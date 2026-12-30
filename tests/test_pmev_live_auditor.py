"""Testes deterministicos do PMev Live Auditor MVP (Onda 2 — 3A).

Cobre:
- Fixtures sinteticas realistas para PokerStars, GGPoker, HRC (nativo, estruturado
  e textual), PKO e mesa parcial de MTT (sem PII real).
- Invariante Zero-PII: nenhum nome ficticio de entrada ("PlayerAlpha123",
  "SuperSecretReg99", "VillainBrazil777") sobrevive em JSON, texto sanitizado ou logs.
- Guarda estrita EXACT_ICM_STATE vs PARTIAL_FIELD_ESTIMATE.
- Integracao com FGS depth=1 para spots 3-4 jogadores.
- Reprodutibilidade via hash SHA-256 deterministico.
- SLA de latencia: 200 maos sinteticas em < 10.0s.
- Handler HTTP E2E ``handle_pmev_live_audit`` (200 sucesso, 400 erro sem ecoar PII).
"""

from __future__ import annotations

import json
import logging
from pathlib import Path
import subprocess
import tempfile
import time

from aiohttp.test_utils import make_mocked_request
import pytest

from api.v1.handlers_pmev_frontier import handle_pmev_live_audit
from engine.pmev_hh_auditor import (
    MAX_PAYLOAD_BYTES,
    IcmRegimeSeal,
    SourceFormat,
    parse_hh_batch,
    sanitize_hh_text,
)
from engine.pmev_live_auditor import audit_session, generate_synthetic_demo_session

CANARY_NAMES = ("PlayerAlpha123", "SuperSecretReg99", "VillainBrazil777")

PS_STT_EXACT = """PokerStars Hand #100200300: Tournament #900111, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 12:00:00 ET
Table '900111 1' 9-max Seat #1 is the button
Seat 1: PlayerAlpha123 (5500 in chips)
Seat 2: SuperSecretReg99 (4200 in chips)
Seat 3: VillainBrazil777 (3800 in chips)
PlayerAlpha123: posts the ante 25
SuperSecretReg99: posts the ante 25
VillainBrazil777: posts the ante 25
SuperSecretReg99: posts small blind 100
VillainBrazil777: posts big blind 200
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [7c 2d]
PlayerAlpha123: raises 400 to 600
SuperSecretReg99: calls 500
VillainBrazil777: calls 400
*** SUMMARY ***
Total pot 1875 | Rake 0
"""

PS_MTT_PARTIAL = """PokerStars Hand #100200400: Tournament #900222, $20+$2 USD Hold'em No Limit - Level X (300/600) - 2026/12/30 12:10:00 ET
Table '900222 14' 9-max Seat #1 is the button
Seat 1: PlayerAlpha123 (14200 in chips)
Seat 2: SuperSecretReg99 (9800 in chips)
Seat 3: VillainBrazil777 (21000 in chips)
SuperSecretReg99: posts small blind 300
VillainBrazil777: posts big blind 600
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [Kh 9d]
PlayerAlpha123: raises 600 to 1200
SuperSecretReg99: calls 900
VillainBrazil777: folds
*** SUMMARY ***
Total pot 3000 | Rake 0
"""

GG_PKO_COMPLETE = """Poker Hand #TM998877: Tournament #776655, Bounty Hunters PKO $10 Hold'em No Limit - Level8(200/400) - 2026/12/30 12:20:00
Table '12' 8-max Seat #1 is the button
Seat 1: PlayerAlpha123 (12000 in chips, $15 bounty)
Seat 2: SuperSecretReg99 (22000 in chips, $25 bounty)
Seat 3: VillainBrazil777 (16000 in chips, $12 bounty)
SuperSecretReg99: posts small blind 200
VillainBrazil777: posts big blind 400
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [As Kd]
PlayerAlpha123: raises 800 to 1200
SuperSecretReg99: calls 1000
VillainBrazil777: folds
*** SUMMARY ***
Total pot 2800 | Rake 0
Tournament #776655, Bounty Hunters PKO $10 Hold'em No Limit
3 players
Total Prize Pool: $30.00 USD
Total Chips: 50000
1: WinnerNameX (Brazil), $15.00 (50%)
2: SecondNameY (Brazil), $9.00 (30%)
3: ThirdNameZ (Brazil), $6.00 (20%)
"""

GG_MTT_PARTIAL = """Poker Hand #TM112233: Tournament #445566, Daily Main $25 Hold'em No Limit - Level12(600/1200) - 2026/12/30 12:30:00
Table '77' 8-max Seat #4 is the button
Seat 1: PlayerAlpha123 (18000 in chips)
Seat 4: SuperSecretReg99 (27000 in chips)
Seat 8: VillainBrazil777 (15000 in chips)
VillainBrazil777: posts small blind 600
PlayerAlpha123: posts big blind 1200
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [Ah Qd]
SuperSecretReg99: raises 1200 to 2400
VillainBrazil777: folds
PlayerAlpha123: folds
*** SUMMARY ***
Total pot 3000 | Rake 0
"""

HRC_STRUCTURED_JSON = json.dumps(
    {
        "format": "hrc",
        "spots": [
            {
                "player_names": ["PlayerAlpha123", "SuperSecretReg99", "VillainBrazil777"],
                "account_id": "ACC-999-SECRET",
                "stacks": [4200, 3100, 2700],
                "total_chips": 10000,
                "payouts": [50.0, 30.0, 20.0],
                "blinds": [100, 200, 25],
                "hero_idx": 1,
                "villain_idx": 0,
                "hero_action": "CALL",
                "hero_cards": "7c2d",
                "hero_equity": 0.31,
                "pot": 900,
                "bet_to_call": 600,
                "active_players": 2,
                "buyin_usd": 33.33,
            },
            {
                "player_names": ["PlayerAlpha123", "SuperSecretReg99", "VillainBrazil777"],
                "stacks": [4200, 3100, 2700],
                "total_chips": 50000,  # Divergente -> PARTIAL_FIELD_ESTIMATE
                "payouts": [50.0, 30.0, 20.0],
                "blinds": [100, 200, 25],
                "hero_action": "CALL",
            },
        ],
    }
)

HRC_NATIVE_JSON = json.dumps(
    {
        "handdata": {"stacks": [500000, 350000, 150000], "blinds": [20000, 10000, 2500]},
        "eqmodel": {
            "id": "mtticm",
            "otherstacks": [],
            "structure": {"chips": 10000, "prizes": {"1": 50.0, "2": 30.0, "3": 20.0}},
        },
        "hero_action": "CALL",
        "hero_cards": "As9d",
    }
)

HRC_TEXT_EXPORT = """Stacks: [4000, 3500, 2500]
Payouts: [50, 30, 20]
Blinds: 100/200/25
Action: CALL
HeroCards: 8c 3d
Equity: 0.34
Players: PlayerAlpha123, SuperSecretReg99, VillainBrazil777
"""


@pytest.mark.pmev
@pytest.mark.unit
def test_pokerstars_exact_and_zero_pii(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.DEBUG)
    sanitized_text, redacted = sanitize_hh_text(PS_STT_EXACT)
    assert redacted == 3
    assert "Hero" in sanitized_text
    assert "Villain_1" in sanitized_text
    for name in CANARY_NAMES:
        assert name not in sanitized_text

    report = audit_session(PS_STT_EXACT)
    serialized = json.dumps(report)
    for name in CANARY_NAMES:
        assert name not in serialized
        assert name not in caplog.text

    assert report["source_format"] == "pokerstars"
    assert report["zero_pii_verified"] is True
    assert report["funnel"]["maos_icm_exato"] == 1
    assert report["funnel"]["maos_excluidas_field_parcial"] == 0
    assert len(report["top_leaks"]) == 1
    spot = report["top_leaks"][0]
    assert spot["regime_seal"] == IcmRegimeSeal.EXACT_ICM_STATE.value
    assert spot["fgs_applied"] is True
    assert spot["fgs_ev_t_dollars"] is not None
    assert {entry["seat_label"] for entry in spot["normalized_stacks"]}.issubset({"Hero", "Villain_1", "Villain_2"})


@pytest.mark.pmev
@pytest.mark.unit
def test_partial_mtt_never_reported_as_exact_icm() -> None:
    for sample in (PS_MTT_PARTIAL, GG_MTT_PARTIAL):
        report = audit_session(sample)
        assert report["funnel"]["maos_lidas"] == 1
        assert report["funnel"]["maos_icm_exato"] == 0
        assert report["funnel"]["maos_excluidas_field_parcial"] == 1
        assert report["top_leaks"] == []
        assert report["partial_field_notices"]["seal"] == IcmRegimeSeal.PARTIAL_FIELD_ESTIMATE.value
        assert report["partial_field_notices"]["count"] == 1


@pytest.mark.pmev
@pytest.mark.unit
def test_ggpoker_pko_activates_bounty_offset() -> None:
    report = audit_session(GG_PKO_COMPLETE)
    serialized = json.dumps(report)
    for name in (*CANARY_NAMES, "WinnerNameX", "SecondNameY", "ThirdNameZ"):
        assert name not in serialized
    assert report["source_format"] == "ggpoker"
    assert report["funnel"]["maos_icm_exato"] == 1
    spot = report["top_leaks"][0]
    assert spot["is_pko"] is True
    assert spot["bounty_ev_t_dollars"] > 0.0


@pytest.mark.pmev
@pytest.mark.unit
def test_hrc_structured_native_and_text_formats() -> None:
    structured = audit_session(HRC_STRUCTURED_JSON)
    serialized = json.dumps(structured)
    for name in (*CANARY_NAMES, "ACC-999-SECRET"):
        assert name not in serialized
    assert structured["source_format"] == "hrc"
    assert structured["funnel"]["maos_lidas"] == 2
    assert structured["funnel"]["maos_icm_exato"] == 1
    assert structured["funnel"]["maos_excluidas_field_parcial"] == 1

    native_batch = parse_hh_batch(HRC_NATIVE_JSON)
    assert native_batch.source_format == SourceFormat.HRC
    assert native_batch.sanitized_hands[0].regime_seal == IcmRegimeSeal.EXACT_ICM_STATE
    assert native_batch.sanitized_hands[0].big_blind == pytest.approx(200.0)

    text_report = audit_session(HRC_TEXT_EXPORT)
    assert text_report["source_format"] == "hrc"
    assert text_report["funnel"]["maos_icm_exato"] == 1
    for name in CANARY_NAMES:
        assert name not in json.dumps(text_report)


@pytest.mark.pmev
@pytest.mark.unit
def test_invalid_inputs_and_dos_limit() -> None:
    with pytest.raises(ValueError, match="Formato nao suportado"):
        audit_session("texto aleatorio sem hand history")
    with pytest.raises(ValueError, match="Formato nao suportado"):
        audit_session("   ")
    with pytest.raises(ValueError, match="Formato nao suportado"):
        audit_session("{json-invalido")
    with pytest.raises(ValueError, match="5 MB"):
        audit_session("x" * (MAX_PAYLOAD_BYTES + 1))


@pytest.mark.pmev
@pytest.mark.unit
def test_reproducibility_hash_and_200_hands_sla() -> None:
    batch_200 = generate_synthetic_demo_session(200)
    t0 = time.perf_counter()
    report_a = audit_session(batch_200)
    elapsed_s = time.perf_counter() - t0
    report_b = audit_session(batch_200)

    assert elapsed_s < 10.0, f"Auditoria de 200 maos levou {elapsed_s:.2f}s (limite 10.0s)"
    assert report_a["funnel"]["maos_lidas"] == 200
    assert report_a["funnel"]["maos_excluidas_field_parcial"] == 25
    assert report_a["funnel"]["maos_icm_exato"] == 175
    assert len(report_a["top_leaks"]) == 10
    assert report_a["session_reproducibility_hash"] == report_b["session_reproducibility_hash"]
    losses = [s["ev_loss_t_dollars"] for s in report_a["top_leaks"]]
    assert losses == sorted(losses, reverse=True)


@pytest.mark.pmev
@pytest.mark.asyncio
async def test_http_handler_live_audit_e2e() -> None:
    req_ok = make_mocked_request("POST", "/api/v1/pmev/live-audit")

    async def _json_ok() -> dict[str, object]:
        return {"raw_text": PS_STT_EXACT, "max_hands": 50}

    req_ok.json = _json_ok  # type: ignore[method-assign]
    resp_ok = await handle_pmev_live_audit(req_ok)
    assert resp_ok.status == 200
    body_ok = json.loads(resp_ok.text or "{}")
    assert body_ok["status"] == "SUCCESS"
    assert body_ok["zero_pii_verified"] is True
    assert "execution_provenance" in body_ok
    for name in CANARY_NAMES:
        assert name not in (resp_ok.text or "")

    req_bad = make_mocked_request("POST", "/api/v1/pmev/live-audit")

    async def _json_bad() -> dict[str, object]:
        return {"raw_text": "PlayerAlpha123 invalid payload"}

    req_bad.json = _json_bad  # type: ignore[method-assign]
    resp_bad = await handle_pmev_live_audit(req_bad)
    assert resp_bad.status == 400
    assert "PlayerAlpha123" not in (resp_bad.text or "")


@pytest.mark.pmev
@pytest.mark.unit
def test_hrc_large_field_uses_cluster_n10_seal() -> None:
    native_13p = json.dumps(
        {
            "handdata": {
                "stacks": [5951000, 684700, 4757000, 3000000, 2100000, 1500000],
                "blinds": [100000, 50000, 12500],
            },
            "eqmodel": {
                "id": "mtticm",
                "otherstacks": [57953.94, 40523.43, 31010.91, 24404.67, 19205.76, 14697.37, 10276.92],
                "structure": {
                    "chips": 378000.0,
                    "prizes": {str(i): max(10.0, 250.0 - i * 10.0) for i in range(1, 24)},
                },
            },
            "hero_action": "CALL",
            "hero_cards": "AsTd",
        }
    )
    report = audit_session(native_13p)
    assert report["funnel"]["maos_icm_exato"] == 0
    assert report["funnel"]["maos_icm_cluster_n10"] == 1
    assert report["funnel"]["maos_cenario_assumido"] == 0
    assert report["funnel"]["maos_excluidas_field_parcial"] == 0
    spot = report["top_leaks"][0]
    assert spot["regime_seal"] == IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10.value
    assert spot["icm_approximation"] == "cluster_exact_n10"
    assert spot["fgs_applied"] is False


_NODE_PARITY_RUNNER = r"""
import { existsSync, readFileSync } from 'node:fs';
import { registerHooks } from 'node:module';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

registerHooks({
  resolve(specifier, context, nextResolve) {
    if (
      (specifier.startsWith('./') || specifier.startsWith('../')) &&
      !path.extname(specifier) &&
      context.parentURL?.endsWith('.ts')
    ) {
      const candidate = path.resolve(path.dirname(fileURLToPath(context.parentURL)), `${specifier}.ts`);
      if (existsSync(candidate)) {
        return { url: pathToFileURL(candidate).href, shortCircuit: true };
      }
    }
    return nextResolve(specifier, context);
  },
});

const input = JSON.parse(readFileSync(0, 'utf8'));
const modPath = path.join(input.root, 'frontend', 'src', 'lib', 'liveAuditorEngine.ts');
const mod = await import(pathToFileURL(modPath).href);
const outputs = input.samples.map((raw) => mod.runLiveAudit(raw));
process.stdout.write(JSON.stringify(outputs));
"""


@pytest.mark.pmev
@pytest.mark.unit
def test_python_ts_cross_parity() -> None:
    """Garante paridade estrita Python <-> TS (funil, 4 selos, FGS d=1, ICM, BF, RP, MDF)."""
    ps_6p_exact = """PokerStars Hand #100200301: Tournament #900111, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 12:01:00 ET
Table '900111 1' 9-max Seat #1 is the button
Seat 1: PlayerAlpha123 (4200 in chips)
Seat 2: SuperSecretReg99 (3100 in chips)
Seat 3: VillainBrazil777 (2200 in chips)
Seat 4: FourthSeat (1800 in chips)
Seat 5: FifthSeat (1200 in chips)
Seat 6: SixthSeat (1000 in chips)
SuperSecretReg99: posts small blind 100
VillainBrazil777: posts big blind 200
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [As Td]
PlayerAlpha123: raises 400 to 600
SuperSecretReg99: calls 500
VillainBrazil777: calls 400
*** SUMMARY ***
Total pot 1800 | Rake 0
"""
    hrc_13p = json.dumps(
        {
            "handdata": {
                "stacks": [5951000, 684700, 4757000, 3000000, 2100000, 1500000],
                "blinds": [100000, 50000, 12500],
            },
            "eqmodel": {
                "id": "mtticm",
                "otherstacks": [57953.94, 40523.43, 31010.91, 24404.67, 19205.76, 14697.37, 10276.92],
                "structure": {
                    "chips": 378000.0,
                    "prizes": {str(i): max(10.0, 250.0 - i * 10.0) for i in range(1, 24)},
                },
            },
            "hero_action": "CALL",
            "hero_cards": "AsTd",
        }
    )
    samples = [PS_STT_EXACT, ps_6p_exact, GG_PKO_COMPLETE, hrc_13p, PS_MTT_PARTIAL]
    raiz = Path(__file__).resolve().parents[1]
    with tempfile.NamedTemporaryFile("w", suffix=".mjs", delete=False, encoding="utf-8") as handle:
        handle.write(_NODE_PARITY_RUNNER)
        runner_path = Path(handle.name)
    try:
        proc = subprocess.run(
            ["node", str(runner_path)],
            input=json.dumps({"root": str(raiz), "samples": samples}),
            capture_output=True,
            text=True,
            check=False,
            cwd=raiz,
            timeout=60,
        )
    finally:
        runner_path.unlink(missing_ok=True)
    assert proc.returncode == 0, f"Node parity runner falhou: {proc.stderr.strip()}"
    ts_reports = json.loads(proc.stdout)

    exact_funnel_keys = (
        "maos_lidas",
        "maos_sanitizadas",
        "maos_icm_exato",
        "maos_icm_cluster_n10",
        "maos_cenario_assumido",
        "maos_excluidas_field_parcial",
    )
    exact_spot_keys = (
        "regime_seal",
        "icm_approximation",
        "fgs_applied",
        "hero_action",
        "optimal_action",
        "primary_axis",
    )
    float_spot_keys = (
        "chip_ev_t_dollars",
        "icm_ev_t_dollars",
        "pmev_t_dollars",
        "bubble_factor",
        "hero_rp_pct",
        "villain_rp_pct",
        "mdf_chipev_pct",
        "mdf_pmev_pct",
        "bounty_ev_t_dollars",
        "ev_loss_t_dollars",
    )

    for idx, (raw, ts_rep) in enumerate(zip(samples, ts_reports, strict=True)):
        py_rep = audit_session(raw)
        for fk in exact_funnel_keys:
            assert ts_rep["funnel"][fk] == py_rep["funnel"][fk], f"sample {idx} funnel[{fk}] divergiu"
        assert len(ts_rep["top_leaks"]) == len(py_rep["top_leaks"]), f"sample {idx} len(top_leaks) divergiu"
        for py_s, ts_s in zip(py_rep["top_leaks"], ts_rep["top_leaks"], strict=True):
            for sk in exact_spot_keys:
                assert ts_s[sk] == py_s[sk], f"sample {idx} spot[{sk}]: ts={ts_s[sk]} vs py={py_s[sk]}"
            if py_s["fgs_ev_t_dollars"] is None:
                assert ts_s["fgs_ev_t_dollars"] is None
            else:
                assert ts_s["fgs_ev_t_dollars"] == pytest.approx(py_s["fgs_ev_t_dollars"], abs=1e-3)
            for flk in float_spot_keys:
                assert ts_s[flk] == pytest.approx(py_s[flk], abs=1e-3), (
                    f"sample {idx} spot[{flk}]: ts={ts_s[flk]} vs py={py_s[flk]}"
                )
