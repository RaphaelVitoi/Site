"""Bateria adversarial completa do PMev Live Auditor (Patch 04 — Sprint 2, Bloco A).

Cobre em Python, no espelho TypeScript (via Node) e no validador PDF:
1. Zero-PII adversarial com nicks hostis (acentos, espacos, colchetes, e-mail/telefone
   ficticios, palavras-chave MysteryKing e BBAntePro) em todas as linhas do HH.
2. Integridade dos 4 selos epistemicos e trava estrita de escopo 3A.2 (fail-closed).
3. Encoding/edge cases: UTF-8 com BOM, Latin-1, mao truncada, vazio e > 5 MiB.
4. Invariantes numericos: conservacao ICM <= 1e-8, ev_loss >= 0, convencao uniforme
   de pmev_t_dollars (pos-decisao otima) e determinismo SHA-256.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path
import subprocess
import tempfile

import pytest

from engine.icm_matrix import calculate_malmuth_harville_icm
from engine.pmev_hh_auditor import (
    MAX_PAYLOAD_BYTES,
    IcmRegimeSeal,
    parse_hh_batch,
    sanitize_hh_text,
)
from engine.pmev_live_auditor import audit_session

HOSTILE_NICKS = (
    "João_Pôker_Élite",
    "Reg Pro (BR)",
    "[TAG]User_Secret_999",
    "secret.reg@example.com",
    "+55-11-99999-8888",
    "MysteryKing",
    "BBAntePro",
)

HOSTILE_PS_EXACT = """PokerStars Hand #8881001: Tournament #777100, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 12:00:00 ET
Table '777100 1' 9-max Seat #1 is the button
Seat 1: João_Pôker_Élite (3000 in chips)
Seat 2: Reg Pro (BR) (2500 in chips)
Seat 3: [TAG]User_Secret_999 (2200 in chips)
Seat 4: secret.reg@example.com (1800 in chips)
Seat 5: +55-11-99999-8888 (1500 in chips)
Seat 6: MysteryKing (1300 in chips)
Seat 7: BBAntePro (1200 in chips)
João_Pôker_Élite: posts the ante 25
Reg Pro (BR): posts the ante 25
[TAG]User_Secret_999: posts the ante 25
secret.reg@example.com: posts the ante 25
+55-11-99999-8888: posts the ante 25
MysteryKing: posts the ante 25
BBAntePro: posts the ante 25
Reg Pro (BR): posts small blind 100
[TAG]User_Secret_999: posts big blind 200
*** HOLE CARDS ***
Dealt to [TAG]User_Secret_999 [As Td]
João_Pôker_Élite: raises 400 to 600
Reg Pro (BR): calls 500
[TAG]User_Secret_999: calls 400
João_Pôker_Élite said, "contact secret.reg@example.com or +55-11-99999-8888"
secret.reg@example.com: folds
+55-11-99999-8888: folds
MysteryKing: folds
BBAntePro: folds
[TAG]User_Secret_999 collected 1975 from pot
BBAntePro finished the tournament in 7th place
*** SUMMARY ***
Total pot 1975 | Rake 0
1: João_Pôker_Élite, $41.40 USD (50.0%)
2: Reg Pro (BR), $24.84 USD (30.0%)
3: [TAG]User_Secret_999, $16.56 USD (20.0%)
"""

HOSTILE_PS_3P_FGS = """PokerStars Hand #8881002: Tournament #777100, $9.20+$0.80 USD Hold'em No Limit - Level VIII (150/300) - 2026/12/30 12:10:00 ET
Table '777100 1' 9-max Seat #1 is the button
Seat 1: MysteryKing (5500 in chips)
Seat 2: [TAG]User_Secret_999 (4200 in chips)
Seat 3: BBAntePro (3800 in chips)
MysteryKing: posts the ante 25
[TAG]User_Secret_999: posts the ante 25
BBAntePro: posts the ante 25
[TAG]User_Secret_999: posts small blind 150
BBAntePro: posts big blind 300
*** HOLE CARDS ***
Dealt to [TAG]User_Secret_999 [7c 2d]
MysteryKing: raises 600 to 900
[TAG]User_Secret_999: calls 750
BBAntePro: calls 600
*** SUMMARY ***
Total pot 2775 | Rake 0
"""

TRUNCATED_PS_HAND = """PokerStars Hand #999001: Tournament #888001, $10+$1 USD Hold'em No Limit - Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '888001 1' 9-max Seat #1 is the button
Seat 1: secret.reg@example.com (10000 in chips)
"""

BLOCKED_MYSTERY_WITH_PII = """PokerStars Hand #999002: Tournament #888002, $11 USD Mystery Bounty Hold'em No Limit - Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '888002 1' 9-max Seat #1 is the button
Seat 1: secret.reg@example.com (10000 in chips)
Seat 2: +55-11-99999-8888 (10000 in chips)
*** HOLE CARDS ***
Dealt to secret.reg@example.com [As Kd]
*** SUMMARY ***
Total pot 300 | Rake 0
"""

BLOCKED_BB_ANTE_WITH_PII = """PokerStars Hand #999003: Tournament #888003, $10+$1 USD Hold'em No Limit BB Ante - Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '888003 1' 9-max Seat #1 is the button
Seat 1: [TAG]User_Secret_999 (10000 in chips)
Seat 2: Reg Pro (BR) (10000 in chips)
Seat 3: João_Pôker_Élite (10000 in chips)
*** HOLE CARDS ***
Dealt to [TAG]User_Secret_999 [As Kd]
*** SUMMARY ***
Total pot 300 | Rake 0
"""

_NODE_ADVERSARIAL_RUNNER = r"""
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
const sanMod = await import(pathToFileURL(path.join(input.root, 'frontend', 'src', 'lib', 'hh-sanitizer.ts')).href);
const engMod = await import(pathToFileURL(path.join(input.root, 'frontend', 'src', 'lib', 'liveAuditorEngine.ts')).href);
const pdfMod = await import(pathToFileURL(path.join(input.root, 'frontend', 'src', 'lib', 'server', 'pmev-pdf-params.ts')).href);

const sanResult = sanMod.sanitizeRawHandHistoryText(input.hostile);
const auditHostile = engMod.runLiveAudit(input.hostile);
const auditBom = engMod.runLiveAudit(input.bom);
const auditFgs = engMod.runLiveAudit(input.fgs);

const blockedErrors = [];
for (const sample of input.blocked) {
  try {
    engMod.runLiveAudit(sample);
    blockedErrors.push({ ok: false, msg: 'DID_NOT_THROW' });
  } catch (err) {
    blockedErrors.push({ ok: true, msg: err instanceof Error ? err.message : String(err) });
  }
}

const pdfGood = pdfMod.validarParametrosDoAuditorPdf(input.pdf_good);
const pdfBadSeat = pdfMod.validarParametrosDoAuditorPdf(input.pdf_bad_seat);
const pdfInjection = pdfMod.validarParametrosDoAuditorPdf(input.pdf_injection);
const pdfEscaped = pdfMod.escapePdfText(') Tj ET BT (\\nacao');

process.stdout.write(JSON.stringify({
  sanResult,
  auditHostile,
  auditBom,
  auditFgs,
  blockedErrors,
  pdfGoodOk: pdfGood !== null,
  pdfBadSeatRejected: pdfBadSeat === null,
  pdfInjectionRejected: pdfInjection === null,
  pdfEscaped,
}));
"""


@pytest.mark.pmev
@pytest.mark.unit
def test_adversarial_zero_pii_python_and_caplog(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.DEBUG)
    sanitized_text, redacted = sanitize_hh_text(HOSTILE_PS_EXACT)
    assert redacted == 7
    for nick in HOSTILE_NICKS:
        assert nick not in sanitized_text, f"Vazamento de nick em sanitize_hh_text: {nick}"

    report = audit_session(HOSTILE_PS_EXACT)
    serialized = json.dumps(report, ensure_ascii=False)
    for nick in HOSTILE_NICKS:
        assert nick not in serialized, f"Vazamento de nick em audit_session: {nick}"
        assert nick not in caplog.text, f"Vazamento de nick em caplog: {nick}"

    assert report["funnel"]["maos_lidas"] == 1
    assert report["funnel"]["maos_icm_exato"] == 1
    assert report["funnel"]["maos_excluidas_fora_escopo"] == 0
    spot = report["top_leaks"][0]
    assert spot["hero_cards"] == "AsTd"
    assert spot["regime_seal"] == IcmRegimeSeal.EXACT_ICM_STATE.value


@pytest.mark.pmev
@pytest.mark.unit
def test_adversarial_encoding_bom_latin1_and_truncated() -> None:
    # UTF-8 com BOM deve preservar a primeira mao intacta.
    bom_payload = "\ufeff" + HOSTILE_PS_3P_FGS
    rep_bom = audit_session(bom_payload)
    rep_clean = audit_session(HOSTILE_PS_3P_FGS)
    assert rep_bom["funnel"]["maos_icm_exato"] == 1
    assert rep_bom["session_reproducibility_hash"] == rep_clean["session_reproducibility_hash"]

    # Latin-1 decodificado explicitamente nao deve crashar nem vazar PII.
    latin1_bytes = HOSTILE_PS_EXACT.encode("latin-1")
    rep_latin1 = audit_session(latin1_bytes.decode("latin-1"))
    assert rep_latin1["funnel"]["maos_icm_exato"] == 1
    serialized = json.dumps(rep_latin1, ensure_ascii=False)
    for nick in HOSTILE_NICKS:
        assert nick not in serialized

    # Mao truncada, vazio e > 5 MiB falham fechados sem ecoar PII.
    with pytest.raises(ValueError, match="Escopo atual|Formato nao suportado") as exc_trunc:
        audit_session(TRUNCATED_PS_HAND)
    assert "secret.reg@example.com" not in str(exc_trunc.value)

    with pytest.raises(ValueError, match="Formato nao suportado"):
        audit_session("\ufeff   \n  ")

    with pytest.raises(ValueError, match="5 MB"):
        audit_session("A" * (MAX_PAYLOAD_BYTES + 1))

    for blocked in (BLOCKED_MYSTERY_WITH_PII, BLOCKED_BB_ANTE_WITH_PII):
        with pytest.raises(ValueError, match="Escopo atual aceita apenas") as exc_blk:
            audit_session(blocked)
        msg = str(exc_blk.value)
        for nick in HOSTILE_NICKS:
            assert nick not in msg


@pytest.mark.pmev
@pytest.mark.unit
def test_numeric_invariants_and_uniform_pmev_convention() -> None:
    rep_fgs = audit_session(HOSTILE_PS_3P_FGS)
    assert rep_fgs["funnel"]["maos_icm_exato"] == 1
    spot = rep_fgs["top_leaks"][0]
    assert spot["fgs_applied"] is True
    assert spot["fgs_ev_t_dollars"] is not None
    assert spot["ev_loss_t_dollars"] >= 0.0
    assert spot["ev_loss_pct_buyin"] >= 0.0
    # Convencao uniforme Patch 04: pmev_t_dollars == EV pos-decisao da acao otima.
    assert spot["pmev_t_dollars"] == pytest.approx(
        spot["action_evs_t_dollars"][spot["optimal_action"]],
        abs=1e-4,
    )

    # Conservacao Malmuth-Harville <= 1e-8 nas maos elegiveis do parser.
    batch = parse_hh_batch(HOSTILE_PS_EXACT + "\n\n" + HOSTILE_PS_3P_FGS)
    for rec in batch.sanitized_hands:
        if rec.regime_seal == IcmRegimeSeal.EXACT_ICM_STATE:
            equities = calculate_malmuth_harville_icm(list(rec.stacks), list(rec.payouts))
            assert abs(sum(equities) - sum(rec.payouts)) <= 1e-8


@pytest.mark.pmev
@pytest.mark.unit
def test_adversarial_zero_pii_and_scope_mirror_ts_and_pdf() -> None:
    raiz = Path(__file__).resolve().parents[1]
    base_pdf = {
        "report_type": "live_auditor",
        "session_hash": "a" * 64,
        "source_format": "pokerstars",
        "funnel": {
            "maos_lidas": 1,
            "maos_sanitizadas": 1,
            "maos_icm_exato": 1,
            "maos_excluidas_field_parcial": 0,
            "maos_excluidas_fora_escopo": 0,
            "tempo_ms": 12.3,
        },
        "total_ev_loss_t_dollars": 1.2,
        "total_ev_loss_pct_buyin": 12.0,
        "top_leaks": [
            {
                "hand_index": 1,
                "hero_position": "SB",
                "hero_action": "CALL",
                "optimal_action": "FOLD",
                "primary_axis": "risk_advantage",
                "bubble_factor": 1.8,
                "hero_rp_pct": 18.0,
                "villain_rp_pct": 12.0,
                "ev_loss_t_dollars": 1.2,
                "ev_loss_pct_buyin": 12.0,
                "hero_stack_bb": 14.0,
                "active_players_in_pot": 3,
                "seat_labels": ["Hero", "Villain_1", "Villain_2"],
            }
        ],
    }
    pdf_bad_seat = {
        **base_pdf,
        "top_leaks": [{**base_pdf["top_leaks"][0], "seat_labels": ["Hero", "[TAG]User_Secret_999"]}],
    }
    pdf_injection = {
        **base_pdf,
        "top_leaks": [{**base_pdf["top_leaks"][0], "seat_labels": ["Hero", "Villain_1) Tj ET BT ("]}],
    }

    payload = {
        "root": str(raiz),
        "hostile": HOSTILE_PS_EXACT,
        "bom": "\ufeff" + HOSTILE_PS_3P_FGS,
        "fgs": HOSTILE_PS_3P_FGS,
        "blocked": [TRUNCATED_PS_HAND, BLOCKED_MYSTERY_WITH_PII, BLOCKED_BB_ANTE_WITH_PII],
        "pdf_good": base_pdf,
        "pdf_bad_seat": pdf_bad_seat,
        "pdf_injection": pdf_injection,
    }
    with tempfile.NamedTemporaryFile("w", suffix=".mjs", delete=False, encoding="utf-8") as handle:
        handle.write(_NODE_ADVERSARIAL_RUNNER)
        runner_path = Path(handle.name)
    try:
        proc = subprocess.run(
            ["node", str(runner_path)],
            input=json.dumps(payload, ensure_ascii=False),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
            cwd=raiz,
            timeout=60,
        )
    finally:
        runner_path.unlink(missing_ok=True)
    assert proc.returncode == 0, f"Node adversarial runner falhou: {proc.stderr.strip()}"
    out = json.loads(proc.stdout)

    san_text = out["sanResult"]["sanitizedText"]
    audit_json = json.dumps(out["auditHostile"], ensure_ascii=False)
    for nick in HOSTILE_NICKS:
        assert nick not in san_text, f"TS sanitize vazou nick: {nick}"
        assert nick not in audit_json, f"TS runLiveAudit vazou nick: {nick}"

    assert out["auditBom"]["funnel"]["maos_icm_exato"] == 1
    fgs_spot = out["auditFgs"]["top_leaks"][0]
    assert fgs_spot["fgs_applied"] is True
    assert fgs_spot["pmev_t_dollars"] == pytest.approx(
        fgs_spot["action_evs_t_dollars"][fgs_spot["optimal_action"]],
        abs=1e-4,
    )

    for blk in out["blockedErrors"]:
        assert blk["ok"] is True
        for nick in HOSTILE_NICKS:
            assert nick not in blk["msg"]

    assert out["pdfGoodOk"] is True
    assert out["pdfBadSeatRejected"] is True
    assert out["pdfInjectionRejected"] is True
    assert "(" not in out["pdfEscaped"]
    assert ")" not in out["pdfEscaped"]
    assert "\\" not in out["pdfEscaped"]
