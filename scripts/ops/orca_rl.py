"""Motor de Aprendizado por Reforco (RL) persistente e personalizado da Equipe Orca."""

from __future__ import annotations

from collections.abc import Generator, Mapping
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
import json
import math
from pathlib import Path
import sys
import time
from typing import Any

if sys.platform == "win32":
    import msvcrt
else:
    import fcntl


@contextmanager
def _exclusive_lock(handle: Any) -> Generator[None, None, None]:
    """Lock exclusivo do arquivo inteiro via byte 0 (Windows) ou flock (POSIX)."""
    if sys.platform == "win32":
        handle.seek(0)
        msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
    else:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
    try:
        yield
    finally:
        try:
            if sys.platform == "win32":
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        except OSError:
            pass


def _ensure_trailing_newline(handle: Any) -> None:
    """Se um append anterior rasgou a ultima linha, fecha a linha antes de anexar.

    Sem isto a linha nova cola no fragmento rasgado e ambas viram lixo JSONL.
    Pressupoe o lock ja adquirido e deixa o cursor no fim.
    """
    handle.seek(0, 2)
    size = handle.tell()
    if size == 0:
        return
    handle.seek(size - 1)
    last = handle.read(1)
    handle.seek(0, 2)
    if last != b"\n":
        handle.write(b"\n")


def _locked_append(path: Path, line: str) -> None:
    """Anexa uma linha com lock exclusivo de arquivo (Windows/POSIX)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+b") as handle, _exclusive_lock(handle):
        _ensure_trailing_newline(handle)
        handle.write(line.encode("utf-8"))
        handle.flush()


# Nome publico: importado por compactar_revisoes_historicas.py e record_gate.py.
locked_append = _locked_append


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RL_LEDGER = REPO_ROOT / "data" / "orca_rl_ledger.jsonl"
DEFAULT_DISPATCH_STAMPS = REPO_ROOT / "data" / "hm2" / "orca_dispatch_stamps.jsonl"
# O selo e telemetria efemera (data/hm2 e ignorado pelo git): rotação mantem o
# arquivo pequeno sem tocar no ledger RL, que e append-only de verdade.
DISPATCH_STAMPS_MAX_BYTES = 64 * 1024
DISPATCH_STAMPS_MAX_LINES = 512
DEFAULT_BOTS_ROOT = Path.home() / ".orca" / "bots"

BOT_DIR_MAP: dict[str, str] = {
    "Virtus": "virtus",
    "Ars": "ars",
    "Artifex": "artifex",
    "Argus": "argus",
    "Sentinela": "sentinela",
    "Aeris": "aeris",
    "Kunstwollen": "kunstwollen",
    "Fio": "tinsel",
}

ROLE_RL_WEIGHTS: dict[str, dict[str, float]] = {
    "Ars": {
        "evidence_rigor": 0.35,
        "contract_integrity": 0.25,
        "verdict_quality": 0.20,
        "devolutorio_compliance": 0.15,
        "eta_calibration": 0.05,
    },
    "Sentinela": {
        "verdict_quality": 0.30,
        "evidence_rigor": 0.30,
        "eta_calibration": 0.15,
        "contract_integrity": 0.15,
        "devolutorio_compliance": 0.10,
    },
    "Argus": {
        "evidence_rigor": 0.30,
        "eta_calibration": 0.20,
        "contract_integrity": 0.20,
        "verdict_quality": 0.15,
        "devolutorio_compliance": 0.15,
    },
    "Artifex": {
        "verdict_quality": 0.30,
        "evidence_rigor": 0.25,
        "contract_integrity": 0.20,
        "devolutorio_compliance": 0.15,
        "eta_calibration": 0.10,
    },
    "Kunstwollen": {
        "evidence_rigor": 0.25,
        "devolutorio_compliance": 0.25,
        "verdict_quality": 0.25,
        "contract_integrity": 0.15,
        "eta_calibration": 0.10,
    },
    "Aeris": {
        "eta_calibration": 0.30,
        "evidence_rigor": 0.25,
        "contract_integrity": 0.20,
        "devolutorio_compliance": 0.15,
        "verdict_quality": 0.10,
    },
    "Virtus": {
        "verdict_quality": 0.25,
        "devolutorio_compliance": 0.25,
        "contract_integrity": 0.20,
        "evidence_rigor": 0.20,
        "eta_calibration": 0.10,
    },
    "Fio": {
        "contract_integrity": 0.25,
        "eta_calibration": 0.20,
        "verdict_quality": 0.20,
        "devolutorio_compliance": 0.20,
        "evidence_rigor": 0.15,
    },
}

_BOT_ALIASES: dict[str, str] = {
    **{k.lower(): k for k in BOT_DIR_MAP},
    "tinsel": "Fio",
}

_VERDICT_SCORES: dict[str, float] = {
    "pass": 1.0,
    "info": 0.5,
    "blocked": 0.25,
    "fail": -0.5,
}
VALID_EVENT_KINDS: frozenset[str] = frozenset({"task_dispatch", "diagnostic"})
_DISPATCH_CONTRACT_VERDICTS: frozenset[str] = frozenset({"pass", "fail", "blocked"})


@dataclass(frozen=True)
class RLSignalInput:
    """Sinal estruturado de reforco por salto da Equipe Orca, agnostico ao condutor Tier 1."""

    bot: str
    request_id: str
    tier: str
    verdict: str
    origin_conductor: str = "antigravity"
    eta_s: float | None = None
    eta_source: str | None = None  # {aeris_cell, executor_declared}; obrigatorio quando eta_s presente
    actual_s: float | None = None
    actual_unknown_reason: str | None = None  # {pre_dispatch_estimate, stamp_unavailable, pending_close}
    evidence_count: int = 0
    not_verified_declared: bool = True
    contract_valid: bool = True
    devolutorio_present: bool = False
    deviation_class: str = ""
    positive_pattern: str = ""
    correction_note: str = ""
    task_kind: str = "general"
    timestamp: str = ""
    event_kind: str = "task_dispatch"


def normalize_bot_name(name: str) -> str:
    """Normaliza nome ou prefixo `bot:<Nome>` (inclui alias `tinsel` -> `Fio`)."""
    raw = name.strip()
    if raw.lower().startswith("bot:"):
        raw = raw[4:].strip()
    canonical = _BOT_ALIASES.get(raw.lower())
    if not canonical:
        raise ValueError(f"Bot Orca desconhecido: {name!r}; esperados: {sorted(BOT_DIR_MAP)}")
    return canonical


def _score_eta_calibration(eta_s: float | None, actual_s: float | None) -> tuple[float, float | None]:
    if actual_s is None or eta_s is None or eta_s <= 0:
        return 0.0, None  # neutro: sem eta_s ou sem actual_s => sem calibracao de eta
    ratio = round(actual_s / eta_s, 4)
    if 0.5 <= ratio <= 1.25:
        return 1.0, ratio
    if ratio < 0.5:
        return 0.85, ratio
    if ratio <= 2.0:
        return 0.35, ratio
    if ratio <= 3.0:
        return -0.25, ratio
    return -0.75, ratio


def compute_rl_reward(signal: RLSignalInput) -> dict[str, Any]:
    """Calcula recompensa proporcional em [-1.0, +1.0] usando os pesos do papel do bot."""
    bot = normalize_bot_name(signal.bot)
    weights = ROLE_RL_WEIGHTS[bot]

    verdict_score = _VERDICT_SCORES.get(signal.verdict, -0.5)
    contract_score = 1.0 if signal.contract_valid else -1.0

    if signal.evidence_count >= 2:
        base_ev = 0.7
    elif signal.evidence_count == 1:
        base_ev = 0.4
    else:
        base_ev = -0.6
    nv_bonus = 0.3 if signal.not_verified_declared else -0.3
    evidence_score = max(-1.0, min(1.0, base_ev + nv_bonus))

    eta_score, eta_ratio = _score_eta_calibration(signal.eta_s, signal.actual_s)
    devolutorio_score = 1.0 if signal.devolutorio_present else -0.2

    dimensions = {
        "verdict_quality": round(verdict_score, 4),
        "contract_integrity": round(contract_score, 4),
        "evidence_rigor": round(evidence_score, 4),
        "eta_calibration": round(eta_score, 4),
        "devolutorio_compliance": round(devolutorio_score, 4),
    }
    total = sum(dimensions[dim] * weight for dim, weight in weights.items())
    return {
        "total": round(max(-1.0, min(1.0, total)), 4),
        "dimensions": dimensions,
        "weights": dict(weights),
        "eta_ratio": eta_ratio,
    }


def _rotate_stamps_locked(handle: Any) -> None:
    """Rotacao in-place sob lock: trunca e regrava os N mais recentes no mesmo handle.

    Nunca usa replace: trocar o arquivo enquanto outro processo o mantem aberto
    para append viola compartilhamento no Windows. Pressupoe lock adquirido.
    """
    handle.seek(0, 2)
    if handle.tell() <= DISPATCH_STAMPS_MAX_BYTES:
        return
    handle.seek(0)
    linhas = handle.read().decode("utf-8", errors="replace").splitlines()[-DISPATCH_STAMPS_MAX_LINES:]
    handle.seek(0)
    handle.truncate()
    handle.write(("\n".join(linhas) + ("\n" if linhas else "")).encode("utf-8"))
    handle.flush()
    handle.seek(0, 2)


def _rotate_dispatch_stamps(path: Path) -> None:
    """Mantem o arquivo de selos pequeno, preservando os N mais recentes (sob lock)."""
    if not path.is_file():
        return
    with path.open("a+b") as handle, _exclusive_lock(handle):
        _rotate_stamps_locked(handle)


def parse_jsonl_text(text: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Separa registros JSON validos (dicts) de linhas corrompidas, sem lancar.

    Contrato unico de leitura JSONL: o ciclo diario ja tolerava linha ruim e
    `load_rl_events` nao; uma linha rasgada nao pode derrubar rl-record/status/sync.
    """
    records: list[dict[str, Any]] = []
    corrupt: list[dict[str, Any]] = []
    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            corrupt.append({"line": line_no, "raw": raw_line})
            continue
        if isinstance(row, dict):
            records.append(row)
        else:
            corrupt.append({"line": line_no, "raw": raw_line})
    return records, corrupt


def register_dispatch_stamp(
    request_id: str,
    *,
    path: Path = DEFAULT_DISPATCH_STAMPS,
    now: float | None = None,
    eta_s: float | None = None,
) -> None:
    """Grava o selo (epoch) do despacho; fonte de `actual_s` e do `eta_s` declarado no fechamento.

    Rotacao e append na mesma secao critica: nenhum selo se perde para a
    rotacao de um processo concorrente, e nenhum replace disputa handle aberto.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    selo: dict[str, object] = {"request_id": request_id, "t": time.time() if now is None else now}
    if eta_s is not None:
        selo["eta_s"] = eta_s
    with path.open("a+b") as handle, _exclusive_lock(handle):
        _rotate_stamps_locked(handle)
        _ensure_trailing_newline(handle)
        handle.write((json.dumps(selo) + "\n").encode("utf-8"))
        handle.flush()


def eta_at_dispatch(
    request_id: str,
    *,
    path: Path = DEFAULT_DISPATCH_STAMPS,
) -> float | None:
    """`eta_s` declarado no PRIMEIRO selo do `request_id`; `None` se nao houver selo ou estimate."""
    if not path.is_file():
        return None
    records, _corrupt = parse_jsonl_text(path.read_text(encoding="utf-8", errors="replace"))
    for row in records:
        if row.get("request_id") == request_id:
            eta = row.get("eta_s")
            try:
                return float(eta) if eta is not None else None
            except (TypeError, ValueError):
                return None
    return None


def elapsed_since_dispatch(
    request_id: str,
    *,
    path: Path = DEFAULT_DISPATCH_STAMPS,
    now: float | None = None,
) -> float | None:
    """Segundos desde o PRIMEIRO selo do `request_id`; `None` se nao houver selo."""
    if not path.is_file():
        return None
    records, _corrupt = parse_jsonl_text(path.read_text(encoding="utf-8", errors="replace"))
    for row in records:
        if row.get("request_id") != request_id:
            continue
        try:
            t_stamp = float(row["t"])
        except (KeyError, TypeError, ValueError):
            continue
        # max(0.0): salto negativo de relogio nunca vira actual_s negativo.
        return round(max(0.0, (time.time() if now is None else now) - t_stamp), 2)
    return None


def load_rl_events(ledger_path: Path = DEFAULT_RL_LEDGER, *, strict: bool = False) -> list[dict[str, Any]]:
    """Carrega eventos append-only do ledger RL, pulando linhas corrompidas.

    Uma linha rasgada (append interrompido) nao derruba mais rl-record,
    rl-status e rl-sync: o default tolerante e o mesmo contrato que o ciclo
    diario ja usava. `strict=True` restaura o erro para diagnostico.
    Linhas puladas sao extraiveis com `quarantine_corrupt_lines`.
    """
    if not ledger_path.is_file():
        return []
    records, corrupt = parse_jsonl_text(ledger_path.read_text(encoding="utf-8", errors="replace"))
    if strict and corrupt:
        first = corrupt[0]
        raise ValueError(f"linha {first['line']} corrompida no ledger RL: {first['raw']!r}")
    return records


def quarantine_corrupt_lines(ledger_path: Path = DEFAULT_RL_LEDGER) -> dict[str, Any]:
    """Extrai linhas corrompidas para `<ledger>.corrupt.jsonl` (append-only), sem reescrever o ledger."""
    quarantine_path = ledger_path.parent / (ledger_path.name + ".corrupt.jsonl")
    if not ledger_path.is_file():
        return {"corrupt_count": 0, "quarantine_path": str(quarantine_path), "lines": []}
    _records, corrupt = parse_jsonl_text(ledger_path.read_text(encoding="utf-8", errors="replace"))
    for entry in corrupt:
        payload = {
            "ledger": str(ledger_path),
            "line": entry["line"],
            "raw": entry["raw"],
            "quarantined_at": datetime.now(UTC).isoformat(timespec="seconds"),
        }
        locked_append(quarantine_path, json.dumps(payload, ensure_ascii=False) + "\n")
    return {
        "corrupt_count": len(corrupt),
        "quarantine_path": str(quarantine_path),
        "lines": [entry["line"] for entry in corrupt],
    }


def _max_sequence(events: list[dict[str, Any]]) -> int:
    best = -1
    for ev in events:
        seq = ev.get("sequence")
        if isinstance(seq, int) and not isinstance(seq, bool) and seq > best:
            best = seq
    return best


def _evidencia_substancial(evidence: object) -> list[Any]:
    """Conta apenas itens de evidencia com conteudo, nao strings em branco ou containers vazios."""
    if not isinstance(evidence, list):
        return []
    return [
        item
        for item in evidence
        if (isinstance(item, str) and bool(item.strip()))
        or (isinstance(item, (Mapping, list)) and bool(item))
        or (not isinstance(item, (str, Mapping, list)) and item is not None)
    ]


def validate_devolutorio_contract(response: Mapping[str, Any] | None) -> tuple[bool, bool, list[str]]:
    """Valida deterministicamente o schema do devolutorio de um despacho."""
    if not isinstance(response, Mapping):
        return False, False, ["response_not_mapping"]
    errors: list[str] = []
    verdict = str(response.get("verdict") or "").strip().lower()
    if verdict not in _DISPATCH_CONTRACT_VERDICTS:
        errors.append(f"invalid_verdict:{verdict or 'empty'}")
    devolutorio = response.get("devolutorio")
    if isinstance(devolutorio, str):
        devolutorio_present = bool(devolutorio.strip())
    elif isinstance(devolutorio, Mapping):
        devolutorio_present = bool(devolutorio)
    else:
        devolutorio_present = False
    if not devolutorio_present:
        errors.append("missing_devolutorio")
    evidence = response.get("evidence")
    if not isinstance(evidence, list):
        errors.append("evidence_not_list")
    elif verdict != "blocked" and not _evidencia_substancial(evidence):
        errors.append("empty_evidence")
    return not errors, devolutorio_present, errors


def record_task_dispatch_event(
    *,
    bot: str,
    request_id: str,
    tier: str,
    actual_s: float,
    response: Mapping[str, Any] | None,
    origin_conductor: str = "antigravity",
    eta_s: float | None = None,
    eta_source: str | None = None,
    task_kind: str = "dispatch",
    timestamp: str = "",
    ledger_path: Path = DEFAULT_RL_LEDGER,
) -> dict[str, Any]:
    """Emissor de despacho de tarefa com validacao de devolutorio e carimbo UTC."""
    if isinstance(actual_s, bool) or not math.isfinite(actual_s) or actual_s <= 0.0:
        raise ValueError(f"record_task_dispatch_event exige actual_s finito > 0; recebido {actual_s!r}")
    contract_valid, devolutorio_present, errors = validate_devolutorio_contract(response)
    payload = response if isinstance(response, Mapping) else {}
    raw_verdict = str(payload.get("verdict") or "").strip().lower()
    verdict = raw_verdict if raw_verdict in _VERDICT_SCORES else "fail"
    evidence_count = len(_evidencia_substancial(payload.get("evidence")))
    note = "" if contract_valid else "contract_errors=" + ",".join(errors)
    sig = RLSignalInput(
        bot=bot,
        request_id=request_id,
        tier=tier,
        verdict=verdict,
        origin_conductor=origin_conductor,
        eta_s=eta_s,
        eta_source=eta_source,
        actual_s=round(float(actual_s), 4),
        evidence_count=evidence_count,
        # `devolutorio_present` e obrigatorio no contrato (missing_devolutorio reprova),
        # entao usa-lo aqui deixava o bonus +0.3 ligado em todo despacho valido. O que
        # expressa "declarou o que nao foi verificado" e a lista `not_verified` do payload.
        not_verified_declared=bool(_evidencia_substancial(payload.get("not_verified"))),
        contract_valid=contract_valid,
        devolutorio_present=devolutorio_present,
        correction_note=note,
        task_kind=task_kind,
        timestamp=timestamp.strip() or datetime.now(UTC).isoformat(timespec="seconds"),
        event_kind="task_dispatch",
    )
    return record_rl_event(sig, ledger_path=ledger_path)


def record_rl_event(
    signal: RLSignalInput,
    *,
    ledger_path: Path = DEFAULT_RL_LEDGER,
) -> dict[str, Any]:
    """Anexa evento RL calculado ao ledger persistente (agnóstico ao condutor Tier 1).

    B2: exige actual_s OU actual_unknown_reason; sem ambos levanta ValueError ANTES de escrever.
    Ledger antigo (sem esses campos) e tolerado na leitura (load_rl_events).
    Idempotente por (bot, request_id): repeticao devolve a linha existente com
    `duplicate=True` no retorno (nao persistido) e nao anexa outra.
    """
    if signal.event_kind not in VALID_EVENT_KINDS:
        raise ValueError(f"event_kind invalido: {signal.event_kind!r}; esperados: {sorted(VALID_EVENT_KINDS)}")
    if signal.eta_s is not None and not signal.eta_source:
        raise ValueError("record_rl_event exige eta_source {aeris_cell, executor_declared} quando eta_s presente")
    if signal.eta_source and signal.eta_source not in {"aeris_cell", "executor_declared"}:
        raise ValueError(f"eta_source invalido: {signal.eta_source!r}")
    if signal.actual_s is not None and (
        isinstance(signal.actual_s, bool) or not math.isfinite(signal.actual_s) or signal.actual_s < 0.0
    ):
        raise ValueError(f"actual_s invalido: {signal.actual_s!r}; deve ser finito >= 0.0")
    if signal.actual_s is None and not signal.actual_unknown_reason:
        raise ValueError(
            "record_rl_event exige actual_s ou actual_unknown_reason "
            "{pre_dispatch_estimate, stamp_unavailable, pending_close}"
        )
    if signal.actual_unknown_reason and signal.actual_unknown_reason not in {
        "pre_dispatch_estimate",
        "stamp_unavailable",
        "pending_close",
    }:
        raise ValueError(f"actual_unknown_reason invalido: {signal.actual_unknown_reason!r}")
    raw_ts = signal.timestamp.strip()
    if raw_ts:
        try:
            datetime.fromisoformat(raw_ts.replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError(f"timestamp ISO-8601 invalido: {raw_ts!r}") from exc
    bot = normalize_bot_name(signal.bot)
    reward = compute_rl_reward(signal)
    ts = raw_ts or datetime.now(UTC).isoformat(timespec="seconds")

    payload = asdict(signal)
    payload["bot"] = bot
    payload["role_folder"] = BOT_DIR_MAP[bot]
    payload["timestamp"] = ts
    payload["reward"] = reward["total"]
    payload["dimensions"] = reward["dimensions"]
    payload["weights"] = reward["weights"]
    payload["eta_ratio"] = reward["eta_ratio"]

    # Sequencia, idempotencia e append na MESMA secao critica: dois fechamentos
    # concorrentes nao recebem a mesma sequence, e reexecutar o fechamento do
    # mesmo (bot, request_id) devolve a linha existente sem duplicar contagens.
    # O mesmo request_id em bots diferentes e hop legitimo e segue permitido.
    # `recorded_at` e o instante do append: `timestamp` e do chamador e pode
    # vir identico em lote (medido em seq 120-125).
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    # Windows: `open("a+b")` pode levantar PermissionError enquanto outra thread
    # segura o msvcrt.locking do byte 0 (lock e obrigatorio no SO). Retry curto
    # fecha a race do teste concorrente sem afrouxar a secao critica.
    handle: Any = None
    for attempt in range(200):
        try:
            handle = ledger_path.open("a+b")
            break
        except PermissionError:
            if attempt == 199:
                raise
            time.sleep(0.002 * (1 + attempt % 10))
    with handle, _exclusive_lock(handle):
        handle.seek(0)
        existing, _corrupt = parse_jsonl_text(handle.read().decode("utf-8", errors="replace"))
        for ev in existing:
            if ev.get("bot") == bot and ev.get("request_id") == signal.request_id:
                return {**ev, "duplicate": True}
        payload["sequence"] = _max_sequence(existing) + 1
        payload["recorded_at"] = datetime.now(UTC).isoformat(timespec="seconds")
        _ensure_trailing_newline(handle)
        handle.write((json.dumps(payload, ensure_ascii=False) + "\n").encode("utf-8"))
        handle.flush()
    return payload


def _push_unique_recent(items: list[str], value: str, *, limit: int = 3) -> None:
    clean = value.strip()
    if not clean:
        return
    if clean in items:
        items.remove(clean)
    items.insert(0, clean)
    del items[limit:]


def _ema_update(current: float | None, value: float, alpha: float) -> float:
    return value if current is None else alpha * value + (1.0 - alpha) * current


def _accumulate_rl_event(ev: dict[str, Any], alpha: float, state: dict[str, Any]) -> None:
    is_diagnostic = ev.get("event_kind") == "diagnostic" or (
        ev.get("verdict") == "info" and ev.get("task_kind") == "diagnostic"
    )
    if is_diagnostic:
        state["diagnostic_events_count"] += 1
        return
    state["ema_reward"] = _ema_update(state["ema_reward"], float(ev.get("reward", 0.0)), alpha)

    eta_ratio = ev.get("eta_ratio")
    if isinstance(eta_ratio, (int, float)):
        state["ema_eta_ratio"] = _ema_update(state["ema_eta_ratio"], float(eta_ratio), alpha)

    if ev.get("verdict") == "pass":
        state["pass_count"] += 1

    dev = str(ev.get("deviation_class") or "").strip()
    is_clean = not dev and bool(ev.get("contract_valid", True)) and ev.get("verdict") in {"pass", "info"}
    state["clean_streak"] = state["clean_streak"] + 1 if is_clean else 0
    if dev:
        state["deviation_counts"][dev] = state["deviation_counts"].get(dev, 0) + 1

    _push_unique_recent(state["positives"], str(ev.get("positive_pattern") or ""))
    _push_unique_recent(state["corrections"], str(ev.get("correction_note") or ""))
    cond = str(ev.get("origin_conductor") or "").strip()
    if cond:
        state["conductors"].add(cond)


def _escalation_summary(deviation_counts: dict[str, int]) -> tuple[str, list[dict[str, Any]]]:
    escalated: list[dict[str, Any]] = []
    highest_level = "none"
    for dev_name, count in sorted(deviation_counts.items()):
        if count >= 6:
            target = "tier1_2330"
            highest_level = "tier1_2330"
            escalated.append({"deviation": dev_name, "count": count, "target": target})
        elif count >= 3:
            target = "virtus"
            if highest_level != "tier1_2330":
                highest_level = "virtus"
            escalated.append({"deviation": dev_name, "count": count, "target": target})
    return highest_level, escalated


def _summarize_single_bot(bot: str, events: list[dict[str, Any]], *, alpha: float) -> dict[str, Any]:
    state: dict[str, Any] = {
        "ema_reward": None,
        "ema_eta_ratio": None,
        "clean_streak": 0,
        "pass_count": 0,
        "diagnostic_events_count": 0,
        "deviation_counts": {},
        "positives": [],
        "corrections": [],
        "conductors": set(),
    }

    for ev in events:
        _accumulate_rl_event(ev, alpha, state)

    highest_level, escalated = _escalation_summary(state["deviation_counts"])

    return {
        "bot": bot,
        "role_folder": BOT_DIR_MAP[bot],
        "weights": dict(ROLE_RL_WEIGHTS[bot]),
        "events_count": len(events),
        "diagnostic_events_count": state["diagnostic_events_count"],
        "pass_count": state["pass_count"],
        "clean_streak": state["clean_streak"],
        "ema_reward": round(state["ema_reward"], 4) if state["ema_reward"] is not None else 0.0,
        "ema_eta_ratio": round(state["ema_eta_ratio"], 4) if state["ema_eta_ratio"] is not None else None,
        "deviation_counts": state["deviation_counts"],
        "escalation": highest_level,
        "escalated_deviations": escalated,
        "top_positive_patterns": state["positives"],
        "active_corrections": state["corrections"],
        "conductors_observed": sorted(state["conductors"]),
    }


def summarize_rl_profiles(
    ledger_path: Path = DEFAULT_RL_LEDGER,
    *,
    alpha: float = 0.30,
) -> dict[str, Any]:
    """Consolida perfis RL personalizados para os 8 membros da Equipe Orca."""
    if not (0.0 < alpha <= 1.0):
        raise ValueError(f"alpha EMA deve estar em (0, 1]; recebido {alpha}")
    if ledger_path.is_file():
        all_events, corrupt_lines = parse_jsonl_text(ledger_path.read_text(encoding="utf-8", errors="replace"))
    else:
        all_events, corrupt_lines = [], []
    grouped: dict[str, list[dict[str, Any]]] = {bot: [] for bot in BOT_DIR_MAP}
    for ev in all_events:
        canonical = normalize_bot_name(str(ev["bot"]))
        grouped[canonical].append(ev)

    bots_summary = {bot: _summarize_single_bot(bot, grouped[bot], alpha=alpha) for bot in BOT_DIR_MAP}
    return {
        "schema_version": "1.0",
        "ledger_path": str(ledger_path),
        "total_events": len(all_events),
        "corrupt_lines": len(corrupt_lines),
        "alpha": alpha,
        "bots": bots_summary,
    }


def _render_profile_markdown(summary: dict[str, Any], ledger_path: Path) -> str:
    weights_str = ", ".join(f"{k}={v:.2f}" for k, v in summary["weights"].items())
    eta_str = f"{summary['ema_eta_ratio']:.4f}" if summary["ema_eta_ratio"] is not None else "sem_amostra"
    conds_str = ", ".join(summary["conductors_observed"]) or "nenhum_registrado"
    lines = [
        f"# Perfil RL Persistente — {summary['bot']}",
        "",
        f"- **Ledger canonico (agnostico ao Tier 1):** `{ledger_path}`",
        f"- **Pesos do papel:** {weights_str}",
        (
            f"- **Estado medido:** eventos={summary['events_count']} | pass={summary['pass_count']} "
            f"| ema_reward={summary['ema_reward']:.4f} | ema_eta_ratio={eta_str} "
            f"| clean_streak={summary['clean_streak']} | escalacao={summary['escalation']}"
        ),
        f"- **Condutores Tier 1 observados:** {conds_str}",
        "",
        "## Padroes positivos a repetir",
    ]
    if summary["top_positive_patterns"]:
        lines.extend(f"- {item}" for item in summary["top_positive_patterns"])
    else:
        lines.append("- Nenhum evento medido ainda; seguir contrato estruturado com `devolutorio`.")

    lines.extend(["", "## Correcoes calibradas ativas"])
    if summary["active_corrections"]:
        lines.extend(f"- {item}" for item in summary["active_corrections"])
    else:
        lines.append("- Nenhuma correcao pendente.")

    if summary["escalated_deviations"]:
        lines.extend(["", "## Escalonamentos (regra 3x Virtus / 6x Tier 1 23:30)"])
        for esc in summary["escalated_deviations"]:
            lines.append(f"- `{esc['deviation']}`: {esc['count']}x -> {esc['target']}")

    return "\n".join(lines) + "\n"


def sync_bot_rl_profiles(
    *,
    bots_root: Path = DEFAULT_BOTS_ROOT,
    ledger_path: Path = DEFAULT_RL_LEDGER,
) -> dict[str, Any]:
    """Grava `memory/rl-profile.md` em cada uma das 8 casas Orca sem alterar `MEMORY.md`."""
    summary = summarize_rl_profiles(ledger_path)
    written: dict[str, str] = {}
    for bot, bot_summary in summary["bots"].items():
        role_dir = bots_root / BOT_DIR_MAP[bot] / "memory"
        role_dir.mkdir(parents=True, exist_ok=True)
        target = role_dir / "rl-profile.md"
        target.write_text(_render_profile_markdown(bot_summary, ledger_path), encoding="utf-8", newline="\n")
        written[bot] = str(target)
    return {"status": "ok", "total_events": summary["total_events"], "written": written, "summary": summary}
