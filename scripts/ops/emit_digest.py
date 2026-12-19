#!/usr/bin/env python3
"""digest/1 generator - one digest line per cycle, built from the recon/1 ledger.

Canonical home (Wave 3 S3): Site/scripts/ops/emit_digest.py
Canonical ledger: Site/data/orca_recon_ledger.jsonl
Canonical digest: Site/data/orca_digest_ciclo.jsonl
Single writer per layer: registro Ars, inbox Virtus, painel Sentinela,
recon ledger Argus, digest this generator.

Format gated in R2: {"schema":"digest/1","digest_ref":"dig_<sha12>","cycle":...,
"header":[{"request_id","hop","veredito"}...],
"pointers":[{"item":n,"ref":"item:n"}...],"note":...}

Rules:
- exactly one current line per cycle in --out (regeneration replaces the cycle's
  previous line; other cycles are preserved);
- body carries pointers to items, never a mirror of the inbox;
- digest_ref = "dig_" + first 12 hex of sha256 over the canonical JSON
  (sorted keys, no digest_ref), so identical inputs give the identical ref;
- header takes the current recon/1 line per dedup_key (highest attempt), in ts order.

Usage:
  python -B emit_digest.py --cycle 2026-12-18 [--ledger data/orca_recon_ledger.jsonl]
      [--out data/orca_digest_ciclo.jsonl] [--pointers item:48,item:50] [--note ...]
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

NOTE = "1/ciclo; escopo=nos servidos por Argus; corpo=ponteiros a itens, nunca espelho do inbox"


def read_jsonl(path):
    records = []
    if not path.exists():
        return records
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        raw = raw.strip()
        if not raw:
            continue
        try:
            records.append(json.loads(raw))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{path}:{n}: JSON invalido: {exc}") from exc
    return records


def current_lines(records):
    """Keep the current line per dedup_key: highest attempt wins (P2/P5')."""
    cur = {}
    for rec in records:
        key = rec.get("dedup_key") or (f"{rec.get('request_id')}#{rec.get('hop')}#{rec.get('node')}")
        attempt = int(rec.get("attempt") or 1)
        if key not in cur or attempt > int(cur[key].get("attempt") or 1):
            cur[key] = rec
    return sorted(cur.values(), key=lambda r: (str(r.get("ts") or ""), str(r.get("node") or "")))


def collect_items(obj, out):
    if isinstance(obj, dict):
        for value in obj.values():
            collect_items(value, out)
    elif isinstance(obj, list):
        for value in obj:
            collect_items(value, out)
    elif isinstance(obj, str):
        for match in re.finditer(r"item:(\d+)", obj):
            out.add(int(match.group(1)))


def _parse_pointers(raw_pointers, in_cycle):
    items = set()
    for raw_token in raw_pointers.split(","):
        token = raw_token.strip()
        if not token:
            continue
        match = re.fullmatch(r"(?:item:)?(\d+)", token)
        if not match:
            print(f"erro: ponteiro invalido: {token}", file=sys.stderr)
            return None
        items.add(int(match.group(1)))
    if not items:
        for rec in in_cycle:
            collect_items(rec, items)
    return [{"item": n, "ref": f"item:{n}"} for n in sorted(items)]


def _read_kept_lines(out, cycle):
    kept = []
    if not out.exists():
        return kept
    for raw in out.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw:
            continue
        try:
            existing = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{out}: linha existente invalida") from exc
        if not str(existing.get("cycle", "")).startswith(cycle):
            kept.append(raw)
    return kept


def _build_digest(cycle, header, pointers, note):
    base = {"schema": "digest/1", "cycle": cycle, "header": header, "pointers": pointers, "note": note}
    canonical = json.dumps(base, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    digest_ref = "dig_" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:12]
    digest = {"schema": "digest/1", "digest_ref": digest_ref, **{k: v for k, v in base.items() if k != "schema"}}
    return json.dumps(digest, ensure_ascii=False, separators=(",", ":"))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Emite 1 linha digest/1 por ciclo a partir do ledger recon/1")
    parser.add_argument("--ledger", default="data/orca_recon_ledger.jsonl")
    parser.add_argument("--out", default="data/orca_digest_ciclo.jsonl")
    parser.add_argument("--cycle", required=True)
    parser.add_argument("--pointers", default="", help="csv de item:<n> ou <n>")
    parser.add_argument("--note", default=NOTE)
    args = parser.parse_args(argv)

    in_cycle = [
        rec for rec in current_lines(read_jsonl(Path(args.ledger))) if str(rec.get("cycle", "")).startswith(args.cycle)
    ]
    if not in_cycle:
        print(f"erro: nenhuma linha corrente recon/1 para o ciclo {args.cycle}", file=sys.stderr)
        return 2

    header = [
        {"request_id": rec.get("request_id"), "hop": rec.get("hop"), "veredito": rec.get("verdict")} for rec in in_cycle
    ]
    pointers = _parse_pointers(args.pointers, in_cycle)
    if pointers is None:
        return 2
    line = _build_digest(args.cycle, header, pointers, args.note)

    out = Path(args.out)
    kept = _read_kept_lines(out, args.cycle)
    kept.append(line)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(kept) + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
