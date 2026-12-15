"""Alimentador empirico estratificado por regime sobre 100% dos torneios elegiveis (HM2 + Benchmark).

Extrai paineis reprodutiveis em DuckDB C++ vetorizado (PokerStars, 888poker,
PartyPoker) sem vazar PII (nomes, tourneynumbers crus ou hand_ids reais) e separando
ortogonalmente:
  - ``game_variant``: ``nlhe`` (elegivel) vs ``non_nlhe`` (excluido no funil);
  - ``speed_bucket``: ``vanilla_regular`` | ``turbo`` | ``hyper_turbo`` | ``unknown_speed``;
  - ``format_bucket``: ``satellite`` | ``pko_bounty`` | ``don_fifty50`` | ``spin_wta``
    | ``rebuy_reentry`` | ``vanilla_freezeout``;
  - ``field_bucket``: ``hu_2p`` | ``spin_3p`` | ``stt_4_10p`` | ``sng_11_45p``
    | ``mtt_46_180p`` | ``mtt_181p`` | ``unknown_field``.

Observa integralmente a disciplina anti-vazamento:
  - Unidade de split = ``tournament_id`` inteiro em ordem temporal deterministica
    (``70%`` treino / ``30%`` teste por celula de regime);
  - Controle negativo explicito em ``spin_wta`` (winner-take-all com ``BF == 1.0``).
"""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import asdict, dataclass
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Final

import duckdb
import pyarrow as pa

RAIZ: Final[Path] = Path(__file__).resolve().parents[2]


def _resolve_default_hm2_parquet_dir() -> Path:
    primary = RAIZ / "Site" / "data" / "hm2" / "parquet"
    if primary.is_dir():
        return primary
    return Path(__file__).resolve().parents[1] / "data" / "hm2" / "parquet"


DEFAULT_HM2_PARQUET_DIR: Final[Path] = _resolve_default_hm2_parquet_dir()
DEFAULT_BENCHMARK_V1_PATH: Final[Path] = (
    Path(__file__).resolve().parents[1] / "data" / "pmev_benchmark_icm_chipev.v1.json"
)

BASELINE_AGGRESSION: Final[float] = 0.30
SPLIT_SEED: Final[int] = 20261213
TRAIN_FRACTION: Final[float] = 0.70

NON_NLHE_KEYWORDS: Final[tuple[str, ...]] = (
    "omaha",
    "plo",
    "stud",
    "razz",
    "badugi",
    "horse",
    "8-game",
    "mixed",
    "limit hold",
    "fixed limit",
    "courchevel",
    "short deck",
)
SATELLITE_KEYWORDS: Final[tuple[str, ...]] = (
    "satellite",
    "target tournament",
    "wins a seat",
    "ticket",
    "qualifier",
    "mega sat",
    "step ",
)
PKO_KEYWORDS: Final[tuple[str, ...]] = (
    "bounty",
    "knockout",
    "progressive ko",
    "pko",
    "super ko",
)
DON_KEYWORDS: Final[tuple[str, ...]] = ("fifty50", "double or nothing")
WTA_KEYWORDS: Final[tuple[str, ...]] = ("winner take all", "winner-take-all", "spin & go", "spin&go", "blast")
REBUY_KEYWORDS: Final[tuple[str, ...]] = ("rebuy", "re-buy", "re-entry", "reentry", "add-on")
HYPER_KEYWORDS: Final[tuple[str, ...]] = ("hyper", "hyper-turbo", "hyper turbo")
TURBO_KEYWORDS: Final[tuple[str, ...]] = ("turbo",)
REGULAR_KEYWORDS: Final[tuple[str, ...]] = ("regular", "normal", "slow", "deep stack", "deepstack")

STACK_BB_BUCKETS: Final[tuple[str, ...]] = (
    "lt_10bb",
    "10_15bb",
    "15_20bb",
    "20_25bb",
    "25_40bb",
    "40_100bb",
    "gt_100bb",
)

POT_RATIO_BUCKETS: Final[tuple[str, ...]] = (
    "lt_0_40",
    "0_40_0_65",
    "0_65_1_10",
    "gt_1_10",
)


@dataclass(frozen=True, slots=True)
class FeederConfig:
    """Configuracao deterministica do alimentador empirico PMev."""

    parquet_dir: Path = DEFAULT_HM2_PARQUET_DIR
    benchmark_v1_path: Path = DEFAULT_BENCHMARK_V1_PATH
    max_hands: int | None = None  # None = 100% dos torneios elegiveis
    train_fraction: float = TRAIN_FRACTION
    min_level_samples_speed: int = 2


@dataclass(frozen=True, slots=True)
class TournamentRegime:
    """Classificacao ortogonal e auditavel de um torneio."""

    tourney_hash: str
    site_id: int
    game_variant: str
    eligible_nlhe: bool
    speed_bucket: str
    format_bucket: str
    field_bucket: str
    is_negative_control: bool
    tourneysize: int
    tablesize: int
    starting_stack: int
    buyin_cents: int
    rake_cents: int
    bounty_cents: int
    rebuy_cents: int
    finish_position: int
    winnings_cents: int
    median_level_minutes: float | None
    first_hand_iso: str
    split: str = "train"

    @property
    def cell_key(self) -> str:
        return f"{self.speed_bucket}|{self.format_bucket}|{self.field_bucket}"


def _hash_tourney(tourneynumber: str) -> str:
    payload = f"{SPLIT_SEED}|{tourneynumber}".encode()
    return hashlib.sha256(payload).hexdigest()[:16]


def classify_field_bucket(tourneysize: int, tablesize: int) -> str:
    """Classifica o tamanho do field de torneio em buckets estaveis."""
    n = tourneysize if tourneysize > 0 else tablesize
    if n <= 0:
        return "unknown_field"
    if n == 2:
        return "hu_2p"
    if n == 3:
        return "spin_3p"
    if n <= 10:
        return "stt_4_10p"
    if n <= 45:
        return "sng_11_45p"
    if n <= 180:
        return "mtt_46_180p"
    return "mtt_181p"


def classify_speed_bucket(
    *,
    tags_text: str,
    summary_text: str,
    header_text: str,
    speedtype_id: int,
    starting_stack: int,
    median_level_minutes: float | None,
) -> str:
    """Classifica velocidade separando explicitamente hyper, turbo, vanilla e desconhecido."""
    combined = f"{tags_text} {summary_text} {header_text}".lower()
    if any(k in combined for k in HYPER_KEYWORDS):
        return "hyper_turbo"
    if any(k in combined for k in TURBO_KEYWORDS):
        return "turbo"
    if any(k in combined for k in REGULAR_KEYWORDS):
        return "vanilla_regular"
    if median_level_minutes is not None and math.isfinite(median_level_minutes):
        if median_level_minutes < 4.0:
            return "hyper_turbo"
        if median_level_minutes <= 7.5:
            return "turbo"
        return "vanilla_regular"
    if speedtype_id == 3 and 0 < starting_stack <= 500:
        return "hyper_turbo"
    if speedtype_id == 1:
        return "vanilla_regular"
    return "unknown_speed"


def classify_format_bucket(
    *,
    tags_text: str,
    summary_text: str,
    header_text: str,
    bounty_cents: int,
    rebuy_cents: int,
    tourneysize: int,
    tablesize: int,
    speed_bucket: str,
) -> tuple[str, bool]:
    """Classifica formato economico do torneio e sinaliza controle negativo WTA."""
    combined = f"{tags_text} {summary_text} {header_text}".lower()
    if any(k in combined for k in SATELLITE_KEYWORDS):
        return "satellite", False
    if bounty_cents > 0 or any(k in combined for k in PKO_KEYWORDS):
        return "pko_bounty", False
    if any(k in combined for k in DON_KEYWORDS):
        return "don_fifty50", False
    if any(k in combined for k in WTA_KEYWORDS) or (
        tourneysize == 3 and tablesize == 3 and speed_bucket == "hyper_turbo"
    ):
        return "spin_wta", True
    if rebuy_cents > 0 or any(k in combined for k in REBUY_KEYWORDS):
        return "rebuy_reentry", False
    return "vanilla_freezeout", False


def _draft_tournament_row(row: tuple[Any, ...], cfg: FeederConfig) -> tuple[str, dict[str, Any] | None, bool]:
    """Classifica uma linha de metadata; draft=None quando o torneio e excluido do funil NLHE."""
    (
        tnum,
        site_id,
        game_id,
        speed_id,
        tsize,
        tabsize,
        sstack,
        buyin,
        rake,
        bounty,
        rebuy,
        fin_pos,
        winnings,
        tags_txt,
        sum_txt,
        hdr_txt,
        n_lvls,
        med_min,
        first_iso,
    ) = row

    combined_low = f"{tags_txt} {sum_txt} {hdr_txt}".lower()
    is_nlhe = int(game_id) == 0 and not any(k in combined_low for k in NON_NLHE_KEYWORDS)
    if not is_nlhe:
        return tnum, None, False

    has_finish = int(fin_pos) > 0
    usable_med = float(med_min) if (med_min is not None and (n_lvls or 0) >= cfg.min_level_samples_speed) else None
    speed_b = classify_speed_bucket(
        tags_text=tags_txt,
        summary_text=sum_txt,
        header_text=hdr_txt,
        speedtype_id=int(speed_id),
        starting_stack=int(sstack),
        median_level_minutes=usable_med,
    )
    fmt_b, is_neg = classify_format_bucket(
        tags_text=tags_txt,
        summary_text=sum_txt,
        header_text=hdr_txt,
        bounty_cents=int(bounty),
        rebuy_cents=int(rebuy),
        tourneysize=int(tsize),
        tablesize=int(tabsize),
        speed_bucket=speed_b,
    )
    fld_b = classify_field_bucket(int(tsize), int(tabsize))
    draft = {
        "tourney_hash": _hash_tourney(tnum),
        "site_id": int(site_id),
        "game_variant": "nlhe",
        "eligible_nlhe": True,
        "speed_bucket": speed_b,
        "format_bucket": fmt_b,
        "field_bucket": fld_b,
        "is_negative_control": is_neg,
        "tourneysize": int(tsize),
        "tablesize": int(tabsize),
        "starting_stack": int(sstack),
        "buyin_cents": int(buyin),
        "rake_cents": int(rake),
        "bounty_cents": int(bounty),
        "rebuy_cents": int(rebuy),
        "finish_position": int(fin_pos),
        "winnings_cents": int(winnings),
        "median_level_minutes": round(usable_med, 3) if usable_med is not None else None,
        "first_hand_iso": str(first_iso),
    }
    return tnum, draft, has_finish


def _temporal_split_map(by_cell: dict[str, list[str]], train_fraction: float) -> dict[str, str]:
    """Split temporal deterministico por celula; celula unitaria vai integral para teste."""
    split_map: dict[str, str] = {}
    for tlist in by_cell.values():
        n = len(tlist)
        if n <= 1:
            for tid in tlist:
                split_map[tid] = "test"
            continue
        cut = max(1, min(n - 1, round(n * train_fraction)))
        for idx, tid in enumerate(tlist):
            split_map[tid] = "train" if idx < cut else "test"
    return split_map


def _compute_tournament_metadata(
    con: duckdb.DuckDBPyConnection, cfg: FeederConfig
) -> tuple[dict[str, TournamentRegime], dict[str, int]]:
    """Classifica 100% dos torneios presentes no HM2 usando metadata + duracao real de niveis."""
    pq_dir = cfg.parquet_dir.resolve()
    td_path = str(pq_dir / "tourneydata.parquet")
    ts_path = str(pq_dir / "tourneysummaries.parquet")
    hh_path = str(pq_dir / "handhistories.parquet")

    q_meta = """
    WITH td_agg AS (
      SELECT
        tourneynumber,
        min(site_id) AS site_id,
        min(pokergametype_id) AS pokergametype_id,
        min(speedtype_id) AS speedtype_id,
        max(tourneysize) AS tourneysize,
        max(tablesize) AS tablesize,
        max(startingstacksizeinchips) AS startingstack,
        max(buyinincents) AS buyin_cents,
        max(rakeincents) AS rake_cents,
        max(bountyincents) AS bounty_cents,
        max(rebuyamountincents) AS rebuy_cents,
        max(CASE WHEN tourneyendedforplayer THEN finishposition ELSE 0 END) AS finish_pos_ended,
        max(finishposition) AS finish_pos_any,
        max(winningsincents) AS winnings_cents,
        string_agg(DISTINCT coalesce(tourneytagscsv, ''), ' ') AS tags_csv,
        min(firsthandtimestamp) AS first_ts
      FROM read_parquet(?)
      WHERE tourneynumber IS NOT NULL AND tourneynumber != ''
      GROUP BY tourneynumber
    ),
    ts_agg AS (
      SELECT
        tourneynumber,
        string_agg(DISTINCT coalesce(tourneysummarytext, ''), ' ') AS summary_text
      FROM read_parquet(?)
      WHERE tourneynumber IS NOT NULL AND tourneynumber != ''
      GROUP BY tourneynumber
    ),
    hh_levels AS (
      SELECT
        tourneynumber,
        min(substr(handhistory, 1, 320)) AS sample_header,
        regexp_extract(
          handhistory,
          '(?:Level\\s+([IVXLC]+|\\d+)|Level:(\\d+)|(\\$[\\d,.]+/\\$[\\d,.]+\\s+Blinds))',
          0
        ) AS blind_key,
        min(handtimestamp) AS lvl_min_ts,
        max(handtimestamp) AS lvl_max_ts
      FROM read_parquet(?)
      WHERE tourneynumber IS NOT NULL AND tourneynumber != '' AND handtimestamp IS NOT NULL
      GROUP BY 1, 3
    ),
    hh_dur AS (
      SELECT
        tourneynumber,
        string_agg(DISTINCT sample_header, ' ') AS sample_header,
        count(DISTINCT CASE WHEN blind_key != '' THEN blind_key END) AS n_distinct_levels,
        median(CASE WHEN blind_key != '' AND epoch(lvl_max_ts) > epoch(lvl_min_ts)
               THEN (epoch(lvl_max_ts) - epoch(lvl_min_ts)) / 60.0 ELSE NULL END) AS median_lvl_min
      FROM hh_levels
      GROUP BY tourneynumber
    )
    SELECT
      td.tourneynumber,
      coalesce(td.site_id, 0),
      coalesce(td.pokergametype_id, 0),
      coalesce(td.speedtype_id, 0),
      coalesce(td.tourneysize, 0),
      coalesce(td.tablesize, 0),
      coalesce(td.startingstack, 0),
      coalesce(td.buyin_cents, 0),
      coalesce(td.rake_cents, 0),
      coalesce(td.bounty_cents, 0),
      coalesce(td.rebuy_cents, 0),
      CASE WHEN td.finish_pos_ended > 0 THEN td.finish_pos_ended ELSE coalesce(td.finish_pos_any, 0) END,
      coalesce(td.winnings_cents, 0),
      coalesce(td.tags_csv, ''),
      coalesce(ts.summary_text, ''),
      coalesce(hd.sample_header, ''),
      hd.n_distinct_levels,
      hd.median_lvl_min,
      strftime(coalesce(td.first_ts, TIMESTAMP '1970-01-01 00:00:00'), '%Y-%m-%dT%H:%M:%S')
    FROM td_agg td
    LEFT JOIN ts_agg ts USING (tourneynumber)
    LEFT JOIN hh_dur hd USING (tourneynumber)
    ORDER BY 19, td.tourneynumber
    """

    rows = con.execute(q_meta, [td_path, ts_path, hh_path]).fetchall()
    regimes: dict[str, TournamentRegime] = {}
    funnel = {
        "tourneydata_distinct": len(rows),
        "excluded_non_nlhe": 0,
        "eligible_nlhe_total": 0,
        "eligible_with_finish": 0,
    }

    by_cell: dict[str, list[str]] = defaultdict(list)
    drafts: dict[str, dict[str, Any]] = {}

    for row in rows:
        tnum, draft, has_finish = _draft_tournament_row(row, cfg)
        if draft is None:
            funnel["excluded_non_nlhe"] += 1
            continue

        funnel["eligible_nlhe_total"] += 1
        if has_finish:
            funnel["eligible_with_finish"] += 1

        cell = f"{draft['speed_bucket']}|{draft['format_bucket']}|{draft['field_bucket']}"
        by_cell[cell].append(tnum)
        drafts[tnum] = draft

    # Split temporal deterministico 70/30 por tournament_id dentro de cada celula (nunca mistura torneios)
    split_map = _temporal_split_map(by_cell, cfg.train_fraction)

    for tnum, info in drafts.items():
        regimes[tnum] = TournamentRegime(**info, split=split_map[tnum])

    return regimes, funnel


def _load_canonical_benchmark_panel(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {"exists": False, "path": str(path), "estados_total": 0, "estruturas": []}
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    structures: list[dict[str, Any]] = []
    for item in raw.get("estruturas", []):
        winner_all = bool(item.get("vencedor_leva_tudo"))
        structures.append(
            {
                "id": item["id"],
                "rotulo": item.get("rotulo", item["id"]),
                "field": int(item["field"]),
                "winner_take_all": winner_all,
                "is_negative_control": winner_all,
                "estados": int(item["estados"]),
                "torneios": int(item["torneios"]),
                "fracoes_premio": item.get("fracoes_premio", []),
                "prize_pool_referencia": item.get("prize_pool_referencia", 0.0),
                "metricas": item.get("metricas", {}),
                "calibracao_itm": item.get("calibracao_itm", []),
                "amostras": item.get("amostras", []),
            }
        )
    return {
        "exists": True,
        "schema": raw.get("schema"),
        "digest_amostra": raw.get("digest_amostra"),
        "estados_total": int(raw.get("estados_total", 0)),
        "estruturas": structures,
    }


def _new_panel_bucket() -> dict[str, Any]:
    return {
        "n_hands": 0,
        "n_tourneys": 0,
        "kappa_calibration": {
            "aggression_ratio": 0.0,
            "vpip_action_share": 0.0,
            "kappa": 1.0,
            "raises": 0,
            "calls": 0,
            "folds": 0,
        },
        "blind_proximity": {
            "t3_near_blind": {
                "hands": 0,
                "vpip": 0,
                "pfr": 0,
                "shoves": 0,
                "vpip_rate": None,
                "pfr_rate": None,
                "shove_rate": None,
            },
            "other_positions": {
                "hands": 0,
                "vpip": 0,
                "pfr": 0,
                "shoves": 0,
                "vpip_rate": None,
                "pfr_rate": None,
                "shove_rate": None,
            },
        },
        "stack_buckets": {
            label: {
                "hands": 0,
                "tourneys": 0,
                "vpip": 0,
                "pfr": 0,
                "shoves": 0,
                "vpip_rate": None,
                "pfr_rate": None,
                "shove_rate": None,
            }
            for label in STACK_BB_BUCKETS
        },
        "river_defense": {
            label: {
                "spr_le_1_5": {"faced": 0, "calls": 0, "raises": 0, "folds": 0, "defense_rate": None},
                "spr_gt_1_5": {"faced": 0, "calls": 0, "raises": 0, "folds": 0, "defense_rate": None},
            }
            for label in POT_RATIO_BUCKETS
        },
        "free_bets": {
            "early": {"bets": 0, "ge_50pct": 0, "ge_50pct_rate": None},
            "late_ft": {"bets": 0, "ge_50pct": 0, "ge_50pct_rate": None},
        },
        "ft_3bet": {
            "cl": {"faced_open": 0, "three_bets": 0, "three_bet_rate": None},
            "vice": {"faced_open": 0, "three_bets": 0, "three_bet_rate": None},
            "other": {"faced_open": 0, "three_bets": 0, "three_bet_rate": None},
        },
    }


def _rounded_rate(numerator: float, denominator: float) -> float | None:
    return round(numerator / denominator, 4) if denominator > 0 else None


def _recompute_kappa(kc: dict[str, Any]) -> None:
    tot_aggr = kc["raises"] + kc["calls"]
    aggr_ratio = (kc["raises"] / tot_aggr) if tot_aggr > 0 else 0.0
    vpip_share = (kc["raises"] + kc["calls"]) / max(1, kc["raises"] + kc["calls"] + kc["folds"])
    kappa = max(0.05, min(1.0, 1.0 - max(0.0, aggr_ratio - BASELINE_AGGRESSION)))
    kc["aggression_ratio"] = round(aggr_ratio, 4)
    kc["vpip_action_share"] = round(vpip_share, 4)
    kc["kappa"] = round(kappa, 4)


def _recompute_hand_rates(rows: Iterable[dict[str, Any]]) -> None:
    for row in rows:
        h = row["hands"]
        row["vpip_rate"] = _rounded_rate(row["vpip"], h)
        row["pfr_rate"] = _rounded_rate(row["pfr"], h)
        row["shove_rate"] = _rounded_rate(row["shoves"], h)


def _recompute_river_defense_rates(river_defense: dict[str, Any]) -> None:
    for spr_dict in river_defense.values():
        for cell in spr_dict.values():
            cell["defense_rate"] = _rounded_rate(cell["calls"] + cell["raises"], cell["faced"])


def _recompute_rates(bucket: dict[str, Any]) -> None:
    _recompute_kappa(bucket["kappa_calibration"])
    _recompute_hand_rates(bucket["blind_proximity"].values())
    _recompute_hand_rates(bucket["stack_buckets"].values())
    _recompute_river_defense_rates(bucket["river_defense"])

    for fb in bucket["free_bets"].values():
        fb["ge_50pct_rate"] = _rounded_rate(fb["ge_50pct"], fb["bets"])

    for ft in bucket["ft_3bet"].values():
        ft["three_bet_rate"] = _rounded_rate(ft["three_bets"], ft["faced_open"])


def _scalar_count(con: duckdb.DuckDBPyConnection, query: str, params: list[Any] | None = None) -> int:
    """Executa uma query escalar de contagem; linha ausente ou NULL conta como zero."""
    cursor = con.execute(query) if params is None else con.execute(query, params)
    row = cursor.fetchone()
    if row is None or row[0] is None:
        return 0
    return int(row[0])


def _register_regime_table(con: duckdb.DuckDBPyConnection, regimes: dict[str, TournamentRegime]) -> None:
    pa_reg = pa.table(
        {
            "tourneynumber": list(regimes.keys()),
            "tourney_hash": [r.tourney_hash for r in regimes.values()],
            "split": [r.split for r in regimes.values()],
            "speed_bucket": [r.speed_bucket for r in regimes.values()],
            "format_bucket": [r.format_bucket for r in regimes.values()],
            "tourneysize": [r.tourneysize for r in regimes.values()],
            "starting_stack": [r.starting_stack for r in regimes.values()],
        }
    )
    con.register("regime_tbl", pa_reg)


def _to_int_or_zero(value: Any) -> int:
    return int(value or 0)


def _build_split_sf_panels(rows_main: list[tuple[Any, ...]]) -> dict[str, dict[str, Any]]:
    """Monta os buckets split|speed|format a partir dos agregados principais (Query A)."""
    by_split_sf: dict[str, dict[str, Any]] = {}
    for row in rows_main:
        (
            k,
            nh,
            nt,
            r,
            c,
            f,
            t3h,
            t3v,
            t3p,
            t3s,
            oh,
            ov,
            op,
            os_,
            fbe,
            fbe50,
            fbl,
            fbl50,
            cl_f,
            cl_3b,
            vc_f,
            vc_3b,
            ot_f,
            ot_3b,
        ) = row
        b = _new_panel_bucket()
        b["n_hands"] = int(nh)
        b["n_tourneys"] = int(nt)
        b["kappa_calibration"].update(
            {"raises": _to_int_or_zero(r), "calls": _to_int_or_zero(c), "folds": _to_int_or_zero(f)}
        )
        b["blind_proximity"]["t3_near_blind"].update(
            {
                "hands": _to_int_or_zero(t3h),
                "vpip": _to_int_or_zero(t3v),
                "pfr": _to_int_or_zero(t3p),
                "shoves": _to_int_or_zero(t3s),
            }
        )
        b["blind_proximity"]["other_positions"].update(
            {
                "hands": _to_int_or_zero(oh),
                "vpip": _to_int_or_zero(ov),
                "pfr": _to_int_or_zero(op),
                "shoves": _to_int_or_zero(os_),
            }
        )
        b["free_bets"]["early"].update({"bets": _to_int_or_zero(fbe), "ge_50pct": _to_int_or_zero(fbe50)})
        b["free_bets"]["late_ft"].update({"bets": _to_int_or_zero(fbl), "ge_50pct": _to_int_or_zero(fbl50)})
        b["ft_3bet"]["cl"].update({"faced_open": _to_int_or_zero(cl_f), "three_bets": _to_int_or_zero(cl_3b)})
        b["ft_3bet"]["vice"].update({"faced_open": _to_int_or_zero(vc_f), "three_bets": _to_int_or_zero(vc_3b)})
        b["ft_3bet"]["other"].update({"faced_open": _to_int_or_zero(ot_f), "three_bets": _to_int_or_zero(ot_3b)})
        by_split_sf[k] = b
    return by_split_sf


def _apply_stack_bucket_rows(by_split_sf: dict[str, dict[str, Any]], rows_stk: list[tuple[Any, ...]]) -> None:
    """Aplica os agregados de stack bucket (Query B) aos paineis ja construidos."""
    for k, sb, nh, nt, vp, pf, sh in rows_stk:
        if k in by_split_sf:
            by_split_sf[k]["stack_buckets"][sb].update(
                {
                    "hands": int(nh),
                    "tourneys": int(nt),
                    "vpip": int(vp or 0),
                    "pfr": int(pf or 0),
                    "shoves": int(sh or 0),
                }
            )


def _apply_river_defense_rows(by_split_sf: dict[str, dict[str, Any]], rows_riv: list[tuple[Any, ...]]) -> None:
    """Aplica os agregados de defesa de river (Query C) aos paineis ja construidos."""
    for k, rb, spr_k, fc, cl, rs, fl in rows_riv:
        if k in by_split_sf:
            by_split_sf[k]["river_defense"][rb][spr_k].update(
                {"faced": int(fc), "calls": int(cl or 0), "raises": int(rs or 0), "folds": int(fl or 0)}
            )


def _add_stats(tgt: dict[str, Any], src: dict[str, Any], stats: Iterable[str]) -> None:
    for stat in stats:
        tgt[stat] += src[stat]


def _add_grouped_stats(
    tgt_group: dict[str, Any],
    src_group: dict[str, Any],
    group_keys: Iterable[str],
    stats: Iterable[str],
) -> None:
    for gk in group_keys:
        _add_stats(tgt_group[gk], src_group[gk], stats)


def _add_double_grouped_stats(
    tgt_group: dict[str, Any],
    src_group: dict[str, Any],
    outer_keys: Iterable[str],
    inner_keys: Iterable[str],
    stats: Iterable[str],
) -> None:
    for ok in outer_keys:
        _add_grouped_stats(tgt_group[ok], src_group[ok], inner_keys, stats)


def _merge_panel_into(tgt: dict[str, Any], src: dict[str, Any]) -> None:
    tgt["n_hands"] += src["n_hands"]
    tgt["n_tourneys"] += src["n_tourneys"]
    _add_stats(tgt["kappa_calibration"], src["kappa_calibration"], ("raises", "calls", "folds"))
    _add_grouped_stats(
        tgt["blind_proximity"],
        src["blind_proximity"],
        ("t3_near_blind", "other_positions"),
        ("hands", "vpip", "pfr", "shoves"),
    )
    _add_grouped_stats(
        tgt["stack_buckets"],
        src["stack_buckets"],
        STACK_BB_BUCKETS,
        ("hands", "tourneys", "vpip", "pfr", "shoves"),
    )
    _add_double_grouped_stats(
        tgt["river_defense"],
        src["river_defense"],
        POT_RATIO_BUCKETS,
        ("spr_le_1_5", "spr_gt_1_5"),
        ("faced", "calls", "raises", "folds"),
    )
    _add_grouped_stats(tgt["free_bets"], src["free_bets"], ("early", "late_ft"), ("bets", "ge_50pct"))
    _add_grouped_stats(tgt["ft_3bet"], src["ft_3bet"], ("cl", "vice", "other"), ("faced_open", "three_bets"))


def _merge_split_regime_panels(by_split_sf: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Merge train + test para produzir hm2_hand_panels_by_regime sem duplicar scans."""
    by_sf: dict[str, dict[str, Any]] = {}
    for split_sf_key, src in by_split_sf.items():
        _, sf_key = split_sf_key.split("|", 1)
        tgt = by_sf.setdefault(sf_key, _new_panel_bucket())
        _merge_panel_into(tgt, src)
    return by_sf


def _extract_hand_panels_duckdb(
    con: duckdb.DuckDBPyConnection,
    regimes: dict[str, TournamentRegime],
    cfg: FeederConfig,
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]], int, int]:
    """Executa extracao vetorizada em C++ DuckDB dos paineis B e C em uma passada."""
    if not regimes:
        return {}, {}, 0, 0

    _register_regime_table(con, regimes)

    hh_path = str(cfg.parquet_dir.resolve() / "handhistories.parquet")
    scan_total = _scalar_count(
        con,
        "SELECT count(*) FROM read_parquet(?) WHERE tourneynumber IS NOT NULL AND tourneynumber != ''",
        [hh_path],
    )
    if cfg.max_hands is not None:
        scan_total = min(scan_total, cfg.max_hands)

    max_limit = cfg.max_hands if cfg.max_hands is not None else 1_000_000_000
    params: list[Any] = [hh_path, max_limit]

    con.execute(
        """
        CREATE OR REPLACE TEMP TABLE hand_features AS
        WITH src AS (
          SELECT hh.pokersite_id, hh.tourneynumber, hh.handhistory,
                 r.tourney_hash, r.split, r.speed_bucket, r.format_bucket,
                 r.tourneysize, r.starting_stack
          FROM read_parquet(?) hh
          INNER JOIN regime_tbl r USING (tourneynumber)
          WHERE hh.tourneynumber IS NOT NULL AND hh.tourneynumber != ''
          ORDER BY hh.tourneynumber, hh.handtimestamp, hh.handhistory
          LIMIT ?
        ),
        sliced AS (
          SELECT
            pokersite_id, tourney_hash, split, speed_bucket, format_bucket, tourneysize, starting_stack,
            CASE
              WHEN contains(handhistory, '*** HOLE CARDS ***') THEN split_part(handhistory, '*** HOLE CARDS ***', 1)
              WHEN contains(handhistory, '** Dealing down cards **') THEN split_part(handhistory, '** Dealing down cards **', 1)
              ELSE handhistory
            END AS header_part,
            split_part(
              CASE
                WHEN contains(handhistory, '*** HOLE CARDS ***') THEN split_part(handhistory, '*** HOLE CARDS ***', 2)
                WHEN contains(handhistory, '** Dealing down cards **') THEN split_part(handhistory, '** Dealing down cards **', 2)
                ELSE ''
              END,
              CASE
                WHEN contains(handhistory, '*** FLOP ***') THEN '*** FLOP ***'
                WHEN contains(handhistory, '** Dealing Flop **') THEN '** Dealing Flop **'
                WHEN contains(handhistory, '*** SUMMARY ***') THEN '*** SUMMARY ***'
                ELSE '** Summary **'
              END,
              1
            ) AS pre,
            CASE
              WHEN contains(handhistory, '*** FLOP ***') THEN split_part(split_part(handhistory, '*** FLOP ***', 2), '***', 1)
              WHEN contains(handhistory, '** Dealing Flop **') THEN split_part(split_part(handhistory, '** Dealing Flop **', 2), '**', 1)
              ELSE ''
            END AS flop,
            CASE
              WHEN contains(handhistory, '*** RIVER ***') THEN split_part(split_part(handhistory, '*** RIVER ***', 2), '***', 1)
              WHEN contains(handhistory, '** Dealing River **') THEN split_part(split_part(handhistory, '** Dealing River **', 2), '**', 1)
              ELSE ''
            END AS riv,
            coalesce(
              nullif(regexp_extract(substr(handhistory, 1, 350), 'Level\\s+[IVXLC\\d]+\\s+\\(\\d+/(\\d+)\\)', 1), ''),
              nullif(replace(regexp_extract(substr(handhistory, 1, 350), '\\$[\\d,.]+/\\$([\\d,.]+)\\s+Blinds', 1), ',', ''), ''),
              nullif(regexp_extract(substr(handhistory, 1, 450), 'Blinds-Antes\\([^/]+/([0-9.,KkMm]+)', 1), '')
            ) AS bb_tok,
            regexp_extract(handhistory, 'Dealt to ([^\\[\\r\\n]+?)\\s*\\[', 1) AS hero_name,
            try_cast(regexp_extract(handhistory, 'Total pot (\\d+)', 1) AS DOUBLE) AS total_pot
          FROM src
        ),
        parsed AS (
          SELECT
            *,
            CASE
              WHEN bb_tok IS NULL OR bb_tok = '' THEN NULL
              WHEN right(lower(bb_tok), 1) = 'k' THEN try_cast(replace(left(bb_tok, length(bb_tok)-1), ',', '') AS DOUBLE) * 1000.0
              WHEN right(lower(bb_tok), 1) = 'm' THEN try_cast(replace(left(bb_tok, length(bb_tok)-1), ',', '') AS DOUBLE) * 1000000.0
              ELSE try_cast(replace(bb_tok, ',', '') AS DOUBLE)
            END AS bb_val,
            len(regexp_extract_all(header_part, 'Seat\\s+\\d+:')) AS seat_count,
            CASE
              WHEN hero_name != '' AND contains(header_part, ': ' || hero_name || ' (') THEN
                try_cast(
                  replace(
                    regexp_extract(
                      substr(header_part, instr(header_part, ': ' || hero_name || ' (') + length(hero_name) + 4, 24),
                      '^[\\s\\$]*([\\d,]+)',
                      1
                    ),
                    ',',
                    ''
                  ) AS DOUBLE
                )
              ELSE NULL
            END AS hero_stack,
            list_transform(
              regexp_extract_all(header_part, 'Seat\\s+\\d+:\\s+[^\\r\\n]+?\\(\\s*\\$?([\\d,]+)', 1),
              lambda x: try_cast(replace(x, ',', '') AS DOUBLE)
            ) AS all_stacks,
            coalesce(
              nullif(regexp_extract(header_part, '([^:\\r\\n]+?):\\s+posts big blind\\b', 1), ''),
              regexp_extract(header_part, '\\n([^\\r\\n]+?)\\s+posts big blind\\s+\\[', 1)
            ) AS bb_player,
            len(regexp_extract_all(pre, '(?m)^[^\\r\\n]+(?:: raises|\\s+raises)\\b')) AS n_raises,
            len(regexp_extract_all(pre, '(?m)^[^\\r\\n]+(?:: calls|\\s+calls)\\b')) AS n_calls,
            len(regexp_extract_all(pre, '(?m)^[^\\r\\n]+(?:: folds|\\s+folds)\\b')) AS n_folds
          FROM sliced
        ),
        enriched AS (
          SELECT
            *,
            CASE WHEN bb_val IS NOT NULL AND bb_val > 0 AND hero_stack IS NOT NULL THEN hero_stack / bb_val ELSE NULL END AS hero_bb,
            CASE WHEN len(all_stacks) >= 2 THEN list_max(all_stacks) ELSE NULL END AS max_stk,
            CASE WHEN len(all_stacks) >= 2 THEN list_reverse_sort(all_stacks)[2] ELSE NULL END AS vice_stk,
            CASE WHEN len(all_stacks) >= 1 THEN list_min(all_stacks) ELSE NULL END AS min_stk,
            CASE
              WHEN hero_name != '' AND bb_player != '' AND seat_count >= 4
                   AND contains(header_part, ': ' || hero_name || ' (')
                   AND contains(header_part, ': ' || bb_player || ' (') THEN
                CASE
                  WHEN instr(header_part, ': ' || hero_name || ' (') < instr(header_part, ': ' || bb_player || ' (') THEN
                    len(regexp_extract_all(
                      substr(header_part, instr(header_part, ': ' || hero_name || ' ('),
                             instr(header_part, ': ' || bb_player || ' (') - instr(header_part, ': ' || hero_name || ' (')),
                      'Seat\\s+\\d+:'
                    ))
                  WHEN instr(header_part, ': ' || hero_name || ' (') > instr(header_part, ': ' || bb_player || ' (') THEN
                    seat_count - len(regexp_extract_all(
                      substr(header_part, instr(header_part, ': ' || bb_player || ' ('),
                             instr(header_part, ': ' || hero_name || ' (') - instr(header_part, ': ' || bb_player || ' (')),
                      'Seat\\s+\\d+:'
                    ))
                  ELSE 0
                END
              ELSE NULL
            END AS hero_dist_bb,
            (hero_name != '' AND (contains(pre, chr(10) || hero_name || ': raises') OR contains(pre, chr(10) || hero_name || ' raises'))) AS hero_pfr,
            (hero_name != '' AND (contains(pre, chr(10) || hero_name || ': calls') OR contains(pre, chr(10) || hero_name || ' calls'))) AS hero_call,
            (hero_name != '' AND (contains(pre, chr(10) || hero_name || ': folds') OR contains(pre, chr(10) || hero_name || ' folds'))) AS hero_fold,
            (hero_name != '' AND (contains(lower(pre), lower(hero_name) || ': raises') OR contains(lower(pre), lower(hero_name) || ' raises'))
             AND contains(lower(pre), 'all-in')) AS hero_shove,
            (
              flop != '' AND regexp_matches(lower(flop), 'bets')
              AND try_cast(replace(regexp_extract(flop, 'bets\\s+\\[?\\$?([\\d,]+)', 1), ',', '') AS DOUBLE) IS NOT NULL
            ) AS has_flop_bet,
            try_cast(replace(regexp_extract(flop, 'bets\\s+\\[?\\$?([\\d,]+)', 1), ',', '') AS DOUBLE) AS flop_bet_amt,
            (
              riv != '' AND regexp_matches(lower(riv), 'bets')
              AND try_cast(replace(regexp_extract(riv, 'bets\\s+\\[?\\$?([\\d,]+)', 1), ',', '') AS DOUBLE) IS NOT NULL
            ) AS has_riv_bet,
            try_cast(replace(regexp_extract(riv, 'bets\\s+\\[?\\$?([\\d,]+)', 1), ',', '') AS DOUBLE) AS riv_bet_amt,
            lower(regexp_extract(riv, 'bets\\b[^\\n]*\\n([^\\n]+)', 1)) AS riv_next_line
          FROM parsed
          WHERE bb_val IS NOT NULL AND bb_val > 0 AND seat_count >= 2
        )
        SELECT
          split, speed_bucket, format_bucket, tourney_hash, tourneysize, starting_stack,
          bb_val, seat_count, hero_bb, hero_stack, max_stk, vice_stk, min_stk,
          hero_dist_bb, n_raises, n_calls, n_folds,
          hero_pfr, (hero_pfr OR hero_call) AS hero_vpip, (hero_pfr OR hero_call OR hero_fold) AS hero_acted, hero_shove,
          has_flop_bet, flop_bet_amt, total_pot,
          has_riv_bet, riv_bet_amt,
          CASE
            WHEN contains(riv_next_line, 'folds') THEN 'folds'
            WHEN contains(riv_next_line, 'calls') THEN 'calls'
            WHEN contains(riv_next_line, 'raises') THEN 'raises'
            ELSE ''
          END AS riv_resp
        FROM enriched
        """,
        params,
    )

    matched_hands = _scalar_count(con, "SELECT count(*) FROM hand_features")

    # Query A: agregados principais por split | speed | format
    rows_main = con.execute(
        """
        SELECT
          split || '|' || speed_bucket || '|' || format_bucket AS k,
          count(*) AS n_hands,
          count(DISTINCT tourney_hash) AS n_tourneys,
          sum(n_raises) AS raises,
          sum(n_calls) AS calls,
          sum(n_folds) AS folds,
          -- t-3 proximidade vs outras posicoes (apenas onde hero agiu)
          sum(CASE WHEN hero_acted AND hero_dist_bb IN (2, 3) THEN 1 ELSE 0 END) AS t3_h,
          sum(CASE WHEN hero_acted AND hero_dist_bb IN (2, 3) AND hero_vpip THEN 1 ELSE 0 END) AS t3_vpip,
          sum(CASE WHEN hero_acted AND hero_dist_bb IN (2, 3) AND hero_pfr THEN 1 ELSE 0 END) AS t3_pfr,
          sum(CASE WHEN hero_acted AND hero_dist_bb IN (2, 3) AND hero_shove THEN 1 ELSE 0 END) AS t3_shove,
          sum(CASE WHEN hero_acted AND (hero_dist_bb NOT IN (2, 3) OR hero_dist_bb IS NULL) THEN 1 ELSE 0 END) AS oth_h,
          sum(CASE WHEN hero_acted AND (hero_dist_bb NOT IN (2, 3) OR hero_dist_bb IS NULL) AND hero_vpip THEN 1 ELSE 0 END) AS oth_vpip,
          sum(CASE WHEN hero_acted AND (hero_dist_bb NOT IN (2, 3) OR hero_dist_bb IS NULL) AND hero_pfr THEN 1 ELSE 0 END) AS oth_pfr,
          sum(CASE WHEN hero_acted AND (hero_dist_bb NOT IN (2, 3) OR hero_dist_bb IS NULL) AND hero_shove THEN 1 ELSE 0 END) AS oth_shove,
          -- H8 apostas livres flop early vs late/FT
          sum(CASE WHEN has_flop_bet AND NOT ((seat_count <= 6 AND tourneysize >= 18) OR (starting_stack > 0 AND bb_val >= starting_stack * 0.05)) THEN 1 ELSE 0 END) AS fb_early_b,
          sum(CASE WHEN has_flop_bet AND NOT ((seat_count <= 6 AND tourneysize >= 18) OR (starting_stack > 0 AND bb_val >= starting_stack * 0.05))
               AND flop_bet_amt / greatest(coalesce(total_pot * 0.6, bb_val * 4.5), flop_bet_amt * 1.2) >= 0.50 THEN 1 ELSE 0 END) AS fb_early_ge50,
          sum(CASE WHEN has_flop_bet AND ((seat_count <= 6 AND tourneysize >= 18) OR (starting_stack > 0 AND bb_val >= starting_stack * 0.05)) THEN 1 ELSE 0 END) AS fb_late_b,
          sum(CASE WHEN has_flop_bet AND ((seat_count <= 6 AND tourneysize >= 18) OR (starting_stack > 0 AND bb_val >= starting_stack * 0.05))
               AND flop_bet_amt / greatest(coalesce(total_pot * 0.6, bb_val * 4.5), flop_bet_amt * 1.2) >= 0.50 THEN 1 ELSE 0 END) AS fb_late_ge50,
          -- H10 3-bet FT/short table (heroi enfrentando/aplicando 3bet por rank de stack)
          sum(CASE WHEN seat_count <= 9 AND n_raises >= 1 AND hero_acted AND hero_stack >= coalesce(max_stk, 1e18) THEN 1 ELSE 0 END) AS ft_cl_f,
          sum(CASE WHEN seat_count <= 9 AND n_raises >= 2 AND hero_pfr AND hero_stack >= coalesce(max_stk, 1e18) THEN 1 ELSE 0 END) AS ft_cl_3b,
          sum(CASE WHEN seat_count <= 9 AND n_raises >= 1 AND hero_acted AND hero_stack < coalesce(max_stk, 1e18) AND hero_stack >= coalesce(vice_stk, 1e18) THEN 1 ELSE 0 END) AS ft_vice_f,
          sum(CASE WHEN seat_count <= 9 AND n_raises >= 2 AND hero_pfr AND hero_stack < coalesce(max_stk, 1e18) AND hero_stack >= coalesce(vice_stk, 1e18) THEN 1 ELSE 0 END) AS ft_vice_3b,
          sum(CASE WHEN seat_count <= 9 AND n_raises >= 1 AND hero_acted AND hero_stack < coalesce(vice_stk, 0.0) THEN 1 ELSE 0 END) AS ft_oth_f,
          sum(CASE WHEN seat_count <= 9 AND n_raises >= 2 AND hero_pfr AND hero_stack < coalesce(vice_stk, 0.0) THEN 1 ELSE 0 END) AS ft_oth_3b
        FROM hand_features
        GROUP BY 1
        ORDER BY 1
        """
    ).fetchall()

    by_split_sf = _build_split_sf_panels(rows_main)

    # Query B: Stack buckets H5/H7
    rows_stk = con.execute(
        """
        SELECT
          split || '|' || speed_bucket || '|' || format_bucket AS k,
          CASE
            WHEN hero_bb < 10.0 THEN 'lt_10bb'
            WHEN hero_bb < 15.0 THEN '10_15bb'
            WHEN hero_bb < 20.0 THEN '15_20bb'
            WHEN hero_bb < 25.0 THEN '20_25bb'
            WHEN hero_bb < 40.0 THEN '25_40bb'
            WHEN hero_bb < 100.0 THEN '40_100bb'
            ELSE 'gt_100bb'
          END AS sb,
          count(*) AS hands,
          count(DISTINCT tourney_hash) AS tourneys,
          sum(CASE WHEN hero_vpip THEN 1 ELSE 0 END) AS vpip,
          sum(CASE WHEN hero_pfr THEN 1 ELSE 0 END) AS pfr,
          sum(CASE WHEN hero_shove THEN 1 ELSE 0 END) AS shoves
        FROM hand_features
        WHERE hero_bb IS NOT NULL
        GROUP BY 1, 2
        ORDER BY 1, 2
        """
    ).fetchall()
    _apply_stack_bucket_rows(by_split_sf, rows_stk)

    # Query C: River defense H4/H6
    rows_riv = con.execute(
        """
        WITH r_calc AS (
          SELECT
            split || '|' || speed_bucket || '|' || format_bucket AS k,
            riv_bet_amt,
            greatest(coalesce(total_pot - riv_bet_amt, bb_val * 4.0), riv_bet_amt * 1.25) AS eff_pot,
            coalesce(min_stk, riv_bet_amt) AS resp_stk,
            riv_resp
          FROM hand_features
          WHERE has_riv_bet AND riv_resp != '' AND riv_bet_amt > 0
        )
        SELECT
          k,
          CASE
            WHEN (riv_bet_amt / eff_pot) < 0.40 THEN 'lt_0_40'
            WHEN (riv_bet_amt / eff_pot) < 0.65 THEN '0_40_0_65'
            WHEN (riv_bet_amt / eff_pot) < 1.10 THEN '0_65_1_10'
            ELSE 'gt_1_10'
          END AS rb,
          CASE WHEN (resp_stk / eff_pot) <= 1.5 THEN 'spr_le_1_5' ELSE 'spr_gt_1_5' END AS spr_key,
          count(*) AS faced,
          sum(CASE WHEN riv_resp = 'calls' THEN 1 ELSE 0 END) AS calls,
          sum(CASE WHEN riv_resp = 'raises' THEN 1 ELSE 0 END) AS raises,
          sum(CASE WHEN riv_resp = 'folds' THEN 1 ELSE 0 END) AS folds
        FROM r_calc
        GROUP BY 1, 2, 3
        ORDER BY 1, 2, 3
        """
    ).fetchall()
    _apply_river_defense_rows(by_split_sf, rows_riv)

    # Merge train + test para produzir hm2_hand_panels_by_regime sem duplicar scans
    by_sf = _merge_split_regime_panels(by_split_sf)

    for bucket in by_split_sf.values():
        _recompute_rates(bucket)
    for bucket in by_sf.values():
        _recompute_rates(bucket)

    return dict(sorted(by_sf.items())), dict(sorted(by_split_sf.items())), scan_total, matched_hands


def extract_empirical_panels(config: FeederConfig | None = None) -> dict[str, Any]:
    """Executa extracao completa e estratificada por regime sobre 100% dos torneios elegiveis."""
    cfg = config if config is not None else FeederConfig()
    con = duckdb.connect(":memory:")
    try:
        regimes, funnel = _compute_tournament_metadata(con, cfg)

        # Agregacao do Painel A (resultados de torneio estratificados por celula + split)
        regime_counts: dict[str, dict[str, int]] = defaultdict(
            lambda: {"train_tourneys": 0, "test_tourneys": 0, "total_tourneys": 0}
        )
        speed_dist: Counter[str] = Counter()
        format_dist: Counter[str] = Counter()
        field_dist: Counter[str] = Counter()
        finish_cells: dict[str, list[dict[str, Any]]] = defaultdict(list)

        for reg in regimes.values():
            speed_dist[reg.speed_bucket] += 1
            format_dist[reg.format_bucket] += 1
            field_dist[reg.field_bucket] += 1
            regime_counts[reg.cell_key]["total_tourneys"] += 1
            regime_counts[reg.cell_key][f"{reg.split}_tourneys"] += 1
            if reg.finish_position > 0 and reg.tourneysize >= 2:
                finish_cells[f"{reg.speed_bucket}|{reg.format_bucket}"].append(
                    {
                        "tourney_hash": reg.tourney_hash,
                        "split": reg.split,
                        "field_size": reg.tourneysize,
                        "finish_position": reg.finish_position,
                        "winnings_cents": reg.winnings_cents,
                        "buyin_cents": reg.buyin_cents,
                        "rake_cents": reg.rake_cents,
                        "bounty_cents": reg.bounty_cents,
                        "is_negative_control": reg.is_negative_control,
                        "median_level_minutes": reg.median_level_minutes,
                    }
                )

        sf_finalized, split_sf_finalized, hands_scanned, hands_matched_eligible = _extract_hand_panels_duckdb(
            con, regimes, cfg
        )
    finally:
        con.close()

    canonical_panel = _load_canonical_benchmark_panel(cfg.benchmark_v1_path)

    buckets_summary: dict[str, Any] = {
        "speed_buckets": dict(sorted(speed_dist.items())),
        "format_buckets": dict(sorted(format_dist.items())),
        "field_buckets": dict(sorted(field_dist.items())),
        "cells": dict(sorted(regime_counts.items())),
    }

    digest_payload = json.dumps(
        {
            "funnel": funnel,
            "hands_scanned": hands_scanned,
            "hands_matched_eligible": hands_matched_eligible,
            "buckets": buckets_summary,
            "canonical_digest": canonical_panel.get("digest_amostra"),
        },
        sort_keys=True,
        ensure_ascii=False,
    )
    digest_sha = hashlib.sha256(digest_payload.encode()).hexdigest()

    funnel["hands_scanned"] = hands_scanned
    funnel["hands_matched_eligible_nlhe"] = hands_matched_eligible

    return {
        "schema": "pmev-empirical-panels/v1",
        "privacy": "zero-pii: apenas tourney_hash sha256[:16] e agregados por bucket",
        "digest_amostra": digest_sha,
        "split_policy": {"unit": "tournament_id", "method": "temporal_ordered_70_30_per_cell", "seed": SPLIT_SEED},
        "funnel": funnel,
        "buckets_summary": buckets_summary,
        "canonical_benchmark_panel": canonical_panel,
        "hm2_finish_panel": dict(sorted(finish_cells.items())),
        "hm2_hand_panels_by_regime": sf_finalized,
        "hm2_hand_panels_by_split_regime": split_sf_finalized,
    }


def summarize_regimes_for_api(regimes: Iterable[TournamentRegime]) -> list[dict[str, Any]]:
    """Converte classificacoes para dicionarios leves sem PII."""
    return [asdict(r) for r in regimes]
