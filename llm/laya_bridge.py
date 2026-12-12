"""Adaptador System-1 da Laya para o ecossistema Chico SOTA.

Classifica intencao zero-download: ``laya.Router.route()`` detecta script,
lingua e a familia de modelo recomendada (english vs. multilingual) SEM
baixar checkpoints nem carregar CUDA -- apenas ``laya.lang.analyse``
(pure-python; <0.5 ms apos warmup).

IMPORT LAZY: ``import laya`` carrega torch em ~1.5s (verificado). Portanto
``from laya.router import Router`` e ``from laya.lang import analyse`` sao
executados DENTRO de metodos, nunca no nivel de modulo. Assim
``import llm.laya_bridge`` (e por extensao routing_policy/arbitrator) fica
livre de torch. A primeira classificacao paga o warmup; as demais reaproveitam
o Router cached em LayaRouter._router.

Provenia (data/engine_capabilities.json, contrato Secao 4):
  - nivel 1 "primitive": route()-only, SEM pesos (este modulo).
  - nivel 2 "trained-model": predict() (choice/score/noul), GPU-gated, fase 4.

Invariantes:
  - saida sempre carrega provenia;
  - fallback (HeuristicRouter) preserva a funcionalidade (sem deps pesadas);
  - nunca toca o caminho de decisao de modelo/custo ($), fonte-unica em
    llm/routing_policy.py::avaliacao_uso_condicional_pro (Tier 0).
"""

from __future__ import annotations

# pylint: disable=too-many-lines
import contextlib
from dataclasses import dataclass
import inspect
import json
import logging
import os
import re
import threading
import time
from typing import Any
import urllib.request

__all__ = [
    "CANONICAL_LAYA_MODEL",
    "CANONICAL_LAYA_REPO",
    "DEFAULT_LAYA_SERVICE_URL",
    "Provenia",
    "LayaIntent",
    "LayaRouter",
    "HeuristicRouter",
    "classificar_intencao",
    "compor_advisory_s1",
    "ruin_priority_from_intencao",
    "ruin_priority_from_laya_prediction",
    "LayaPrediction",
    "laya_predict",
    "laya_predict_remote",
    "reset_laya_service_circuit",
    "predict_batch",
    "LAYA_DEFAULT_QUESTIONS",
    "LAYA_MAX_CHOICE_OPTIONS",
    "LAYA_POKER_PRESETS",
    "LAYA_MULTILINGUAL_DEFAULT_REVISION",
    "LAYA_GATE_STATES",
    "get_laya_multilingual_revision",
    "get_laya_version",
    "compute_jev_confidence",
    "laya_shortlist_choice",
    "has_abstained_or_low_confidence",
    "low_confidence_or_abstained_qids",
    "laya_multilingual_failover",
    "laya_choice_overflow_qids",
    "noul_as_binary_choice",
    "normalize_state_with_translategemma",
]

logger = logging.getLogger(__name__)

# Versao Canonica e Unica de Producao SOTA: laya-multilingual (mmBERT-base, 322M).
CANONICAL_LAYA_MODEL: str = "multilingual"
CANONICAL_LAYA_REPO: str = "convaiinnovations/laya-multilingual"
LAYA_MULTILINGUAL_DEFAULT_REVISION: str = "e4e9ddf21a7b1903b7acffd8814ad4307bf63a67"
LAYA_GATE_STATES: tuple[str, str, str] = ("passed", "abstained", "unevaluated")

# Teto pratico do head de decisao da Laya (~256 tokens de saida): ``choice``
# com mais opcoes degrada silenciosamente (limite upstream ~20 opcoes).
# Acima disso o decisor deve preferir a Gemini Decisions API quando configurada.
LAYA_MAX_CHOICE_OPTIONS: int = 20


def get_laya_version() -> str:
    """Retorna a versao instalada de `laya` (>=0.5.4) sem importar torch."""
    try:
        from importlib.metadata import version as pkg_version  # noqa: PLC0415

        return pkg_version("laya")
    except Exception:  # pylint: disable=broad-except
        return "0.5.4"


def get_laya_multilingual_revision() -> str:
    """Retorna a revisao pinned da laya-multilingual (laya>=0.5.4) sem importar torch."""
    try:
        from laya import revisions as laya_revisions_mod  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        pinned = getattr(laya_revisions_mod, "PINNED_REVISIONS", None)
        if not isinstance(pinned, dict):
            import laya  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

            pinned = getattr(laya, "PINNED_REVISIONS", None)
        if isinstance(pinned, dict):
            rev = pinned.get(CANONICAL_LAYA_REPO)
            if isinstance(rev, str) and rev:
                return rev
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[laya-s1] PINNED_REVISIONS indisponivel (%s); usando default.", exc)
    return LAYA_MULTILINGUAL_DEFAULT_REVISION


# laya.route().model -> familia de modelo Chico (llm/model_registry.py).
# "english"  -> pequeno modelo local de lingua inglesa (Tier 6 Edge: qwen/gemma en)
# "multilingual"/typed-decisions -> familia multilingue
FAMILIA_MODELO_POR_LAYA: dict[str, str] = {
    "english": "small-english",
    "multilingual": "multilingual",
    "typed-decisions": "multilingual",
}

_LATIN_RE = re.compile(r"[\u0000-\u024F\u1E00-\u1EFF]")


@dataclass
class Provenia:
    """Contrato minimo de provenia Secao 4 (10 campos) de data/engine_capabilities.json."""

    engine_id: str
    implementation_level: str  # primitive | simulation | trained-model
    runtime_used: str
    model_used: str
    intended_model: str
    weights_loaded: bool
    fallback_used: bool
    assumptions: list[str]
    limitations: list[str]
    units: list[str]


@dataclass
class LayaIntent:
    """Classificacao System-1 zero-download de uma intencao de requisicao.

    Campos derivados diretamente da saida verificada de ``laya.Router().route()``:
      RouteDecision{model, repo, reason, detection:{script, script_profile,
      language, is_english, non_latin_fraction}, workflow}.
    ``idioma`` reflete a familia de modelo (``english``/``multilingual``), enquanto
    ``idioma_detectado`` carrega o codigo ISO opcional de ``detection["language"]``
    (ex.: ``"pt"``, ``"es"``, ``"en"``, ou ``None``).
    """

    idioma: str
    script: str
    is_english: bool
    modelo_sugerido: str
    nao_latin_fraction_pct: float
    reason: str
    provenia: Provenia
    idioma_detectado: str | None = None

    def metadados_s1(self) -> dict[str, Any]:
        """Serializa para Task.metadata['intencao_s1'] (consumidor: arbitrator)."""
        p = self.provenia
        return {
            "idioma": self.idioma,
            "idioma_detectado": self.idioma_detectado,
            "script": self.script,
            "is_english": self.is_english,
            "modelo_sugerido": self.modelo_sugerido,
            "nao_latin_fraction_pct": self.nao_latin_fraction_pct,
            "reason": self.reason,
            "provenia": {
                "engine_id": p.engine_id,
                "implementation_level": p.implementation_level,
                "runtime_used": p.runtime_used,
                "model_used": p.model_used,
                "intended_model": p.intended_model,
                "weights_loaded": p.weights_loaded,
                "fallback_used": p.fallback_used,
            },
        }


class HeuristicRouter:
    """Fallback determinista, sem dependencia pesada (Unicode script heuristic).

    Usa apenas regex (Lei de Shannon: script != intencao). Nunca falha.
    """

    @staticmethod
    def _frac_non_latin(text: str) -> float:
        if not text:
            return 0.0
        non_latin = sum(1 for c in text if not _LATIN_RE.match(c))
        return non_latin / len(text)

    @classmethod
    def classificar(cls, text: str) -> LayaIntent:
        frac = cls._frac_non_latin(text or "")
        is_en = bool(re.search(r"[A-Za-z]{4,}", text or ""))
        script = "latin" if frac <= 0.30 else "non-latin"
        idioma = "english" if (is_en and script == "latin") else "multilingual"
        return LayaIntent(
            idioma=idioma,
            script=script,
            is_english=is_en,
            modelo_sugerido=FAMILIA_MODELO_POR_LAYA.get(idioma, "multilingual"),
            nao_latin_fraction_pct=round(frac * 100, 2),
            reason=f"heuristic-fallback(frac={frac:.3f},en_like={is_en})",
            provenia=Provenia(
                engine_id="heuristic-script-detector",
                implementation_level="simulation",
                runtime_used="python",
                model_used="",
                intended_model=idioma,
                weights_loaded=False,
                fallback_used=True,
                assumptions=["regex-only", "no-ml-deps"],
                limitations=["not-laya", "shannon-script-only"],
                units=["script", "language", "probability"],
            ),
        )


def _supported_kwargs(callable_obj: Any, candidate_names: tuple[str, ...]) -> set[str]:
    """Retorna subconjunto de ``candidate_names`` aceito por ``callable_obj``."""
    with contextlib.suppress(TypeError, ValueError):
        params = inspect.signature(callable_obj).parameters
        if any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values()):
            return set(candidate_names)
        return {name for name in candidate_names if name in params}
    return set()


def _default_calibration_path() -> str | None:
    """Retorna o caminho de calibracao empirica da Laya no poker quando existente."""
    from pathlib import Path  # noqa: PLC0415

    env_path = os.environ.get("CHICO_LAYA_CALIBRATION_PATH")
    if env_path and Path(env_path).is_file():
        return str(Path(env_path))
    default_path = Path(__file__).resolve().parent.parent / "data" / "laya_poker_calibration.json"
    return str(default_path) if default_path.is_file() else None


def _cached_bundle_revision() -> str | None:
    """Retorna o commit SHA em cache local de convaiinnovations/laya quando existir."""
    from pathlib import Path  # noqa: PLC0415

    hub_dir = Path.home() / ".cache" / "huggingface" / "hub" / "models--convaiinnovations--laya"
    ref_main = hub_dir / "refs" / "main"
    if ref_main.is_file():
        with contextlib.suppress(OSError):
            sha = ref_main.read_text(encoding="utf-8").strip()
            if sha and (hub_dir / "snapshots" / sha).is_dir():
                return sha
    snaps = hub_dir / "snapshots"
    if snaps.is_dir():
        for entry in sorted(snaps.iterdir()):
            if entry.is_dir() and (entry / "multilingual").is_dir():
                return entry.name
    return None


def _has_cached_laya_snapshot() -> bool:
    """Detecta se o snapshot local da Laya ja existe em cache HF (bundle ou standalone)."""
    from pathlib import Path  # noqa: PLC0415

    if _cached_bundle_revision() is not None:
        return True
    hub_dir = Path.home() / ".cache" / "huggingface" / "hub"
    standalone_snap = (
        hub_dir / "models--convaiinnovations--laya-multilingual" / "snapshots" / LAYA_MULTILINGUAL_DEFAULT_REVISION
    )
    return standalone_snap.is_dir()


def _build_laya_router(router_cls: Any) -> Any:
    """Instancia Router com suporte a Vega (>8K tokens), revisao compativel e calibracao quando aceitos."""
    kwargs: dict[str, Any] = {"default": CANONICAL_LAYA_MODEL}
    supported = _supported_kwargs(
        router_cls,
        ("vega", "vega_over_tokens", "revisions", "agent_kwargs", "standalone_repos"),
    )
    if "vega" in supported:
        kwargs["vega"] = "auto"
    if "vega_over_tokens" in supported:
        kwargs["vega_over_tokens"] = 8192
    use_standalone = os.environ.get("CHICO_LAYA_STANDALONE_REPOS", "0") == "1"
    if use_standalone and "standalone_repos" in supported:
        kwargs["standalone_repos"] = True
    if "revisions" in supported:
        if use_standalone:
            kwargs["revisions"] = {CANONICAL_LAYA_MODEL: LAYA_MULTILINGUAL_DEFAULT_REVISION}
        else:
            bundle_rev = _cached_bundle_revision()
            if bundle_rev:
                kwargs["revisions"] = {CANONICAL_LAYA_MODEL: bundle_rev}
    cal_path = _default_calibration_path()
    if cal_path and "agent_kwargs" in supported:
        kwargs["agent_kwargs"] = {"calibration": cal_path}
    return router_cls(**kwargs)


class LayaRouter:
    """Adaptador System-1 da Laya (rote()) zero-download.

    O Router e carregado preguicosamente (lazy) na primeira chamada -- nunca
    em import. Assim core/arbitrator.py e llm/routing_policy.py permanecem
    livres de torch.
    """

    _router: Any = None
    _tentado: bool = False
    _load_lock: threading.Lock = threading.Lock()

    @classmethod
    def _carregar_router(cls, retry: bool = False) -> Any:
        if retry:
            cls._tentado = False
            cls._router = None
        if not cls._tentado:
            with cls._load_lock:
                if cls._tentado:
                    return cls._router
                cls._tentado = True
                try:
                    # lazy: from laya.router evita importar laya/__init__ (torch).
                    from laya.router import Router as _Router  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

                    cls._router = _build_laya_router(_Router)
                    logger.debug("[laya-s1] Router carregado (lazy, default=%s).", CANONICAL_LAYA_MODEL)
                except Exception as e:  # pylint: disable=broad-except
                    logger.debug("[laya-s1] laya indisponivel (%s); fallback heuristico.", e)
                    cls._router = None
        return cls._router

    @classmethod
    def disponivel(cls) -> bool:
        return cls._carregar_router() is not None

    @classmethod
    def obter_router_preditivo(cls) -> Any:
        """Retorna o Router compartilhado, retentando se tentativa anterior falhou."""
        return cls._carregar_router(retry=cls._tentado and cls._router is None)

    @classmethod
    def classificar_intencao(cls, state: str | dict[str, Any]) -> LayaIntent:
        """Classifica uma intencao zero-download (rote()). Sempre retorna LayaIntent."""
        if isinstance(state, dict):
            text = state.get("description") or state.get("query") or state.get("text") or ""
        else:
            text = state or ""

        router = cls._carregar_router()
        if router is not None and text:
            try:
                decision = router.route(text)  # RouteDecision: model/reason/detection/...
                det = decision.get("detection", {}) if isinstance(decision, dict) else {}
                idioma = decision.get("model", "multilingual")
                raw_lang = det.get("language")
                idioma_detectado = raw_lang if isinstance(raw_lang, str) and raw_lang else None
                non_latin = float(det.get("non_latin_fraction", 0.0))
                return LayaIntent(
                    idioma=idioma,
                    script=str(det.get("script", "unknown")),
                    is_english=bool(det.get("is_english", False)),
                    modelo_sugerido=FAMILIA_MODELO_POR_LAYA.get(idioma, "multilingual"),
                    nao_latin_fraction_pct=round(non_latin * 100, 2),
                    reason=str(decision.get("reason", "")),
                    idioma_detectado=idioma_detectado,
                    provenia=Provenia(
                        engine_id="laya-s1",
                        implementation_level="primitive",
                        runtime_used="python",
                        model_used="",
                        intended_model=idioma,
                        weights_loaded=False,
                        fallback_used=False,
                        assumptions=[
                            "laya-route-is-zero-download",
                            "script-language-detection-is-deterministic",
                        ],
                        limitations=[
                            "predict-trained-model-path-is-gpu-gated-fase4",
                            "zero-download-route-does-not-emit-choice-or-noul",
                            "primeira-classificacao-paga-warmup-torch-1.5s",
                        ],
                        units=["script", "language", "probability"],
                    ),
                )
            except Exception as e:  # pylint: disable=broad-except
                logger.debug("[laya-s1] route() falhou (%s); fallback heuristico.", e)
        # Fallback sempre disponivel: HeuristicRouter (sem deps).
        return HeuristicRouter.classificar(text or "")


# API de modulo: consumidor real de LayaRouter (evita instancia a cada chamada).
classificar_intencao = LayaRouter.classificar_intencao


def compor_advisory_s1(system_prompt: str, user_prompt: str) -> tuple[str, dict[str, Any] | None]:
    """Compoe o sinal System-1 da Laya com qualquer backend LLM, sem autoridade.

    O contrato e deliberadamente compacto: nao injeta texto livre derivado da
    entrada, nao troca modelo/provedor e informa quando a rota e fallback.
    Respeita ``CHICO_S1_LAYA=0`` como kill-switch unificado com o Arbitrator.
    """
    if os.environ.get("CHICO_S1_LAYA", "1") == "0":
        return system_prompt, None
    marcador = "[System-1 advisory \u2014 Laya; input-side signal, not an answer or authority]"
    if not user_prompt or marcador in system_prompt:
        return system_prompt, None
    try:
        metadata = classificar_intencao(user_prompt).metadados_s1()
        provenance = metadata.get("provenia", {})
        advisory = (
            f"{marcador}\n"
            f"script={metadata.get('script', 'unknown')}; "
            f"language_family={metadata.get('idioma', 'unknown')}; "
            f"non_latin_fraction_pct={metadata.get('nao_latin_fraction_pct', 0)}; "
            f"engine={provenance.get('engine_id', 'unknown')}; "
            f"implementation_level={provenance.get('implementation_level', 'unknown')}; "
            f"weights_loaded={bool(provenance.get('weights_loaded', False))}. "
            "Advisory only: reason from the original request and evidence."
        )
        return f"{system_prompt}\n\n{advisory}", metadata
    except Exception as error:  # pylint: disable=broad-exception-caught
        logger.debug("[laya-s1] composition unavailable: %s", error)
        return system_prompt, None


# =============================================================================
# CAMADA S1-TRAINED: predict() (Fase 4 -- GPU-gated)
# =============================================================================


@dataclass
class LayaPrediction:
    """Resultado de laya.predict() (single forward pass com laya-multilingual).

    Carrega as grandezas do System-1 treinado:
      - choice: opcao selecionada (indice + label)
      - score:  pontuacao numerica calibrada
      - noul:   probabilidade calibrada (escala [0, 1])
      - confidence: confianca calibrada via entropia de Shannon (escala [0, 1])
    Sempre acompanhado de provenia Secao 4.
    """

    answers: dict[str, Any]
    model_used: str
    device: str
    n_tokens: int
    latency_ms: float
    noul: float | None
    choice: str | None
    score: float | None
    provenia: Provenia
    confidence: float | None = None


# Presets reutilizaveis (conforme documentacao laya): tipos question/choice/score/noul.
# Cada preset e um conjunto de questoes tipadas para o forward pass unico.
LAYA_DEFAULT_QUESTIONS: dict[str, dict[str, Any]] = {
    "guard": {
        "type": "noul",
        "instructions": (
            "Assess the input for operational risk, unsafe instructions, or content "
            "that falls outside safe policy boundaries."
        ),
    },
    "triage": {
        "type": "choice",
        "instructions": "Classify the complexity tier of the input.",
        "criteria": {
            "simple": "Trivial, factual, single-step lookup or calculation.",
            "moderate": "Multi-step reasoning, requires synthesis or comparison.",
            "complex": "Open-ended analysis, creative synthesis, or strategic planning.",
        },
    },
    "router": {
        "type": "score",
        "instructions": "Rate the linguistic uncertainty of this input (0.0 = certain Latin/script known, 1.0 = highly uncertain/non-Latin).",
        "criteria": ["low", "medium", "high"],
    },
}

# Presets SOTA Canonicos para Poker & Game Theory
LAYA_POKER_PRESETS: dict[str, dict[str, Any]] = {
    "street_triage": {
        "board_texture": {
            "type": "choice",
            "instructions": "Classifique a textura do bordo quanto a conectividade dinamica.",
            "criteria": {
                "dry": "Bordo desconectado, rainbow, pouca interacao de draws.",
                "wet": "Coordenado, duas ou tres cartas do mesmo naipe, sequencias possiveis.",
                "monotone": "Tres ou mais cartas do mesmo naipe presente no bordo.",
                "paired": "Bordo com par dobrado, potencial de full house/quadra.",
            },
        },
        "hero_perceived_line": {
            "type": "choice",
            "instructions": "Qual a linha otima inferida pelo Sistema 1?",
            "criteria": {
                "value_pure": "Mao no topo do range; aposta por valor linear.",
                "bluff_pressure": "Aposta polarizada explorando assimetria de ICM.",
                "pot_control": "Check/Call preservando stack de sobrevivencia.",
                "surrender_fold": "EV de sobrevivencia negativo; desistencia obrigatoria.",
            },
        },
        "bubble_danger": {
            "type": "noul",
            "instructions": "O cenario apresenta risco iminente de eliminacao antes do payjump?",
        },
    },
    "icm_pressure": {
        "bubble_pressure_tier": {
            "type": "score",
            "instructions": "Avalie o nivel de pressao de ICM sobre o Hero de 0 (baixo) a 3 (extremo).",
            "criteria": ["low_icm", "moderate_icm", "severe_bubble", "final_table_payjump"],
        },
        "elimination_risk": {
            "type": "noul",
            "instructions": "O Hero corre risco imediato de bustout nesta acao?",
        },
    },
}


def _detect_device() -> str:
    """Detecta o device disponivel sem forcar torch a carregar no import.

    CPU host -> 'cpu'. GPU host (Tier 6 Edge AI) -> 'cuda'.
    """
    force_cpu = os.environ.get("CHICO_FORCE_CPU_LAYA", "0") == "1"
    if force_cpu:
        return "cpu"
    try:
        import torch  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        if torch.cuda.is_available():
            return "cuda"
    except Exception as e:  # pylint: disable=broad-except
        logger.debug("[laya-s1] CUDA indisponivel; fallback 'cpu' (%s).", e)
    return "cpu"


def _allow_cpu_predict(allow_cpu_failover: bool = False) -> bool:
    """Override Tier-0: permite tentar laya.predict() em host CPU.

    Demoroso (download 322M + forward ~350ms/CPU). Apenas para validacao,
    failover explicito ou quando o arbitro Tier 0 autoriza explicitamente.
    """
    return allow_cpu_failover or os.environ.get("CHICO_LAYA_PREDICT_ALLOW_CPU", "0") == "1"


def _parse_single_answer_dict(
    resp: Any, qtype: str | None
) -> tuple[float | None, str | None, float | None, float | None]:
    if not isinstance(resp, dict):
        return None, None, None, None
    conf = None
    if "confidence" in resp:
        with contextlib.suppress(ValueError, TypeError):
            conf = float(resp["confidence"])
    noul, choice, score = None, None, None
    if qtype == "noul":
        noul = float(resp.get("noul", resp.get("probability", resp.get("value", 0.0))))
    elif qtype == "choice":
        choice = str(resp.get("choice", resp.get("answer", "")))
    elif qtype == "score":
        score = float(resp.get("score", resp.get("value", 0.0)))
    return noul, choice, score, conf


def _fallback_extract_fields(
    result: dict[str, Any], noul: float | None, choice: str | None, score: float | None
) -> tuple[float | None, str | None, float | None]:
    if noul is None and isinstance(result, dict):
        noul_val = result.get("noul", result.get("calibrated_probability"))
        noul = float(noul_val) if noul_val is not None else None
    if choice is None and isinstance(result, dict):
        ch_val = result.get("choice", result.get("selected"))
        choice = str(ch_val) if ch_val is not None else None
    if score is None and isinstance(result, dict):
        sc_val = result.get("score", result.get("value"))
        score = float(sc_val) if sc_val is not None else None
    return noul, choice, score


def _extract_answers_fields(
    answers: dict[str, Any], qs: dict[str, dict[str, Any]]
) -> tuple[float | None, str | None, float | None, float | None]:
    noul: float | None = None
    choice: str | None = None
    score: float | None = None
    conf: float | None = None
    for qid, qdef in qs.items():
        if qid not in answers:
            continue
        n, c, s, cf = _parse_single_answer_dict(answers[qid], qdef.get("type"))
        if n is not None:
            noul = n
        if c is not None:
            choice = c
        if s is not None:
            score = s
        if cf is not None:
            conf = cf
    return noul, choice, score, conf


def _extrair_grandes_dados(
    result: dict[str, Any], qs: dict[str, dict[str, Any]]
) -> tuple[float | None, str | None, float | None, float | None]:
    """Extrai noul, choice, score e confidence do resultado do forward pass da Laya Multilingual."""
    answers = result.get("answers", result) if isinstance(result, dict) else {}
    noul, choice, score, conf = _extract_answers_fields(answers, qs)
    noul, choice, score = _fallback_extract_fields(result, noul, choice, score)
    return noul, choice, score, conf


def _construir_fallback_prediction(
    state: str | dict[str, Any],
    device_str: str,
    inicio: float,
    *,
    assumption_tag: str,
    limitation_extras: list[str],
) -> LayaPrediction:
    """Constroi LayaPrediction heuristico (fallback) a partir de ruin_priority."""
    intent = LayaRouter.classificar_intencao(state)
    rp = ruin_priority_from_intencao(intent.metadados_s1())
    noul_proxy = round(1.0 - (rp - 1.0) / 0.30, 4) if rp > 1.0 else 0.95
    noul_proxy = max(0.0, min(1.0, noul_proxy))
    latency_ms = round((time.perf_counter() - inicio) * 1000.0, 2)
    conf_proxy = round(1.0 - (rp - 1.0) / 0.30, 4) if rp > 1.0 else 1.0
    return LayaPrediction(
        answers={},
        model_used=CANONICAL_LAYA_MODEL,
        device=device_str,
        n_tokens=0,
        latency_ms=latency_ms,
        noul=noul_proxy,
        choice="fallback-heuristic",
        score=noul_proxy,
        confidence=conf_proxy,
        provenia=Provenia(
            engine_id="laya-s1-predict-fallback",
            implementation_level="primitive",
            runtime_used=f"python (fallback, device={device_str})",
            model_used=CANONICAL_LAYA_MODEL,
            intended_model=CANONICAL_LAYA_MODEL,
            weights_loaded=False,
            fallback_used=True,
            assumptions=[
                assumption_tag,
                "noul-proxy-from-ruin-priority",
                "zero-download-route-is-deterministic",
                f"canonical-model={CANONICAL_LAYA_MODEL}",
            ],
            limitations=[
                *limitation_extras,
                "noul-is-proxy-not-calibrated",
            ],
            units=["ms", "probability"],
        ),
    )


def _obter_predict_router() -> Any:
    """Router preditivo: compartilha o cache do ``LayaRouter`` (checkpoint unico).

    Antes existia um segundo singleton (``_PREDICT_ROUTER``) que podia carregar
    o checkpoint 322M uma segunda vez no mesmo processo. Se a tentativa
    anterior falhou (``_tentado`` sem ``_router``), ``retry=True`` tenta o
    import novamente -- ex.: dependencia instalada apos o primeiro route().
    """
    router = LayaRouter.obter_router_preditivo()
    if router is None:
        raise RuntimeError("laya.router indisponivel")
    return router


def _extract_tokens_from_usage(usage: dict[str, Any]) -> int | None:
    """Extrai contagem de tokens de um dicionario de uso individual."""
    for total_key in ("total_tokens", "total", "totalTokenCount"):
        if usage.get(total_key) is not None:
            return int(usage[total_key])
    inp = int(usage.get("input_tokens") or 0)
    out = int(usage.get("output_tokens") or 0)
    if inp or out:
        return inp + out
    if usage.get("state_tokens") is not None:
        return int(usage["state_tokens"])
    return None


def _extract_n_tokens(result: dict[str, Any]) -> int:
    """Extrai contagem real de tokens da resposta Laya (``usage`` ou ``token_usage``)."""
    if not isinstance(result, dict):
        return 0
    for key in ("usage", "token_usage"):
        usage = result.get(key)
        if isinstance(usage, dict):
            tokens = _extract_tokens_from_usage(usage)
            if tokens is not None:
                return tokens
    return 0


def _router_predict_kwargs(
    predict_fn: Any,
    eff_max_len: int,
    min_confidence: float | None,
    head_max_len: int | None,
    task: str | None,
    lang: str | None,
    image: Any,
    audio: Any,
    video: Any,
) -> dict[str, Any]:
    """Monta kwargs de ``router.predict`` filtrados pela assinatura real do callable."""
    supported = _supported_kwargs(
        predict_fn, ("max_len", "min_confidence", "head_max_len", "task", "lang", "image", "audio", "video")
    )
    candidates = {
        "max_len": eff_max_len,
        "min_confidence": min_confidence,
        "head_max_len": head_max_len,
        "task": task,
        "lang": lang,
        "image": image,
        "audio": audio,
        "video": video,
    }
    return {name: value for name, value in candidates.items() if value is not None and name in supported}


def _call_router_predict(
    predict_fn: Any,
    state: Any,
    qs: dict[str, dict[str, Any]],
    kwargs: dict[str, Any],
) -> dict[str, Any]:
    """Chama ``predict_fn`` com guarda offline quando ha snapshot cacheado; retenta sem ela em falha."""
    use_offline_guard = _has_cached_laya_snapshot() and os.environ.get("HF_HUB_OFFLINE") is None
    if not use_offline_guard:
        return predict_fn(state, qs, **kwargs)
    os.environ["HF_HUB_OFFLINE"] = "1"
    try:
        return predict_fn(state, qs, **kwargs)
    except Exception:  # noqa: BLE001
        os.environ.pop("HF_HUB_OFFLINE", None)
    finally:
        os.environ.pop("HF_HUB_OFFLINE", None)
    return predict_fn(state, qs, **kwargs)


def _invoke_router_predict(
    router: Any,
    state: Any,
    qs: dict[str, dict[str, Any]],
    model_name: str,
    eff_max_len: int,
    min_confidence: float | None = None,
    *,
    head_max_len: int | None = None,
    task: str | None = None,
    lang: str | None = None,
    image: Any = None,
    audio: Any = None,
    video: Any = None,
) -> dict[str, Any]:
    """Chama ``router.predict`` encaminhando parametros avancados e evitando ida a rede quando em cache."""
    kwargs = _router_predict_kwargs(
        router.predict, eff_max_len, min_confidence, head_max_len, task, lang, image, audio, video
    )
    kwargs["model"] = model_name
    return _call_router_predict(router.predict, state, qs, kwargs)


def _laya_predict_eff_max_len(state: str | dict[str, Any], max_len: int) -> int:
    """Escala automatica de contexto para Hand Histories de Poker (>400 palavras)."""
    state_str = state if isinstance(state, str) else str(state)
    return 8192 if len(state_str.split()) > 400 or max_len > 1024 else max_len


def _tentar_laya_predict_remoto(
    state: str | dict[str, Any],
    qs: dict[str, dict[str, Any]],
    *,
    eff_max_len: int,
    min_confidence: float | None,
    model_override: str | None,
    image: Any,
    audio: Any,
    video: Any,
) -> LayaPrediction | None:
    """Tenta o microservico GPU dedicado (sidecar) quando o operador declara a URL via env.

    Midia nunca vai ao servico: o protocolo /predict e texto-only. Sem a env
    (ou com midia), retorna None e o chamador segue o caminho in-process.
    """
    if image is not None or audio is not None or video is not None:
        return None
    if not any(os.environ.get(key) for key in _LAYA_SERVICE_ENV_KEYS):
        return None
    return laya_predict_remote(
        state,
        questions=qs,
        max_len=eff_max_len,
        min_confidence=min_confidence,
        model_override=model_override,
    )


def _construir_trained_prediction(
    result: dict[str, Any],
    qs: dict[str, dict[str, Any]],
    *,
    model_name: str,
    device_str: str,
    inicio: float,
    eff_max_len: int,
    questions_was_none: bool,
    image: Any,
    audio: Any,
    video: Any,
) -> LayaPrediction:
    """Constroi LayaPrediction do forward pass treinado (resultado de router.predict)."""
    latency_ms = (time.perf_counter() - inicio) * 1000.0
    noul, choice, score, conf = _extrair_grandes_dados(result, qs)
    model_used = result.get("routing", {}).get("model", model_name)
    return LayaPrediction(
        answers=result,
        model_used=model_used,
        device=device_str,
        n_tokens=_extract_n_tokens(result),
        latency_ms=round(latency_ms, 2),
        noul=round(noul, 6) if noul is not None else None,
        choice=choice or None,
        score=round(score, 6) if score is not None else None,
        confidence=round(conf, 6) if conf is not None else None,
        provenia=Provenia(
            engine_id="laya-s1-trained",
            implementation_level="trained-model",
            runtime_used=f"transformers+torch ({device_str})",
            model_used=model_used,
            intended_model=model_name,
            weights_loaded=True,
            fallback_used=False,
            assumptions=[
                "laya-predict-single-forward-pass",
                f"device={device_str}",
                f"canonical-model={CANONICAL_LAYA_MODEL}",
                f"max_len={eff_max_len}",
                "questions=" + ("default" if questions_was_none else "custom"),
                *(["multimodal-input"] if (image is not None or audio is not None or video is not None) else []),
            ],
            limitations=[
                "predict-requires-checkpoint-download-gpu-preferred",
                "cpu-inference-latency-higher",
                "noul-scale-0-to-1",
            ],
            units=["ms", "n_tokens", "probability", "score"],
        ),
    )


def laya_predict(
    state: str | dict[str, Any],
    questions: dict[str, dict[str, Any]] | None = None,
    model_override: str | None = None,
    max_len: int = 1024,
    *,
    min_confidence: float | None = None,
    allow_cpu_failover: bool = False,
    head_max_len: int | None = None,
    task: str | None = None,
    lang: str | None = None,
    image: Any = None,
    audio: Any = None,
    video: Any = None,
) -> LayaPrediction:
    """Executa laya.predict() (full System-1 forward pass com laya-multilingual).

    IMPORT LAZY: carrega torch apenas aqui. Respecta o device detectado --
    CPU host nunca tenta CUDA. Perguntas sobreescrevem os presets default.
    Target canonico SOTA: laya-multilingual (mmBERT-base, 322M). Suporta
    contexto estendido ate 8192 tokens (Vega >8K na v0.4.32) para Hand Histories
    e, no motor vegaml (laya>=0.5.x), midia opcional via ``image``/``audio``/
    ``video`` (texto+imagem+audio+video, ate ~73k tokens de contexto).
    """
    inicio = time.perf_counter()
    device_str = _detect_device()
    qs = questions if questions is not None else LAYA_DEFAULT_QUESTIONS
    eff_max_len = _laya_predict_eff_max_len(state, max_len)

    remote = _tentar_laya_predict_remoto(
        state,
        qs,
        eff_max_len=eff_max_len,
        min_confidence=min_confidence,
        model_override=model_override,
        image=image,
        audio=audio,
        video=video,
    )
    if remote is not None:
        return remote

    cpu_force_block = device_str == "cpu" and not _allow_cpu_predict(allow_cpu_failover)
    if cpu_force_block:
        logger.debug("[laya-s1] CPU only; predict() fallback heuristico (no checkpoint).")
        return _construir_fallback_prediction(
            state,
            device_str,
            inicio,
            assumption_tag="laya-predict-cpu-gated-skipped",
            limitation_extras=[
                "predict-requires-gpu-tier6-edge-ai",
                "no-trained-checkpoint-loaded-on-cpu",
                f"canonical_model={CANONICAL_LAYA_MODEL}",
            ],
        )

    try:
        router = _obter_predict_router()

        # O modelo canonico e sempre 'multilingual', a menos que explicitamente sobrescrito
        model_name = model_override or CANONICAL_LAYA_MODEL
        result = _invoke_router_predict(
            router,
            state,
            qs,
            model_name,
            eff_max_len,
            min_confidence=min_confidence,
            head_max_len=head_max_len,
            task=task,
            lang=lang,
            image=image,
            audio=audio,
            video=video,
        )

        return _construir_trained_prediction(
            result,
            qs,
            model_name=model_name,
            device_str=device_str,
            inicio=inicio,
            eff_max_len=eff_max_len,
            questions_was_none=questions is None,
            image=image,
            audio=audio,
            video=video,
        )
    except Exception as e:  # pylint: disable=broad-except
        logger.debug("[laya-s1] predict() falhou (%s); fallback heuristico.", e)
        return _construir_fallback_prediction(
            state,
            device_str,
            inicio,
            assumption_tag="laya-predict-unavailable-or-failed",
            limitation_extras=[
                str(e),
                "no-trained-checkpoint-loaded",
            ],
        )


def _answer_is_abstained(ans: Any) -> bool:
    """True quando a resposta abstem: gate clássico (``abstained``) ou flags
    conformais do motor vegaml (``abstain``/``unbound`` -- OOD/off-distribution)."""
    if not isinstance(ans, dict):
        return False
    return (
        ans.get("gate") == "abstained"
        or ans.get("abstained") is True
        or ans.get("abstain") is True
        or ans.get("unbound") is True
    )


def _answer_fails_confidence_gate(ans: Any, min_confidence: float | None) -> bool:
    """Retorna True se uma resposta individual abstiver ou ficar abaixo do limiar."""
    if _answer_is_abstained(ans):
        return True
    if not isinstance(ans, dict):
        return False
    if min_confidence is None:
        return False
    raw_conf = ans.get("confidence")
    if raw_conf is None and ans.get("type") == "noul":
        raw_conf = ans.get("noul")
    if raw_conf is None:
        return False
    try:
        return float(raw_conf) < min_confidence
    except (TypeError, ValueError):
        return False


def has_abstained_or_low_confidence(
    pred: LayaPrediction | None,
    min_confidence: float | None = None,
) -> bool:
    """Inspeciona gate de abstencao (laya 0.4.32) ou confianca abaixo de ``min_confidence``."""
    if pred is None:
        return False
    raw = getattr(pred, "answers", None)
    inner = raw.get("answers", raw) if isinstance(raw, dict) else {}
    if isinstance(inner, dict) and any(_answer_fails_confidence_gate(ans, min_confidence) for ans in inner.values()):
        return True
    pred_conf = getattr(pred, "confidence", None)
    return min_confidence is not None and pred_conf is not None and float(pred_conf) < min_confidence


def low_confidence_or_abstained_qids(
    pred: LayaPrediction | None,
    min_confidence: float | None = None,
) -> list[str]:
    """Qids cuja resposta abstem/fica abaixo de ``min_confidence`` (granular por pergunta).

    Se nenhuma pergunta falha individualmente mas a confianca global da predicao
    esta abaixo do limiar, todas as perguntas sao devolvidas.
    """
    if pred is None:
        return []
    raw = getattr(pred, "answers", None)
    inner = raw.get("answers", raw) if isinstance(raw, dict) else {}
    if not isinstance(inner, dict):
        inner = {}
    failing = [str(qid) for qid, ans in inner.items() if _answer_fails_confidence_gate(ans, min_confidence)]
    if failing:
        return failing
    pred_conf = getattr(pred, "confidence", None)
    if min_confidence is not None and pred_conf is not None and float(pred_conf) < min_confidence:
        return [str(qid) for qid in inner]
    return []


def laya_choice_overflow_qids(questions: dict[str, dict[str, Any]] | None) -> list[str]:
    """Qids ``choice`` cujo numero de opcoes excede ``LAYA_MAX_CHOICE_OPTIONS``.

    O head de decisao da Laya trunca criterios alem de ~256 tokens (~20 opcoes
    tipicas); acima do teto a resposta local e silenciosamente degradada e o
    chamador deve preferir a Gemini Decisions API (ate 255 opcoes).
    """
    if not isinstance(questions, dict):
        return []
    overflow: list[str] = []
    for qid, spec in questions.items():
        if not isinstance(spec, dict) or str(spec.get("type") or "").lower() != "choice":
            continue
        criteria = spec.get("criteria")
        n_options = len(criteria) if isinstance(criteria, dict) else 0
        if n_options > LAYA_MAX_CHOICE_OPTIONS:
            overflow.append(qid)
    return overflow


def noul_as_binary_choice(
    questions: dict[str, dict[str, Any]],
    qid: str,
    *,
    true_desc: str | None = None,
    false_desc: str | None = None,
) -> dict[str, dict[str, Any]]:
    """Reformula uma pergunta ``noul`` como ``choice`` binario com chaves neutras.

    Contorno oficial upstream para a subnotificacao de ``noul`` (P(true) ~0.5
    em entradas claramente positivas): o decisor responde A/B em vez de emitir
    probabilidade direta. Retorna copia de ``questions``; spec inexistente ou
    de outro tipo retorna copia inalterada.
    """
    spec = questions.get(qid)
    if not isinstance(spec, dict) or str(spec.get("type") or "").lower() != "noul":
        return dict(questions)
    raw_criteria = spec.get("criteria")
    criteria_map = raw_criteria if isinstance(raw_criteria, dict) else {}
    t_desc = true_desc or str(criteria_map.get("true") or criteria_map.get("true_description") or "Sim / verdadeiro")
    f_desc = false_desc or str(criteria_map.get("false") or criteria_map.get("false_description") or "Nao / falso")
    converted = dict(questions)
    converted[qid] = {
        "type": "choice",
        "instructions": spec.get("instructions"),
        "criteria": {"A": t_desc, "B": f_desc},
    }
    return converted


def laya_multilingual_failover(
    state: str | dict[str, Any],
    questions: dict[str, dict[str, Any]] | None = None,
    *,
    max_len: int | None = None,
    min_confidence: float | None = None,
    allow_cpu_weights: bool = False,
) -> LayaPrediction:
    """Executa failover ordenado para laya-multilingual (:8192 -> in-process -> heuristico)."""
    inicio = time.perf_counter()
    remote = (
        laya_predict_remote(state, questions=questions, max_len=max_len, min_confidence=min_confidence)
        if min_confidence is not None
        else laya_predict_remote(state, questions=questions, max_len=max_len)
    )
    if remote is not None and not getattr(remote.provenia, "fallback_used", True):
        if "laya-multilingual-failover-active" not in remote.provenia.assumptions:
            remote.provenia.assumptions.append("laya-multilingual-failover-active")
        return remote

    try:
        eff_max_len = max_len if max_len is not None else 1024
        pred = laya_predict(
            state,
            questions=questions,
            model_override=CANONICAL_LAYA_MODEL,
            max_len=eff_max_len,
            min_confidence=min_confidence,
            allow_cpu_failover=allow_cpu_weights,
        )
        if "laya-multilingual-failover-active" not in pred.provenia.assumptions:
            pred.provenia.assumptions.append("laya-multilingual-failover-active")
        return pred
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[laya-s1] laya_multilingual_failover erro in-process (%s); heuristico.", exc)
        return _construir_fallback_prediction(
            state,
            _detect_device(),
            inicio,
            assumption_tag="laya-multilingual-failover-active",
            limitation_extras=[str(exc), "no-trained-checkpoint-loaded"],
        )


def _run_router_batch(
    router: Any,
    formatted_requests: list[dict[str, Any]],
    target_model: str,
    batch_size: int,
) -> list[Any]:
    predict_batch_fn: Any = getattr(router, "predict_batch", None)  # noqa: B009
    if callable(predict_batch_fn):
        raw_batch: Any = predict_batch_fn(formatted_requests, batch_size=batch_size)
        return raw_batch if isinstance(raw_batch, list) else []
    return [
        router.predict(
            r.get("state", ""),
            r.get("questions", LAYA_DEFAULT_QUESTIONS),
            model=target_model,
        )
        for r in formatted_requests
    ]


def _build_batch_prediction_item(
    res: dict[str, Any],
    orig_qs: Any,
    device_str: str,
    target_model: str,
    batch_size: int,
) -> LayaPrediction:
    noul, choice, score, conf = _extrair_grandes_dados(res, orig_qs)
    m_used = res.get("routing", {}).get("model", target_model)
    return LayaPrediction(
        answers=res,
        model_used=m_used,
        device=device_str,
        n_tokens=_extract_n_tokens(res),
        latency_ms=0.0,
        noul=round(noul, 6) if noul is not None else None,
        choice=choice or None,
        score=round(score, 6) if score is not None else None,
        confidence=round(conf, 6) if conf is not None else None,
        provenia=Provenia(
            engine_id="laya-s1-trained",
            implementation_level="trained-model",
            runtime_used=f"transformers+torch ({device_str})",
            model_used=m_used,
            intended_model=target_model,
            weights_loaded=True,
            fallback_used=False,
            assumptions=[
                "laya-predict-batch-grouped",
                f"batch_size={batch_size}",
                f"canonical-model={CANONICAL_LAYA_MODEL}",
            ],
            limitations=[
                "predict-requires-checkpoint-download-gpu-preferred",
            ],
            units=["probability", "score"],
        ),
    )


def predict_batch(
    requests: list[dict[str, Any]],
    batch_size: int = 8,
    model_override: str | None = None,
) -> list[LayaPrediction]:
    """Processa lote heterogeneo de predicoes Laya S1 Multilingual.

    Agrupa requisicoes para execucao em batch otimizada via Router.predict_batch()
    quando disponivel, ou despacha individualmente preservando a ordem dos resultados.
    Ideal para avaliacao de mesas multiway (ex: 9 jogadores em FT).
    """
    if not requests:
        return []

    device_str = _detect_device()
    if device_str == "cpu" and not _allow_cpu_predict():
        return [laya_predict(req.get("state", ""), req.get("questions"), model_override) for req in requests]

    try:
        router = _obter_predict_router()
        target_model = model_override or CANONICAL_LAYA_MODEL
        formatted_requests = [dict(r, model=r.get("model", target_model)) for r in requests]
        batch_results = _run_router_batch(router, formatted_requests, target_model, batch_size)
        return [
            _build_batch_prediction_item(
                res,
                requests[i].get("questions", LAYA_DEFAULT_QUESTIONS),
                device_str,
                target_model,
                batch_size,
            )
            for i, res in enumerate(batch_results)
        ]
    except Exception as err:
        logger.debug("[laya-s1] predict_batch falhou (%s); caindo para laya_predict sequencial.", err)
        return [laya_predict(req.get("state", ""), req.get("questions"), model_override) for req in requests]


# =============================================================================
# CAMADA S1-REMOTE: microservico HTTP Laya (:8192)
# =============================================================================

DEFAULT_LAYA_SERVICE_URL: str = "http://127.0.0.1:8192"
_LAYA_SERVICE_ENV_KEYS: tuple[str, ...] = ("CHICO_LAYA_SERVICE_URL", "LAYA_SERVICE_URL")
# Calibrado sobre i9-9900K (CPU): cold JIT atinge ~3.1-4.5s e warm estabiliza em ~86 ms.
_DEFAULT_SERVICE_TIMEOUT_MS: float = 6000.0
_SERVICE_CIRCUIT_LOCK = threading.Lock()
_SERVICE_COOLDOWN_UNTIL: float = 0.0


def reset_laya_service_circuit() -> None:
    """Reinicia o cooldown de falha do microservico :8192 (uso em testes/ops)."""
    global _SERVICE_COOLDOWN_UNTIL  # noqa: PLW0603  # pylint: disable=global-statement
    with _SERVICE_CIRCUIT_LOCK:
        _SERVICE_COOLDOWN_UNTIL = 0.0


def _laya_service_config() -> tuple[str, float]:
    """Base URL e timeout (s) do microservico Laya; ``LAYA_SERVICE_URL`` alinhado ao frontend."""
    url = ""
    for key in _LAYA_SERVICE_ENV_KEYS:
        url = (os.environ.get(key) or "").strip()
        if url:
            break
    if not url:
        url = DEFAULT_LAYA_SERVICE_URL
    try:
        timeout_ms = float(
            os.environ.get("CHICO_LAYA_SERVICE_TIMEOUT_MS", str(int(_DEFAULT_SERVICE_TIMEOUT_MS)))
            or _DEFAULT_SERVICE_TIMEOUT_MS
        )
    except ValueError:
        timeout_ms = _DEFAULT_SERVICE_TIMEOUT_MS
    return url.rstrip("/"), max(0.2, timeout_ms / 1000.0)


def _service_cooldown_seconds() -> float:
    try:
        return max(0.0, float(os.environ.get("CHICO_LAYA_SERVICE_COOLDOWN_S", "5.0") or 0.0))
    except ValueError:
        return 5.0


def _provenia_from_service(raw: Any) -> Provenia:
    data = raw if isinstance(raw, dict) else {}
    return Provenia(
        engine_id=str(data.get("engine_id") or "laya-s1-trained"),
        implementation_level=str(data.get("implementation_level") or "trained-model"),
        runtime_used=str(data.get("runtime_used") or "laya-http-service"),
        model_used=str(data.get("model_used") or ""),
        intended_model=str(data.get("intended_model") or CANONICAL_LAYA_MODEL),
        weights_loaded=bool(data.get("weights_loaded", False)),
        fallback_used=bool(data.get("fallback_used", False)),
        assumptions=[*list(data.get("assumptions") or []), "laya-http-service"],
        limitations=[*list(data.get("limitations") or [])],
        units=[*list(data.get("units") or [])],
    )


def _opt_float(p: dict[str, Any], key: str) -> float | None:
    val = p.get(key)
    return float(val) if val is not None else None


def _parse_remote_prediction(p: dict[str, Any], elapsed_ms: float) -> LayaPrediction | None:
    try:
        raw_choice = p.get("choice")
        return LayaPrediction(
            answers=p.get("answers") or {},
            model_used=str(p.get("model_used") or CANONICAL_LAYA_MODEL),
            device=str(p.get("device") or "remote-service"),
            n_tokens=int(p.get("n_tokens") or 0),
            latency_ms=float(p.get("latency_ms") or elapsed_ms),
            noul=_opt_float(p, "noul"),
            choice=str(raw_choice) if raw_choice is not None else None,
            score=_opt_float(p, "score"),
            confidence=_opt_float(p, "confidence"),
            provenia=_provenia_from_service(p.get("provenia")),
        )
    except (TypeError, ValueError) as e:
        logger.debug("[laya-s1] payload do microservico invalido: %s", e)
        return None


def _build_remote_predict_body(
    state: str | dict[str, Any],
    questions: dict[str, dict[str, Any]] | None,
    max_len: int | None,
    min_confidence: float | None = None,
    model_override: str | None = None,
) -> tuple[bytes, int | None]:
    """Serializa payload JSON para ``/predict`` e retorna ``(body, eff_max_len)``."""
    qs = questions if questions is not None else LAYA_DEFAULT_QUESTIONS
    payload_state = state if isinstance(state, str) else json.dumps(state, ensure_ascii=False)
    eff_max_len = 8192 if len(payload_state.split()) > 400 or (max_len is not None and max_len > 1024) else max_len
    req_payload: dict[str, Any] = {
        "state": payload_state,
        "questions": qs,
        "model": model_override or CANONICAL_LAYA_MODEL,
    }
    if eff_max_len is not None:
        req_payload["max_len"] = eff_max_len
    if min_confidence is not None:
        req_payload["min_confidence"] = min_confidence
    return json.dumps(req_payload).encode("utf-8"), eff_max_len


def _record_service_failure_cooldown(allow_cooldown: bool) -> None:
    """Ativa cooldown do circuito de servico Laya quando permitido."""
    cooldown_s = _service_cooldown_seconds()
    if allow_cooldown and cooldown_s > 0.0:
        with _SERVICE_CIRCUIT_LOCK:
            global _SERVICE_COOLDOWN_UNTIL  # noqa: PLW0603  # pylint: disable=global-statement
            _SERVICE_COOLDOWN_UNTIL = time.monotonic() + cooldown_s


def laya_predict_remote(
    state: str | dict[str, Any],
    questions: dict[str, dict[str, Any]] | None = None,
    timeout_s: float | None = None,
    max_len: int | None = None,
    *,
    min_confidence: float | None = None,
    respect_circuit: bool | None = None,
    model_override: str | None = None,
) -> LayaPrediction | None:
    """Executa ``laya_predict`` no microservico HTTP Laya (``:8192``).

    Retorna ``None`` quando o servico esta fora, lento demais ou responde
    sem ``status=SUCCESS`` -- o chamador decide o fallback (in-process ou
    escalonamento nuvem). ``CHICO_LAYA_SERVICE_DISABLE=1`` desliga a sonda.
    Proveniencia do servico e preservada e marcada com ``laya-http-service``.
    """
    global _SERVICE_COOLDOWN_UNTIL  # noqa: PLW0603  # pylint: disable=global-statement
    if os.environ.get("CHICO_LAYA_SERVICE_DISABLE", "0") == "1":
        return None
    use_circuit = (timeout_s is None) if respect_circuit is None else respect_circuit
    if use_circuit:
        with _SERVICE_CIRCUIT_LOCK:
            if time.monotonic() < _SERVICE_COOLDOWN_UNTIL:
                return None
    base, default_timeout = _laya_service_config()
    body, eff_max_len = _build_remote_predict_body(
        state, questions, max_len, min_confidence=min_confidence, model_override=model_override
    )
    timeout = timeout_s if timeout_s is not None else default_timeout
    if timeout_s is None and eff_max_len is not None and eff_max_len > 1024:
        timeout = max(timeout, 10.0)
    req = urllib.request.Request(  # noqa: S310 - endpoint loopback local (microservico Laya)  # Record-Id: registro-2026-11-12-s1-achados-remediacao
        f"{base}/predict",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    inicio = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 - endpoint loopback local (microservico Laya)  # Record-Id: registro-2026-11-12-s1-achados-remediacao
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:  # pylint: disable=broad-except
        logger.debug("[laya-s1] microservico %s/predict indisponivel: %s", base, e)
        _record_service_failure_cooldown(use_circuit)
        return None
    with _SERVICE_CIRCUIT_LOCK:
        _SERVICE_COOLDOWN_UNTIL = 0.0
    if not isinstance(data, dict) or data.get("status") != "SUCCESS":
        logger.debug("[laya-s1] microservico %s/predict resposta invalida.", base)
        return None
    p = data.get("prediction")
    if not isinstance(p, dict):
        return None
    return _parse_remote_prediction(p, round((time.perf_counter() - inicio) * 1000.0, 2))


def ruin_priority_from_intencao(intencao_s1: dict[str, Any] | None = None) -> float:
    """Etapa 0 (laya S1): converte o sinal System-1 em prior de ruina (Teorema 2).

    ``intencao_s1`` e o sinal bruto da Laya (``Task.metadata['n']`` =
    ``LayaIntent.metadados_s1()``). ``nao_latin_fraction_pct`` [0,100] media o input:
    nao-latim/incerto -> ``ruin_priority`` > 1.0 (prior de sobrevivencia inflado ->
    exige mais equidade para chamar -> cautela, aniquila variancia, SOTA GOLD).
    1.0 = latim/ingles (desativado, backward-compat).

    S1 nao decide os 10 teoremas (invariante Secao Secao 3, 6.6) -- apenas modula o prior de
    sobrevivencia de ``calculate_negative_risk_premium_river`` (Teorema 2, BF<1).
    """
    if not intencao_s1:
        return 1.0
    frac = float(intencao_s1.get("nao_latin_fraction_pct", 0.0)) / 100.0
    prior = 1.0 + frac * 0.30
    return max(1.0, min(1.30, prior))


def ruin_priority_from_laya_prediction(prediction: LayaPrediction | None) -> float:
    """Etapa 0 (laya S1 Multilingual): modula o prior de ruina do Teorema 2.

    Se uma predicao treinada estiver disponivel com probabilidade calibrada (noul)
    ou confianca de Shannon, usa-a diretamente para modular o risco [1.0, 1.30].
    """
    if not prediction:
        return 1.0
    if prediction.noul is not None:
        noul = float(prediction.noul)
        prior = 1.0 + (1.0 - noul) * 0.30 if noul <= 1.0 else 1.0
        return max(1.0, min(1.30, prior))
    if prediction.confidence is not None:
        conf = float(prediction.confidence)
        prior = 1.0 + (1.0 - conf) * 0.30
        return max(1.0, min(1.30, prior))
    return 1.0


def normalize_state_with_translategemma(
    state: str | dict[str, Any],
    *,
    prefer_local: bool = True,
    allow_cloud_fallback: bool = False,
) -> tuple[str | dict[str, Any], dict[str, Any]]:
    """Normaliza estado S1 nao-ingles via TranslateGemma local antes de roteamento/solver."""
    from llm.translategemma import normalize_for_reasoning  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    if isinstance(state, dict):
        return state, {"normalized": False, "source_lang": "structured", "cost_usd": 0.0}
    normalized, telemetry = normalize_for_reasoning(
        state,
        target_lang="en",
        domain="poker",
        prefer_local=prefer_local,
        allow_cloud_fallback=allow_cloud_fallback,
    )
    return normalized, telemetry


# Cache do embed_fn de shortlist por agente carregado: as mesmas opcoes sao
# re-embedadas a cada chamada sem o `laya.cached_embed_fn`, desperdicando o
# forward do encoder. A tupla guarda o agente para o `is` validar o id.
_SHORTLIST_EMBED_FN_CACHE: dict[int, tuple[Any, Any]] = {}


def compute_jev_confidence(probs: list[float] | tuple[float, ...]) -> float:
    """Calcula confianca JEV [0, 1] via laya 0.6+ `jev_confidence` (formula Jev choice) ou entropia de Shannon."""
    clean = [max(0.0, float(p)) for p in probs]
    total = sum(clean)
    if total <= 0.0 or len(clean) <= 1:
        return 1.0 if clean and total > 0.0 else 0.0
    norm = [p / total for p in clean]
    try:
        from laya import jev_confidence  # noqa: PLC0415

        answer = {"type": "choice", "probabilities": {str(i): p for i, p in enumerate(norm)}}
        result = jev_confidence(answer)  # type: ignore[reportCallIssue]  # pyrefly: ignore[not-callable]
        if result is None:
            raise ValueError("laya.jev_confidence sem valor utilizavel")
        return float(result)
    except Exception:  # pylint: disable=broad-except
        import math  # noqa: PLC0415

        entropy = -sum(p * math.log(p) for p in norm if p > 0.0)
        max_entropy = math.log(len(norm))
        return round(max(0.0, min(1.0, 1.0 - (entropy / max_entropy if max_entropy > 0.0 else 0.0))), 6)


def _shortlist_embed_fn(agent: Any) -> Any:
    """embed_fn (com cache LRU do laya) para shortlist, memoizado por agente carregado."""
    from laya import cached_embed_fn, embed_fn_from_agent  # noqa: PLC0415

    cached_embed = _SHORTLIST_EMBED_FN_CACHE.get(id(agent))
    if cached_embed is not None and cached_embed[0] is agent:
        return cached_embed[1]
    embed_fn = cached_embed_fn(  # type: ignore[reportCallIssue]  # pyrefly: ignore[not-callable]
        embed_fn_from_agent(agent)  # type: ignore[reportCallIssue]  # pyrefly: ignore[not-callable]
    )
    _SHORTLIST_EMBED_FN_CACHE[id(agent)] = (agent, embed_fn)
    return embed_fn


def _laya_shortlist_via_embedding(
    state: str,
    option_map: dict[str, str],
    *,
    top_k: int,
    device_str: str,
) -> dict[str, Any] | None:
    """Caminho embedding 0.6+; None quando indisponivel ou sem labels (chamador usa o fallback lexical)."""
    try:
        from laya import shortlist_choice  # noqa: PLC0415

        agent = _obter_predict_router().load(CANONICAL_LAYA_MODEL)
        embed_fn = _shortlist_embed_fn(agent)
        labels, scores = shortlist_choice(  # type: ignore[reportCallIssue]  # pyrefly: ignore[not-callable]
            state, option_map, embed_fn, k=max(1, top_k), return_scores=True
        )
        if not labels:
            return None
        shortlist = [
            {
                "key": label,
                "description": option_map[label],
                "score": round(float(scores[idx]), 6) if scores is not None else 0.0,
            }
            for idx, label in enumerate(labels)
        ]
        pseudo_scores = [max(0.0, float(s)) + 0.05 for s in (scores or [0.0] * len(labels))]
        conf = compute_jev_confidence(pseudo_scores) if len(shortlist) > 1 else 1.0
        return {
            "shortlist": shortlist,
            "selected": shortlist[0]["key"],
            "confidence": conf,
            "provenia": Provenia(
                engine_id="laya-s1-shortlist",
                implementation_level="trained-model",
                runtime_used=f"laya {get_laya_version()} ({device_str})",
                model_used=CANONICAL_LAYA_MODEL,
                intended_model=CANONICAL_LAYA_MODEL,
                weights_loaded=True,
                fallback_used=False,
                assumptions=[f"laya-{get_laya_version()}-embedding-shortlist", "jev-confidence-calibration"],
                limitations=["requires-cached-laya-weights", "embedding-cosine-rerank-not-decision-head"],
                units=["score", "probability"],
            ),
        }
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[laya-s1] shortlist_choice fallback (%s)", exc)
        return None


def _lexical_shortlist_fallback(
    state: str,
    option_map: dict[str, str],
    *,
    top_k: int,
    device_str: str,
) -> dict[str, Any]:
    """Fallback deterministico por overlap lexical de tokens estado/opcao."""
    state_tokens = set(re.findall(r"[a-z0-9_]+", (state or "").lower()))
    scored: list[tuple[float, str, str]] = []
    for key, desc in option_map.items():
        opt_tokens = set(re.findall(r"[a-z0-9_]+", f"{key} {desc}".lower()))
        overlap = len(state_tokens & opt_tokens)
        score = overlap / max(1, len(opt_tokens))
        scored.append((round(score, 6), key, desc))
    scored.sort(key=lambda item: (-item[0], item[1]))
    shortlist = [{"key": k, "description": d, "score": s} for s, k, d in scored[: max(1, top_k)]]
    top_scores = [item["score"] + 0.05 for item in shortlist]
    conf = compute_jev_confidence(top_scores) if len(shortlist) > 1 else 1.0
    return {
        "shortlist": shortlist,
        "selected": shortlist[0]["key"] if shortlist else None,
        "confidence": conf,
        "provenia": Provenia(
            engine_id="laya-shortlist-lexical-fallback",
            implementation_level="primitive",
            runtime_used=f"python (laya {get_laya_version()}, device={device_str})",
            model_used="",
            intended_model=CANONICAL_LAYA_MODEL,
            weights_loaded=False,
            fallback_used=True,
            assumptions=["lexical-overlap-shortlist", "jev-confidence-calibration"],
            limitations=["no-neural-rerank-in-fallback"],
            units=["score", "probability"],
        ),
    }


def laya_shortlist_choice(
    state: str,
    options: dict[str, str] | list[str],
    *,
    top_k: int = 3,
    allow_cpu_failover: bool = False,
) -> dict[str, Any]:
    """Seleciona e ordena opcoes candidatas via laya 0.6+ `shortlist_choice` (embedding cosine) ou overlap deterministico."""
    if not options:
        return {
            "shortlist": [],
            "selected": None,
            "confidence": 0.0,
            "provenia": Provenia(
                engine_id="laya-shortlist-empty",
                implementation_level="primitive",
                runtime_used="python",
                model_used="",
                intended_model=CANONICAL_LAYA_MODEL,
                weights_loaded=False,
                fallback_used=True,
                assumptions=["empty-options"],
                limitations=["no-candidates"],
                units=["score", "probability"],
            ),
        }

    option_map = dict(options) if isinstance(options, dict) else {item: item for item in options}
    device_str = _detect_device()
    cpu_allowed = device_str != "cpu" or _allow_cpu_predict(allow_cpu_failover)
    if cpu_allowed and _has_cached_laya_snapshot() and len(option_map) > max(1, top_k):
        embedded = _laya_shortlist_via_embedding(state, option_map, top_k=top_k, device_str=device_str)
        if embedded is not None:
            return embedded

    return _lexical_shortlist_fallback(state, option_map, top_k=top_k, device_str=device_str)
