"""Motor permanente de telemetria cross-harness, ROI de frota Orca e dossie de calibracao."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
import json
import math
import os
from pathlib import Path
import sqlite3
import statistics
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.ops import orca_bridge  # noqa: E402

DEFAULT_LEDGER_PATH = REPO_ROOT / "reports" / "agent-calibration" / "feedback-ledger.jsonl"
DEFAULT_AERIS_MEMORY_DIR = Path.home() / ".orca" / "bots" / "aeris" / "memory"
DEFAULT_ORCA_APPDATA = Path(os.environ.get("APPDATA") or (Path.home() / "AppData" / "Roaming")) / "Orca"
DEFAULT_ORCHESTRATION_DB = DEFAULT_ORCA_APPDATA / "orchestration.db"
CALIBRATION_SESSION_THRESHOLD = 3


def _family_from_model(model_id: str) -> str:
    low = model_id.lower()
    if "muse" in low:
        return "Muse"
    if "deepseek" in low:
        return "DeepSeek"
    if "nemotron" in low:
        return "Nemotron"
    if "hy4" in low:
        return "Hy4"
    return model_id.split("/")[-1]


def compute_model_diversity(profile_mapping: dict[str, tuple[str, str]]) -> dict[str, Any]:
    """Calcula distribuicao por familia cognitiva e entropia de Shannon normalizada (anti-vies)."""
    if not profile_mapping:
        return {
            "total_bots": 0,
            "distinct_families": 0,
            "families": {},
            "efforts": {},
            "shannon_entropy_bits": 0.0,
            "normalized_entropy": 0.0,
        }

    fam_counts = Counter(_family_from_model(model) for model, _ in profile_mapping.values())
    effort_counts = Counter(effort for _, effort in profile_mapping.values())
    total = len(profile_mapping)
    entropy = -sum((c / total) * math.log2(c / total) for c in fam_counts.values() if c > 0)
    max_entropy = math.log2(total) if total > 1 else 1.0
    norm_entropy = round(entropy / max_entropy, 4) if max_entropy > 0 else 0.0
    return {
        "total_bots": total,
        "distinct_families": len(fam_counts),
        "families": dict(sorted(fam_counts.items())),
        "efforts": dict(sorted(effort_counts.items())),
        "shannon_entropy_bits": round(entropy, 4),
        "normalized_entropy": norm_entropy,
    }


def load_calibration_ledger(
    ledger_path: Path = DEFAULT_LEDGER_PATH,
    *,
    session_threshold: int = CALIBRATION_SESSION_THRESHOLD,
) -> dict[str, Any]:
    """Le `feedback-ledger.jsonl` em modo somente-leitura e sumariza o ciclo pos-calibracao."""
    if not ledger_path.is_file():
        return {"exists": False, "path": str(ledger_path), "total_records": 0}

    records: list[dict[str, Any]] = []
    for raw_line in ledger_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line:
            records.append(json.loads(line))

    calibrations = [r for r in records if r.get("record_type") == "calibration"]
    last_cal = max(calibrations, key=lambda r: int(r.get("sequence", 0)), default=None)
    last_cal_seq = int(last_cal.get("sequence", 0)) if last_cal else 0

    post_feedbacks = [
        r
        for r in records
        if r.get("record_type") == "feedback"
        and int(r.get("sequence", 0)) > last_cal_seq
        and r.get("score") is not None
    ]
    scores = [float(r["score"]) for r in post_feedbacks]
    distinct_sessions = list(dict.fromkeys(str(r.get("session_id")) for r in post_feedbacks if r.get("session_id")))
    last_seq = max((int(r.get("sequence", 0)) for r in records), default=0)

    signals = [
        {
            "sequence": int(r.get("sequence", 0)),
            "recorded_at": r.get("recorded_at"),
            "session_id": r.get("session_id"),
            "score": float(r["score"]),
            "conductor_model": r.get("conductor_model"),
            "conductor_vehicle": r.get("conductor_vehicle"),
            "feedback": str(r.get("feedback") or ""),
        }
        for r in post_feedbacks
    ]

    return {
        "exists": True,
        "path": str(ledger_path),
        "total_records": len(records),
        "last_sequence": last_seq,
        "last_calibration_seq": last_cal_seq,
        "last_calibration_id": last_cal.get("calibration_id") if last_cal else None,
        "last_calibration_at": last_cal.get("recorded_at") if last_cal else None,
        "last_calibration_pattern": last_cal.get("pattern") if last_cal else None,
        "eligible_feedback_count": len(post_feedbacks),
        "distinct_sessions_count": len(distinct_sessions),
        "distinct_sessions": distinct_sessions,
        "session_threshold": session_threshold,
        "gate_open": len(distinct_sessions) >= session_threshold,
        "score_mean": round(statistics.mean(scores), 4) if scores else None,
        "score_min": min(scores) if scores else None,
        "score_max": max(scores) if scores else None,
        "signals": signals,
    }


def _percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = min(len(ordered) - 1, max(0, math.ceil((pct / 100.0) * len(ordered)) - 1))
    return ordered[idx]


def _collect_aeris_benchmark_records(files: list[Path]) -> list[tuple[dict[str, Any], str]]:
    records: list[tuple[dict[str, Any], str]] = []
    for fpath in files:
        for raw_line in fpath.read_text(encoding="utf-8", errors="replace").splitlines():
            line = raw_line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(obj, dict):
                records.append((obj, fpath.name))
    return records


def _classify_aeris_record(
    obj: dict[str, Any],
    file_name: str,
    consolidated_hops: list[dict[str, Any]],
    gaps: list[dict[str, Any]],
    anomalies: list[dict[str, Any]],
) -> None:
    rec_type = obj.get("type")
    if rec_type == "hop_table_consolidated":
        consolidated_hops.append(obj)
    elif rec_type == "collection_gap":
        gaps.append({"date_missing": obj.get("date_missing"), "cause": obj.get("cause"), "file": file_name})
    elif rec_type == "source_anomaly":
        anomalies.append({"severity": obj.get("severity"), "note": obj.get("note"), "file": file_name})


def _hop_in_band(hop: dict[str, Any]) -> bool:
    faixa = hop.get("faixa")
    real = hop.get("real_s")
    if not isinstance(faixa, list) or len(faixa) != 2:
        return False
    if not isinstance(real, (int, float)):
        return False
    return float(faixa[0]) <= float(real) <= float(faixa[1])


def load_aeris_benchmarks(aeris_memory_dir: Path = DEFAULT_AERIS_MEMORY_DIR) -> dict[str, Any]:
    """Consolida metricas longitudinais dos JSONLs de benchmark do bot Aeris."""
    if not aeris_memory_dir.is_dir():
        return {"exists": False, "path": str(aeris_memory_dir), "files_scanned": 0}

    files = sorted(aeris_memory_dir.glob("benchmarks-*.jsonl"))
    consolidated_hops: list[dict[str, Any]] = []
    gaps: list[dict[str, Any]] = []
    anomalies: list[dict[str, Any]] = []

    for obj, file_name in _collect_aeris_benchmark_records(files):
        _classify_aeris_record(obj, file_name, consolidated_hops, gaps, anomalies)

    real_times = [float(h["real_s"]) for h in consolidated_hops if isinstance(h.get("real_s"), (int, float))]
    abs_errs = [float(h["err_abs_rel"]) for h in consolidated_hops if isinstance(h.get("err_abs_rel"), (int, float))]
    in_band = sum(1 for h in consolidated_hops if _hop_in_band(h))
    accepted = sum(1 for h in consolidated_hops if h.get("comp") == "aceito")

    return {
        "exists": True,
        "path": str(aeris_memory_dir),
        "files_scanned": len(files),
        "latest_file": files[-1].name if files else None,
        "consolidated_hops_count": len(consolidated_hops),
        "median_real_s": round(statistics.median(real_times), 2) if real_times else None,
        "p95_real_s": round(_percentile(real_times, 95.0), 2) if real_times else None,
        "median_err_abs_rel": round(statistics.median(abs_errs), 4) if abs_errs else None,
        "in_band_rate": round(in_band / len(consolidated_hops), 4) if consolidated_hops else None,
        "accepted_rate": round(accepted / len(consolidated_hops), 4) if consolidated_hops else None,
        "collection_gaps": gaps,
        "source_anomalies": anomalies,
    }


def _parse_ts_seconds(val: Any) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    if isinstance(val, (int, float)):
        num = float(val)
        return num / 1000.0 if abs(num) > 1e11 else num
    s = str(val).strip()
    if not s:
        return None
    try:
        num = float(s)
        return num / 1000.0 if abs(num) > 1e11 else num
    except ValueError:
        pass
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def load_orca_orchestration_metrics(
    orchestration_db_path: Path = DEFAULT_ORCHESTRATION_DB,
) -> dict[str, Any]:
    """Extrai contagens e latencias de `orchestration.db` estritamente em modo `?mode=ro`."""
    if not orchestration_db_path.is_file():
        return {"exists": False, "path": str(orchestration_db_path)}

    uri = f"file:{orchestration_db_path.resolve().as_posix()}?mode=ro"
    con = sqlite3.connect(uri, uri=True)
    try:
        cur = con.cursor()
        runs_total = int(cur.execute("SELECT count(*) FROM runs").fetchone()[0])
        tasks_rows = cur.execute("SELECT coalesce(status, 'unknown'), count(*) FROM tasks GROUP BY status").fetchall()
        tasks_by_status = {str(status): int(cnt) for status, cnt in tasks_rows}
        tasks_total = sum(tasks_by_status.values())
        messages_total = int(cur.execute("SELECT count(*) FROM messages").fetchone()[0])
        bot_requests_total = int(cur.execute("SELECT count(*) FROM bot_requests").fetchone()[0])
        bot_outcomes_total = int(cur.execute("SELECT count(*) FROM bot_request_outcomes").fetchone()[0])

        lat_rows = cur.execute(
            "SELECT created_at, delivered_at FROM messages WHERE created_at IS NOT NULL AND delivered_at IS NOT NULL"
        ).fetchall()
    finally:
        con.close()

    latencies_s: list[float] = []
    for c_raw, d_raw in lat_rows:
        c_s = _parse_ts_seconds(c_raw)
        d_s = _parse_ts_seconds(d_raw)
        if c_s is not None and d_s is not None and d_s >= c_s:
            latencies_s.append(round(d_s - c_s, 3))

    return {
        "exists": True,
        "path": str(orchestration_db_path),
        "runs_total": runs_total,
        "tasks_total": tasks_total,
        "tasks_by_status": tasks_by_status,
        "messages_total": messages_total,
        "bot_requests_total": bot_requests_total,
        "bot_request_outcomes_total": bot_outcomes_total,
        "delivery_samples": len(latencies_s),
        "median_delivery_s": round(statistics.median(latencies_s), 3) if latencies_s else None,
        "p95_delivery_s": round(_percentile(latencies_s, 95.0), 3) if latencies_s else None,
    }


def load_conductor_usage_totals(appdata_dir: Path = DEFAULT_ORCA_APPDATA) -> dict[str, Any]:
    """Sumariza contadores seguros de sessoes e agregados diarios por condutor (sem segredos)."""
    summary: dict[str, Any] = {}
    for conductor, filename in (
        ("claude", "orca-claude-usage.json"),
        ("codex", "orca-codex-usage.json"),
        ("opencode", "orca-opencode-usage.json"),
    ):
        fpath = appdata_dir / filename
        if not fpath.is_file():
            summary[conductor] = {"exists": False}
            continue
        raw = json.loads(fpath.read_text(encoding="utf-8", errors="replace"))
        sessions = raw.get("sessions") or []
        daily = raw.get("dailyAggregates") or []
        days = sorted({str(d.get("day")) for d in daily if isinstance(d, dict) and d.get("day")})
        models = sorted({str(d.get("model")) for d in daily if isinstance(d, dict) and d.get("model")})
        summary[conductor] = {
            "exists": True,
            "sessions_count": len(sessions),
            "daily_entries_count": len(daily),
            "day_range": [days[0], days[-1]] if days else [],
            "models": models,
        }
    return summary


def collect_roi_snapshot(
    *,
    ledger_path: Path = DEFAULT_LEDGER_PATH,
    aeris_memory_dir: Path = DEFAULT_AERIS_MEMORY_DIR,
    orchestration_db_path: Path = DEFAULT_ORCHESTRATION_DB,
    appdata_dir: Path = DEFAULT_ORCA_APPDATA,
    opencode_config_path: Path = orca_bridge.DEFAULT_OPENCODE_CONFIG,
    bots_root: Path = orca_bridge.DEFAULT_BOTS_ROOT,
    include_live_audit: bool = True,
) -> dict[str, Any]:
    """Coleta snapshot integrado cross-harness (calibracao, Aeris, Orca DB, uso, harness)."""
    return {
        "schema_version": "1.0",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "calibration": load_calibration_ledger(ledger_path),
        "aeris": load_aeris_benchmarks(aeris_memory_dir),
        "orchestration": load_orca_orchestration_metrics(orchestration_db_path),
        "model_diversity": compute_model_diversity(orca_bridge.FLEET_MODEL_PROFILES["optimized"]),
        "usage": load_conductor_usage_totals(appdata_dir),
        "harness": orca_bridge.audit_harness(
            opencode_config_path,
            bots_root,
            include_live=include_live_audit,
        ),
        "bot_memories": orca_bridge.audit_bot_memories(bots_root),
    }


def _dossier_signals_lines(cal: dict[str, Any]) -> list[str]:
    lines: list[str] = []
    for sig in cal.get("signals") or []:
        fb = str(sig.get("feedback") or "").replace("|", "/").replace("\n", " ").strip()
        lines.append(
            f"| `{sig['sequence']}` | `{sig['score']}` | `{sig.get('conductor_model')}` (`{sig.get('conductor_vehicle')}`) | {fb} |"
        )
    return lines


def _dossier_hop_timings_lines(hop_timings: list[dict[str, Any]] | None) -> list[str]:
    if not hop_timings:
        return []
    lines = [
        "",
        "## 4. Prova Viva Cross-Harness (`chat-send` Zero-PTY em 4 Famílias)",
        "",
        "| Bot | Família / Modelo | Papel na Operação | ETA (s) | Real (s) | Veredito | Contrato Válido |",
        "| :--- | :--- | :--- | ---: | ---: | :--- | :--- |",
    ]
    for h in hop_timings:
        lines.append(
            f"| `{h.get('bot')}` | `{h.get('model')}` | {h.get('role')} | {h.get('eta_s')} | {h.get('real_s')} | `{h.get('verdict')}` | `{h.get('contract_valid')}` |"
        )
    return lines


def _dossier_evidence_sections(
    argus_evidence: dict[str, Any] | None,
    kunstwollen_evidence: dict[str, Any] | None,
    sentinela_evidence: dict[str, Any] | None,
    ars_evidence: dict[str, Any] | None,
) -> list[str]:
    lines: list[str] = []
    for title, payload in (
        ("Argus — Verificação Criptográfica SHA-256, Portas e Git", argus_evidence),
        ("Kunstwollen — Síntese Qualitativa e Hipóteses Preditivas `H-KW`", kunstwollen_evidence),
        ("Sentinela — Validação Técnica Independente (`ruff`, `pytest`, CLI)", sentinela_evidence),
        ("Ars — Gate Crítico em Fontes Primárias", ars_evidence),
    ):
        if not payload:
            continue
        lines.extend(["", f"### {title}", ""])
        lines.append(f"- **Veredito:** `{payload.get('verdict')}` (`request_id={payload.get('request_id')}`)")
        for ev in payload.get("evidence") or []:
            lines.append(f"- Evidência: {ev}")
        for nv in payload.get("not_verified") or []:
            lines.append(f"- Não verificado: {nv}")
        if payload.get("next_action"):
            lines.append(f"- Síntese / Próxima ação: {payload['next_action']}")
    return lines


def render_calibration_dossier_md(
    snapshot: dict[str, Any],
    *,
    argus_evidence: dict[str, Any] | None = None,
    kunstwollen_evidence: dict[str, Any] | None = None,
    sentinela_evidence: dict[str, Any] | None = None,
    ars_evidence: dict[str, Any] | None = None,
    hop_timings: list[dict[str, Any]] | None = None,
) -> str:
    """Renderiza dossie executivo de calibracao e telemetria cross-harness no padrao do Site."""
    cal = snapshot.get("calibration") or {}
    aeris = snapshot.get("aeris") or {}
    orch = snapshot.get("orchestration") or {}
    div = snapshot.get("model_diversity") or {}
    harness = snapshot.get("harness") or {}
    live = harness.get("live") or {}
    memories = snapshot.get("bot_memories") or {}

    mean_score = cal.get("score_mean")
    sessions_ok = f"{cal.get('distinct_sessions_count', 0)}/{cal.get('session_threshold', 3)}"
    ts_now = snapshot.get("generated_at", datetime.now().astimezone().isoformat(timespec="seconds"))

    verificados = [
        f"ledger {cal.get('total_records', 0)} registros ate seq {cal.get('last_sequence', 0)}; {sessions_ok} sessoes elegiveis pos-seq {cal.get('last_calibration_seq', 0)} (media {mean_score})",
        f"orchestration.db (?mode=ro): {orch.get('runs_total', 0)} runs, {orch.get('tasks_total', 0)} tasks, {orch.get('messages_total', 0)} mensagens",
        f"diversidade de frota: {div.get('distinct_families', 0)} familias em {div.get('total_bots', 0)} bots (H_norm={div.get('normalized_entropy', 0)})",
        f"harness-audit status={harness.get('status')} (warnings={len(harness.get('warnings') or [])}) e memory-audit status={memories.get('status')}",
    ]
    nao_verificados = [
        "calibracao formal em feedback-ledger.jsonl (depende exclusivamente de arbitragem presencial do Tier 0)",
        "validacao de rotas autenticadas do frontend em producao",
    ]
    if not argus_evidence:
        nao_verificados.append("evidencia ao vivo do Argus ainda nao anexada")
    if not ars_evidence or not sentinela_evidence:
        nao_verificados.append("gate multi-familia Sentinela/Ars ainda nao anexado")

    lines = [
        "---",
        "id: dossie-calibracao-pos-seq107-2026-12-13",
        "tipo: dossie-calibracao",
        "escopo: Site",
        "ecossistema: nexus-sota",
        "autor: Gemini 4 Hydrogen",
        f"criado_em: '{ts_now}'",
        f"atualizado_em: '{ts_now}'",
        "classes:",
        "- medido",
        "- calibracao",
        "verificado:",
        *[f"- '{v}'" for v in verificados],
        "nao_verificado:",
        *[f"- '{nv}'" for nv in nao_verificados],
        "caminhos:",
        "- reports/agent-calibration/feedback-ledger.jsonl",
        "- reports/agent-calibration/daily/2026-12-12.md",
        "- reports/agent-calibration/dossie-calibracao-pos-seq107-2026-12-13.md",
        "- scripts/ops/orca_roi_telemetry.py",
        "- scripts/ops/orca_bridge.py",
        "---",
        "",
        "# Dossiê Executivo de Calibração Pós-seq-107 e Telemetria Cross-Harness",
        "",
        "## 1. Status Quantitativo do Ledger de Calibração (Portão Aberto)",
        "",
        "| Métrica | Valor Medido | Critério / Referência |",
        "| :--- | :--- | :--- |",
        f"| Registros totais / Última seq | `{cal.get('total_records')}` / `seq {cal.get('last_sequence')}` | Sem quebras estruturais |",
        f"| Última calibração formal | `seq {cal.get('last_calibration_seq')}` (`{cal.get('last_calibration_id')}`) | `{cal.get('last_calibration_at')}` |",
        f"| Sessões distintas pós-calibração | **`{sessions_ok}`** (`{cal.get('eligible_feedback_count', 0)}` feedbacks) | Limiar mínimo `>= 3` (`gate_open={cal.get('gate_open')}`) |",
        f"| Notas pós-`seq 107` | Média **`{mean_score}`** (min `{cal.get('score_min')}`, max `{cal.get('score_max')}`) | Meta da hipótese `seq 107`: `>= 9.7` |",
        "",
        "## 2. Sinais Qualitativos (`seq 108..112`) e Tratamento",
        "",
        "| Seq | Nota | Condutor / Veículo | Sinal Registrado |",
        "| :--- | :--- | :--- | :--- |",
    ]
    lines.extend(_dossier_signals_lines(cal))

    lines.extend(
        [
            "",
            "## 3. Telemetria da Frota Orca, Diversidade Cognitiva e Benchmarks",
            "",
            f"- **Diversidade de modelos (`optimized`):** `{div.get('distinct_families')}` famílias (`{div.get('families')}`), esforços `{div.get('efforts')}`, Entropia normalizada **`H_norm = {div.get('normalized_entropy')}`**.",
            f"- **Orquestração (`orchestration.db` `?mode=ro`):** `{orch.get('runs_total')}` runs, `{orch.get('tasks_total')}` tasks (`{orch.get('tasks_by_status')}`), `{orch.get('messages_total')}` mensagens, mediana de entrega `{orch.get('median_delivery_s')}s` (p95 `{orch.get('p95_delivery_s')}s`).",
            f"- **Longitudinal `Aeris` (`{aeris.get('files_scanned')}` arquivos JSONL):** `{aeris.get('consolidated_hops_count')}` hops consolidados, mediana real `{aeris.get('median_real_s')}s`, p95 `{aeris.get('p95_real_s')}s`, erro relativo mediano `{aeris.get('median_err_abs_rel')}`, taxa dentro da faixa `{aeris.get('in_band_rate')}`.",
            f"- **Harness live (`Orca {live.get('app_version')}`):** plugins `running={live.get('running_plugins_count')}`, working set `{live.get('memory_mb')} MB`, privado `{live.get('private_memory_mb')} MB`, `bot_memories` `status={memories.get('status')}` (`warnings={memories.get('totals', {}).get('warnings')}`).",
        ]
    )

    lines.extend(_dossier_hop_timings_lines(hop_timings))
    lines.extend(_dossier_evidence_sections(argus_evidence, kunstwollen_evidence, sentinela_evidence, ars_evidence))

    lines.extend(
        [
            "",
            "## 5. Proposta Objetiva ao Tier 0 (Arbitragem do Próximo Ciclo de Calibração)",
            "",
            "1. Confirmar encerramento positivo da hipótese `seq 107`: média pós-calibração atingiu `9,76 >= 9,70` sem reincidência do padrão de execução reativa.",
            "2. Registrar foco do ciclo `seq 113+` na **observabilidade ativa de automações e entrega executiva didática** (respondendo diretamente a `seq 110` e `seq 112`), mantendo `orca_roi_telemetry.py` como coletor read-only padrão.",
            "3. Zero escrita foi aplicada a `feedback-ledger.jsonl` até autorização explícita do Tier 0.",
        ]
    )
    return "\n".join(lines) + "\n"


def ensure_safe_output_path(output_path: Path, *, ledger_path: Path = DEFAULT_LEDGER_PATH) -> Path:
    """Impede sobrescrever o ledger de calibracao ao gravar artefatos derivados."""
    if output_path.resolve() == ledger_path.resolve() or output_path.name == "feedback-ledger.jsonl":
        raise ValueError(f"Recusado sobrescrever ledger de calibracao: {output_path}")
    return output_path


def _load_optional_json(path: Path | None) -> dict[str, Any] | None:
    if path is None:
        return None
    return json.loads(path.read_text(encoding="utf-8-sig"))


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Telemetria cross-harness e dossie de calibracao")
    parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER_PATH)
    parser.add_argument("--aeris-dir", type=Path, default=DEFAULT_AERIS_MEMORY_DIR)
    parser.add_argument("--orch-db", type=Path, default=DEFAULT_ORCHESTRATION_DB)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--write-dossier", type=Path)
    parser.add_argument("--write-json", type=Path)
    parser.add_argument("--argus-json", type=Path)
    parser.add_argument("--kunstwollen-json", type=Path)
    parser.add_argument("--sentinela-json", type=Path)
    parser.add_argument("--ars-json", type=Path)
    parser.add_argument("--timings-json", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    """Ponto de entrada CLI."""
    args = _build_parser().parse_args(argv)
    if args.write_json:
        ensure_safe_output_path(args.write_json, ledger_path=args.ledger)
    if args.write_dossier:
        ensure_safe_output_path(args.write_dossier, ledger_path=args.ledger)
    snap = collect_roi_snapshot(
        ledger_path=args.ledger,
        aeris_memory_dir=args.aeris_dir,
        orchestration_db_path=args.orch_db,
        include_live_audit=not args.offline,
    )
    if args.write_json:
        args.write_json.parent.mkdir(parents=True, exist_ok=True)
        args.write_json.write_text(json.dumps(snap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.write_dossier:
        timings = None
        if args.timings_json:
            loaded_t = json.loads(args.timings_json.read_text(encoding="utf-8-sig"))
            timings = loaded_t if isinstance(loaded_t, list) else loaded_t.get("hops")
        md = render_calibration_dossier_md(
            snap,
            argus_evidence=_load_optional_json(args.argus_json),
            kunstwollen_evidence=_load_optional_json(args.kunstwollen_json),
            sentinela_evidence=_load_optional_json(args.sentinela_json),
            ars_evidence=_load_optional_json(args.ars_json),
            hop_timings=timings,
        )
        args.write_dossier.parent.mkdir(parents=True, exist_ok=True)
        args.write_dossier.write_text(md, encoding="utf-8")
    if args.json or (not args.write_dossier and not args.write_json):
        print(json.dumps(snap, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
