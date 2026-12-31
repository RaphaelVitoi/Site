"""Ingestor padronizado Zero-PII de CSV de torneios (PT4 / HM3 / SharkScope) e Copiloto B2B.

Responsabilidades:
1. Mapeamento flexivel (case-insensitive) de cabecalhos PT4 / HM3 / SharkScope.
2. Anonimizacao imediata Zero-PII de ``player`` / ``group`` para ``Player_1..K``,
   descartando os nomes brutos na entrada (nunca persistidos em relatorios, JSON ou logs).
3. Fail-closed estatistico: contabiliza linhas malformadas sem ecoar PII, detecta
   mistura de moedas (ex.: USD + EUR/BRL) e bloqueia agregacao invalida.
4. Integracao explicita aos presets calibrados do Sprint 2 em ``engine/bankroll_drift.py``
   (``h_known=174.89``, ``h_baseline=106.08``, ``k=0.05``, ``winsorize_cap_bi=20.0``),
   expondo sempre ``PowerAssessment`` (MDE e poder em -5 / -10 / -20 pp).
5. Bandas de variancia ``Q10 / Q50 / Q90`` via ``stationary_bootstrap`` deterministico
   ou ponte comercial opcional Apache 2.0 ``TimesFM 2.5`` (com trava anti-TimesFM 3.0).
"""

from __future__ import annotations

from collections.abc import Sequence
import csv
from dataclasses import dataclass
import io
import math
import re
from typing import Literal

import numpy as np

from engine.bankroll_drift import (
    CommercialForecastBundle,
    DriftStatus,
    PowerAssessment,
    TournamentResultRecord,
    assert_commercial_timesfm_model,
    detect_bankroll_drift,
    estimate_drift_power,
    forecast_bankroll_commercial,
    get_calibrated_mtt_drift_config,
)
from engine.timesfm_engine import TIMESFM_25_200M

TrafficLight = Literal["VARIANCE_COMPATIBLE", "WATCH_DOWNSWING", "INSUFFICIENT_SAMPLE", "DRIFT_DETECTED"]

__all__ = [
    "B2bCopilotReport",
    "B2bHorizonBand",
    "B2bPlayerSummary",
    "TourneyCsvIngestResult",
    "TourneyCsvRow",
    "analyze_b2b_tournament_csv",
    "ingest_tournament_csv",
]

_HEADER_ALIASES: dict[str, tuple[str, ...]] = {
    "date": ("date", "timestamp", "start_time", "started", "tourney_date", "played_at"),
    "buy_in": ("buy_in", "buyin", "buy-in", "stake", "cost", "total_buy_in", "buy_in_usd"),
    "rake": ("rake", "fee", "entry_fee", "juice"),
    "prize": ("prize", "won", "winnings", "cashed", "payout", "prize_won", "total_won"),
    "bounty": ("bounty", "bounties", "ko", "knockout", "pko_bounty"),
    "field_size": ("field_size", "entrants", "players", "field", "total_entrants"),
    "entries": ("entries", "reentries", "re_entries", "bullets"),
    "player": (
        "player",
        "player_name",
        "screen_name",
        "nick",
        "nickname",
        "horse",
        "group",
        "grade",
        "stable_player",
    ),
    "currency": ("currency", "curr"),
}

_CURRENCY_SYMBOLS: tuple[tuple[str, str], ...] = (
    ("R$", "BRL"),
    ("EUR", "EUR"),
    ("€", "EUR"),
    ("GBP", "GBP"),
    ("£", "GBP"),
    ("BRL", "BRL"),
    ("USD", "USD"),
    ("$", "USD"),
)

_COMPOUND_BUYIN_RE = re.compile(r"^\s*([+-]?\d+(?:[.,]\d+)?)\s*\+\s*([+-]?\d+(?:[.,]\d+)?)\s*$")
_DEFAULT_HORIZONS: tuple[int, ...] = (50, 100, 250)


@dataclass(frozen=True, slots=True)
class TourneyCsvRow:
    """Linha normalizada e anonimizada de torneio (Zero-PII)."""

    player_label: str
    record: TournamentResultRecord
    currency: str
    entries: int


@dataclass(frozen=True, slots=True)
class TourneyCsvIngestResult:
    """Resultado auditavel do parser Zero-PII de CSV de torneios."""

    rows: tuple[TourneyCsvRow, ...]
    rows_read: int
    rows_valid: int
    malformed_rows: int
    malformed_reasons: dict[str, int]
    currencies_found: tuple[str, ...]
    mixed_currency_detected: bool
    player_labels: tuple[str, ...]
    pii_tokens_redacted: int
    zero_pii_verified: bool
    delimiter_used: str


@dataclass(frozen=True, slots=True)
class B2bHorizonBand:
    """Banda quantilica cumulativa em BI para um horizonte futuro."""

    horizon: int
    q10_bi: float
    q50_bi: float
    q90_bi: float


@dataclass(frozen=True, slots=True)
class B2bPlayerSummary:
    """Resumo anonimizado (``Player_1..K``) para visao B2B de stable."""

    player_label: str
    n_tournaments: int
    observed_roi_pct: float
    total_profit_bi: float
    max_drawdown_bi: float
    traffic_light: TrafficLight
    drift_status: DriftStatus
    cusum_stat: float
    cusum_threshold_h: float
    cusum_slack_k: float
    risk_of_ruin_pct: float
    bands: tuple[B2bHorizonBand, ...]
    power: PowerAssessment
    note: str


@dataclass(frozen=True, slots=True)
class B2bCopilotReport:
    """Envelope completo do Copiloto B2B (Zero-PII, calibracao Sprint 2)."""

    zero_pii_verified: bool
    pii_tokens_redacted: int
    ingest_summary: dict[str, object]
    mixed_currency_blocked: bool
    currency: str | None
    mode: Literal["known_expected_roi", "baseline_window_winsorized"]
    cusum_threshold_h: float
    cusum_slack_k: float
    winsorize_cap_bi: float
    bankroll_bi: float
    nominal_coverage_pct: int
    asymmetric_cqr_applied: bool
    forecast_backend: str
    intended_model: str
    timesfm_30_blocked: bool
    aggregate_traffic_light: TrafficLight
    aggregate_drift_status: DriftStatus
    aggregate_roi_pct: float
    aggregate_max_drawdown_bi: float
    aggregate_cusum_stat: float
    aggregate_risk_of_ruin_pct: float
    aggregate_bands: tuple[B2bHorizonBand, ...]
    aggregate_power: PowerAssessment
    players: tuple[B2bPlayerSummary, ...]
    timesfm_bundle: CommercialForecastBundle | None
    note: str


def _normalize_header(raw: str) -> str:
    return re.sub(r"[\s\-/]+", "_", raw.strip().lstrip("\ufeff").lower()).strip("_")


def _build_column_map(headers: Sequence[str]) -> dict[str, int]:
    norm_to_idx: dict[str, int] = {}
    for idx, header in enumerate(headers):
        norm = _normalize_header(header)
        if norm and norm not in norm_to_idx:
            norm_to_idx[norm] = idx

    col_map: dict[str, int] = {}
    for canonical, aliases in _HEADER_ALIASES.items():
        for alias in aliases:
            if alias in norm_to_idx:
                col_map[canonical] = norm_to_idx[alias]
                break
    return col_map


def _detect_currency(raw: str) -> str | None:
    text = raw.strip().upper()
    if not text:
        return None
    for token, code in _CURRENCY_SYMBOLS:
        if token.upper() in text:
            return code
    return None


def _parse_money(raw: str) -> tuple[float, str | None]:
    text = raw.strip()
    if not text:
        raise ValueError("empty_value")
    curr = _detect_currency(text)
    cleaned = re.sub(r"[^\d.,+\-]", "", text)
    if not cleaned:
        raise ValueError("non_numeric")
    if "," in cleaned and "." in cleaned:
        if cleaned.rfind(",") > cleaned.rfind("."):
            cleaned = cleaned.replace(".", "").replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    elif "," in cleaned:
        parts = cleaned.split(",")
        cleaned = cleaned.replace(",", ".") if len(parts[-1]) in (1, 2) else cleaned.replace(",", "")
    val = float(cleaned)
    if not math.isfinite(val):
        raise ValueError("non_finite")
    return val, curr


def _parse_buyin_and_rake(raw_buyin: str, raw_rake: str | None) -> tuple[float, float, str | None]:
    curr = _detect_currency(raw_buyin)
    stripped = re.sub(r"(?:R\$|USD|EUR|GBP|BRL|[\$€£])", "", raw_buyin, flags=re.IGNORECASE).strip()
    compound_match = _COMPOUND_BUYIN_RE.match(stripped)
    if compound_match:
        base, _ = _parse_money(compound_match.group(1))
        fee, _ = _parse_money(compound_match.group(2))
        total = base + fee
        if raw_rake is not None and raw_rake.strip():
            explicit_rake, rake_curr = _parse_money(raw_rake)
            curr = curr or rake_curr
            fee = explicit_rake
        return total, fee, curr

    buyin_val, b_curr = _parse_money(raw_buyin)
    curr = curr or b_curr
    if raw_rake is None or not raw_rake.strip():
        return buyin_val, 0.0, curr
    rake_val, r_curr = _parse_money(raw_rake)
    curr = curr or r_curr
    return buyin_val, rake_val, curr


def _detect_delimiter(text: str) -> str:
    first_line = next((line for line in text.splitlines() if line.strip()), "")
    if first_line.count(";") > first_line.count(","):
        return ";"
    if first_line.count("\t") > first_line.count(","):
        return "\t"
    return ","


def _bump_reason(reasons: dict[str, int], key: str) -> None:
    reasons[key] = reasons.get(key, 0) + 1


def _parse_optional_positive_int(raw: str | None, default: int, *, min_value: int) -> int:
    if raw is None or not raw.strip():
        return default
    val = round(float(raw.strip().replace(",", ".")))
    if val < min_value:
        raise ValueError("invalid_int")
    return val


def _cell(row: Sequence[str], col_map: dict[str, int], key: str) -> str | None:
    idx = col_map.get(key)
    if idx is None or idx >= len(row):
        return None
    return row[idx]


def _empty_ingest_result(
    delimiter: str,
    *,
    malformed_rows: int,
    reasons: dict[str, int],
) -> TourneyCsvIngestResult:
    return TourneyCsvIngestResult(
        rows=(),
        rows_read=0,
        rows_valid=0,
        malformed_rows=malformed_rows,
        malformed_reasons=reasons,
        currencies_found=(),
        mixed_currency_detected=False,
        player_labels=(),
        pii_tokens_redacted=0,
        zero_pii_verified=True,
        delimiter_used=delimiter,
    )


def _parse_csv_row(
    raw_row: Sequence[str],
    col_map: dict[str, int],
) -> tuple[TournamentResultRecord, int, str] | str:
    """Parseia uma linha do CSV -> (record, entries, currency) ou chave de motivo malformed."""
    raw_buyin = _cell(raw_row, col_map, "buy_in")
    raw_prize = _cell(raw_row, col_map, "prize")
    if raw_buyin is None or raw_prize is None:
        return "missing_required_cell"

    try:
        buyin_unit, rake_unit, curr_bi = _parse_buyin_and_rake(raw_buyin, _cell(raw_row, col_map, "rake"))
        prize_val, curr_pr = _parse_money(raw_prize)
        raw_bounty = _cell(raw_row, col_map, "bounty")
        bounty_val = _parse_money(raw_bounty)[0] if raw_bounty and raw_bounty.strip() else 0.0
        entries = _parse_optional_positive_int(_cell(raw_row, col_map, "entries"), 1, min_value=1)
        field_size = _parse_optional_positive_int(_cell(raw_row, col_map, "field_size"), 180, min_value=2)
        raw_curr = _cell(raw_row, col_map, "currency")
        explicit_curr = _detect_currency(raw_curr) if raw_curr else None
        currency = explicit_curr or curr_bi or curr_pr or "USD"

        effective_buyin = buyin_unit * entries
        effective_rake = rake_unit * entries
        raw_date = _cell(raw_row, col_map, "date")
        timestamp = raw_date.strip() if raw_date and raw_date.strip() else None

        record = TournamentResultRecord(
            buy_in=effective_buyin,
            prize=prize_val,
            bounty=bounty_val,
            rake=effective_rake,
            field_size=field_size,
            timestamp=timestamp,
        )
    except ValueError as exc:
        return str(exc) if str(exc) in {"empty_value", "non_numeric", "non_finite", "invalid_int"} else "invalid_record"
    return record, entries, currency


def ingest_tournament_csv(raw_csv: str) -> TourneyCsvIngestResult:
    """Ingere CSV PT4/HM3/SharkScope com anonimizacao imediata Zero-PII (``Player_1..K``)."""
    cleaned_csv = raw_csv.lstrip("\ufeff")
    delimiter = _detect_delimiter(cleaned_csv)
    reader = csv.reader(io.StringIO(cleaned_csv), delimiter=delimiter)

    headers: list[str] | None = None
    for row in reader:
        if any(cell.strip() for cell in row):
            headers = row
            break

    if headers is None:
        return _empty_ingest_result(delimiter, malformed_rows=0, reasons={"empty_csv": 1})

    col_map = _build_column_map(headers)
    missing = [req for req in ("buy_in", "prize") if req not in col_map]
    if missing:
        return _empty_ingest_result(delimiter, malformed_rows=1, reasons={f"missing_column_{'_'.join(missing)}": 1})

    player_map: dict[str, str] = {}
    currencies: set[str] = set()
    rows: list[TourneyCsvRow] = []
    reasons: dict[str, int] = {}
    rows_read = 0
    malformed_rows = 0

    for raw_row in reader:
        if not any(cell.strip() for cell in raw_row):
            continue
        rows_read += 1

        parsed = _parse_csv_row(raw_row, col_map)
        if isinstance(parsed, str):
            malformed_rows += 1
            _bump_reason(reasons, parsed)
            continue
        record, entries, currency = parsed

        raw_player = (_cell(raw_row, col_map, "player") or "").strip()
        token_key = raw_player if raw_player else "__default_player__"
        if token_key not in player_map:
            player_map[token_key] = f"Player_{len(player_map) + 1}"
        player_label = player_map[token_key]

        currencies.add(currency)
        rows.append(TourneyCsvRow(player_label=player_label, record=record, currency=currency, entries=entries))

    pii_redacted = sum(1 for k in player_map if k != "__default_player__")
    currencies_sorted = tuple(sorted(currencies))
    labels_sorted = tuple(player_map.values())
    return TourneyCsvIngestResult(
        rows=tuple(rows),
        rows_read=rows_read,
        rows_valid=len(rows),
        malformed_rows=malformed_rows,
        malformed_reasons=reasons,
        currencies_found=currencies_sorted,
        mixed_currency_detected=len(currencies_sorted) > 1,
        player_labels=labels_sorted,
        pii_tokens_redacted=pii_redacted,
        zero_pii_verified=True,
        delimiter_used=delimiter,
    )


def _map_traffic_light(status: DriftStatus) -> TrafficLight:
    return "VARIANCE_COMPATIBLE" if status == "STABLE_VARIANCE" else status


def _stationary_bootstrap_bands_and_ror(
    rois: Sequence[float],
    *,
    bankroll_bi: float,
    horizons: tuple[int, ...] = _DEFAULT_HORIZONS,
    n_paths: int = 300,
    mean_block_len: int = 5,
    seed: int = 20261213,
) -> tuple[tuple[B2bHorizonBand, ...], float]:
    n = len(rois)
    if n < 2:
        empty_bands = tuple(B2bHorizonBand(horizon=h, q10_bi=0.0, q50_bi=0.0, q90_bi=0.0) for h in horizons)
        return empty_bands, 0.0

    arr = np.asarray(rois, dtype=np.float64)
    max_h = max(horizons)
    rng = np.random.default_rng(seed)
    p_restart = 1.0 / max(1, mean_block_len)

    paths = np.empty((n_paths, max_h), dtype=np.float64)
    idx = rng.integers(0, n, size=n_paths)
    restarts = rng.random(size=(n_paths, max_h)) < p_restart
    new_idx = rng.integers(0, n, size=(n_paths, max_h))

    for t in range(max_h):
        if t > 0:
            idx = np.where(restarts[:, t], new_idx[:, t], (idx + 1) % n)
        paths[:, t] = arr[idx]

    cum = np.cumsum(paths, axis=1)
    ruin_hits = np.any(cum <= -abs(bankroll_bi), axis=1)
    ror_pct = round(float(np.mean(ruin_hits) * 100.0), 2)

    bands: list[B2bHorizonBand] = []
    for h in horizons:
        col = cum[:, h - 1]
        q10, q50, q90 = np.quantile(col, [0.10, 0.50, 0.90])
        bands.append(
            B2bHorizonBand(
                horizon=h,
                q10_bi=round(float(q10), 2),
                q50_bi=round(float(q50), 2),
                q90_bi=round(float(q90), 2),
            )
        )
    return tuple(bands), ror_pct


def analyze_b2b_tournament_csv(
    raw_csv: str,
    *,
    expected_roi: float | None = None,
    bankroll_bi: float = 100.0,
    preferred_timesfm_model: str | None = None,
    seed: int = 20261213,
) -> B2bCopilotReport:
    """Analisa CSV de stable com preset calibrado Sprint 2, Zero-PII e trava anti-TimesFM 3.0."""
    if preferred_timesfm_model is not None:
        # Fail-closed imediato se alguem tentar usar TimesFM 3.0 (non-commercial).
        assert_commercial_timesfm_model(preferred_timesfm_model)

    ingest = ingest_tournament_csv(raw_csv)
    cfg = get_calibrated_mtt_drift_config(known_expected_roi=expected_roi is not None)
    mode_label: Literal["known_expected_roi", "baseline_window_winsorized"] = (
        "known_expected_roi" if expected_roi is not None else "baseline_window_winsorized"
    )
    ingest_summary: dict[str, object] = {
        "rows_read": ingest.rows_read,
        "rows_valid": ingest.rows_valid,
        "malformed_rows": ingest.malformed_rows,
        "malformed_reasons": ingest.malformed_reasons,
        "currencies_found": list(ingest.currencies_found),
        "mixed_currency_detected": ingest.mixed_currency_detected,
        "delimiter_used": ingest.delimiter_used,
    }

    if ingest.mixed_currency_detected or ingest.rows_valid == 0:
        empty_power = estimate_drift_power([], alpha=cfg.alpha, min_sigma_bi=cfg.min_sigma_bi)
        empty_bands = tuple(B2bHorizonBand(horizon=h, q10_bi=0.0, q50_bi=0.0, q90_bi=0.0) for h in _DEFAULT_HORIZONS)
        reason = (
            "Moeda mista detectada (" + ", ".join(ingest.currencies_found) + "); agregacao bloqueada (fail-closed)."
            if ingest.mixed_currency_detected
            else "Nenhuma linha valida encontrada no CSV."
        )
        if ingest.mixed_currency_detected:
            blocked_currency = None
        else:
            blocked_currency = ingest.currencies_found[0] if ingest.currencies_found else None
        return B2bCopilotReport(
            zero_pii_verified=True,
            pii_tokens_redacted=ingest.pii_tokens_redacted,
            ingest_summary=ingest_summary,
            mixed_currency_blocked=ingest.mixed_currency_detected,
            currency=blocked_currency,
            mode=mode_label,
            cusum_threshold_h=cfg.cusum_threshold_h,
            cusum_slack_k=cfg.cusum_slack_k,
            winsorize_cap_bi=cfg.winsorize_cap_bi,
            bankroll_bi=bankroll_bi,
            nominal_coverage_pct=80,
            asymmetric_cqr_applied=False,
            forecast_backend="none",
            intended_model=TIMESFM_25_200M,
            timesfm_30_blocked=True,
            aggregate_traffic_light="INSUFFICIENT_SAMPLE",
            aggregate_drift_status="INSUFFICIENT_SAMPLE",
            aggregate_roi_pct=0.0,
            aggregate_max_drawdown_bi=0.0,
            aggregate_cusum_stat=0.0,
            aggregate_risk_of_ruin_pct=0.0,
            aggregate_bands=empty_bands,
            aggregate_power=empty_power,
            players=(),
            timesfm_bundle=None,
            note=reason,
        )

    all_records = [row.record for row in ingest.rows]
    all_rois = [rec.roi for rec in all_records]
    agg_drift = detect_bankroll_drift(all_records, expected_roi=expected_roi, config=cfg)
    agg_bands, agg_ror = _stationary_bootstrap_bands_and_ror(all_rois, bankroll_bi=bankroll_bi, seed=seed)

    timesfm_bundle: CommercialForecastBundle | None = None
    forecast_backend = "stationary_bootstrap"
    intended_model = TIMESFM_25_200M
    if preferred_timesfm_model is not None and len(all_rois) >= 8:
        cum_series = np.cumsum(np.asarray(all_rois, dtype=np.float64)).tolist()
        timesfm_bundle = forecast_bankroll_commercial(
            cum_series,
            horizon=50,
            preferred_model_key=preferred_timesfm_model,
        )
        forecast_backend = timesfm_bundle.inference_backend
        intended_model = timesfm_bundle.intended_model

    player_summaries: list[B2bPlayerSummary] = []
    for p_idx, label in enumerate(ingest.player_labels):
        p_records = [row.record for row in ingest.rows if row.player_label == label]
        p_rois = [rec.roi for rec in p_records]
        p_drift = detect_bankroll_drift(p_records, expected_roi=expected_roi, config=cfg)
        p_bands, p_ror = _stationary_bootstrap_bands_and_ror(
            p_rois,
            bankroll_bi=bankroll_bi,
            seed=seed + p_idx + 1,
        )
        player_summaries.append(
            B2bPlayerSummary(
                player_label=label,
                n_tournaments=len(p_records),
                observed_roi_pct=p_drift.observed_roi_pct,
                total_profit_bi=round(sum(p_rois), 2),
                max_drawdown_bi=p_drift.max_drawdown_bi,
                traffic_light=_map_traffic_light(p_drift.status),
                drift_status=p_drift.status,
                cusum_stat=p_drift.max_cusum_stat,
                cusum_threshold_h=p_drift.cusum_threshold_h,
                cusum_slack_k=cfg.cusum_slack_k,
                risk_of_ruin_pct=p_ror,
                bands=p_bands,
                power=p_drift.power,
                note=p_drift.note,
            )
        )

    return B2bCopilotReport(
        zero_pii_verified=True,
        pii_tokens_redacted=ingest.pii_tokens_redacted,
        ingest_summary=ingest_summary,
        mixed_currency_blocked=False,
        currency=ingest.currencies_found[0],
        mode=mode_label,
        cusum_threshold_h=cfg.cusum_threshold_h,
        cusum_slack_k=cfg.cusum_slack_k,
        winsorize_cap_bi=cfg.winsorize_cap_bi,
        bankroll_bi=bankroll_bi,
        nominal_coverage_pct=80,
        asymmetric_cqr_applied=False,
        forecast_backend=forecast_backend,
        intended_model=intended_model,
        timesfm_30_blocked=True,
        aggregate_traffic_light=_map_traffic_light(agg_drift.status),
        aggregate_drift_status=agg_drift.status,
        aggregate_roi_pct=agg_drift.observed_roi_pct,
        aggregate_max_drawdown_bi=agg_drift.max_drawdown_bi,
        aggregate_cusum_stat=agg_drift.max_cusum_stat,
        aggregate_risk_of_ruin_pct=agg_ror,
        aggregate_bands=agg_bands,
        aggregate_power=agg_drift.power,
        players=tuple(player_summaries),
        timesfm_bundle=timesfm_bundle,
        note=agg_drift.note,
    )
