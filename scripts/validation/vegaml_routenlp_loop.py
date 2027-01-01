"""Apache-2.0 closed-loop RouteNLP-style diagnostic and per-QID promotion gate for vegaml.

Zero commercial dependencies (no Learner/Escalator). Operates strictly on open
artifacts (`data/vegaml_calibration.json`, `data/vegaml_review_bands.json`, and
`data/vegaml_pseudo_*.jsonl`).
"""

from __future__ import annotations

import argparse
from collections.abc import Mapping, Sequence
import copy
import hashlib
import json
import math
from pathlib import Path
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CALIBRATION_FILE = REPO_ROOT / "data" / "vegaml_calibration.json"
DEFAULT_BANDS_FILE = REPO_ROOT / "data" / "vegaml_review_bands.json"
DEFAULT_DATA_DIR = REPO_ROOT / "data"


def _log_binom_pmf(i: int, n: int, p: float) -> float:
    return (
        math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log(1.0 - p)
    )


def _binom_upper_tail(k: int, n: int, p: float) -> float:
    """Compute P(X >= k) for X ~ Binomial(n, p) stably via log-sum-exp."""
    if p <= 0.0:
        return 0.0 if k > 0 else 1.0
    if p >= 1.0:
        return 1.0 if k <= n else 0.0
    log_terms = [_log_binom_pmf(i, n, p) for i in range(k, n + 1)]
    max_log = max(log_terms)
    return math.exp(max_log) * sum(math.exp(lt - max_log) for lt in log_terms)


def clopper_pearson_lower_bound(k: int, n: int, confidence: float = 0.95) -> float:
    """Exact one-sided Clopper-Pearson lower bound at `confidence` (pure stdlib)."""
    if n <= 0 or k <= 0:
        return 0.0
    if k > n:
        raise ValueError(f"k ({k}) cannot exceed n ({n})")
    if not (0.0 < confidence < 1.0):
        raise ValueError(f"confidence must be in (0, 1); got {confidence}")
    alpha = 1.0 - confidence
    if k == n:
        return round(alpha ** (1.0 / n), 6)
    lo, hi = 0.0, k / n
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if _binom_upper_tail(k, n, mid) > alpha:
            hi = mid
        else:
            lo = mid
    return round(lo, 6)


def min_samples_for_lb(
    target_precision: float = 0.95,
    confidence: float = 0.95,
    empirical_precision: float = 0.97,
) -> int:
    """Estimate minimum auto-routed samples needed for Clopper-Pearson LB >= target_precision."""
    if empirical_precision <= target_precision:
        return -1
    for n in range(10, 5001, 5):
        k = math.floor(empirical_precision * n)
        if clopper_pearson_lower_bound(k, n, confidence=confidence) >= target_precision:
            return n
    return 5000


def _count_pseudo_rows_by_pack(data_dir: Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    for fp in sorted(data_dir.glob("vegaml_pseudo_*.jsonl")):
        if fp.name.endswith(".pending.jsonl"):
            continue
        pack = fp.stem.removeprefix("vegaml_pseudo_")
        counts[pack] = sum(1 for ln in fp.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip())
    return counts


def rank_qids_by_promotion_roi(
    calibration_path: Path = DEFAULT_CALIBRATION_FILE,
    pseudo_glob_dir: Path = DEFAULT_DATA_DIR,
    *,
    top_k: int = 10,
    target_precision: float = 0.95,
    confidence: float = 0.95,
) -> dict[str, Any]:
    """Diagnose baseline coverage and rank non-reachable choice/score QIDs by promotion ROI."""
    cal = json.loads(calibration_path.read_text(encoding="utf-8"))
    questions = cal.get("questions") or {}
    report = cal.get("report") or {}
    band_qs = (cal.get("band") or {}).get("questions") or {}
    pseudo_counts = _count_pseudo_rows_by_pack(pseudo_glob_dir)

    baseline_reachable: list[str] = []
    candidates: list[dict[str, Any]] = []
    for qid, spec in sorted(questions.items()):
        qtype = str(spec.get("type", "unknown"))
        band_info = band_qs.get(qid) or {}
        if band_info.get("reachable"):
            baseline_reachable.append(qid)
            continue
        if qtype not in {"choice", "score"}:
            continue
        rep_entry = report.get(qid) or {}
        rep_band = rep_entry.get("band") or {}
        best = rep_band.get("best_achievable") or {}
        best_lb = float(best.get("precision_lb") or 0.0)
        best_prec = float(best.get("precision") or 0.0)
        n_auto = int(best.get("n_auto") or 0)
        n_total = int(best.get("n") or spec.get("examples") or 0)
        gap_to_target = round(max(0.0, target_precision - best_lb), 4)
        # Higher ROI score favors smaller Clopper-Pearson gap and larger auto-routed mass.
        mass_factor = min(1.0, n_auto / max(1, n_total))
        roi_score = round((1.0 - gap_to_target) * (0.5 + 0.5 * mass_factor), 4)
        needed_auto = min_samples_for_lb(
            target_precision=target_precision,
            confidence=confidence,
            empirical_precision=max(best_prec, target_precision + 0.01) if best_prec > target_precision else 0.97,
        )
        candidates.append(
            {
                "qid": qid,
                "type": qtype,
                "examples": n_total,
                "best_n_auto": n_auto,
                "best_precision": round(best_prec, 4),
                "best_precision_lb": round(best_lb, 4),
                "gap_to_target": gap_to_target,
                "ece_before": rep_entry.get("ece_before"),
                "ece_after": rep_entry.get("ece_after"),
                "est_min_auto_for_lb": needed_auto,
                "roi_score": roi_score,
            }
        )

    candidates.sort(key=lambda item: (-item["roi_score"], item["gap_to_target"], item["qid"]))
    total_qids = len(questions)
    reach_count = len(baseline_reachable)
    return {
        "calibration_version": cal.get("version"),
        "total_qids": total_qids,
        "reachable_count": reach_count,
        "reachable_pct": round((reach_count / total_qids * 100.0), 2) if total_qids else 0.0,
        "baseline_reachable_qids": baseline_reachable,
        "choice_score_pending_count": len(candidates),
        "target_precision": target_precision,
        "confidence": confidence,
        "pseudo_pack_rows": pseudo_counts,
        "top_k_candidates": candidates[: max(1, top_k)],
    }


def split_disjoint_oos(
    rows: Sequence[Mapping[str, Any]],
    *,
    train_frac: float = 0.6,
    cal_frac: float = 0.2,
    seed: str = "20270101",
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Deterministic SHA-256 split producing strictly disjoint (train, cal, test) partitions."""
    if not (0.0 < train_frac < 1.0) or not (0.0 < cal_frac < 1.0) or (train_frac + cal_frac >= 1.0):
        raise ValueError("train_frac and cal_frac must be in (0, 1) with train_frac + cal_frac < 1")
    train: list[dict[str, Any]] = []
    cal: list[dict[str, Any]] = []
    test: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for idx, row in enumerate(rows):
        row_id = str(row.get("id") or f"row_{idx}")
        if row_id in seen_ids:
            continue
        seen_ids.add(row_id)
        digest = hashlib.sha256(f"{seed}:{row_id}".encode()).digest()
        bucket = int.from_bytes(digest[:8], "big") / float(1 << 64)
        copied = dict(row)
        if bucket < train_frac:
            train.append(copied)
        elif bucket < train_frac + cal_frac:
            cal.append(copied)
        else:
            test.append(copied)
    return train, cal, test


def promote_qids_fail_closed(
    baseline_calibration: Mapping[str, Any],
    baseline_bands: Mapping[str, Any],
    candidate_metrics: Mapping[str, Mapping[str, Any]],
    *,
    target_precision: float = 0.95,
    confidence: float = 0.95,
) -> dict[str, Any]:
    """Promote only QIDs meeting strict OOS precision LB + ECE non-regression + boolean lock."""
    new_cal = copy.deepcopy(dict(baseline_calibration))
    new_bands = copy.deepcopy(dict(baseline_bands))
    base_q_types = {
        str(qid): str((spec or {}).get("type", "unknown"))
        for qid, spec in (baseline_calibration.get("questions") or {}).items()
    }
    base_band_qs = (baseline_calibration.get("band") or {}).get("questions") or {}
    protected_booleans = {
        qid for qid, info in base_band_qs.items() if info.get("reachable") and base_q_types.get(qid) == "boolean"
    }

    promoted: list[str] = []
    rolled_back: list[dict[str, str]] = []
    regression_blocked: list[str] = []

    base_qids = set(baseline_calibration.get("questions") or {})

    for qid, metrics in sorted(candidate_metrics.items()):
        plb = float(metrics.get("precision_lb") or 0.0)
        conf = float(metrics.get("confidence") or 0.0)
        raw_eb = metrics.get("ece_before")
        raw_ea = metrics.get("ece_after")
        raw_n = metrics.get("n_samples", metrics.get("n_auto", metrics.get("n")))
        try:
            n_samples = int(raw_n) if raw_n is not None else 0
        except (TypeError, ValueError):
            n_samples = 0
        threshold = metrics.get("threshold")
        reasons: list[str] = []
        if qid not in base_qids:
            reasons.append("qid_absent_from_baseline")
        if plb < target_precision:
            reasons.append(f"precision_lb({plb:.4f})<{target_precision:.2f}")
        if conf < confidence:
            reasons.append(f"confidence({conf:.2f})<{confidence:.2f}")
        if raw_eb is None or raw_ea is None:
            reasons.append("ece_metrics_missing")
        else:
            ece_before, ece_after = float(raw_eb), float(raw_ea)
            if ece_after > ece_before:
                reasons.append(f"ece_regressed({ece_after:.4f}>{ece_before:.4f})")
        if n_samples <= 0:
            reasons.append("sample_size_missing")

        if reasons:
            if qid in protected_booleans:
                regression_blocked.append(qid)
            rolled_back.append({"qid": qid, "reasons": ";".join(reasons)})
            # Keep baseline for protected QIDs; otherwise mark full_review in calibration band metadata
            # and keep vegaml_review_bands.json threshold schema strictly numeric (float).
            if qid in base_qids and qid not in protected_booleans:
                new_cal.setdefault("band", {}).setdefault("questions", {}).setdefault(qid, {})
                new_cal["band"]["questions"][qid]["reachable"] = False
                new_cal["band"]["questions"][qid]["route"] = "full_review"
            continue

        promoted.append(qid)
        new_cal.setdefault("band", {}).setdefault("questions", {}).setdefault(qid, {})
        new_cal["band"]["questions"][qid].update(
            {
                "reachable": True,
                "confidence": conf,
                "target_precision": target_precision,
                "precision_lb": round(plb, 4),
                "route": "auto",
                **({"threshold": float(threshold)} if threshold is not None else {}),
            }
        )
        if threshold is not None:
            new_bands.setdefault("questions", {})[qid] = round(float(threshold), 6)

    total_qids = len(new_cal.get("questions") or {})
    final_reachable = sum(
        1 for info in (new_cal.get("band") or {}).get("questions", {}).values() if info.get("reachable")
    )
    return {
        "gate_passed": not regression_blocked,
        "promoted_qids": promoted,
        "rolled_back_qids": rolled_back,
        "protected_boolean_regressions": regression_blocked,
        "total_qids": total_qids,
        "reachable_count": final_reachable,
        "reachable_pct": round((final_reachable / total_qids * 100.0), 2) if total_qids else 0.0,
        "calibration": new_cal,
        "bands": new_bands,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Apache-2.0 RouteNLP-style loop for vegaml.")
    parser.add_argument("--mode", choices=("diagnose", "gate"), default="diagnose")
    parser.add_argument("--calibration", type=Path, default=DEFAULT_CALIBRATION_FILE)
    parser.add_argument("--bands", type=Path, default=DEFAULT_BANDS_FILE)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--candidate-metrics", type=Path, default=None)
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    if args.mode == "diagnose":
        diag = rank_qids_by_promotion_roi(
            calibration_path=args.calibration,
            pseudo_glob_dir=args.data_dir,
            top_k=args.top_k,
        )
        if args.json:
            print(json.dumps(diag, indent=2, ensure_ascii=True))
        else:
            print(
                f"[VEGAML-ROUTENLP] version={diag['calibration_version']} | "
                f"reachable={diag['reachable_count']}/{diag['total_qids']} ({diag['reachable_pct']}%)"
            )
            for item in diag["top_k_candidates"]:
                print(
                    f"  - {item['qid']} ({item['type']}): best_lb={item['best_precision_lb']:.4f} "
                    f"gap={item['gap_to_target']:.4f} n_auto={item['best_n_auto']} roi={item['roi_score']:.4f}"
                )
        return 0

    if args.candidate_metrics is None or not args.candidate_metrics.is_file():
        print("[VEGAML-ROUTENLP] --candidate-metrics JSON required for --mode gate", file=sys.stderr)
        return 2
    base_cal = json.loads(args.calibration.read_text(encoding="utf-8"))
    base_bands = json.loads(args.bands.read_text(encoding="utf-8"))
    cand = json.loads(args.candidate_metrics.read_text(encoding="utf-8"))
    res = promote_qids_fail_closed(base_cal, base_bands, cand)
    summary = {k: v for k, v in res.items() if k not in {"calibration", "bands"}}
    print(json.dumps(summary, indent=2, ensure_ascii=True))
    return 0 if res["gate_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
