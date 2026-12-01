"""Ponte SOTA para a Gemini Decisions API (``gemini-decision-1``) e cascata System-1.

A Gemini Decisions API (``POST /v1beta/decisions``, anunciada em 2026-11-11)
avalia ate 1.000 perguntas fechadas (``noul``/``choice``/``score``) sobre um
input multimodal compartilhado em um unico forward pass -- 150-250 ms,
$0.10/1M tokens de input, output gratis. O formato de perguntas e quase
identico ao da Laya (``{type, instructions, criteria}``), o que permite a
cascata System-1 local -> nuvem calibrada:

  - ``decide_s1`` tenta primeiro ``laya_predict`` (System-1 local, Tier 6,
    custo marginal zero, ~33 ms em GPU) para entradas texto-only;
  - escala para ``gemini-decision-1`` quando a Laya esta indisponivel/gated
    (fallback heuristico), quando o input e multimodal (imagem/audio/video/
    PDF -- a Laya so ve texto) ou quando o chamador exige a nuvem.

Proveniencia: toda resposta carrega ``Provenia`` (contrato Secao 4 de
data/engine_capabilities.json), reutilizando o dataclass de ``llm.laya_bridge``.

Invariantes:
  - IMPORT LAZY de ``google.genai``: o modulo importa sem a SDK instalada;
  - chave resolvida de GEMINI_API_KEY/GOOGLE_API_KEY (env ou registro
    Windows), nunca logada;
  - nao toca decisao de modelo/custo ($) -- fonte unica segue em
    llm/routing_policy.py (Tier 0).
"""

from __future__ import annotations

import logging
import os
import time
from typing import Any

from llm.decision_pool import DECISION_POOL_NAME, _sha8, decision_pool_manager
from llm.laya_bridge import (
    Provenia,
    has_abstained_or_low_confidence,
    laya_choice_overflow_qids,
    laya_multilingual_failover,
    laya_predict,
    laya_predict_remote,
)
from llm.vegaml_bridge import (
    band_review_qids,
    vegaml_answers_normalized,
    vegaml_decide,
    vegaml_engine_name,
    vegaml_provenia,
)

__all__ = [
    "CONTROL_PLANE_S1_QUESTIONS",
    "DECISIONS_API_VERSION",
    "DEFAULT_S1_MIN_CONFIDENCE",
    "GEMINI_DECISION_MODEL",
    "MAX_CHOICE_OPTIONS",
    "MAX_DECISION_QUESTIONS",
    "MAX_SCORE_LEVELS",
    "QUESTION_TYPES",
    "DecisionResult",
    "GeminiDecisionsClient",
    "decide",
    "decide_control_plane",
    "decide_s1",
    "default_min_confidence",
    "is_multimodal_input",
    "normalize_questions",
]

logger = logging.getLogger(__name__)

GEMINI_DECISION_MODEL: str = "gemini-decision-1"
DECISIONS_API_VERSION: str = "v1beta"
DEFAULT_S1_MIN_CONFIDENCE: float = 0.55
QUESTION_TYPES: tuple[str, ...] = ("noul", "choice", "score")
MIN_CHOICE_OPTIONS: int = 2
MAX_CHOICE_OPTIONS: int = 255
MAX_SCORE_LEVELS: int = 255
MAX_DECISION_QUESTIONS: int = 1000
ENV_NOT_CONFIGURED: str = "GeminiDecisionsClient nao configurado: GEMINI_API_KEY/GOOGLE_API_KEY ausente."

_ENV_KEYS: tuple[str, ...] = ("GEMINI_API_KEY", "GOOGLE_API_KEY", "GOOGLE_GENAI_API_KEY")


def default_min_confidence() -> float:
    """Retorna limiar S1 padrao para escalar predicoes Laya incertas para gemini-decision-1."""
    raw = os.environ.get("CHICO_S1_MIN_CONFIDENCE")
    if raw is None or not raw.strip():
        return DEFAULT_S1_MIN_CONFIDENCE
    try:
        return max(0.0, min(1.0, float(raw)))
    except ValueError:
        return DEFAULT_S1_MIN_CONFIDENCE


def _env_loaded() -> bool:
    return bool(os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"))


def _load_env_once() -> None:
    """Carrega .env/.env.local uma unica vez, sem depender de core.config."""
    if _env_loaded():
        return
    try:
        from utils.env_loader import load_env  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        load_env()
    except Exception as e:  # pylint: disable=broad-except
        logger.debug("[gemini-decisions] load_env indisponivel: %s", e)


def _resolve_api_keys() -> list[str]:
    """Resolve candidatas: pool dedicado 'decision' primeiro, fallback Gemini/Google."""
    _load_env_once()
    try:
        candidates = decision_pool_manager.iter_candidate_keys()
        if candidates:
            return candidates
        if decision_pool_manager.has_credentials:
            # Credenciais existem mas estao todas em cooldown/revogacao:
            # reload() reconstruiria os estados e apagaria os bloqueios.
            return []
        decision_pool_manager.reload(read_registry=True)
        return decision_pool_manager.iter_candidate_keys()
    except Exception as e:  # pylint: disable=broad-except
        logger.debug("[gemini-decisions] decision_pool indisponivel: %s", e)
    keys: list[str] = []
    for key in _ENV_KEYS:
        val = (os.environ.get(key) or "").strip()
        if val and val not in keys:
            keys.append(val)
    return keys


def _resolve_api_key() -> str:
    """Primeira candidata do pool 'decision' (ou fallback)."""
    keys = _resolve_api_keys()
    return keys[0] if keys else ""


_MEDIA_PART_TYPES: frozenset[str] = frozenset(
    {
        "image",
        "img",
        "audio",
        "video",
        "pdf",
        "file",
        "media",
        "blob",
        "binary",
        "document",
        "inline_data",
        "file_data",
    }
)
_MEDIA_DATA_KEYS: frozenset[str] = frozenset(
    {
        "inline_data",
        "inlinedata",
        "file_data",
        "filedata",
        "image_url",
        "image",
        "audio",
        "video",
        "pdf",
        "media",
        "blob",
    }
)
_MEDIA_MIME_PREFIXES: tuple[str, ...] = ("image/", "audio/", "video/", "application/pdf")
_MAX_MEDIA_SCAN_DEPTH: int = 8


def _dict_direto_tem_midia(obj: dict[Any, Any]) -> bool:
    """Verifica marcadores de midia diretos num unico dicionario."""
    part_type = obj.get("type")
    if isinstance(part_type, str) and part_type.strip().lower() in _MEDIA_PART_TYPES:
        return True
    mime = obj.get("mime_type") or obj.get("mimetype")
    if isinstance(mime, str) and mime.strip().lower().startswith(_MEDIA_MIME_PREFIXES):
        return True
    return any(str(key).lower() in _MEDIA_DATA_KEYS and value for key, value in obj.items())


def _dict_tem_marcador_midia(obj: Any, depth: int = 0) -> bool:
    """Varredura recursiva por marcadores de midia reais (chaves de blob, tipos
    de parte de midia e mime_type midia). Dicts de estado arbitrarios
    (ex.: ``{"pot": 100, "street": "flop"}``) NAO sao multimodais -- so
    conteudo explicitamente binario/midia escala para a nuvem."""
    if depth > _MAX_MEDIA_SCAN_DEPTH:
        return False
    if isinstance(obj, (list, tuple)):
        return any(_dict_tem_marcador_midia(item, depth + 1) for item in obj)
    if not isinstance(obj, dict):
        return False
    if _dict_direto_tem_midia(obj):
        return True
    return any(_dict_tem_marcador_midia(value, depth + 1) for value in obj.values())


def is_multimodal_input(state: Any) -> bool:
    """True quando ``state`` carrega conteudo multimodal de verdade.

    - ``str`` -> texto puro;
    - ``list``/``tuple`` -> blocos de conteudo: qualquer parte dict com
      ``type`` nao-texto (semantica original de content-parts) ou marcador
      de midia aninhado;
    - ``dict`` -> somente com marcador de midia explicito (chave de blob,
      ``type`` de midia, ``mime_type`` midia) -- dicts textuais/estruturados
      seguem o caminho local da Laya.
    """
    if isinstance(state, str):
        return False
    if isinstance(state, (list, tuple)):
        return any(
            isinstance(b, dict) and b.get("type") not in (None, "text") for b in state
        ) or _dict_tem_marcador_midia(state)
    if isinstance(state, dict):
        return _dict_tem_marcador_midia(state)
    return False


def _normalize_instructions(raw: Any) -> Any:
    """Instructions aceita str ou lista de blocos de texto; devolve como esta."""
    if isinstance(raw, str):
        return raw.strip()
    if isinstance(raw, list):
        return [b for b in raw if isinstance(b, dict)]
    return raw


def _norm_noul_criteria(qid: str, criteria: Any) -> dict[str, str] | None:
    """Criteria ``noul``: aceita ``{"true":..,"false":..}`` (Laya) e devolve
    o shape do SDK ``true_description``/``false_description``."""
    if criteria is None:
        return None
    if not isinstance(criteria, dict):
        raise ValueError(f"questions[{qid!r}].criteria (noul) deve ser mapa true/false.")
    mapped: dict[str, str] = {}
    for k, v in criteria.items():
        key = str(k)
        if key in ("true", "false"):
            key = f"{key}_description"
        if key in ("true_description", "false_description"):
            mapped[key] = str(v)
    return mapped or None


def _norm_choice_criteria(qid: str, criteria: Any) -> dict[str, str]:
    if not isinstance(criteria, dict) or not MIN_CHOICE_OPTIONS <= len(criteria) <= MAX_CHOICE_OPTIONS:
        raise ValueError(
            f"questions[{qid!r}].criteria (choice) deve ser mapa com {MIN_CHOICE_OPTIONS}..{MAX_CHOICE_OPTIONS} opcoes."
        )
    return {str(k): str(v) for k, v in criteria.items()}


def _norm_score_criteria(qid: str, criteria: Any) -> list[str]:
    if not isinstance(criteria, list) or not 2 <= len(criteria) <= MAX_SCORE_LEVELS:
        raise ValueError(
            f"questions[{qid!r}].criteria (score) deve ser lista ordenada com 2..{MAX_SCORE_LEVELS} niveis (rubrica)."
        )
    return [str(c) for c in criteria]


_CRITERIA_NORMALIZERS: dict[str, Any] = {
    "noul": _norm_noul_criteria,
    "choice": _norm_choice_criteria,
    "score": _norm_score_criteria,
}


def _normalize_question_entry(qid: Any, spec: Any) -> dict[str, Any]:
    """Valida um item de ``questions`` e devolve a entrada normalizada."""
    if not isinstance(qid, str) or not qid.strip() or len(qid) > 64:
        raise ValueError(f"question id invalido: {qid!r} (ate 64 chars, [A-Za-z0-9_-]).")
    if not isinstance(spec, dict):
        raise ValueError(f"questions[{qid!r}] deve ser um mapa com type/instructions/criteria.")
    qtype = str(spec.get("type") or "").strip().lower()
    if qtype not in QUESTION_TYPES:
        raise ValueError(f"questions[{qid!r}].type invalido: {qtype!r} (use noul|choice|score).")
    instructions = _normalize_instructions(spec.get("instructions"))
    if not instructions:
        raise ValueError(f"questions[{qid!r}].instructions obrigatorio.")

    item: dict[str, Any] = {"type": qtype, "instructions": instructions}
    criteria = _CRITERIA_NORMALIZERS[qtype](qid, spec.get("criteria"))
    if criteria is not None:
        item["criteria"] = criteria
    return item


def normalize_questions(questions: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Valida e normaliza perguntas no formato aceito pela Decisions API.

    Aceita o mesmo shape da Laya (``{type, instructions, criteria}``):
      - ``noul``: criteria opcional ``{"true": ..., "false": ...}``;
      - ``choice``: criteria dict com 2..255 opcoes;
      - ``score``: criteria lista ordenada (rubrica a partir de 0).

    Levanta ``ValueError`` em formato invalido -- falhar alto e melhor que
    deixar a API rejeitar um payload silenciosamente errado.
    """
    if not isinstance(questions, dict) or not questions:
        raise ValueError("questions deve ser um mapa nao vazio de perguntas.")
    if len(questions) > MAX_DECISION_QUESTIONS:
        raise ValueError(f"questions excede o teto da Decisions API ({MAX_DECISION_QUESTIONS}).")
    return {qid: _normalize_question_entry(qid, spec) for qid, spec in questions.items()}


def _to_api_input(state: Any) -> Any:
    """Converte ``state`` para o campo ``input`` da Decisions API."""
    if isinstance(state, str):
        return state
    if isinstance(state, (list, tuple)):
        return list(state)
    if isinstance(state, dict):
        return state
    return str(state)


class GeminiDecisionsClient:
    """Cliente hermetico para ``client.decisions.create`` (google-genai >=3.2).

    Suporta pool de chaves: ``api_keys`` ordenado (dedicadas DECISION_API_*
    primeiro, fallback Gemini/Google depois) com failover por tentativa.
    """

    def __init__(
        self,
        api_key: str | None = None,
        api_keys: list[str] | None = None,
        model: str = GEMINI_DECISION_MODEL,
    ) -> None:
        # ``None`` = cliente gerido pelo pool: as candidatas sao resolvidas a
        # cada chamada, para que cooldown/revogacao entre tentativas seja
        # respeitado em vez de reutilizar um snapshot congelado no __init__.
        if api_keys is not None:
            self._explicit_keys: list[str] | None = list(dict.fromkeys(k for k in api_keys if k))
        elif api_key is not None:
            self._explicit_keys = [api_key] if api_key else []
        else:
            self._explicit_keys = None
        self._api_keys = _resolve_api_keys() if self._explicit_keys is None else list(self._explicit_keys)
        self._model = model
        self._clients: dict[str, Any] = {}

    def _candidate_keys(self) -> list[str]:
        """Candidatas vigentes: explicitas preservadas (mesmo fora do pool);
        pool-managed consulta ``iter_candidate_keys`` a cada chamada."""
        if self._explicit_keys is not None:
            return list(self._explicit_keys)
        return _resolve_api_keys()

    @property
    def is_configured(self) -> bool:
        return any(self._candidate_keys())

    @property
    def model(self) -> str:
        return self._model

    @property
    def api_keys(self) -> list[str]:
        return self._candidate_keys()

    def _get_client(self, api_key: str) -> Any:
        if api_key not in self._clients:
            from google import genai  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

            self._clients[api_key] = genai.Client(
                api_key=api_key,
                http_options={"api_version": DECISIONS_API_VERSION},
            )
        return self._clients[api_key]

    def create(
        self,
        state: Any,
        questions: dict[str, dict[str, Any]],
        key: str | None = None,
    ) -> Any:
        """Executa ``decisions.create`` e devolve a resposta crua do SDK."""
        api_key = key or next(iter(self._candidate_keys()), "")
        if not api_key:
            raise ValueError(ENV_NOT_CONFIGURED)
        normalized = normalize_questions(questions)
        return self._get_client(api_key).decisions.create(
            model=self._model,
            input=_to_api_input(state),
            questions=normalized,
        )


def _as_dict(obj: Any) -> dict[str, Any]:
    """Converte modelo pydantic/dict para dict de forma defensiva."""
    if isinstance(obj, dict):
        return obj
    dump = getattr(obj, "model_dump", None)
    if callable(dump):
        try:
            dumped = dump(mode="python")
            if isinstance(dumped, dict):
                return dumped
        except Exception as e:  # pylint: disable=broad-except
            logger.debug("[gemini-decisions] model_dump falhou: %s", e)
    return {k: getattr(obj, k) for k in dir(obj) if not k.startswith("_")} if obj is not None else {}


def _float_or_none(value: Any) -> float | None:
    try:
        return float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None


def _answer_from_gemini(raw: Any) -> dict[str, Any]:
    """Normaliza um Answer do SDK (union noul/choice/score) para dict estavel."""
    data = _as_dict(raw)
    qtype = str(data.get("type") or "").lower()
    out: dict[str, Any] = {"type": qtype, "confidence": _float_or_none(data.get("confidence"))}
    if qtype == "noul":
        out["noul"] = _float_or_none(data.get("noul"))
    elif qtype == "choice":
        out["choice"] = data.get("choice")
        out["probabilities"] = {str(k): _float_or_none(v) for k, v in dict(data.get("probabilities") or {}).items()}
    elif qtype == "score":
        out["score"] = _float_or_none(data.get("score"))
        out["legend"] = {str(k): str(v) for k, v in dict(data.get("legend") or {}).items()}
        out["probabilities"] = {str(k): _float_or_none(v) for k, v in dict(data.get("probabilities") or {}).items()}
    else:
        out["raw"] = data
    return out


def _answer_from_laya(raw: Any, qtype: str) -> dict[str, Any]:
    """Normaliza uma resposta da Laya para o mesmo shape de DecisionAnswer, preservando probabilidades."""
    data = _as_dict(raw)
    out: dict[str, Any] = {"type": qtype, "confidence": _float_or_none(data.get("confidence"))}
    ans_conf = _float_or_none(data.get("answer_confidence"))
    if ans_conf is not None:
        out["answer_confidence"] = ans_conf
    raw_probs = data.get("probabilities") or data.get("probs")
    if isinstance(raw_probs, dict) and raw_probs:
        out["probabilities"] = {str(k): _float_or_none(v) for k, v in raw_probs.items()}
    if qtype == "noul":
        out["noul"] = _float_or_none(data.get("noul", data.get("probability", data.get("value"))))
    elif qtype == "choice":
        out["choice"] = data.get("choice", data.get("answer"))
    elif qtype == "score":
        out["score"] = _float_or_none(data.get("score", data.get("value")))
    return out


def _laya_answers(pred: Any, questions: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Extrai answers por questao do resultado bruto da Laya predict."""
    raw = getattr(pred, "answers", None)
    inner = raw.get("answers", raw) if isinstance(raw, dict) else {}
    type_counts: dict[str, int] = {}
    for spec in questions.values():
        qtype = str(spec.get("type") or "")
        type_counts[qtype] = type_counts.get(qtype, 0) + 1
    answers: dict[str, Any] = {}
    for qid, spec in questions.items():
        qtype = str(spec.get("type") or "")
        entry = inner.get(qid) if isinstance(inner, dict) else None
        if entry is None:
            if type_counts.get(qtype, 0) != 1:
                # O agregado do pred (noul/choice/score unico) nao da para
                # associar inequivocamente a esta pergunta -- trata como
                # ausente em vez de fabricar uma resposta.
                continue
            # fallback: campos agregados do LayaPrediction
            entry = {
                "noul": getattr(pred, "noul", None),
                "choice": getattr(pred, "choice", None),
                "score": getattr(pred, "score", None),
                "confidence": getattr(pred, "confidence", None),
            }
        answers[qid] = _answer_from_laya(entry, qtype)
    return answers


def _laya_answer_present(answer: dict[str, Any], qtype: str) -> bool:
    """True quando a resposta tem valor no campo do tipo da pergunta.

    ``0``/``0.0`` sao respostas validas; somente ``None`` (ou campo ausente)
    conta como resposta faltante.
    """
    if qtype not in ("noul", "choice", "score"):
        return True
    return answer.get(qtype) is not None


def _laya_missing(answers: dict[str, Any], questions: dict[str, dict[str, Any]]) -> list[str]:
    """Qids sem resposta utilizavel: ausentes de ``answers`` ou com o campo
    do tipo ``None`` (``0`` segue valido)."""
    return [
        qid
        for qid, spec in questions.items()
        if qid not in answers or not _laya_answer_present(answers[qid], str(spec.get("type") or ""))
    ]


def _provenia_gemini(model: str, latency_ms: float, n_tokens: int, multimodal: bool) -> Provenia:
    return Provenia(
        engine_id="gemini-decision-1",
        implementation_level="trained-model",
        runtime_used="google-genai v1beta (cloud)",
        model_used=model,
        intended_model=model,
        weights_loaded=True,
        fallback_used=False,
        assumptions=[
            "decisions-api-single-forward-pass",
            "closed-set-questions-only",
            f"multimodal={multimodal}",
            f"latency_ms={latency_ms:.1f}",
            f"n_tokens={n_tokens}",
        ],
        limitations=[
            "paid-api-0.10-per-1m-input-tokens",
            "requires-GEMINI_API_KEY-or-GOOGLE_API_KEY",
            "beta-endpoint-v1beta",
        ],
        units=["ms", "n_tokens", "probability", "score"],
    )


def _provenia_laya(pred: Any, engine_id: str = "laya-s1-trained") -> Provenia:
    base = getattr(pred, "provenia", None)
    if isinstance(base, Provenia):
        return Provenia(
            engine_id=engine_id,
            implementation_level=base.implementation_level,
            runtime_used=base.runtime_used,
            model_used=base.model_used,
            intended_model=base.intended_model,
            weights_loaded=base.weights_loaded,
            fallback_used=base.fallback_used,
            assumptions=[*base.assumptions, "cascata-laya-primeiro"],
            limitations=list(base.limitations),
            units=list(base.units),
        )
    return Provenia(
        engine_id=engine_id,
        implementation_level="trained-model",
        runtime_used="unknown",
        model_used="",
        intended_model="",
        weights_loaded=True,
        fallback_used=False,
        assumptions=["cascata-laya-primeiro"],
        limitations=[],
        units=["probability", "score"],
    )


class DecisionResult:
    """Resultado normalizado de uma decisao System-1 (Laya ou Gemini Decision 1)."""

    def __init__(
        self,
        answers: dict[str, dict[str, Any]],
        engine: str,
        model_used: str,
        latency_ms: float,
        n_tokens: int,
        provenia: Provenia,
    ) -> None:
        self.answers = answers
        self.engine = engine
        self.model_used = model_used
        self.latency_ms = round(latency_ms, 2)
        self.n_tokens = n_tokens
        self.provenia = provenia

    def answer(self, qid: str) -> dict[str, Any] | None:
        return self.answers.get(qid)

    def to_dict(self) -> dict[str, Any]:
        return {
            "engine": self.engine,
            "model_used": self.model_used,
            "latency_ms": self.latency_ms,
            "n_tokens": self.n_tokens,
            "answers": self.answers,
            "provenia": {
                "engine_id": self.provenia.engine_id,
                "implementation_level": self.provenia.implementation_level,
                "runtime_used": self.provenia.runtime_used,
                "model_used": self.provenia.model_used,
                "intended_model": self.provenia.intended_model,
                "weights_loaded": self.provenia.weights_loaded,
                "fallback_used": self.provenia.fallback_used,
            },
        }


def _extract_usage_n_tokens(response: Any) -> int:
    usage = _as_dict(getattr(response, "usage", None)) if response is not None else {}
    for key in ("total_tokens", "totalTokenCount", "total"):
        val = _float_or_none(usage.get(key))
        if val is not None:
            return int(val)
    return 0


def _status_code_of(err: BaseException) -> int:
    """Extrai HTTP status de erros do SDK genai de forma defensiva."""
    code = getattr(err, "code", None)
    if isinstance(code, int):
        return code
    status = getattr(err, "status_code", None)
    if isinstance(status, int):
        return status
    return 0


def _raise_if_project_quota(err: Exception, api_key: str, remaining_keys: list[str]) -> None:
    """HTTP 429 aborta o failover somente com projeto comprovado em TODAS as restantes.

    Cota e por PROJETO: se a chave que falhou e as candidatas restantes tem a
    mesma associacao de projeto (``project_of``), insistir e inutil. Chaves sem
    associacao (fora do pool) ou de projeto divergente seguem sendo tentadas.
    """
    failed_project = decision_pool_manager.project_of(api_key)
    if failed_project and all(decision_pool_manager.project_of(k) == failed_project for k in remaining_keys):
        raise RuntimeError(
            f"[gemini-decisions] HTTP 429: cota do projeto "
            f"'{decision_pool_manager.project_name}' esgotada; cooldown aplicado pelo pool."
        ) from err


def _create_with_key_failover(
    cli: GeminiDecisionsClient,
    state: Any,
    normalized: dict[str, dict[str, Any]],
):
    """Failover por chave do pool 'decision': 4xx/429/5xx marcam breaker e rotacionam.

    Erros de validacao (400) e erros sem status nao rotacionam -- sao
    deterministicos e falhariam igual com outra chave.
    """
    keys = cli.api_keys
    if not keys:
        raise RuntimeError(f"[gemini-decisions] pool '{DECISION_POOL_NAME}' sem chave saudavel.")
    last_err: Exception | None = None
    for idx, api_key in enumerate(keys):
        try:
            return cli.create(state, normalized, key=api_key)
        except Exception as e:  # pylint: disable=broad-except
            last_err = e
            status = _status_code_of(e)
            if status == 400 or not status:
                raise
            decision_pool_manager.mark_failure(api_key, status_code=status)
            if status == 429:
                _raise_if_project_quota(e, api_key, keys[idx + 1 :])
            logger.debug("[gemini-decisions] chave sha8=%.8s falhou HTTP %s; failover.", _sha8(api_key), status)
    raise RuntimeError(f"[gemini-decisions] pool '{DECISION_POOL_NAME}' sem chave saudavel.") from last_err


def _gemini_answer_present(raw: Any, qtype: str) -> bool:
    """True quando a Answer tem valor no campo do tipo (``0``/``False`` validos;
    ``None`` ou campo ausente conta como resposta faltante)."""
    field = {"noul": "noul", "choice": "choice", "score": "score"}.get(qtype)
    if field is None:
        return raw is not None
    return _as_dict(raw).get(field) is not None


def _validated_answers(response: Any, normalized: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Extrai ``answers`` do response; rejeita prompt bloqueado e respostas
    sem o valor de decisao do tipo (ex.: ``choice``/``noul``/``score`` nulos)."""
    feedback = _as_dict(getattr(response, "prompt_feedback", None) or getattr(response, "promptFeedback", None))
    block_reason = feedback.get("block_reason") or feedback.get("blockReason")
    if block_reason:
        raise RuntimeError(f"[gemini-decisions] prompt bloqueado pela Decisions API: {block_reason}")

    raw_answers = _as_dict(getattr(response, "answers", None))
    missing = [
        qid
        for qid, spec in normalized.items()
        if not _gemini_answer_present(raw_answers.get(qid), str(spec.get("type") or ""))
    ]
    if missing:
        raise RuntimeError(f"[gemini-decisions] Decisions API omitiu respostas para: {', '.join(missing)}.")
    return {qid: _answer_from_gemini(raw_answers[qid]) for qid in normalized}


def decide(
    state: Any,
    questions: dict[str, dict[str, Any]],
    client: GeminiDecisionsClient | None = None,
) -> DecisionResult:
    """Executa a Decisions API com failover pelo pool 'decision'."""
    inicio = time.perf_counter()
    normalized = normalize_questions(questions)
    cli = client or GeminiDecisionsClient()
    response = _create_with_key_failover(cli, state, normalized)
    if response is None:  # pragma: no cover - defensivo
        raise RuntimeError("[gemini-decisions] resposta vazia do SDK.")
    latency_ms = (time.perf_counter() - inicio) * 1000.0

    answers = _validated_answers(response, normalized)
    n_tokens = _extract_usage_n_tokens(response)

    return DecisionResult(
        answers=answers,
        engine="gemini-decision-1",
        model_used=cli.model,
        latency_ms=latency_ms,
        n_tokens=n_tokens,
        provenia=_provenia_gemini(cli.model, latency_ms, n_tokens, is_multimodal_input(state)),
    )


def _gemini_available(client: GeminiDecisionsClient | None) -> bool:
    cli = client or GeminiDecisionsClient()
    return cli.is_configured


def _avaliar_vegaml_com_candidato(
    state: Any,
    questions: dict[str, dict[str, Any]],
    normalized: dict[str, dict[str, Any]],
    cli: GeminiDecisionsClient,
    *,
    ignore_review_band: bool = False,
) -> tuple[DecisionResult | None, DecisionResult | None]:
    """Tier local vegaml (reader 0.8B/cascade conformal, texto/estruturado).

    Retorna ``(accepted, candidate)``:
      - ``accepted`` e ``None`` quando o tier esta desligado (``CHICO_VEGAML_LOCAL``),
        o reader nao carregou, as respostas vieram incompletas ou alguma answer
        saiu ``route="review"``/``unsettled`` com nuvem configurada;
      - ``candidate`` preserva o ``DecisionResult`` ja computado para reutilizacao
        em failover se a nuvem falhar, evitando dupla inferencia.
    """
    raw = vegaml_decide(state, dict(questions))
    if not isinstance(raw, dict):
        return None, None
    answers = vegaml_answers_normalized(raw, normalized)
    missing = _laya_missing(answers, normalized)
    if missing:
        logger.debug("[gemini-decisions] vegaml sem answers para %s.", missing)
        return None, None
    has_review = any(str(a.get("route") or "") == "review" for a in answers.values())
    unsettled = [str(q) for q in (raw.get("unsettled") or [])]
    engine_name = vegaml_engine_name()
    latency_ms = float(raw.get("latency_ms") or 0.0)
    n_tokens = int(raw.get("n_tokens") or 0)
    res = DecisionResult(
        answers=answers,
        engine=engine_name,
        model_used=engine_name,
        latency_ms=latency_ms,
        n_tokens=n_tokens,
        provenia=vegaml_provenia(engine_name, latency_ms, n_tokens),
    )
    if has_review:
        res.provenia.assumptions.append("band-review-no-cloud" if not cli.is_configured else "band-review-ignored")
    if unsettled:
        res.provenia.assumptions.append(f"cascade-unsettled={','.join(unsettled)}")
    cal_version = raw.get("calibration_version")
    if cal_version:
        res.provenia.assumptions.append(f"calibration={cal_version}")
    if (has_review or unsettled) and cli.is_configured and not ignore_review_band:
        return None, res
    return res, res


def _tentar_vegaml_decisao(
    state: Any,
    questions: dict[str, dict[str, Any]],
    normalized: dict[str, dict[str, Any]],
    cli: GeminiDecisionsClient,
    *,
    ignore_review_band: bool = False,
) -> DecisionResult | None:
    """Tier local vegaml (reader 0.8B conformal): gratuito para texto/estruturado."""
    accepted, _ = _avaliar_vegaml_com_candidato(
        state,
        questions,
        normalized,
        cli,
        ignore_review_band=ignore_review_band,
    )
    return accepted


def _laya_decision_result(pred: Any, questions: dict[str, dict[str, Any]], engine: str) -> DecisionResult:
    """DecisionResult a partir de um ``laya_predict`` (engine ``laya-s1-trained`` ou ``-fallback``).

    Resposta incompta nunca vira decisao: qid sem valor no campo do tipo
    levanta erro explicito em vez de devolver ``DecisionResult`` vazio.
    """
    answers = _laya_answers(pred, questions)
    missing = _laya_missing(answers, questions)
    if missing:
        raise RuntimeError(f"[gemini-decisions] Laya ({engine}) sem respostas para {missing}.")
    return DecisionResult(
        answers=answers,
        engine=engine,
        model_used=str(getattr(pred, "model_used", "") or ""),
        latency_ms=float(getattr(pred, "latency_ms", 0.0) or 0.0),
        n_tokens=int(getattr(pred, "n_tokens", 0) or 0),
        provenia=_provenia_laya(pred, engine_id=engine),
    )


def _laya_predict_com_servico(
    state: Any,
    questions: dict[str, dict[str, Any]],
) -> Any:
    """Predict System-1 local com degrau de microservico HTTP (:8192).

    Ordem:
      - ``CHICO_LAYA_PREFER_SERVICE=1`` -> microservico primeiro (pesos quentes);
      - ``laya_predict`` in-process (GPU/custo zero);
      - se o resultado esta em ``fallback_used`` (CPU-gated/checkpoint ausente)
        ou falhou, o microservico dedicado e sondado -- neste host (GTX 1060 6GB
        sm_61 com PyTorch CPU para Laya), o servico :8192 executa o checkpoint
        322M com 0 MiB de VRAM consumida da placa.
    O microservico nunca e consultado quando o caminho in-process ja entregou
    predicao treinada -- o fast path local permanece intocado.
    """
    remote_tried = False
    if os.environ.get("CHICO_LAYA_PREFER_SERVICE", "0") == "1":
        remote_tried = True
        remote = laya_predict_remote(state, questions=dict(questions))
        if remote is not None and not getattr(remote.provenia, "fallback_used", True):
            return remote
    try:
        pred = laya_predict(state, questions=dict(questions))
    except Exception as e:  # pylint: disable=broad-except
        logger.debug("[gemini-decisions] laya_predict falhou (%s).", e)
        pred = None
    if pred is not None and not getattr(getattr(pred, "provenia", None), "fallback_used", True):
        return pred
    if not remote_tried:
        remote = laya_predict_remote(state, questions=dict(questions))
        if remote is not None:
            return remote
    return pred


def _laya_tem_respostas_completas(pred: Any, normalized: dict[str, dict[str, Any]]) -> bool:
    """True quando ``pred`` responde todos os qids de ``normalized``."""
    answers = _laya_answers(pred, normalized)
    return not _laya_missing(answers, normalized)


def _failover_para_laya_apos_erro_nuvem(
    state: Any,
    questions: dict[str, dict[str, Any]],
    normalized: dict[str, dict[str, Any]],
    pred_existente: Any,
    cloud_error: Exception,
    *,
    cli: GeminiDecisionsClient | None = None,
    vegaml_existente: DecisionResult | None = None,
) -> DecisionResult | None:
    """Degrada graciosamente para vegaml local (reutilizando candidato) e depois laya-multilingual."""
    vegaml_res = vegaml_existente
    if vegaml_res is None:
        vegaml_res = _tentar_vegaml_decisao(
            state,
            questions,
            normalized,
            cli or GeminiDecisionsClient(),
            ignore_review_band=True,
        )
    if vegaml_res is not None:
        vegaml_res.provenia.fallback_used = True
        if "failover-from-gemini-decision-1" not in vegaml_res.provenia.assumptions:
            vegaml_res.provenia.assumptions.append("failover-from-gemini-decision-1")
        logger.warning(
            "[gemini-decisions] gemini-decision-1 indisponivel (%s); failover para %s.",
            cloud_error,
            vegaml_res.engine,
        )
        return vegaml_res
    pred = pred_existente if pred_existente is not None else _laya_predict_com_servico(state, questions)
    allow_cpu_env = os.environ.get("CHICO_LAYA_CPU_ON_CLOUD_FAILOVER", "0") == "1"
    pred_in_fallback = getattr(getattr(pred, "provenia", None), "fallback_used", True)
    if pred is None or (pred_in_fallback and allow_cpu_env):
        pred = laya_multilingual_failover(
            state,
            questions=dict(questions),
            allow_cpu_weights=allow_cpu_env,
        )
    if pred is None or not _laya_tem_respostas_completas(pred, normalized):
        return None
    engine = (
        "laya-s1-trained" if not getattr(getattr(pred, "provenia", None), "fallback_used", True) else "laya-s1-fallback"
    )
    res = _laya_decision_result(pred, normalized, engine=engine)
    res.provenia.fallback_used = True
    if "failover-from-gemini-decision-1" not in res.provenia.assumptions:
        res.provenia.assumptions.append("failover-from-gemini-decision-1")
    logger.warning("[gemini-decisions] gemini-decision-1 indisponivel (%s); failover para %s.", cloud_error, engine)
    return res


def _tentar_decide_com_failover(
    state: Any,
    questions: dict[str, dict[str, Any]],
    normalized: dict[str, dict[str, Any]],
    cli: GeminiDecisionsClient,
    pred_existente: Any,
    *,
    allow_laya_failover: bool,
    vegaml_existente: DecisionResult | None = None,
) -> DecisionResult:
    """Executa ``decide()`` com failover automatico para vegaml/Laya Multilingual se permitido."""
    try:
        return decide(state, normalized, client=cli)
    except Exception as cloud_err:  # pylint: disable=broad-except
        if allow_laya_failover:
            failover_res = _failover_para_laya_apos_erro_nuvem(
                state,
                questions,
                normalized,
                pred_existente,
                cloud_err,
                cli=cli,
                vegaml_existente=vegaml_existente,
            )
            if failover_res is not None:
                return failover_res
        raise


def _escalar_vegaml_ou_nuvem(
    state: Any,
    questions: dict[str, dict[str, Any]],
    normalized: dict[str, dict[str, Any]],
    cli: GeminiDecisionsClient,
    pred: Any,
    *,
    allow_laya_failover: bool,
) -> DecisionResult | None:
    """Tenta vegaml local antes de escalar para a nuvem; devolve None se sem nuvem e sem vegaml."""
    accepted, vegaml_cand = _avaliar_vegaml_com_candidato(state, questions, normalized, cli)
    if accepted is not None:
        return accepted
    if cli.is_configured:
        return _tentar_decide_com_failover(
            state,
            questions,
            normalized,
            cli,
            pred,
            allow_laya_failover=allow_laya_failover,
            vegaml_existente=vegaml_cand,
        )
    return vegaml_cand


def _avaliar_predicao_laya_ou_escalonar(
    state: Any,
    questions: dict[str, dict[str, Any]],
    normalized: dict[str, dict[str, Any]],
    cli: GeminiDecisionsClient,
    pred: Any,
    *,
    min_confidence: float | None,
    allow_laya_failover: bool,
) -> DecisionResult | None:
    """Retorna DecisionResult treinado/escalonado quando ``pred`` nao esta em fallback."""
    if pred is None or getattr(getattr(pred, "provenia", None), "fallback_used", True):
        return None
    answers = _laya_answers(pred, normalized)
    missing = _laya_missing(answers, normalized)
    if missing:
        logger.debug("[gemini-decisions] laya sem answers para %s; escalando para vegaml/nuvem.", missing)
        escalated = _escalar_vegaml_ou_nuvem(
            state,
            questions,
            normalized,
            cli,
            pred,
            allow_laya_failover=allow_laya_failover,
        )
        if escalated is not None:
            return escalated
        raise RuntimeError(f"[gemini-decisions] Laya sem respostas para {missing} e GeminiDecisionsClient sem chave.")

    # Banda de revisao por pergunta (vegaml_band / data/vegaml_review_bands.json):
    # confidence abaixo da linha da pergunta escala para vegaml local e depois nuvem.
    band_qids = band_review_qids(answers)
    if band_qids:
        escalated = _escalar_vegaml_ou_nuvem(
            state,
            questions,
            normalized,
            cli,
            pred,
            allow_laya_failover=allow_laya_failover,
        )
        if escalated is not None:
            return escalated
        res = _laya_decision_result(pred, normalized, engine="laya-s1-trained")
        res.provenia.assumptions.append("band-review-no-cloud")
        return res

    if min_confidence is not None and has_abstained_or_low_confidence(pred, min_confidence):
        escalated = _escalar_vegaml_ou_nuvem(
            state,
            questions,
            normalized,
            cli,
            pred,
            allow_laya_failover=allow_laya_failover,
        )
        if escalated is not None:
            return escalated
        res = _laya_decision_result(pred, normalized, engine="laya-s1-trained")
        res.provenia.assumptions.append("min-confidence-gate-unmet-no-cloud")
        return res
    return _laya_decision_result(pred, normalized, engine="laya-s1-trained")


def decide_s1(
    state: Any,
    questions: dict[str, dict[str, Any]],
    client: GeminiDecisionsClient | None = None,
    prefer_cloud: bool = False,
    *,
    min_confidence: float | None = None,
    allow_laya_failover: bool = True,
) -> DecisionResult:
    """Cascata System-1 bidirecional: Laya local -> vegaml local -> Gemini Decision 1.

    Regras medidas:
      - input multimodal -> Gemini direto (``gemini-direct-for-multimodal``);
      - ``prefer_cloud=True`` -> Gemini primeiro, com failover automatico para
        vegaml/``laya-multilingual`` se ``allow_laya_failover=True``;
      - ``questions`` validada uma unica vez no topo (``normalize_questions``);
      - texto-only -> ``laya_predict`` in-process / microservico HTTP :8192;
        se o gate ``min_confidence``/banda nao for atingido ou Laya estiver em fallback,
        tenta ``vegaml`` local e so entao escalona para a Decisions API com failover.
    """
    cli = client or GeminiDecisionsClient()
    normalized = normalize_questions(questions)

    if is_multimodal_input(state):
        return decide(state, normalized, client=cli)
    if prefer_cloud:
        return _tentar_decide_com_failover(
            state, questions, normalized, cli, None, allow_laya_failover=allow_laya_failover
        )

    # ``choice`` acima do teto pratico do head Laya (~20 opcoes / 256 tokens de
    # saida) degrada silenciosamente; com nuvem configurada, vai direto para ela
    # (mesma regra do input multimodal). Sem nuvem, o caminho local segue.
    overflow_qids = laya_choice_overflow_qids(normalized)
    if overflow_qids and cli.is_configured:
        logger.debug("[gemini-decisions] choice acima do teto Laya (%s); preferindo nuvem.", overflow_qids)
        return _tentar_decide_com_failover(
            state, questions, normalized, cli, None, allow_laya_failover=allow_laya_failover
        )

    pred = _laya_predict_com_servico(state, questions)
    trained_res = _avaliar_predicao_laya_ou_escalonar(
        state,
        questions,
        normalized,
        cli,
        pred,
        min_confidence=min_confidence,
        allow_laya_failover=allow_laya_failover,
    )
    if trained_res is not None:
        return trained_res

    # Tier vegaml local (gratuito, conformal): antes da nuvem paga e do fallback
    # heuristico da Laya. Desligado por default via CHICO_VEGAML_LOCAL.
    accepted, vegaml_cand = _avaliar_vegaml_com_candidato(state, questions, normalized, cli)
    if accepted is not None:
        return accepted

    if cli.is_configured:
        logger.debug("[gemini-decisions] laya em fallback; escalando para %s.", cli.model)
        return _tentar_decide_com_failover(
            state,
            questions,
            normalized,
            cli,
            pred,
            allow_laya_failover=allow_laya_failover,
            vegaml_existente=vegaml_cand,
        )

    if pred is not None:
        return _laya_decision_result(pred, normalized, engine="laya-s1-fallback")
    raise RuntimeError("Nenhum motor de decisao disponivel: Laya falhou e GeminiDecisionsClient sem chave.")


CONTROL_PLANE_S1_QUESTIONS: dict[str, dict[str, Any]] = {
    "route_tier": {
        "type": "choice",
        "instructions": "Select the optimal execution tier for this task balancing capability and cost.",
        "criteria": {
            "apex_carbon": "Critical multi-repo architecture, security defense, or extreme formal proof escalation.",
            "edge_local": "Short triage, local parsing, translation, or privacy-sensitive local 6GB GPU task.",
            "fast_worker": "Everyday multi-file coding, builds, tests, or structured extraction.",
            "frontier_neon": "Complex engineering, PMev math proofs, or 256K-1M graph traversal.",
        },
    },
    "thinking_effort": {
        "type": "choice",
        "instructions": "Select the minimum thinking_level required to satisfy quality.",
        "criteria": {
            "high": "Default multi-step engineering, tool calling, and debugging.",
            "low": "Fast chat, simple lookup, or latency-sensitive triage.",
            "medium": "Interactive coding or UI prototyping.",
            "xhigh": "Hard multi-step math/PMev proofs or race-condition audits where high saturates.",
        },
    },
    "needs_long_decode": {
        "type": "noul",
        "instructions": "Does a single response likely require more than 65,536 output+thinking tokens?",
        "criteria": {
            "true": "Monolithic formal proof, exhaustive multi-file generation, or deep synthesis exceeding 64K tokens.",
            "false": "Normal interactive turn or agentic step finishing under 64K tokens.",
        },
    },
    "complexity_score": {
        "type": "score",
        "instructions": "Rate task structural complexity from 0 (trivial) to 3 (frontier).",
        "criteria": [
            "0: trivial lookup or formatting",
            "1: standard bounded edit or query",
            "2: multi-file engineering or coupled debugging",
            "3: frontier mathematical proof or cross-layer architecture",
        ],
    },
}


def decide_control_plane(
    state: Any,
    *,
    confidence_threshold: float = 0.85,
    prefer_cloud: bool = False,
    client: GeminiDecisionsClient | None = None,
) -> dict[str, Any]:
    """Executa plano de controle System-1 em passe unico empacotando 4 perguntas tipadas."""
    res = decide_s1(
        state,
        CONTROL_PLANE_S1_QUESTIONS,
        client=client,
        prefer_cloud=prefer_cloud,
        min_confidence=confidence_threshold,
    )
    route_ans = res.answer("route_tier") or {}
    effort_ans = res.answer("thinking_effort") or {}
    long_ans = res.answer("needs_long_decode") or {}
    comp_ans = res.answer("complexity_score") or {}

    conf = float(route_ans.get("confidence") or 0.0)
    circuit_action = "execute_direct" if conf >= confidence_threshold else "escalate_planner"

    return {
        "route_tier": route_ans.get("choice", "fast_worker"),
        "thinking_effort": effort_ans.get("choice", "high"),
        "needs_long_decode": bool((long_ans.get("noul") or 0.0) >= 0.55),
        "complexity_score": comp_ans.get("score"),
        "confidence": conf,
        "circuit_action": circuit_action,
        "engine": res.engine,
        "latency_ms": res.latency_ms,
        "n_tokens": res.n_tokens,
    }


def decisions_available() -> bool:
    """True quando ha chave Gemini configurada para a Decisions API."""
    return bool(_resolve_api_key())
