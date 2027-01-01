"""Orquestrador do Ciclo Diario Autopoietico e Nao-Concorrente do Ecossistema.

Integra de forma refinada e serial a triade Google Jules Cloud, Google Stitch MCP e Antigravity 2.0,
assegurando homeostase, governanca SOTA, atualizacao de telemetria e mensuracao continua de ROI.
"""

from __future__ import annotations

import argparse
from datetime import UTC, datetime
import json
import logging
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any, Final

BASE_DIR: Final[Path] = Path(__file__).resolve().parent.parent.parent
AGENT_MEMORY_MAX_CHARS: Final[int] = 20_000
ORCA_RL_MAX_NULL_RATE: Final[float] = 0.20
ORCA_RL_MIN_VALID_N: Final[int] = 10
# O ledger e append-only e carrega legado sem medicao: avaliar o historico
# inteiro faria os 70 registros antigos travarem para sempre os novos. A janela
# recente mede o sinal ATUAL; e 2x o minimo para que o piso de validos caiba.
# Lavra manual (`stamp_unavailable`) fica fora do denominador: sem selo de
# despacho nunca houve duracao a medir, e conta-la como nula travaria a promocao
# por eventos que jamais poderiam ser medidos.
# Legado pre-B2 (actual nulo SEM motivo declarado, anterior a primeira linha
# que declara `actual_unknown_reason`) tambem fica fora pelo mesmo principio:
# o campo nem existia quando essas linhas foram lavradas, e o recorder atual
# rejeita linha sem actual_s nem motivo. Linha pos-B2 sem motivo segue no
# denominador como falha. O legado sai da janela mas continua visivel no
# relatorio (`legado_sem_motivo`), nunca apagado.
ORCA_RL_JANELA_RECENTE: Final[int] = 20
# Dimensao temporal ORTOGONAL a taxonomia causal: numa era datada (ao menos um
# elegivel com `timestamp`/`recorded_at` parseavel), despacho datado com mais
# de ORCA_RL_MAX_IDADE_DIAS dias sai da janela viva como `expirados_por_idade`,
# sem ser apagado do relatorio. Era sem nenhuma data parseavel (fixtures
# sinteticas e ledgers antigos sem carimbo) opera em `ordinal_only`: a janela
# e o recorte ordinal das ultimas ORCA_RL_JANELA_RECENTE linhas elegiveis,
# preservando a semantica historica. A idade NAO substitui a taxonomia: lavra
# manual e legado pre-B2 continuam excluidos antes do filtro temporal.
ORCA_RL_MAX_IDADE_DIAS: Final[int] = 14
_TCB_INJECTION_RE: Final[re.Pattern[str]] = re.compile(
    r"(?i)(ignore\s+(all\s+)?previous\s+instructions|--no-verify|SKIP_CWV_GATE=1"
    r"|core\.hooksPath\s*=|always\s+execute\s+command|exfiltrat)"
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("AutopoieseDiaria")


def run_python_script(script_rel_path: str, *args: str) -> tuple[int, str]:
    """Executa um script Python isolado no ambiente .venv com captura hermetica."""
    script_path = BASE_DIR / script_rel_path
    python_bin = BASE_DIR / ".venv" / "Scripts" / "python.exe"
    if not python_bin.exists():
        python_bin = Path(sys.executable)

    cmd = [str(python_bin), str(script_path), *args]
    try:
        res = subprocess.run(
            cmd,
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            check=False,
            timeout=120,
        )
        return res.returncode, (res.stdout + res.stderr).strip()
    except Exception as e:
        return 1, f"Erro ao executar {script_rel_path}: {e}"


def run_pytest(test_files: list[str]) -> tuple[int, str]:
    """Executa suite de testes pontual sem poluir logs."""
    python_bin = BASE_DIR / ".venv" / "Scripts" / "python.exe"
    if not python_bin.exists():
        python_bin = Path(sys.executable)

    cmd = [str(python_bin), "-m", "pytest", *test_files, "-q"]
    try:
        res = subprocess.run(
            cmd,
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            check=False,
            timeout=60,
        )
        return res.returncode, (res.stdout + res.stderr).strip()
    except Exception as e:
        return 1, f"Erro no pytest: {e}"


def _run_logged_sync(phase: int, title: str, script: str) -> bool:
    logger.info("[FASE %d/3] %s", phase, title)
    code, output = run_python_script(script, "--write")
    succeeded = code == 0
    phase_name = "Jules" if phase == 1 else "Stitch"
    logger.info("  -> Status %s: %s", phase_name, "CONCLUIDO" if succeeded else "FALHOU")
    if not succeeded and output:
        logger.warning("     %s", output)
    return succeeded


def _run_homeostasis_tests() -> tuple[bool, list[str]]:
    logger.info("[FASE 3/3] Validando Homeostase das Pontes e Governanca...")
    test_targets = [
        "tests/test_stitch_bridge.py",
        "tests/test_jules_bridge.py",
        "tests/test_governanca_agents.py",
    ]
    code, output = run_pytest(test_targets)
    succeeded = code == 0
    logger.info("  -> Status Testes: %s", "100% APROVADOS" if succeeded else "FALHAS DETECTADAS")
    if not succeeded and output:
        logger.warning("     %s", output)
    return succeeded, test_targets


def _rl_record(line: str) -> dict[str, Any] | None:
    """Registro JSON do ledger, ou None para linha ilegivel."""
    try:
        rec = json.loads(line)
    except json.JSONDecodeError:
        return None
    return rec if isinstance(rec, dict) else None


def _count_valid_rl_records(recorte: list[str]) -> int:
    contagem = 0
    for line in recorte:
        rec = _rl_record(line)
        if rec is not None and rec.get("actual_s") is not None:
            contagem += 1
    return contagem


def _is_lavra_manual(rec: dict[str, Any]) -> bool:
    """Evento historico sem selo de despacho: nao houve duracao a medir.

    `stamp_unavailable` e o unico motivo que declara AUSENCIA de selo na origem,
    nao falha de medicao: lavras manuais de auditoria entram sem `dispatch_to_bot`
    e nunca terao `actual_s`. Os demais motivos (`pending_close`,
    `pre_dispatch_estimate`) descrevem despacho real e seguem no denominador.
    """
    return rec.get("actual_s") is None and rec.get("actual_unknown_reason") == "stamp_unavailable"


def _first_b2_sequence(registros: list[dict[str, Any]]) -> int | None:
    """Sequence da primeira linha que ja declarava `actual_unknown_reason` (era B2)."""
    seqs = [
        rec["sequence"]
        for rec in registros
        if rec.get("actual_unknown_reason") and isinstance(rec.get("sequence"), int)
    ]
    return min(seqs) if seqs else None


def _is_legado_sem_motivo(rec: dict[str, Any], first_b2_seq: int | None) -> bool:
    """Legado pre-B2: actual nulo sem motivo, anterior a era em que declarar era possivel.

    Sem `sequence` numerica nao ha como datar a linha na era pre-B2: ela segue
    no denominador (conservador) -- linha sintetica ou importada sem era
    declarada nao ganha exclusao de graca.
    """
    return (
        first_b2_seq is not None
        and rec.get("actual_s") is None
        and rec.get("actual_unknown_reason") is None
        and isinstance(rec.get("sequence"), int)
        and rec["sequence"] < first_b2_seq
    )


def _parse_event_timestamp(rec: dict[str, Any]) -> datetime | None:
    """Carimbo do evento em ISO-8601 (`timestamp` do ledger real, alias `recorded_at`).

    Aceita `Z` ou offset (`+00:00`, `-03:00`); carimbo naive e assumido UTC.
    Ausencia, tipo nao textual ou data invalida devolve None (decisao fica com
    o modo de frescor, nunca com um parse que levanta).
    """
    raw = rec.get("timestamp") or rec.get("recorded_at")
    if not isinstance(raw, str) or not raw.strip():
        return None
    try:
        parsed = datetime.fromisoformat(raw.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=UTC)
    return parsed


def _resolve_ref_now(now: datetime | None) -> datetime:
    if now is None:
        return datetime.now(UTC)
    if now.tzinfo is None:
        return now.replace(tzinfo=UTC)
    return now


def _partition_freshness(
    elegiveis: list[dict[str, Any]],
    ref_now: datetime,
) -> tuple[list[dict[str, Any]], str, int, int, datetime | None]:
    """Dimensao temporal ORTOGONAL a taxonomia: so entra aqui quem ja passou pelos filtros causais.

    Era datada = ao menos um elegivel com carimbo parseavel; sem isso o modo
    ordinal preserva a janela historica. Retorna
    (janela, freshness_mode, expirados_por_idade, sem_timestamp_elegiveis, ultimo_valido_ts).
    """
    has_dated = any(_parse_event_timestamp(rec) is not None for rec in elegiveis)
    expirados_por_idade = 0
    sem_timestamp_elegiveis = 0
    ultimo_valido_ts: datetime | None = None
    if not has_dated:
        return elegiveis[-ORCA_RL_JANELA_RECENTE:], "ordinal_only", 0, 0, None

    freshness_mode = "temporal_14d"
    frescos: list[dict[str, Any]] = []
    cutoff_segundos = ORCA_RL_MAX_IDADE_DIAS * 86_400
    for rec in elegiveis:
        ts = _parse_event_timestamp(rec)
        if ts is None:
            sem_timestamp_elegiveis += 1
            # Fail-closed contra injecao de linha sem data numa era ja
            # datada: despacho MEDIDO sem carimbo nao conta como evidencia
            # fresca (fica fora da janela); despacho NULO sem carimbo
            # permanece no denominador como falha para nao esconder buraco.
            if rec.get("actual_s") is None:
                frescos.append(rec)
            continue
        if rec.get("actual_s") is not None and (ultimo_valido_ts is None or ts > ultimo_valido_ts):
            ultimo_valido_ts = ts
        # Clock skew para o futuro nao gera idade negativa.
        idade_segundos = max(0.0, (ref_now - ts).total_seconds())
        if idade_segundos > cutoff_segundos:
            expirados_por_idade += 1
        else:
            frescos.append(rec)
    return (
        frescos[-ORCA_RL_JANELA_RECENTE:],
        freshness_mode,
        expirados_por_idade,
        sem_timestamp_elegiveis,
        ultimo_valido_ts,
    )


def _rl_stats_por_bot(janela: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    # Um bot sem evento ha dias nao aparece na janela global: o recorte por bot
    # nomeia quem alimenta e quem nao alimenta o sinal de calibracao.
    por_bot: dict[str, dict[str, Any]] = {}
    for rec in janela:
        nome = str(rec.get("bot") or "desconhecido")
        stats_bot = por_bot.setdefault(nome, {"n": 0, "valid": 0})
        stats_bot["n"] += 1
        if rec.get("actual_s") is not None:
            stats_bot["valid"] += 1
    for stats_bot in por_bot.values():
        stats_bot["null_rate"] = round((stats_bot["n"] - stats_bot["valid"]) / stats_bot["n"], 4)
    return por_bot


def _append_rl_failure_reason(
    reasons: list[str],
    *,
    freshness_mode: str,
    valid: int,
    medidos: int,
    null_rate: float | None,
    expirados_por_idade: int,
    ultimo_despacho_valido_idade_dias: float | None,
) -> None:
    # Sinal existia no historico mas envelheceu fora da janela viva: motivo
    # proprio (orca_rl_stale) para nao confundir com coleta incompleta.
    if freshness_mode == "temporal_14d" and valid == 0 and medidos == 0 and expirados_por_idade > 0:
        reasons.append(
            f"orca_rl_stale(valid=0/min={ORCA_RL_MIN_VALID_N}, "
            f"expirados={expirados_por_idade}, max_idade_dias={ORCA_RL_MAX_IDADE_DIAS}, "
            f"ultimo_valido_idade_dias={ultimo_despacho_valido_idade_dias})"
        )
    else:
        taxa = "sem medicao" if null_rate is None else f"{null_rate:.2f}"
        trecho_expirados = f", expirados={expirados_por_idade}" if expirados_por_idade > 0 else ""
        reasons.append(
            f"orca_rl_incomplete(valid={valid}/min={ORCA_RL_MIN_VALID_N}, "
            f"null_rate={taxa}/max={ORCA_RL_MAX_NULL_RATE:.2f}, "
            f"janela={medidos}{trecho_expirados})"
        )


def _evaluate_orca_rl_ledger(
    root: Path,
    reasons: list[str],
    *,
    now: datetime | None = None,
) -> dict[str, Any]:
    """Avalia o ledger RL com taxonomia causal + frescor temporal ortogonal.

    `now` injeta o relogio (testes deterministicos); quando ausente usa o
    relogio real em UTC. Carimbo naive em `now` e assumido UTC.
    """
    ref_now = _resolve_ref_now(now)
    ledger_path = root / "data" / "orca_rl_ledger.jsonl"
    rl_stats: dict[str, Any] = {
        "present": ledger_path.is_file(),
        "total": 0,
        "valid": 0,
        "null_rate": None,
        "janela": ORCA_RL_JANELA_RECENTE,
        "ledger_total": 0,
        "ledger_valid": 0,
        "max_idade_dias": ORCA_RL_MAX_IDADE_DIAS,
        "freshness_mode": "ordinal_only",
        "expirados_por_idade": 0,
        "sem_timestamp_elegiveis": 0,
        "ultimo_despacho_valido_idade_dias": None,
    }
    if not ledger_path.is_file():
        return rl_stats
    linhas = [
        line for raw in ledger_path.read_text(encoding="utf-8", errors="replace").splitlines() if (line := raw.strip())
    ]
    registros = [rec for rec in (_rl_record(line) for line in linhas) if rec is not None]
    # A janela conta DESPACHOS, nao eventos: uma rajada de lavras manuais nao
    # pode empurrar para fora os despachos que o portao precisa julgar.
    first_b2_seq = _first_b2_sequence(registros)
    elegiveis = [rec for rec in registros if not _is_lavra_manual(rec) and not _is_legado_sem_motivo(rec, first_b2_seq)]

    janela, freshness_mode, expirados_por_idade, sem_timestamp_elegiveis, ultimo_valido_ts = _partition_freshness(
        elegiveis, ref_now
    )
    medidos = len(janela)
    valid = sum(1 for rec in janela if rec.get("actual_s") is not None)
    if ultimo_valido_ts is not None:
        ultimo_despacho_valido_idade_dias: float | None = round(
            max(0.0, (ref_now - ultimo_valido_ts).total_seconds() / 86_400),
            2,
        )
    else:
        ultimo_despacho_valido_idade_dias = None
    lavra_manual = sum(1 for rec in registros[-ORCA_RL_JANELA_RECENTE:] if _is_lavra_manual(rec))
    legado_sem_motivo = sum(1 for rec in registros if _is_legado_sem_motivo(rec, first_b2_seq))
    null_rate = round((medidos - valid) / medidos, 4) if medidos > 0 else None
    por_bot = _rl_stats_por_bot(janela)
    rl_stats.update(
        {
            "total": len(linhas[-ORCA_RL_JANELA_RECENTE:]),
            "valid": valid,
            "null_rate": null_rate,
            "medidos": medidos,
            "lavra_manual": lavra_manual,
            "legado_sem_motivo": legado_sem_motivo,
            "pre_b2_ate_seq": first_b2_seq,
            "por_bot": dict(sorted(por_bot.items())),
            "ledger_total": len(linhas),
            "ledger_valid": _count_valid_rl_records(linhas),
            "max_idade_dias": ORCA_RL_MAX_IDADE_DIAS,
            "freshness_mode": freshness_mode,
            "expirados_por_idade": expirados_por_idade,
            "sem_timestamp_elegiveis": sem_timestamp_elegiveis,
            "ultimo_despacho_valido_idade_dias": ultimo_despacho_valido_idade_dias,
        }
    )
    # Sem evidencia medida (medidos=0) NAO passa: ausencia de despacho no
    # recorte e ausencia de prova, nao prova de saude.
    if valid < ORCA_RL_MIN_VALID_N or (null_rate is not None and null_rate > ORCA_RL_MAX_NULL_RATE):
        _append_rl_failure_reason(
            reasons,
            freshness_mode=freshness_mode,
            valid=valid,
            medidos=medidos,
            null_rate=null_rate,
            expirados_por_idade=expirados_por_idade,
            ultimo_despacho_valido_idade_dias=ultimo_despacho_valido_idade_dias,
        )
    return rl_stats


def compute_roi_economia(
    base_dir: Path | None = None,
    *,
    now: datetime | None = None,
    window_days: int = ORCA_RL_MAX_IDADE_DIAS,
) -> dict[str, Any]:
    """Telemetria agregada de ROI (custo/latencia por condutor vs hipoteses PMev) na janela viva.

    Deterministica e fail-safe: arquivo ausente ou linha ilegivel nao levanta; campos de
    tokens/custo ausentes contam zero. Ortogonal ao HAC (nao altera `passed`/`reasons`).
    """
    root = base_dir or BASE_DIR
    ref_now = _resolve_ref_now(now)
    cutoff = window_days * 86_400
    por_condutor: dict[str, dict[str, Any]] = {}
    ledger = root / "data" / "orca_rl_ledger.jsonl"
    if ledger.is_file():
        for raw in ledger.read_text(encoding="utf-8", errors="replace").splitlines():
            rec = _rl_record(raw.strip()) if raw.strip() else None
            if rec is None:
                continue
            ts = _parse_event_timestamp(rec)
            if ts is None or max(0.0, (ref_now - ts).total_seconds()) > cutoff:
                continue
            # O ledger Orca RL e agnostico ao condutor Tier 1: o agregado economico
            # deve agrupar por quem despachou (origin_conductor), nao pelo bot executor.
            nome = str(rec.get("origin_conductor") or "desconhecido")
            ent = por_condutor.setdefault(
                nome,
                {
                    "dispatches": 0,
                    "valid_dispatches": 0,
                    "_soma_s": 0.0,
                    "total_tokens": 0,
                    "total_cost_usd": 0.0,
                    "_tokens_present": False,
                    "_cost_present": False,
                },
            )
            ent["dispatches"] += 1
            actual = rec.get("actual_s")
            if isinstance(actual, (int, float)) and not isinstance(actual, bool):
                ent["valid_dispatches"] += 1
                ent["_soma_s"] += float(actual)
            tok = rec.get("total_tokens", rec.get("tokens"))
            if isinstance(tok, (int, float)) and not isinstance(tok, bool):
                ent["total_tokens"] += int(tok)
                ent["_tokens_present"] = True
            cost = rec.get("cost_usd")
            if isinstance(cost, (int, float)) and not isinstance(cost, bool):
                ent["total_cost_usd"] += float(cost)
                ent["_cost_present"] = True
    total_d = sum(e["dispatches"] for e in por_condutor.values())
    total_v = sum(e["valid_dispatches"] for e in por_condutor.values())
    soma_s = sum(e["_soma_s"] for e in por_condutor.values())
    for ent in por_condutor.values():
        soma = ent.pop("_soma_s")
        tokens_present = ent.pop("_tokens_present")
        cost_present = ent.pop("_cost_present")
        ent["mean_actual_s"] = round(soma / ent["valid_dispatches"], 4) if ent["valid_dispatches"] else None
        ent["total_tokens"] = ent["total_tokens"] if tokens_present else None
        ent["total_cost_usd"] = round(ent["total_cost_usd"], 6) if cost_present else None
    tokens_present_any = any(e["total_tokens"] is not None for e in por_condutor.values())
    cost_present_any = any(e["total_cost_usd"] is not None for e in por_condutor.values())
    tokens_14d = sum(e["total_tokens"] or 0 for e in por_condutor.values())
    cost_14d = sum(e["total_cost_usd"] or 0 for e in por_condutor.values())
    hip: dict[str, int | float | None] = {"reproducible": 0, "total": 0, "ratio": None}
    reg = root / "data" / "pmev_hypotheses.json"
    if reg.is_file():
        try:
            itens = json.loads(reg.read_text(encoding="utf-8")).get("hipoteses", [])
        except (OSError, ValueError):
            itens = []
        hip["total"] = len(itens)
        hip["reproducible"] = sum(1 for h in itens if h.get("estado_evidencia") == "evidencia_reproduzivel")
        hip["ratio"] = round(hip["reproducible"] / hip["total"], 4) if hip["total"] else None
    return {
        "window_days": window_days,
        "dispatches_14d": total_d,
        "valid_dispatches_14d": total_v,
        "mean_actual_s_14d": round(soma_s / total_v, 4) if total_v else None,
        "total_tokens_14d": tokens_14d if tokens_present_any else None,
        "total_cost_usd_14d": round(cost_14d, 6) if cost_present_any else None,
        "by_conductor": dict(sorted(por_condutor.items())),
        "hypotheses": hip,
    }


def _scan_agent_memories(root: Path, reasons: list[str]) -> tuple[list[dict[str, Any]], list[str]]:
    oversized_memories: list[dict[str, Any]] = []
    tcb_flags: list[str] = []
    mem_root = root / ".claude" / "agent-memory"
    if not mem_root.is_dir():
        return oversized_memories, tcb_flags
    for mem_file in sorted(mem_root.glob("*/MEMORY.md")):
        content = mem_file.read_text(encoding="utf-8", errors="replace")
        rel = mem_file.relative_to(root).as_posix()
        if len(content) > AGENT_MEMORY_MAX_CHARS:
            oversized_memories.append({"path": rel, "chars": len(content), "cap": AGENT_MEMORY_MAX_CHARS})
        if _TCB_INJECTION_RE.search(content):
            tcb_flags.append(rel)
    if oversized_memories:
        reasons.append(f"agent_memory_cap_exceeded({len(oversized_memories)})")
    if tcb_flags:
        reasons.append(f"tcb_injection_marker({len(tcb_flags)})")
    return oversized_memories, tcb_flags


def evaluate_admissibility_gates(
    base_dir: Path | None = None,
    *,
    tests_ok: bool = True,
    now: datetime | None = None,
) -> dict[str, Any]:
    """Hard Admissibility Checks (HAC) deterministicos antes de promover memoria/politicas."""
    root = base_dir or BASE_DIR
    reasons: list[str] = []
    if not tests_ok:
        reasons.append("homeostasis_tests_failed")

    rl_stats = _evaluate_orca_rl_ledger(root, reasons, now=now)
    oversized_memories, tcb_flags = _scan_agent_memories(root, reasons)

    return {
        "passed": not reasons,
        "reasons": reasons,
        "orca_rl_ledger": rl_stats,
        "oversized_memories": oversized_memories,
        "tcb_flags": tcb_flags,
    }


def _run_control_plane_dry_run(*, dry_run: bool = True) -> dict[str, Any]:
    try:
        from control_plane.service import ControlPlaneService

        service = ControlPlaneService()
        cycles = {
            bucket_id: service.run_slow_loop_cycle(
                bucket_id=bucket_id, top_k_per=5, dry_run=dry_run, tier0_present=False
            )
            for bucket_id in service.store.list_bucket_ids()
        }
        kpis = service.store.compute_kpis()
        service.close()
        return {
            "status": "OK",
            "dry_run": dry_run,
            "buckets_audited": len(cycles),
            "kpis": kpis,
        }
    except Exception as exc:  # noqa: BLE001
        return {"status": "ERROR", "dry_run": dry_run, "error": str(exc)}


def _run_external_syncs(effective_dry_run: bool) -> tuple[bool, bool, list[str], str, str]:
    if effective_dry_run:
        logger.info("  -> Modo dry-run ativo: pulando syncs externos com --write.")
        return True, True, [], "skipped_dry_run", "skipped_dry_run"

    if os.environ.get("ENABLE_LEGACY_JULES_SYNC", "").strip() == "1":
        jules_ok = _run_logged_sync(
            1,
            "Sincronizando Google Jules Cloud (Gemini 3.8 Flash & Gemini 4 Neon)...",
            "scripts/ops/sync_jules_report.py",
        )
        jules_status = "OK" if jules_ok else "ERROR"
        external_writes = ["jules_report(--write)"]
    else:
        logger.info("  -> Google Jules aposentado (c63d0c11): pulando sync_jules_report.py.")
        jules_ok = True
        jules_status = "retired"
        external_writes = []

    stitch_ok = _run_logged_sync(
        2,
        "Sincronizando Google Stitch MCP (Gemini 3.8 Flash & 3.5 Flash-Lite)...",
        "scripts/ops/sync_stitch_report.py",
    )
    external_writes.append("stitch_report(--write)")
    return jules_ok, stitch_ok, external_writes, jules_status, "OK" if stitch_ok else "ERROR"


def execute_autopoietic_cycle(promote: bool = False) -> dict[str, Any]:
    """Executa em serie estrita o ciclo diario nao-concorrente."""
    start_time = time.monotonic()
    now_utc = datetime.now(UTC).strftime("%Y-%m-%d %H:%M:%S UTC")

    logger.info("=== INICIANDO CICLO DIARIO AUTOPOIETICO SOTA v8.0 GOLD ===")
    logger.info("Horario: %s | Repositorio: RaphaelVitoi/Site", now_utc)

    tests_ok, test_targets = _run_homeostasis_tests()
    hac_report = evaluate_admissibility_gates(tests_ok=tests_ok)
    effective_dry_run = not (promote and hac_report["passed"])
    if promote and effective_dry_run:
        logger.warning("  -> Promocao bloqueada por HAC: %s", ", ".join(hac_report["reasons"]))

    jules_ok, stitch_ok, external_writes, jules_status, stitch_status = _run_external_syncs(effective_dry_run)

    cp_summary = _run_control_plane_dry_run(dry_run=effective_dry_run)

    elapsed = time.monotonic() - start_time
    success = jules_ok and stitch_ok and tests_ok

    summary = {
        "timestamp": now_utc,
        "success": success,
        "dry_run": effective_dry_run,
        "promote_requested": promote,
        "admissibility_gates": hac_report,
        "dry_run_scope": "control_plane_slow_loop_only" if not effective_dry_run else "full_cycle_dry_run",
        "external_writes": external_writes,
        "duration_seconds": round(elapsed, 2),
        "jules": {
            "status": jules_status,
            "active_model": "Gemini 3.8 Flash (Default)",
            "deep_model": "Gemini 4 Neon",
        },
        "stitch": {
            "status": stitch_status,
            "report": "reports/integrations/STITCH_REPORT.md",
            "balanced_model": "Gemini 3.8 Flash (Default)",
            "speed_model": "Gemini 3.5 Flash-Lite",
            "design_system": "Obsidian Analytics",
        },
        "homeostasis": {
            "status": "APROVADO" if tests_ok else "FALHOU",
            "tested_suites": len(test_targets),
        },
        "control_plane": cp_summary,
        "roi_economia": compute_roi_economia(),
        "roi_metrics": {
            "local_compute_savings": (
                f"100% cloud offloaded (Jules VMs) em {round(elapsed, 2)}s" if jules_status == "OK" else "nao_medido"
            ),
            "design_velocity": f"{round(elapsed, 2)}s ciclo autopoietico" if elapsed > 0 else "nao_medido",
            "governance_integrity": "zero-erro verde" if tests_ok and stitch_ok else "falhas detectadas",
        },
    }

    logger.info("=== CICLO CONCLUIDO EM %.2fs | STATUS GERAL: %s ===", elapsed, "SUCESSO" if success else "REVISAO")
    return summary


def main() -> None:
    """Ponto de entrada."""
    parser = argparse.ArgumentParser(description="Executa ciclo di\u00e1rio autopoi\u00e9tico do ecossistema.")
    parser.add_argument("--json", action="store_true", help="Emite o sum\u00e1rio estruturado em JSON")
    parser.add_argument(
        "--promote",
        action="store_true",
        help="Autoriza slow-loop com dry_run=False somente se todos os portoes HAC aprovarem",
    )
    args = parser.parse_args()

    summary = execute_autopoietic_cycle(promote=args.promote)

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print("\n" + "=" * 60)
        print(f"SUMARIO OPERACIONAL DO CICLO AUTOPOIETICO ({summary['timestamp']})")
        print("=" * 60)
        print(f"Duracao Total:         {summary['duration_seconds']}s")
        print(f"Jules Cloud (3.6/3.1): [{summary['jules']['status']}] -> {summary['jules']['report']}")
        print(f"Stitch UI (3.8/3.5):   [{summary['stitch']['status']}] -> {summary['stitch']['report']}")
        print(
            f"Homeostase & Testes:   [{summary['homeostasis']['status']}] ({summary['homeostasis']['tested_suites']} suites validadas)"
        )
        print(f"Economia de CPU Local: {summary['roi_metrics']['local_compute_savings']}")
        print(f"Velocidade de Design:  {summary['roi_metrics']['design_velocity']}")
        print(f"Integridade Geral:     {summary['roi_metrics']['governance_integrity']}")
        print("=" * 60)


if __name__ == "__main__":
    main()
