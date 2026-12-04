"""Calibracao vegaml (Apache-2.0) sobre labels proprios do ecossistema.

Roda ``vegaml.calibrate.calibrate`` (temperatura por pergunta + conjunto
conformal + banda de revisao) sobre um JSONL rotulado no mesmo formato do
canario (``data/laya_teacher_canary.jsonl``):

    {"id": str, "state": str, "questions": {...}, "expected": {qid: valor}}

``expected`` segue o tipo da pergunta: ``choice`` -> chave da opcao;
``noul`` -> true/false; ``score`` -> indice numerico do nivel.

Saidas:
  - ``data/vegaml_calibration.json`` — Calibration completa (checksum
    proprio); ``llm/vegaml_bridge.py`` aplica via ``cal.apply`` em cada
    ``vegaml_decide`` quando presente e compativel com o reader carregado.
  - ``data/vegaml_review_bands.json`` — quando uma banda foi ajustada
    (``--target-precision``/``--review-rate``), os thresholds sao
    espelhados aqui para o gate ``band_review_qids`` do lado Laya, e a
    ``reference_mix`` alimenta o ``vegaml.monitor.Monitor`` (drift PSI).

Uso:
    uv run python scripts/vegaml_calibrate.py --data data/laya_teacher_canary.jsonl \
        --target-precision 0.95
    uv run python scripts/vegaml_calibrate.py --emit-seed  # template de dados

Recomendacao upstream: ~500 exemplos por tipo de pergunta; minimo tecnico
``--min-examples`` (default 10) por questao -- abaixo disso a pergunta fica
de fora da calibracao e o report diz por que.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA = REPO_ROOT / "data" / "laya_teacher_canary.jsonl"
DEFAULT_OUT = REPO_ROOT / "data" / "vegaml_calibration.json"
DEFAULT_BANDS = REPO_ROOT / "data" / "vegaml_review_bands.json"


def _write_bands(cal: Any, path: Path) -> None:
    """Espelha a banda ajustada em ``vegaml_review_bands.json`` (gate Laya-side)."""
    band = getattr(cal, "band", None)
    if band is None:
        return
    payload: dict[str, Any] = {
        "_doc": "Bandas de revisao vegaml/laya por pergunta.",
        "default": band.default,
        "questions": {},
        "reference_mix": cal.reference or {},
    }
    for qid, entry in (band.questions or {}).items():
        threshold = entry.get("threshold") if isinstance(entry, dict) else entry
        if isinstance(threshold, (int, float)):
            payload["questions"][qid] = float(threshold)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _collect_data_files(args: argparse.Namespace) -> list[Path]:
    """Arquivos ``--data`` (um ou mais) + pseudo/gold do ecossistema quando ``--include-gold``."""
    data_arg = args.data if isinstance(args.data, list) else [args.data]
    files = [Path(p) for p in data_arg]
    if getattr(args, "include_gold", False):
        data_dir = REPO_ROOT / "data"
        for pattern in ("vegaml_pseudo_*.jsonl", "vegaml_gold_*.jsonl"):
            files.extend(p for p in sorted(data_dir.glob(pattern)) if not p.name.endswith(".pending.jsonl"))
    unique: dict[str, Path] = {str(p.resolve()): p for p in files}
    return list(unique.values())


def run(args: argparse.Namespace) -> int:
    rows: list[dict[str, Any]] = []
    for data_file in _collect_data_files(args):
        rows.extend(json.loads(line) for line in data_file.read_text(encoding="utf-8").splitlines() if line.strip())
    if not rows:
        print("[ERRO] JSONL vazio.", file=sys.stderr)
        return 1
    sys.path.insert(0, str(REPO_ROOT))
    from llm.vegaml_bridge import get_vega, vegaml_examples_from_rows  # noqa: PLC0415 - import tardio: torch e pesado

    examples, vquestions = vegaml_examples_from_rows(rows)
    print(f"{len(rows)} linhas -> {len(examples)} exemplos rotulados, {len(vquestions)} questions")
    if not examples or not vquestions:
        print("[ERRO] nenhum exemplo utilizavel (verifique 'state' e 'expected').", file=sys.stderr)
        return 1

    vega = get_vega()
    if vega is None:
        print("[ERRO] reader vegaml indisponivel (download HF ou CHICO_VEGAML_*).", file=sys.stderr)
        return 1

    import importlib  # noqa: PLC0415

    vcal = importlib.import_module("vegaml.calibrate")  # shadowed por vegaml.calibrate() top-level

    cal = vcal.calibrate(
        vega,
        examples,
        vquestions,
        alpha=args.alpha,
        min_examples=args.min_examples,
        target_precision=args.target_precision,
        review_rate=args.review_rate,
        max_review_rate=args.max_review_rate,
    )
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cal.save(out_path)
    print(f"calibracao gravada em {out_path} (versao {cal.version()})")

    if cal.band is not None:
        bands_path = Path(args.bands_out)
        _write_bands(cal, bands_path)
        print(f"banda espelhada em {bands_path}: default={cal.band.default} questions={list(cal.band.questions or {})}")

    for qid, rep in sorted((cal.report or {}).items()):
        if rep.get("calibrated"):
            print(
                f"  {qid}: T={rep.get('temperature'):.3f} qhat={rep.get('qhat')} "
                f"ECE {rep.get('ece_before')} -> {rep.get('ece_after')} ({rep.get('examples')} ex)"
            )
        else:
            print(f"  {qid}: fora da calibracao -- {rep.get('reason')}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--data",
        nargs="+",
        default=[str(DEFAULT_DATA)],
        help="um ou mais JSONL rotulados (formato do canario)",
    )
    parser.add_argument(
        "--include-gold",
        action="store_true",
        help="funde data/vegaml_pseudo_*.jsonl e data/vegaml_gold_*.jsonl (exclui .pending)",
    )
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="destino da Calibration JSON")
    parser.add_argument("--bands-out", default=str(DEFAULT_BANDS), help="espelho das bandas p/ gate Laya")
    parser.add_argument("--alpha", type=float, default=0.1, help="miscoverage do conjunto conformal")
    parser.add_argument("--min-examples", type=int, default=10, help="minimo de exemplos rotulados por questao")
    parser.add_argument(
        "--target-precision",
        type=float,
        default=None,
        help="precisao alvo da banda de revisao (ex.: 0.95); mutuamente exclusivo com --review-rate",
    )
    parser.add_argument(
        "--review-rate",
        type=float,
        default=None,
        help="fracao fixa de trafego enviada a revisao; mutuamente exclusivo com --target-precision",
    )
    parser.add_argument("--max-review-rate", type=float, default=1.0)
    args = parser.parse_args()
    if args.target_precision is not None and args.review_rate is not None:
        parser.error("--target-precision e --review-rate sao mutuamente exclusivos")
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
