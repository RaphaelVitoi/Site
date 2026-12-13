"""Testes hermiticos do alimentador empirico estratificado por regime PMev."""

from __future__ import annotations

from datetime import datetime, timedelta
import json
from pathlib import Path

import duckdb
import pytest

from engine.pmev_empirical_feeder import (
    FeederConfig,
    classify_field_bucket,
    classify_format_bucket,
    classify_speed_bucket,
    extract_empirical_panels,
)

SAMPLE_PS_HAND_TEMPLATE = """PokerStars Hand #{hand_id}: Tournament #{tnum}, $10+$1 USD Hold'em No Limit - Level {level_roman} ({sb}/{bb}) - 2018/05/01 12:00:00 ET
Table '{tnum} 1' {table_max}-max Seat #3 is the button
Seat 1: HeroPlayer ({s1} in chips)
Seat 2: OppOne ({s2} in chips)
Seat 3: OppTwo ({s3} in chips)
Seat 4: OppThree ({s4} in chips)
OppOne: posts small blind {sb}
OppTwo: posts big blind {bb}
*** HOLE CARDS ***
Dealt to HeroPlayer [Ah Kd]
OppThree: raises {open_to} to {open_to}
HeroPlayer: raises {three_bet} to {three_bet}
OppOne: folds
OppTwo: folds
OppThree: calls {call_diff}
*** FLOP *** [As 7c 2d]
HeroPlayer: bets {cbet}
OppThree: calls {cbet}
*** TURN *** [As 7c 2d] [9h]
HeroPlayer: checks
OppThree: checks
*** RIVER *** [As 7c 2d 9h] [4s]
HeroPlayer: bets {rbet}
OppThree: folds
*** SUMMARY ***
Total pot {tot_pot} | Rake 0
"""


def _write_synthetic_hm2_parquets(pq_dir: Path) -> None:
    pq_dir.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(":memory:")
    base_ts = datetime(2018, 5, 1, 12, 0, 0)

    con.execute(
        """
        CREATE TABLE td (
            tourneydata_id INTEGER, tourneynumber VARCHAR, site_id SMALLINT,
            tourneytagscsv VARCHAR, buyinincents INTEGER, rakeincents INTEGER,
            pokergametype_id SMALLINT, speedtype_id SMALLINT, tourneysize INTEGER,
            tablesize SMALLINT, startingstacksizeinchips SMALLINT,
            firsthandtimestamp TIMESTAMP, tourneyendedforplayer BOOLEAN,
            finishposition INTEGER, winningsincents INTEGER, rebuyamountincents INTEGER,
            bountyincents INTEGER
        )
        """
    )
    con.execute(
        """
        CREATE TABLE ts (
            tourneysummary_id INTEGER, pokersite_id SMALLINT, tourneysummarytext VARCHAR,
            tourneynumber VARCHAR, speedtype_id SMALLINT
        )
        """
    )
    con.execute(
        """
        CREATE TABLE hh (
            handhistory_id INTEGER, pokersite_id SMALLINT, handhistory VARCHAR,
            handtimestamp TIMESTAMP, tourneynumber VARCHAR
        )
        """
    )

    specs = [
        ("T_VANILLA_1", 0, 1, 18, 9, 1500, 1000, 100, 0, 0, "Regular", 3, 2500, 12, 0),
        ("T_VANILLA_2", 0, 1, 18, 9, 1500, 1000, 100, 0, 0, "Regular", 10, 0, 12, 1),
        ("T_TURBO_1", 0, 2, 45, 9, 1500, 500, 50, 0, 0, "Turbo", 2, 4000, 5, 2),
        ("T_PKO_1", 0, 2, 100, 9, 3000, 1000, 100, 500, 0, "Bounty PKO", 12, 1200, 6, 3),
        ("T_SAT_1", 0, 3, 27, 9, 1500, 300, 30, 0, 0, "Satellite Target Tournament", 1, 2200, 4, 4),
        ("T_SPIN_1", 0, 3, 3, 3, 500, 100, 7, 0, 0, "Hyper Turbo Spin & Go", 1, 200, 2, 5),
        ("T_OMAHA_EXCL", 4, 2, 18, 9, 1500, 1000, 100, 0, 0, "Pot Limit Omaha", 5, 0, 6, 6),
    ]

    hid = 1
    for idx, (
        tnum,
        gtype,
        sid,
        tsize,
        tabsize,
        sstack,
        buyin,
        rake,
        bounty,
        rebuy,
        sum_txt,
        fin,
        win,
        lvl_min,
        day_off,
    ) in enumerate(specs, start=1):
        t0 = base_ts + timedelta(days=day_off)
        con.execute(
            "INSERT INTO td VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [idx, tnum, 2, "", buyin, rake, gtype, sid, tsize, tabsize, sstack, t0, True, fin, win, rebuy, bounty],
        )
        con.execute(
            "INSERT INTO ts VALUES (?, ?, ?, ?, ?)",
            [idx, 2, sum_txt, tnum, sid],
        )
        for lvl_i, (rom, sb, bb) in enumerate([("I", 10, 20), ("II", 25, 50)]):
            htxt = SAMPLE_PS_HAND_TEMPLATE.format(
                hand_id=hid,
                tnum=tnum,
                level_roman=rom,
                sb=sb,
                bb=bb,
                table_max=tabsize,
                s1=sstack,
                s2=sstack + 200,
                s3=max(200, sstack - 300),
                s4=sstack,
                open_to=bb * 2,
                three_bet=bb * 6,
                call_diff=bb * 4,
                cbet=bb * 3,
                rbet=bb * 4,
                tot_pot=bb * 14,
            )
            con.execute(
                "INSERT INTO hh VALUES (?, ?, ?, ?, ?)", [hid, 2, htxt, t0 + timedelta(minutes=lvl_i * lvl_min), tnum]
            )
            hid += 1

    con.execute(f"COPY td TO '{(pq_dir / 'tourneydata.parquet').as_posix()}' (FORMAT PARQUET)")
    con.execute(f"COPY ts TO '{(pq_dir / 'tourneysummaries.parquet').as_posix()}' (FORMAT PARQUET)")
    con.execute(f"COPY hh TO '{(pq_dir / 'handhistories.parquet').as_posix()}' (FORMAT PARQUET)")
    con.close()


@pytest.mark.unit
def test_regime_bucket_classifiers_ortogonais() -> None:
    assert classify_field_bucket(3, 3) == "spin_3p"
    assert classify_field_bucket(9, 9) == "stt_4_10p"
    assert classify_field_bucket(180, 9) == "mtt_46_180p"

    assert (
        classify_speed_bucket(
            tags_text="", summary_text="", header_text="", speedtype_id=2, starting_stack=500, median_level_minutes=2.5
        )
        == "hyper_turbo"
    )
    assert (
        classify_speed_bucket(
            tags_text="", summary_text="", header_text="", speedtype_id=2, starting_stack=1500, median_level_minutes=5.0
        )
        == "turbo"
    )
    assert (
        classify_speed_bucket(
            tags_text="",
            summary_text="",
            header_text="",
            speedtype_id=2,
            starting_stack=1500,
            median_level_minutes=12.0,
        )
        == "vanilla_regular"
    )
    assert (
        classify_speed_bucket(
            tags_text="",
            summary_text="",
            header_text="",
            speedtype_id=2,
            starting_stack=1500,
            median_level_minutes=None,
        )
        == "unknown_speed"
    )

    fmt_sat, neg_sat = classify_format_bucket(
        tags_text="",
        summary_text="Target Tournament Satellite",
        header_text="",
        bounty_cents=0,
        rebuy_cents=0,
        tourneysize=27,
        tablesize=9,
        speed_bucket="turbo",
    )
    assert fmt_sat == "satellite"
    assert neg_sat is False

    fmt_pko, neg_pko = classify_format_bucket(
        tags_text="Bounty",
        summary_text="",
        header_text="",
        bounty_cents=500,
        rebuy_cents=0,
        tourneysize=100,
        tablesize=9,
        speed_bucket="turbo",
    )
    assert fmt_pko == "pko_bounty"
    assert neg_pko is False

    fmt_spin, neg_spin = classify_format_bucket(
        tags_text="",
        summary_text="",
        header_text="",
        bounty_cents=0,
        rebuy_cents=0,
        tourneysize=3,
        tablesize=3,
        speed_bucket="hyper_turbo",
    )
    assert fmt_spin == "spin_wta"
    assert neg_spin is True


@pytest.mark.unit
def test_extract_empirical_panels_sem_pii_e_com_split_disjunto(tmp_path: Path) -> None:
    pq_dir = tmp_path / "parquet"
    _write_synthetic_hm2_parquets(pq_dir)

    bench_path = tmp_path / "bench.json"
    bench_path.write_text(
        json.dumps({"schema": "v1", "digest_amostra": "abc", "estados_total": 0, "estruturas": []}), encoding="utf-8"
    )

    panels = extract_empirical_panels(FeederConfig(parquet_dir=pq_dir, benchmark_v1_path=bench_path))
    assert panels["funnel"]["tourneydata_distinct"] == 7
    assert panels["funnel"]["excluded_non_nlhe"] == 1
    assert panels["funnel"]["eligible_nlhe_total"] == 6
    assert panels["funnel"]["hands_matched_eligible_nlhe"] == 12

    fmt_buckets = panels["buckets_summary"]["format_buckets"]
    assert fmt_buckets["vanilla_freezeout"] == 3
    assert fmt_buckets["pko_bounty"] == 1
    assert fmt_buckets["satellite"] == 1
    assert fmt_buckets["spin_wta"] == 1

    # Nenhum PII (HeroPlayer / OppOne / T_VANILLA_1) deve aparecer serializado
    serialized = json.dumps(panels, ensure_ascii=False)
    for forbidden in ("HeroPlayer", "OppOne", "T_VANILLA_1", "T_PKO_1"):
        assert forbidden not in serialized

    # Disjuncao estrita de split treino vs teste na celula vanilla_regular|vanilla_freezeout|sng_11_45p
    rows = panels["hm2_finish_panel"]["vanilla_regular|vanilla_freezeout"]
    train_ids = {r["tourney_hash"] for r in rows if r["split"] == "train"}
    test_ids = {r["tourney_hash"] for r in rows if r["split"] == "test"}
    assert train_ids
    assert test_ids
    assert train_ids.isdisjoint(test_ids)
