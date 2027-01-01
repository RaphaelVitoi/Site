"""Guarda do HAC (autopoietic_daily_cycle): janela recente do ledger RL e tetos.

O ledger RL e append-only e carrega legado sem medicao. Sem janela, cada registro
novo herdava os 70 antigos nulos e o `--promote` nunca destravava. Estes testes
fixam a semantica: a janela recente mede o sinal atual, e o legado continua
visivel no relatorio (`ledger_total`/`ledger_valid`) sem decidir o veredito.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import UTC, datetime, timedelta
import json
from pathlib import Path

import pytest

from scripts.ops import autopoietic_daily_cycle as ciclo

# Relogio fixo dos testes temporais (despacho Onda 6): 2026-12-31 12:00 UTC.
REF_AGORA = datetime(2026, 12, 31, 12, 0, tzinfo=UTC)


def _carimbo_iso(dias_atras: float, *, zulu: bool = False) -> str:
    """Carimbo ISO-8601 deterministico relativo a REF_AGORA (offset ou sufixo Z)."""
    texto = (REF_AGORA - timedelta(days=dias_atras)).isoformat()
    return texto.replace("+00:00", "Z") if zulu else texto


def _ledger(base: Path, eventos: Sequence[Mapping[str, object] | str]) -> None:
    pasta = base / "data"
    pasta.mkdir(parents=True)
    linhas = [e if isinstance(e, str) else json.dumps(e) for e in eventos]
    (pasta / "orca_rl_ledger.jsonl").write_text("\n".join(linhas) + "\n", encoding="utf-8")


def test_legado_nulo_nao_trava_a_janela_recente(tmp_path: Path) -> None:
    _ledger(tmp_path, [{"actual_s": None}] * 70 + [{"actual_s": 12.0}] * ciclo.ORCA_RL_JANELA_RECENTE)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert rel["passed"], rel["reasons"]
    stats = rel["orca_rl_ledger"]
    assert stats["janela"] == ciclo.ORCA_RL_JANELA_RECENTE
    assert stats["total"] == ciclo.ORCA_RL_JANELA_RECENTE
    assert stats["null_rate"] == 0.0
    assert stats["ledger_total"] > stats["total"]
    assert stats["ledger_valid"] == ciclo.ORCA_RL_JANELA_RECENTE


def test_janela_recente_nula_continua_bloqueando(tmp_path: Path) -> None:
    _ledger(tmp_path, [{"actual_s": 12.0}] * 70 + [{"actual_s": None}] * ciclo.ORCA_RL_JANELA_RECENTE)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_incomplete") for r in rel["reasons"]), rel["reasons"]


def test_lavra_manual_nao_conta_como_nula_mas_sem_evidencia_reprova(tmp_path: Path) -> None:
    """Lavra manual (`stamp_unavailable`) nao e nula; sem despacho medido tambem nao ha prova."""
    _ledger(
        tmp_path,
        [{"actual_s": None, "actual_unknown_reason": "stamp_unavailable"}] * ciclo.ORCA_RL_JANELA_RECENTE,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_incomplete") for r in rel["reasons"]), rel["reasons"]
    stats = rel["orca_rl_ledger"]
    assert stats["lavra_manual"] == ciclo.ORCA_RL_JANELA_RECENTE
    assert stats["medidos"] == 0
    assert stats["null_rate"] is None


def test_rajada_de_lavras_nao_esconde_despachos_nulos(tmp_path: Path) -> None:
    """A janela conta despachos: 20 lavras depois nao apagam 9 nulos + 1 ok."""
    _ledger(
        tmp_path,
        [{"actual_s": None, "actual_unknown_reason": "pending_close"}] * 9
        + [{"actual_s": 42.0}]
        + [{"actual_s": None, "actual_unknown_reason": "stamp_unavailable"}] * ciclo.ORCA_RL_JANELA_RECENTE,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert rel["orca_rl_ledger"]["null_rate"] == 0.9


def test_dez_despachos_validos_passam_apos_rajada_de_lavras(tmp_path: Path) -> None:
    """Com 10 despachos medidos na janela de despachos, a lavra posterior nao derruba o portao."""
    _ledger(
        tmp_path,
        [{"actual_s": 42.0}] * 10
        + [{"actual_s": None, "actual_unknown_reason": "stamp_unavailable"}] * ciclo.ORCA_RL_JANELA_RECENTE,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert rel["passed"], rel["reasons"]
    assert rel["orca_rl_ledger"]["valid"] == 10


def test_despacho_sem_actual_s_entre_lavras_continua_bloqueando(tmp_path: Path) -> None:
    """So a lavra manual sai do denominador; despacho real sem medicao segue bloqueando."""
    _ledger(
        tmp_path,
        [{"actual_s": None, "actual_unknown_reason": "stamp_unavailable"}] * (ciclo.ORCA_RL_JANELA_RECENTE - 5)
        + [{"actual_s": None, "actual_unknown_reason": "pending_close"}] * 5,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_incomplete") for r in rel["reasons"]), rel["reasons"]


def test_recorte_por_bot_nomeia_quem_alimenta_o_sinal(tmp_path: Path) -> None:
    """A janela global esconde bot ocioso; o recorte por bot o nomeia."""
    _ledger(
        tmp_path,
        [{"bot": "Ars", "actual_s": 10.0}] * 6
        + [{"bot": "Virtus", "actual_s": None, "actual_unknown_reason": "pending_close"}] * 4,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    por_bot = rel["orca_rl_ledger"]["por_bot"]
    assert por_bot["Ars"] == {"n": 6, "valid": 6, "null_rate": 0.0}
    assert por_bot["Virtus"] == {"n": 4, "valid": 0, "null_rate": 1.0}
    assert not rel["passed"]  # 6 validos < minimo 10


def test_janela_curta_exige_o_minimo_de_validos(tmp_path: Path) -> None:
    _ledger(tmp_path, [{"actual_s": 12.0}] * (ciclo.ORCA_RL_MIN_VALID_N - 1))
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any("orca_rl_incomplete" in r for r in rel["reasons"]), rel["reasons"]


def test_memoria_acima_do_teto_bloqueia(tmp_path: Path) -> None:
    memoria = tmp_path / ".claude" / "agent-memory" / "x" / "MEMORY.md"
    memoria.parent.mkdir(parents=True)
    memoria.write_text("a" * (ciclo.AGENT_MEMORY_MAX_CHARS + 1), encoding="utf-8")
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert "agent_memory_cap_exceeded(1)" in rel["reasons"], rel["reasons"]
    assert rel["oversized_memories"][0]["cap"] == ciclo.AGENT_MEMORY_MAX_CHARS


def test_teste_vermelho_bloqueia(tmp_path: Path) -> None:
    _ledger(tmp_path, [{"actual_s": 12.0}] * ciclo.ORCA_RL_JANELA_RECENTE)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=False)
    assert "homeostasis_tests_failed" in rel["reasons"]


def test_legado_pre_b2_sem_motivo_sai_da_janela_mas_fica_visivel(tmp_path: Path) -> None:
    """Antes da era B2 nao existia motivo a declarar: legado nulo nao trava o sinal atual.

    O legado continua contado no relatorio (`legado_sem_motivo`); o despacho
    pos-B2 sem medicao (`pending_close`) segue no denominador.
    """
    eventos: list[Mapping[str, object]] = [{"sequence": i, "actual_s": None} for i in range(15)]
    eventos.append({"sequence": 15, "actual_s": None, "actual_unknown_reason": "stamp_unavailable"})
    eventos += [{"sequence": 16 + i, "actual_s": 10.0} for i in range(10)]
    eventos.append({"sequence": 26, "actual_s": None, "actual_unknown_reason": "pending_close"})
    _ledger(tmp_path, eventos)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert rel["passed"], rel["reasons"]
    stats = rel["orca_rl_ledger"]
    assert stats["legado_sem_motivo"] == 15
    assert stats["pre_b2_ate_seq"] == 15
    assert stats["medidos"] == 11
    assert stats["valid"] == 10
    assert stats["null_rate"] == pytest.approx(0.0909)


def test_nulo_sem_motivo_pos_b2_continua_bloqueando(tmp_path: Path) -> None:
    """Pos-B2, linha sem actual_s nem motivo e falha conservada no denominador."""
    eventos: list[Mapping[str, object]] = [
        {"sequence": 0, "actual_s": None, "actual_unknown_reason": "stamp_unavailable"}
    ]
    eventos += [{"sequence": 1 + i, "actual_s": 10.0} for i in range(5)]
    eventos += [{"sequence": 6 + i, "actual_s": None} for i in range(10)]
    _ledger(tmp_path, eventos)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_incomplete") for r in rel["reasons"]), rel["reasons"]
    assert rel["orca_rl_ledger"]["legado_sem_motivo"] == 0


# ---------------------------------------------------------------------------
# Onda 6: dimensao temporal ortogonal (janela viva de 14 dias, relogio injetado)
# ---------------------------------------------------------------------------


def test_sinal_fossil_de_20_dias_emite_orca_rl_stale(tmp_path: Path) -> None:
    """15 validos de 20d atras envelhecem: stale, nao incomplete generico."""
    eventos: list[Mapping[str, object]] = [
        {"bot": "Ars", "actual_s": 12.0, "timestamp": _carimbo_iso(20)} for _ in range(15)
    ]
    _ledger(tmp_path, eventos)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True, now=REF_AGORA)
    stats = rel["orca_rl_ledger"]
    assert stats["freshness_mode"] == "temporal_14d"
    assert stats["max_idade_dias"] == ciclo.ORCA_RL_MAX_IDADE_DIAS
    assert stats["expirados_por_idade"] == 15
    assert stats["valid"] == 0
    assert stats["medidos"] == 0
    assert stats["ultimo_despacho_valido_idade_dias"] == 20.0
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_stale") for r in rel["reasons"]), rel["reasons"]


def test_sinal_fresco_isola_expirados_e_destrava(tmp_path: Path) -> None:
    """15 fossilizados (25d) nao contaminam os 10 frescos (2d): portao passa."""
    eventos: list[Mapping[str, object]] = [
        {"bot": "Ars", "actual_s": 300.0, "timestamp": _carimbo_iso(25)} for _ in range(15)
    ]
    eventos += [{"bot": "Fio", "actual_s": 12.0, "timestamp": _carimbo_iso(2)} for _ in range(10)]
    _ledger(tmp_path, eventos)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True, now=REF_AGORA)
    stats = rel["orca_rl_ledger"]
    assert rel["passed"], rel["reasons"]
    assert stats["freshness_mode"] == "temporal_14d"
    assert stats["expirados_por_idade"] == 15
    assert stats["valid"] == 10
    assert stats["medidos"] == 10
    assert stats["null_rate"] == 0.0


def test_timestamps_mistos_timestamp_recorded_at_z_e_offset(tmp_path: Path) -> None:
    """Parser aceita `timestamp` e `recorded_at`, com sufixo Z ou offset."""
    eventos: list[Mapping[str, object]] = []
    for i in range(12):
        if i % 4 == 0:
            eventos.append({"actual_s": 10.0 + i, "timestamp": _carimbo_iso(1 + (i % 3), zulu=True)})
        elif i % 4 == 1:
            eventos.append({"actual_s": 10.0 + i, "timestamp": _carimbo_iso(2)})
        elif i % 4 == 2:
            eventos.append({"actual_s": 10.0 + i, "recorded_at": _carimbo_iso(3, zulu=True)})
        else:
            eventos.append({"actual_s": 10.0 + i, "recorded_at": _carimbo_iso(1)})
    _ledger(tmp_path, eventos)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True, now=REF_AGORA)
    stats = rel["orca_rl_ledger"]
    assert rel["passed"], rel["reasons"]
    assert stats["freshness_mode"] == "temporal_14d"
    assert stats["valid"] == 12
    assert stats["expirados_por_idade"] == 0
    assert stats["sem_timestamp_elegiveis"] == 0


def test_antifraude_validos_sem_timestamp_nao_destrava_era_datada(tmp_path: Path) -> None:
    """Fail-closed: 10 validos injetados sem data numa era datada nao contam."""
    eventos: list[Mapping[str, object]] = [{"actual_s": 9.0, "timestamp": _carimbo_iso(1)} for _ in range(5)]
    eventos += [{"actual_s": 10.0} for _ in range(10)]
    _ledger(tmp_path, eventos)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True, now=REF_AGORA)
    stats = rel["orca_rl_ledger"]
    assert stats["freshness_mode"] == "temporal_14d"
    assert stats["sem_timestamp_elegiveis"] == 10
    assert stats["valid"] == 5
    assert stats["medidos"] == 5
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_incomplete") for r in rel["reasons"]), rel["reasons"]


def test_lavra_manual_recente_segue_fora_do_denominador_temporal(tmp_path: Path) -> None:
    """Lavra (`stamp_unavailable`) datada e recente continua excluida pela taxonomia."""
    eventos: list[Mapping[str, object]] = [{"actual_s": 12.0, "timestamp": _carimbo_iso(1)} for _ in range(10)]
    eventos += [
        {
            "actual_s": None,
            "actual_unknown_reason": "stamp_unavailable",
            "timestamp": _carimbo_iso(0.5),
        }
        for _ in range(3)
    ]
    _ledger(tmp_path, eventos)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True, now=REF_AGORA)
    stats = rel["orca_rl_ledger"]
    assert rel["passed"], rel["reasons"]
    assert stats["valid"] == 10
    assert stats["medidos"] == 10
    assert stats["lavra_manual"] == 3
    assert stats["expirados_por_idade"] == 0


# ---------------------------------------------------------------------------
# P2.3: telemetria roi_economia (janela viva de 14 dias, ortogonal ao HAC)
# ---------------------------------------------------------------------------


def _registro_hipoteses(base: Path, estados: list[str]) -> None:
    pasta = base / "data"
    pasta.mkdir(parents=True, exist_ok=True)
    itens = [{"id": f"H{i}", "estado_evidencia": e} for i, e in enumerate(estados, 1)]
    (pasta / "pmev_hypotheses.json").write_text(json.dumps({"hipoteses": itens}), encoding="utf-8")


def test_roi_economia_agrega_por_condutor_na_janela_de_14d(tmp_path: Path) -> None:
    eventos: list[Mapping[str, object]] = [
        {
            "bot": "Ars",
            "origin_conductor": "opencode",
            "actual_s": 10.0,
            "tokens": 100,
            "cost_usd": 0.5,
            "timestamp": _carimbo_iso(1),
        },
        {
            "bot": "Ars",
            "origin_conductor": "opencode",
            "actual_s": 20.0,
            "total_tokens": 300,
            "cost_usd": 0.25,
            "timestamp": _carimbo_iso(3),
        },
        {"bot": "Fio", "origin_conductor": "orca-bot", "actual_s": None, "timestamp": _carimbo_iso(2)},
        {"bot": "Ars", "origin_conductor": "opencode", "actual_s": 99.0, "tokens": 999, "timestamp": _carimbo_iso(30)},
    ]
    _ledger(tmp_path, eventos)
    roi = ciclo.compute_roi_economia(tmp_path, now=REF_AGORA)
    assert roi["window_days"] == ciclo.ORCA_RL_MAX_IDADE_DIAS
    assert roi["dispatches_14d"] == 3
    assert roi["valid_dispatches_14d"] == 2
    assert roi["mean_actual_s_14d"] == 15.0
    assert roi["total_tokens_14d"] == 400
    assert roi["total_cost_usd_14d"] == 0.75
    assert set(roi["by_conductor"]) == {"opencode", "orca-bot"}
    assert roi["by_conductor"]["opencode"]["mean_actual_s"] == 15.0
    assert roi["by_conductor"]["orca-bot"]["mean_actual_s"] is None


def test_roi_economia_nao_fabrica_tokens_ou_custo_ausentes_do_ledger_real(tmp_path: Path) -> None:
    eventos: list[Mapping[str, object]] = [
        {
            "bot": "Ars",
            "origin_conductor": "opencode",
            "actual_s": 12.5,
            "evidence_count": 5,
            "not_verified_declared": True,
            "contract_valid": True,
            "devolutorio_present": True,
            "timestamp": _carimbo_iso(1),
        }
    ]
    _ledger(tmp_path, eventos)
    roi = ciclo.compute_roi_economia(tmp_path, now=REF_AGORA)
    assert roi["dispatches_14d"] == 1
    assert roi["mean_actual_s_14d"] == 12.5
    assert roi["total_tokens_14d"] is None
    assert roi["total_cost_usd_14d"] is None
    assert roi["by_conductor"]["opencode"]["total_tokens"] is None
    assert roi["by_conductor"]["opencode"]["total_cost_usd"] is None


def test_roi_economia_razao_de_hipoteses(tmp_path: Path) -> None:
    _registro_hipoteses(tmp_path, ["evidencia_reproduzivel"] * 3 + ["sem_evidencia"])
    roi = ciclo.compute_roi_economia(tmp_path, now=REF_AGORA)
    assert roi["hypotheses"] == {"reproducible": 3, "total": 4, "ratio": 0.75}


def test_roi_economia_sem_arquivos_e_fail_safe(tmp_path: Path) -> None:
    roi = ciclo.compute_roi_economia(tmp_path, now=REF_AGORA)
    assert roi["dispatches_14d"] == 0
    assert roi["mean_actual_s_14d"] is None
    assert roi["by_conductor"] == {}
    assert roi["hypotheses"] == {"reproducible": 0, "total": 0, "ratio": None}


def test_roi_economia_ignora_linhas_ilegiveis_e_nao_altera_o_hac(tmp_path: Path) -> None:
    eventos: list[Mapping[str, object] | str] = ["nao-e-json"]
    eventos += [{"bot": "Ars", "actual_s": 12.0, "timestamp": _carimbo_iso(1)} for _ in range(10)]
    _ledger(tmp_path, eventos)
    antes = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True, now=REF_AGORA)
    roi = ciclo.compute_roi_economia(tmp_path, now=REF_AGORA)
    depois = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True, now=REF_AGORA)
    assert roi["valid_dispatches_14d"] == 10
    assert antes == depois
    assert antes["passed"], antes["reasons"]
