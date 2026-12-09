"""Calibração empírica do fator kappa (credibilidade do vilão) sobre o HM2.

Uso:
    .venv/Scripts/python.exe scripts/validation/calibrar_kappa_hm2.py [--max-rows N] [--out PATH]

Motivo de existir: o dataset histórico HM2 (`data/hm2/parquet/`, ~2M mãos
PokerStars 2010-2019) declarava três finalidades no seu README — mineração de
tendências, calibração do kappa do WASM e benchmarks — mas nenhum código o
consumia em runtime. Este script é a ponte: lê as mãos de torneio, mede
comportamento populacional pré-flop real e deriva o kappa que a UI oferece
como calibração (`frontend/src/lib/kappaCalibration.ts` → toggles em
PmLensPanel/PerspectivePanel → `apply_kappa_mutation` no Rust).

Medições (sem fabricação — contagens sobre as mãos lidas):
- VPIP populacional pré-flop (voluntários / jogadores sentados);
- agressão pré-flop = raises / (raises + calls voluntários);
- fold-to-raise por bucket de stack efetivo (em BBs): jogador que desiste
  depois de um raise alheio sem ter investido voluntariamente.

Derivação declarada (modelo, não medição): kappa = clamp(1 - excesso, .05, 1)
onde excesso = max(0, agressão - BASELINE_AGGRESSION). A baseline 0.30 é
premissa de modelagem registrada no JSON de saída — trocá-la muda o kappa,
não as contagens. Semântica: população mais agressiva que a baseline blefa
além do GTO puro, logo a máscara do vilão merece injeção de combos marginais
(kappa < 1 no Rust), proporcional ao excesso medido.

Amostragem: primeiras `--max-rows` linhas do parquet em ordem de arquivo
(determinística, reproduzível), apenas mãos com `tourneynumber` não-nulo.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import UTC, datetime
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PARQUET = ROOT / "data" / "hm2" / "parquet" / "handhistories.parquet"
DEFAULT_OUT = ROOT / "data" / "kappa_calibration.json"
BASELINE_AGGRESSION = 0.30

RE_BLIND = re.compile(r"Level \S+ \((\d+)/(\d+)\)")
RE_SEAT = re.compile(r"^Seat \d+: (.+) \((\d+) in chips\)")
RE_ACTION = re.compile(r"^([^:]+): (folds|checks|calls|raises|bets)\b")


def bucket_of(stack_bb: float) -> str:
    if stack_bb < 15:
        return "curto_<15bb"
    if stack_bb <= 35:
        return "medio_15_35bb"
    return "longo_>35bb"


def analisar_mao(texto: str) -> dict | None:
    """Métricas pré-flop de uma mão, ou None se não for torneio parseável."""
    head = texto.splitlines()[:3]
    blind_match = RE_BLIND.search("\n".join(texto.splitlines()[:1]))
    bb = int(blind_match.group(2)) if blind_match else 0
    seats: dict[str, int] = {}
    for line in texto.splitlines():
        m = RE_SEAT.match(line)
        if m:
            seats[m.group(1)] = int(m.group(2))
        elif line.startswith("*** HOLE CARDS ***"):
            break
    if not seats:
        return None

    start = texto.find("*** HOLE CARDS ***")
    if start < 0:
        return None
    end_candidates = [i for i in (texto.find("*** FLOP ***", start), texto.find("*** SUMMARY ***", start)) if i > 0]
    end = min(end_candidates) if end_candidates else len(texto)
    preflop = texto[start:end]

    voluntary: set[str] = set()
    raises = 0
    calls = 0
    fold_spots: list[str] = []
    for line in preflop.splitlines():
        m = RE_ACTION.match(line)
        if not m:
            continue
        actor, action = m.group(1), m.group(2)
        if action in ("calls", "raises", "bets"):
            voluntary.add(actor)
            if action == "calls":
                calls += 1
            else:
                raises += 1
        elif action == "folds" and raises > 0 and actor not in voluntary:
            stack = seats.get(actor)
            fold_spots.append(bucket_of(stack / bb) if stack is not None and bb > 0 else "desconhecido")
    _ = head
    return {
        "seated": len(seats),
        "voluntary": len(voluntary),
        "raises": raises,
        "calls": calls,
        "fold_spots": fold_spots,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-rows", type=int, default=120_000)
    parser.add_argument("--parquet", type=Path, default=DEFAULT_PARQUET)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    if not args.parquet.exists():
        print(f"parquet não encontrado: {args.parquet}", file=sys.stderr)
        return 2

    import pyarrow.parquet as pq

    pf = pq.ParquetFile(args.parquet)
    scanned = 0
    hands = 0
    seated_total = voluntary_total = raises_total = calls_total = 0
    fold_by_bucket: Counter[str] = Counter()
    fold_spot_by_bucket: Counter[str] = Counter()

    for batch in pf.iter_batches(batch_size=5000, columns=["handhistory", "tourneynumber"]):
        texts = batch.column("handhistory").to_pylist()
        tourneys = batch.column("tourneynumber").to_pylist()
        for text, tourney in zip(texts, tourneys, strict=True):
            if scanned >= args.max_rows:
                break
            scanned += 1
            if not tourney or not text:
                continue
            metrics = analisar_mao(text)
            if metrics is None:
                continue
            hands += 1
            seated_total += metrics["seated"]
            voluntary_total += metrics["voluntary"]
            raises_total += metrics["raises"]
            calls_total += metrics["calls"]
            for bucket in metrics["fold_spots"]:
                fold_spot_by_bucket[bucket] += 1
                fold_by_bucket[bucket] += 1
        if scanned >= args.max_rows:
            break

    aggression = raises_total / (raises_total + calls_total) if (raises_total + calls_total) else 0.0
    excess = max(0.0, aggression - BASELINE_AGGRESSION)
    kappa = round(max(0.05, min(1.0, 1.0 - excess)), 4)

    buckets = {}
    for bucket, spots in sorted(fold_spot_by_bucket.items()):
        buckets[bucket] = {"fold_spots": spots, "folds": fold_by_bucket[bucket]}

    payload = {
        "generated_at": datetime.now(UTC).isoformat(),
        "source": {
            "parquet": str(args.parquet.relative_to(ROOT)) if args.parquet.is_relative_to(ROOT) else str(args.parquet),
            "rows_scanned": scanned,
            "tournament_hands_analyzed": hands,
            "sampling": "primeiras linhas em ordem de arquivo, apenas torneios",
        },
        "metrics": {
            "vpip_populacional": round(voluntary_total / seated_total, 4) if seated_total else 0.0,
            "aggression_preflop": round(aggression, 4),
            "raises": raises_total,
            "calls_voluntarios": calls_total,
            "player_hands": seated_total,
            "fold_to_raise_por_bucket": buckets,
        },
        "derivation": {
            "formula": "kappa = clamp(1 - max(0, aggression - baseline), 0.05, 1.0)",
            "baseline_aggression": BASELINE_AGGRESSION,
            "baseline_is_assumption": True,
            "kappa": kappa,
            "semantics": "kappa<1 injeta combos marginais de blefe na máscara do vilão (apply_kappa_mutation); excesso de agressão populacional sobre a baseline vira injeção proporcional.",
            "assumptions": [
                "baseline_aggression=0.30 é premissa de modelagem declarada, não medição",
                "amostra = primeiras linhas do parquet (ordem de arquivo)",
                "apenas pré-flop; pós-flop não entra na derivação",
            ],
        },
    }
    args.out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"mãos analisadas: {hands} | agressão: {aggression:.4f} | kappa: {kappa}")
    print(f"escrito: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
