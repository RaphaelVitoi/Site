"""Ponte vegaml (Apache-2.0) — motor de decisao conformal 0.8B do ecossistema.

Camada complementar a ``llm/laya_bridge.py`` (checkpoint classico mmBERT 322M)
e a ``llm/gemini_decisions.py`` (Gemini Decisions API, pago):

  - ``vegaml.Vega`` (reader congelado 0.8B, ``quantize="int8"`` para CPU) responde
    as mesmas perguntas tipadas ``{type, instructions, criteria}`` com conjuntos
    conformais, flags ``abstain``/``unbound`` e calibracao por pergunta;
  - ``vegaml.band.Band`` aplica linhas de revisao por pergunta
    (``route = auto|review``) lidas de ``data/vegaml_review_bands.json``;
  - ``vegaml.monitor.Monitor`` vigia drift por PSI na mistura de respostas
    (persistido em ``data/vegaml_monitor_state.json``).

Continuous learning (Learner/Escalator/teacher) NAO entra aqui: e pacote
comercial separado (PolyForm Noncommercial / licenca Embedding Space) e hoje
inexistente no PyPI. Esta ponte cobre somente o motor Apache-2.0.

Invariantes:
  - IMPORT LAZY: ``import vegaml`` carrega torch; tudo dentro de funcoes;
  - ``vegaml_decide`` opera sobre ``state`` textual/estruturado (nao midia
    bruta — imagem/audio/video exigiriam ``decide_image``/``decide_audio``/
    ``decide_video``);
  - kill-switch ``CHICO_VEGAML_LOCAL=0`` desliga o tier sem remover codigo;
  - nenhuma decisao de custo ($) e tomada aqui -- quem consome decide_s1
    decide quando escalar para a nuvem (Tier 0).
"""

from __future__ import annotations

import importlib
import json
import logging
import os
from pathlib import Path
import threading
from typing import Any

from llm.laya_bridge import Provenia

__all__ = [
    "DEFAULT_REVIEW_BANDS_PATH",
    "DEFAULT_MONITOR_STATE_PATH",
    "vegaml_available",
    "get_vega",
    "to_vegaml_questions",
    "vegaml_decide",
    "vegaml_cascade_decide",
    "vegaml_engine_name",
    "vegaml_answers_normalized",
    "vegaml_examples_from_rows",
    "vegaml_eval_rows_from",
    "vegaml_fit_rows",
    "ensure_vegaml_fit",
    "vegaml_eval_rows",
    "load_review_bands",
    "band_review_qids",
    "get_calibration",
    "observe_vegaml_result",
    "flush_vegaml_monitor",
    "vegaml_monitor_health",
    "vegaml_provenia",
]

logger = logging.getLogger(__name__)

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REVIEW_BANDS_PATH: str = str(REPO_ROOT / "data" / "vegaml_review_bands.json")
DEFAULT_MONITOR_STATE_PATH: str = str(REPO_ROOT / "data" / "vegaml_monitor_state.json")
DEFAULT_CALIBRATION_PATH: str = str(REPO_ROOT / "data" / "vegaml_calibration.json")

_VEGAML_QTYPE_MAP: dict[str, str] = {"noul": "boolean", "choice": "choice", "score": "score"}

_VEGA: Any = None
_VEGA_TENTADO: bool = False
_VEGA_LOCK = threading.Lock()
_CALIBRATION: Any = None
_CALIBRATION_TENTADO: bool = False
_MONITOR: Any = None
_MONITOR_OBSERVED: int = 0
_MONITOR_SAVE_EVERY: int = 25
_CASCADE: Any = None
_CASCADE_TENTADO: bool = False
_FIT_ATTEMPTED: bool = False


def _vegaml_enabled() -> bool:
    return os.environ.get("CHICO_VEGAML_LOCAL", "0") == "1"


def _vegaml_quantize() -> str | None:
    raw = (os.environ.get("CHICO_VEGAML_QUANTIZE") or "int8").strip().lower()
    return None if raw in ("", "none", "off", "float") else raw


def _vegaml_threads() -> int | None:
    try:
        n = int(os.environ.get("CHICO_VEGAML_THREADS", "0") or 0)
    except ValueError:
        n = 0
    return n if n > 0 else None


def _vegaml_repo() -> str | None:
    """``CHICO_VEGAML_REPO``: repo Hub, dir local ou nome de tamanho ("0.8b"/"4b")."""
    raw = (os.environ.get("CHICO_VEGAML_REPO") or "").strip()
    return raw or None


def _vegaml_cascade_spec() -> list[str] | None:
    """``CHICO_VEGAML_CASCADE``: tiers separados por virgula; "1"/"on" = default upstream.

    ``None`` desliga a cascata vegaml (comportamento anterior: um unico reader).
    """
    raw = (os.environ.get("CHICO_VEGAML_CASCADE") or "").strip()
    if not raw or raw in ("0", "off", "false", "no"):
        return None
    if raw in ("1", "on", "true", "yes"):
        return ["0.8b", "4b"]
    tiers = [t.strip() for t in raw.split(",") if t.strip()]
    return tiers or None


def vegaml_engine_name() -> str:
    """Nome do engine vegaml ativo: ``vegaml-cascade`` quando a cascata esta ligada."""
    return "vegaml-cascade" if _vegaml_cascade_spec() is not None else "vegaml-0.8b"


def get_vega(retry: bool = False) -> Any:
    """Singleton lazy do ``vegaml.Vega`` (0.8B reader). Nunca importa no module-level."""
    global _VEGA, _VEGA_TENTADO  # noqa: PLW0603  # pylint: disable=global-statement
    if retry:
        _VEGA_TENTADO = False
        _VEGA = None
    if not _VEGA_TENTADO:
        with _VEGA_LOCK:
            if _VEGA_TENTADO:
                return _VEGA
            _VEGA_TENTADO = True
            try:
                import vegaml  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

                repo = _vegaml_repo()
                _VEGA = (
                    vegaml.load(repo, quantize=_vegaml_quantize(), threads=_vegaml_threads())
                    if repo
                    else vegaml.load(quantize=_vegaml_quantize(), threads=_vegaml_threads())
                )
                logger.debug("[vegaml] reader carregado (quantize=%s).", _vegaml_quantize())
            except Exception as exc:  # pylint: disable=broad-except
                logger.debug("[vegaml] reader indisponivel (%s).", exc)
                _VEGA = None
    return _VEGA


def vegaml_available() -> bool:
    """True quando o tier esta habilitado por env e o reader carregou."""
    return _vegaml_enabled() and get_vega() is not None


def get_calibration(model: Any = None, *, retry: bool = False) -> Any:
    """``vegaml.calibrate.Calibration`` persistida em ``data/vegaml_calibration.json``.

    ``None`` quando o arquivo nao existe ou foi recusa por ``mismatches`` (a
    calibracao foi ajustada para outro reader/engine -- aplicar seria
    aritmetica sem sentido). ``model`` e o ``Vega`` carregado; sem ele a
    checagem de proveniencia e pulada (uso em testes/diagnostico).
    """
    global _CALIBRATION, _CALIBRATION_TENTADO  # noqa: PLW0603  # pylint: disable=global-statement
    if retry:
        _CALIBRATION_TENTADO = False
        _CALIBRATION = None
    if _CALIBRATION_TENTADO:
        return _CALIBRATION
    _CALIBRATION_TENTADO = True
    path = Path(os.environ.get("CHICO_VEGAML_CALIBRATION_PATH") or DEFAULT_CALIBRATION_PATH)
    if not path.is_file():
        return None
    try:
        import json as _json  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        vcal = importlib.import_module("vegaml.calibrate")  # shadowed por vegaml.calibrate() top-level

        payload = _json.loads(path.read_text(encoding="utf-8"))
        cal = vcal.Calibration.from_payload(payload)
        if model is not None:
            mismatches = cal.mismatches(model)
            if mismatches:
                logger.warning("[vegaml] calibracao recusada: %s", "; ".join(mismatches))
                return None
        _CALIBRATION = cal
        logger.debug("[vegaml] calibracao v%s carregada de %s.", cal.version(), path)
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[vegaml] calibracao indisponivel (%s).", exc)
        _CALIBRATION = None
    return _CALIBRATION


def to_vegaml_questions(questions: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Converte o shape Laya/Decisions (``noul``) para o vocabulario vegaml (``boolean``)."""
    converted: dict[str, dict[str, Any]] = {}
    for qid, spec in questions.items():
        if not isinstance(spec, dict):
            continue
        qtype = _VEGAML_QTYPE_MAP.get(str(spec.get("type") or "").lower())
        if qtype is None:
            continue
        entry: dict[str, Any] = {
            "type": qtype,
            "instructions": spec.get("instructions"),
        }
        criteria = spec.get("criteria")
        if criteria is not None:
            entry["criteria"] = criteria
        converted[qid] = entry
    return converted


def _label_boolean(expected: Any) -> str | None:
    """Label boolean: ``True``/``False`` ou "true"/"false" -> "true"/"false"."""
    if isinstance(expected, bool):
        return "true" if expected else "false"
    norm = str(expected).strip().lower()
    return norm if norm in ("true", "false") else None


def _label_score(spec: dict[str, Any], expected: Any) -> str | None:
    """Label score: indice do nivel em ``criteria`` (aceita indice numerico ou o rotulo do nivel)."""
    criteria = spec.get("criteria")
    n = len(criteria) if isinstance(criteria, list) else len(criteria or {})
    try:
        idx = int(float(expected))
    except (TypeError, ValueError):
        if isinstance(criteria, list):
            for i, level in enumerate(criteria):
                if str(level) == str(expected):
                    return str(i)
        return None
    return str(idx) if 0 <= idx < n else None


def _label_for(qtype: str, spec: dict[str, Any], expected: Any) -> str | None:
    """Converte ``expected`` do ecossistema para o label_id vegaml (ver scripts/vegaml_calibrate.py)."""
    if expected is None:
        return None
    if qtype == "boolean":
        return _label_boolean(expected)
    if qtype == "score":
        return _label_score(spec, expected)
    return str(expected)


def _vegaml_questions_from_rows(rows: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Primeira ocorrencia de cada qid valida entre os rows, ja convertida para o vocabulario vegaml."""
    vquestions: dict[str, dict[str, Any]] = {}
    for row in rows:
        for qid, entry in to_vegaml_questions(row.get("questions") or {}).items():
            vquestions.setdefault(qid, entry)
    return vquestions


def _labels_for_expected(
    expected: dict[str, Any],
    vquestions: dict[str, dict[str, Any]],
    by_type: dict[str, str],
) -> dict[str, str]:
    """Converte ``expected`` de um row em ``{qid: label_id}`` valido para o vegaml."""
    labels: dict[str, str] = {}
    for qid, exp in expected.items():
        spec = vquestions.get(qid)
        if spec is None:
            continue
        label = _label_for(by_type[qid], spec, exp)
        if label is not None:
            labels[qid] = label
    return labels


def vegaml_examples_from_rows(
    rows: list[dict[str, Any]],
) -> tuple[list[tuple[Any, dict[str, str]]], dict[str, dict[str, Any]]]:
    """JSONL ``{state, questions, expected}`` -> ``(examples, vquestions)`` no formato ``Vega.fit``/``calibrate``.

    Mesma conversao de ``scripts/vegaml_calibrate.py``: ``noul``->``boolean``, labels
    boolean como "true"/"false", score como indice do nivel, choice como chave da opcao.
    """
    vquestions = _vegaml_questions_from_rows(rows)
    by_type = {qid: spec["type"] for qid, spec in vquestions.items()}
    examples: list[tuple[Any, dict[str, str]]] = []
    for row in rows:
        state = row.get("state")
        if state is None:
            continue
        marks = _labels_for_expected(row.get("expected") or {}, vquestions, by_type)
        if marks:
            examples.append((state, marks))
    return examples, vquestions


def vegaml_eval_rows_from(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """JSONL do ecossistema -> rows ``{"state", "labels"}`` para ``vegaml.evals.evaluate``."""
    vquestions = _vegaml_questions_from_rows(rows)
    by_type = {qid: spec["type"] for qid, spec in vquestions.items()}
    out: list[dict[str, Any]] = []
    for row in rows:
        state = row.get("state")
        if state is None:
            continue
        expected = row.get("expected") or row.get("labels") or {}
        labels = _labels_for_expected(expected, vquestions, by_type)
        if labels:
            out.append({"state": state, "labels": labels})
    return out


def load_review_bands(path: str | None = None) -> dict[str, Any]:
    """Le ``{"default": float|null, "questions": {qid: float}}`` de bandas de revisao.

    Ausencia de arquivo ou entradas vazias desliga o gate por pergunta -- o
    comportamento atual (``min_confidence`` flat) permanece intacto.
    """
    bands_path = Path(path or os.environ.get("CHICO_REVIEW_BANDS_PATH") or DEFAULT_REVIEW_BANDS_PATH)
    try:
        data = json.loads(bands_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"default": None, "questions": {}}
    if not isinstance(data, dict):
        return {"default": None, "questions": {}}
    default = data.get("default")
    raw_per_q = data.get("questions")
    per_q: dict[str, Any] = raw_per_q if isinstance(raw_per_q, dict) else {}
    return {
        "default": float(default) if isinstance(default, (int, float)) else None,
        "questions": {k: float(v) for k, v in per_q.items() if isinstance(v, (int, float))},
        "reference_mix": data.get("reference_mix") if isinstance(data.get("reference_mix"), dict) else {},
    }


def _answer_confidence(ans: dict[str, Any]) -> float | None:
    """Confidence numerica de um answer normalizado (``confidence`` ou ``answer_confidence``)."""
    conf = ans.get("confidence")
    if conf is None:
        conf = ans.get("answer_confidence")
    if conf is None:
        return None
    try:
        return float(conf)
    except (TypeError, ValueError):
        return None


def band_review_qids(answers: dict[str, Any], bands: dict[str, Any] | None = None) -> list[str]:
    """Qids cuja ``confidence`` ficou abaixo da linha de revisao da banda.

    Funciona sobre answers normalizados (Laya ou vegaml): cada entrada dict com
    ``confidence`` numerica e ``type`` em noul/choice/score. Sem banda configurada
    retorna lista vazia -- nunca inventa revisao.
    """
    cfg = bands if bands is not None else load_review_bands()
    per_q = cfg.get("questions") or {}
    default = cfg.get("default")
    if default is None and not per_q:
        return []
    review: list[str] = []
    for qid, ans in (answers or {}).items():
        if not isinstance(ans, dict):
            continue
        conf_f = _answer_confidence(ans)
        if conf_f is None:
            continue
        line = per_q.get(qid, default)
        if line is not None and conf_f < float(line):
            review.append(qid)
    return review


def _answer_from_vegaml(raw: Any, qtype: str) -> dict[str, Any]:
    """Normaliza answer vegaml para o shape estavel do ecossistema (espelha _answer_from_laya)."""
    data = raw if isinstance(raw, dict) else {}
    out: dict[str, Any] = {"type": qtype, "confidence": data.get("confidence")}
    probs = data.get("probs") or data.get("probabilities")
    if isinstance(probs, dict) and probs:
        out["probabilities"] = {str(k): v for k, v in probs.items()}
    for extra in ("abstain", "unbound", "prediction_set", "route", "route_reason", "readout", "gate", "tier"):
        if extra in data:
            out[extra] = data[extra]
    if qtype == "noul":
        out["noul"] = data.get("boolean", data.get("noul"))
    elif qtype == "choice":
        out["choice"] = data.get("choice")
    elif qtype == "score":
        out["score"] = data.get("score")
        if data.get("expected_score") is not None:
            out["expected_score"] = data.get("expected_score")
    return out


def vegaml_answers_normalized(result: dict[str, Any], questions: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Devolve ``{qid: answer}`` no vocabulario noul/choice/score do ecossistema."""
    raw_answers = result.get("answers") if isinstance(result, dict) else None
    if not isinstance(raw_answers, dict):
        return {}
    normalized: dict[str, Any] = {}
    for qid, spec in questions.items():
        qtype = str(spec.get("type") or "").lower()
        entry = raw_answers.get(qid)
        if entry is None:
            continue
        normalized[qid] = _answer_from_vegaml(entry, qtype)
    return normalized


def _load_cascade_tier(name: str) -> Any:
    """Carrega um tier da Cascade aplicando ``quantize`` e ``threads`` do host."""
    import vegaml  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    return vegaml.load(name, quantize=_vegaml_quantize(), threads=_vegaml_threads())


def _build_cascade(spec: list[str]) -> Any:
    """Instancia ``vegaml.router.Cascade`` com floor/max_set do ambiente e reuso do reader 0.8b."""
    from vegaml.router import Cascade  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    floor = float(os.environ.get("CHICO_VEGAML_CASCADE_FLOOR", "0.75") or 0.75)
    max_set = int(os.environ.get("CHICO_VEGAML_CASCADE_MAX_SET", "1") or 1)
    tiers: list[Any] = []
    for name in spec:
        # Reusa o reader ja carregado no tier default para nao pagar 2x RAM/load.
        if name == "0.8b" and _vegaml_repo() is None:
            tiers.append(get_vega() or name)
        else:
            tiers.append(name)
    cascade = Cascade(
        tiers=tiers,
        floor=floor,
        max_set=max_set,
        mode="engine",
        load_fn=_load_cascade_tier,
    )
    logger.debug("[vegaml] cascade tiers=%s floor=%.2f max_set=%d.", spec, floor, max_set)
    return cascade


def _get_cascade() -> Any:
    """``vegaml.router.Cascade`` lazy; ``None`` quando ``CHICO_VEGAML_CASCADE`` esta desligada."""
    global _CASCADE, _CASCADE_TENTADO  # noqa: PLW0603  # pylint: disable=global-statement
    spec = _vegaml_cascade_spec()
    if spec is None:
        return None
    if not _CASCADE_TENTADO:
        with _VEGA_LOCK:
            if _CASCADE_TENTADO:
                return _CASCADE
            _CASCADE_TENTADO = True
            try:
                _CASCADE = _build_cascade(spec)
            except Exception as exc:  # pylint: disable=broad-except
                logger.debug("[vegaml] cascade indisponivel (%s).", exc)
                _CASCADE = None
    return _CASCADE


def vegaml_cascade_decide(
    state: Any,
    questions: dict[str, dict[str, Any]],
    *,
    _observe: bool = True,
) -> dict[str, Any] | None:
    """``vegaml.router.Cascade.decide``: 0.8B primeiro, tiers seguintes so no que nao settle.

    Devolve o dict cru (``answers[*].tier``, ``escalated``, ``unsettled``,
    ``latency_ms``, ``n_tokens``) ou ``None`` se a cascata nao estiver habilitada.
    """
    cascade = _get_cascade()
    if cascade is None:
        return None
    vq = to_vegaml_questions(questions)
    if not vq:
        return None
    try:
        raw = cascade.decide(state, vq)
        if isinstance(raw, dict):
            raw["cascade_tiers"] = list(_vegaml_cascade_spec() or [])
            if _observe:
                observe_vegaml_result(raw)
        return raw if isinstance(raw, dict) else None
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[vegaml] cascade decide falhou (%s).", exc)
        return None


def vegaml_fit_rows(rows: list[dict[str, Any]], *, qids: list[str] | None = None) -> dict[str, Any] | None:
    """``Vega.fit`` (heads TTT cross-validadas, Apache-2.0) sobre JSONL rotulado do ecossistema.

    As heads vivem na instancia do reader (singleton): o efeito persiste ate o processo
    reiniciar. ``qids`` restringe as perguntas ajustadas; sem ele, todas as presentes.
    Retorna o report do fit ou ``None`` quando vegaml esta desligado/indisponivel.
    """
    if not _vegaml_enabled():
        return None
    vega = get_vega()
    if vega is None:
        return None
    examples, vquestions = vegaml_examples_from_rows(rows)
    if qids:
        keep = set(qids)
        vquestions = {q: s for q, s in vquestions.items() if q in keep}
        examples = [(s, {q: label for q, label in marks.items() if q in keep}) for s, marks in examples]
        examples = [ex for ex in examples if ex[1]]
    if not examples or not vquestions:
        return {"fitted": {}, "reason": "sem exemplos rotulados suficientes"}
    try:
        report = vega.fit(examples, vquestions)
        observe_vegaml_result({"answers": {}, "fit_report": report})
        return report if isinstance(report, dict) else {"report": report}
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[vegaml] fit falhou (%s).", exc)
        return None


def ensure_vegaml_fit() -> None:
    """Autofit uma vez por processo quando ``CHICO_VEGAML_FIT_JSONL`` aponta um JSONL rotulado.

    Custo: uma passada do reader por exemplo (~1s/item em CPU int8). Opt-in por env.
    """
    global _FIT_ATTEMPTED  # noqa: PLW0603  # pylint: disable=global-statement
    if _FIT_ATTEMPTED:
        return
    _FIT_ATTEMPTED = True
    path = (os.environ.get("CHICO_VEGAML_FIT_JSONL") or "").strip()
    if not path:
        return
    try:
        rows = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
        qids = [q.strip() for q in (os.environ.get("CHICO_VEGAML_FIT_QIDS") or "").split(",") if q.strip()] or None
        report = vegaml_fit_rows(rows, qids=qids)
        logger.info("[vegaml] autofit de %s concluido: %s", path, "ok" if report else "falhou")
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[vegaml] autofit falhou (%s).", exc)


def vegaml_eval_rows(rows: list[dict[str, Any]], *, mode: str = "engine") -> dict[str, Any] | None:
    """``vegaml.evals.evaluate`` sobre JSONL rotulado: accuracy/ECE/coverage/abstain/unbound/latencia."""
    if not _vegaml_enabled():
        return None
    vega = get_vega()
    if vega is None:
        return None
    eval_rows = vegaml_eval_rows_from(rows)
    _, vquestions = vegaml_examples_from_rows(rows)
    if not eval_rows or not vquestions:
        return {"error": "sem linhas rotuladas utilizaveis"}
    try:
        import vegaml.evals as vevals  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        return vevals.evaluate(vega, eval_rows, vquestions, mode=mode)
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[vegaml] eval falhou (%s).", exc)
        return None


def _apply_calibration_and_band(raw: dict[str, Any], bands: dict[str, Any], vega: Any) -> dict[str, Any]:
    """Aplica ``Calibration.apply`` quando ha calibracao compativel; senao, ``Band`` das bandas JSON."""
    cal = get_calibration(vega)
    if cal is not None:
        try:
            applied = cal.apply(raw)
            if isinstance(applied, dict):
                applied["calibration_version"] = cal.version()
                return applied
        except Exception as exc:  # pylint: disable=broad-except
            logger.debug("[vegaml] calibracao.apply falhou (%s).", exc)
    band = None
    if bands.get("questions") or bands.get("default") is not None:
        try:
            import vegaml  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

            band = vegaml.Band.from_thresholds(bands.get("questions") or {}, default=bands.get("default"))
        except Exception as exc:  # pylint: disable=broad-except
            logger.debug("[vegaml] Band indisponivel (%s); decide sem banda.", exc)
    if band is not None:
        try:
            applied = band.apply(raw)
            if isinstance(applied, dict):
                return applied
        except Exception as exc:  # pylint: disable=broad-except
            logger.debug("[vegaml] band.apply falhou (%s).", exc)
    return raw


def vegaml_decide(
    state: Any,
    questions: dict[str, dict[str, Any]],
    *,
    review_below: float | None = None,
    mode: str = "auto",
) -> dict[str, Any] | None:
    """Executa ``vegaml.Vega.decide`` (ou ``Cascade`` quando ``CHICO_VEGAML_CASCADE``); ``None`` se indisponivel."""
    if not _vegaml_enabled():
        return None
    ensure_vegaml_fit()
    vega = get_vega()
    if vega is None:
        return None
    vq = to_vegaml_questions(questions)
    if not vq:
        return None
    bands = load_review_bands()
    try:
        cascade_raw = vegaml_cascade_decide(state, questions, _observe=False)
        if cascade_raw is not None:
            cal = get_calibration(vega)
            if cal is not None:
                try:
                    cascade_raw = cal.apply(cascade_raw)
                    if isinstance(cascade_raw, dict):
                        cascade_raw["calibration_version"] = cal.version()
                except Exception as exc:  # pylint: disable=broad-except
                    logger.debug("[vegaml] calibracao.apply falhou (%s).", exc)
            observe_vegaml_result(cascade_raw)
            return cascade_raw
        if review_below is not None:
            raw = vega.decide(state, vq, mode=mode, review_below=review_below)
        else:
            raw = vega.decide(state, vq, mode=mode)
            raw = _apply_calibration_and_band(raw, bands, vega)
        observe_vegaml_result(raw)
        return raw
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[vegaml] decide falhou (%s).", exc)
        return None


def _monitor_reference_mix() -> dict[str, Any]:
    cal = get_calibration()
    ref = getattr(cal, "reference", None)
    if isinstance(ref, dict) and ref:
        return ref
    return load_review_bands().get("reference_mix") or {}


def _get_monitor() -> Any:
    global _MONITOR  # noqa: PLW0603  # pylint: disable=global-statement
    if _MONITOR is None:
        try:
            import vegaml.monitor as vmon  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

            cal = get_calibration()
            if cal is not None:
                _MONITOR = vmon.Monitor.from_calibration(cal)
            elif Path(DEFAULT_MONITOR_STATE_PATH).is_file():
                _MONITOR = vmon.Monitor.load_state(DEFAULT_MONITOR_STATE_PATH)
            else:
                ref = _monitor_reference_mix()
                _MONITOR = vmon.Monitor(ref) if ref else None
        except Exception as exc:  # pylint: disable=broad-except
            logger.debug("[vegaml] Monitor indisponivel (%s).", exc)
            _MONITOR = None
    return _MONITOR


def observe_vegaml_result(result: dict[str, Any]) -> None:
    """Alimenta o Monitor de drift (PSI na mistura de respostas) e persiste periodicamente."""
    global _MONITOR_OBSERVED  # noqa: PLW0603  # pylint: disable=global-statement
    monitor = _get_monitor()
    if monitor is None or not isinstance(result, dict):
        return
    try:
        monitor.observe(result)
        _MONITOR_OBSERVED += 1
        if _MONITOR_OBSERVED % _MONITOR_SAVE_EVERY == 0:
            flush_vegaml_monitor()
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[vegaml] monitor.observe falhou (%s).", exc)


def flush_vegaml_monitor() -> dict[str, Any] | None:
    """Persiste o estado do Monitor e devolve o reporte atual (ou ``None``)."""
    monitor = _get_monitor()
    if monitor is None:
        return None
    try:
        monitor.save_state(DEFAULT_MONITOR_STATE_PATH)
        return monitor.report()
    except Exception as exc:  # pylint: disable=broad-except
        logger.debug("[vegaml] monitor flush falhou (%s).", exc)
        return None


def _extract_per_qid_psi(payload: dict[str, Any]) -> dict[str, float]:
    """Extrai mapa {qid: psi} tolerando formatos de report ou state persistido."""
    per_qid: dict[str, float] = {}
    candidates = payload.get("questions") or payload.get("per_question") or payload.get("psi") or {}
    if not isinstance(candidates, dict):
        return per_qid
    for qid, val in candidates.items():
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            per_qid[str(qid)] = round(float(val), 6)
        elif isinstance(val, dict):
            raw_psi = val.get("psi")
            if isinstance(raw_psi, (int, float)) and not isinstance(raw_psi, bool):
                per_qid[str(qid)] = round(float(raw_psi), 6)
    return per_qid


def vegaml_monitor_health(
    *,
    psi_threshold: float = 0.20,
    state_path: Path | None = None,
) -> dict[str, Any]:
    """Retorna saude de drift PSI do monitor vegaml sem forcar import de torch."""
    threshold = float(psi_threshold)
    payload: dict[str, Any] | None = None
    if state_path is not None:
        target = Path(state_path)
        if target.is_file():
            try:
                loaded = json.loads(target.read_text(encoding="utf-8"))
                payload = loaded if isinstance(loaded, dict) else None
            except (OSError, json.JSONDecodeError) as exc:
                logger.debug("[vegaml] falha lendo estado PSI em %s (%s).", target, exc)
    else:
        if _MONITOR is not None:
            report = flush_vegaml_monitor()
            payload = report if isinstance(report, dict) else None
        if payload is None:
            default_path = Path(DEFAULT_MONITOR_STATE_PATH)
            if default_path.is_file():
                try:
                    loaded = json.loads(default_path.read_text(encoding="utf-8"))
                    payload = loaded if isinstance(loaded, dict) else None
                except (OSError, json.JSONDecodeError) as exc:
                    logger.debug("[vegaml] falha lendo estado PSI default (%s).", exc)

    if payload is None:
        return {
            "available": False,
            "max_psi": 0.0,
            "psi_threshold": threshold,
            "recalibration_required": False,
            "drifted_qids": [],
            "per_qid_psi": {},
        }

    per_qid = _extract_per_qid_psi(payload)
    max_psi = max(per_qid.values(), default=0.0)
    raw_global = payload.get("max_psi")
    if isinstance(raw_global, (int, float)) and not isinstance(raw_global, bool):
        max_psi = max(max_psi, round(float(raw_global), 6))
    drifted = sorted(qid for qid, psi_val in per_qid.items() if psi_val > threshold)
    return {
        "available": True,
        "max_psi": round(max_psi, 6),
        "psi_threshold": threshold,
        "recalibration_required": bool(drifted) or max_psi > threshold,
        "drifted_qids": drifted,
        "per_qid_psi": dict(sorted(per_qid.items())),
    }


def vegaml_provenia(model_used: str, latency_ms: float, n_tokens: int) -> Provenia:
    return Provenia(
        engine_id=model_used,
        implementation_level="trained-model",
        runtime_used="vegaml local (frozen reader)",
        model_used=model_used,
        intended_model=model_used,
        weights_loaded=True,
        fallback_used=False,
        assumptions=[
            "vegaml-decide-single-read",
            "conformal-sets-and-band-routes",
            f"latency_ms={latency_ms:.1f}",
            f"n_tokens={n_tokens}",
        ],
        limitations=[
            f"local-reader={model_used}",
            "tier-disabled-unless-CHICO_VEGAML_LOCAL=1",
        ],
        units=["ms", "n_tokens", "probability", "score"],
    )
