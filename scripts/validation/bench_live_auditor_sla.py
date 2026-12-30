"""Benchmark de SLA (latencia p50/p95/p99 e pico de RAM) do PMev Live Auditor.

Executa lotes sinteticos reprodutiveis de 100, 500 e 2.000 maos. Se o arquivo
local ``data/hm2/parquet/handhistories.parquet`` existir (ignorado pelo git),
executa opcionalmente uma amostra estratificada read-only de 2.000 maos
reportando exclusivamente estatisticas agregadas (Zero-PII).
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import time
import tracemalloc
from typing import Any

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from engine.pmev_hh_auditor import parse_hh_batch  # noqa: E402
from engine.pmev_live_auditor import audit_session, generate_synthetic_demo_session  # noqa: E402

_SEAT_NAME_RE = re.compile(r"^Seat \d+:\s*(.+?)\s+\(", re.MULTILINE)


def _measure_synthetic_batch(n_hands: int, runs: int) -> dict[str, Any]:
    payload = generate_synthetic_demo_session(n_hands)
    latencies_ms: list[float] = []
    peak_mb = 0.0
    last_funnel: dict[str, Any] = {}

    # Warmup fora da estatistica
    _ = audit_session(payload)

    for _ in range(runs):
        tracemalloc.start()
        t0 = time.perf_counter()
        report = audit_session(payload)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        latencies_ms.append(elapsed_ms)
        peak_mb = max(peak_mb, peak_bytes / (1024.0 * 1024.0))
        last_funnel = report["funnel"]

    arr = np.asarray(latencies_ms, dtype=np.float64)
    return {
        "n_hands": n_hands,
        "runs": runs,
        "p50_ms": round(float(np.percentile(arr, 50)), 2),
        "p95_ms": round(float(np.percentile(arr, 95)), 2),
        "p99_ms": round(float(np.percentile(arr, 99)), 2),
        "max_ms": round(float(np.max(arr)), 2),
        "peak_tracemalloc_mb": round(peak_mb, 3),
        "maos_icm_exato": last_funnel.get("maos_icm_exato", 0),
        "maos_excluidas_field_parcial": last_funnel.get("maos_excluidas_field_parcial", 0),
        "sla_60s_pass": bool(np.percentile(arr, 95) < 60_000.0),
    }


def _measure_local_hm2_sample() -> dict[str, Any]:
    parquet_path = RAIZ / "data" / "hm2" / "parquet" / "handhistories.parquet"
    if not parquet_path.is_file():
        return {"executed": False, "reason": "parquet_not_present_locally"}

    import pyarrow.parquet as pq  # noqa: PLC0415

    pf = pq.ParquetFile(parquet_path)
    ps_nlhe_total = 0
    accepted = 0
    blocked_reasons: Counter[str] = Counter()
    other_rejected = 0
    pii_leaks = 0
    parse_latencies_ms: list[float] = []
    sampled = 0

    for rg in range(pf.num_row_groups):
        tbl = pf.read_row_group(rg, columns=["handhistory"])
        hhs = tbl["handhistory"].to_pylist()
        step = max(1, len(hhs) // 20)
        for raw_hh in hhs[::step][:20]:
            hh = raw_hh or ""
            sampled += 1
            first = hh.splitlines()[0] if hh else ""
            is_ps_nlhe_mtt = (
                first.startswith("PokerStars ")
                and ("Tournament #" in first)
                and ("Hold'em No Limit" in first or "No Limit Hold'em" in first)
            )
            if is_ps_nlhe_mtt:
                ps_nlhe_total += 1
            t0 = time.perf_counter()
            try:
                batch = parse_hh_batch(hh)
                parse_latencies_ms.append((time.perf_counter() - t0) * 1000.0)
                if batch.sanitized_hands:
                    accepted += len(batch.sanitized_hands)
                    # Verifica zero-PII de forma agregada sem registrar nomes em lugar nenhum.
                    seat_names = [m.group(1).strip() for m in _SEAT_NAME_RE.finditer(hh)]
                    safe_check_names = [nm for nm in seat_names if len(nm) >= 5 and nm not in {"Hero"}]
                    serialized = json.dumps(
                        [list(h.seat_labels) for h in batch.sanitized_hands],
                        ensure_ascii=False,
                    )
                    if any(nm in serialized for nm in safe_check_names):
                        pii_leaks += 1
                for key, count in batch.out_of_scope_reasons:
                    blocked_reasons[key] += count
            except ValueError as exc:
                parse_latencies_ms.append((time.perf_counter() - t0) * 1000.0)
                msg = str(exc)
                if "Bloqueado:" in msg:
                    detail = msg.split("Bloqueado:", 1)[1].strip().rstrip(".")
                    blocked_reasons[detail] += 1
                else:
                    other_rejected += 1

    arr = np.asarray(parse_latencies_ms, dtype=np.float64)
    return {
        "executed": True,
        "sampled_rows": sampled,
        "ps_nlhe_mtt_total": ps_nlhe_total,
        "accepted": accepted,
        "blocked_reasons": dict(blocked_reasons),
        "other_rejected": other_rejected,
        "pii_leaks_detected": pii_leaks,
        "parse_p50_ms": round(float(np.percentile(arr, 50)), 3) if arr.size else 0.0,
        "parse_p95_ms": round(float(np.percentile(arr, 95)), 3) if arr.size else 0.0,
    }


def run_sla_benchmark(*, include_hm2: bool = True) -> dict[str, Any]:
    synthetic = [
        _measure_synthetic_batch(100, runs=15),
        _measure_synthetic_batch(500, runs=10),
        _measure_synthetic_batch(2000, runs=5),
    ]
    hm2_summary = _measure_local_hm2_sample() if include_hm2 else {"executed": False, "reason": "skipped_by_flag"}
    return {
        "synthetic_batches": synthetic,
        "hm2_local_sample": hm2_summary,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Benchmark de SLA do PMev Live Auditor.")
    parser.add_argument("--output", type=Path, default=None, help="Arquivo JSON opcional para salvar resultados.")
    parser.add_argument("--skip-hm2", action="store_true", help="Nao ler parquet local HM2.")
    args = parser.parse_args()

    result = run_sla_benchmark(include_hm2=not args.skip_hm2)
    text = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
