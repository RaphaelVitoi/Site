"""Regras do guard da instancia oca do gateway MCP: o que ele repara e o que nao."""

from __future__ import annotations

import json
import pathlib

from scripts.ops import guard_gateway_oco as guard


def _relatorio(**estados: str) -> dict[str, dict[str, object]]:
    return {
        nome: {"estado": estado, "tools": 5 if estado == "ok" else 0, "erro": None} for nome, estado in estados.items()
    }


def test_classificar_ignora_quarentenados_declarados() -> None:
    resumo = guard.classificar(
        _relatorio(exa="ok", oco="oco", fora="inacessivel", neon="inacessivel"),
        {"neon"},
    )
    assert resumo["servidores"] == 3
    assert resumo["ocos"] == ["oco"]
    assert resumo["inacessiveis"] == ["fora"]
    assert resumo["todas_as_tools"] == 5


def test_deve_reparar_so_com_oco_e_gateway_alcancavel() -> None:
    oco = guard.classificar(_relatorio(exa="ok", servidor="oco"), set())
    reparar, _ = guard.deve_reparar(oco, None, agora=10_000.0)
    assert reparar

    saudavel = guard.classificar(_relatorio(exa="ok"), set())
    assert guard.deve_reparar(saudavel, None, agora=10_000.0) == (False, "nenhum servidor oco")

    parcial = guard.classificar(_relatorio(exa="inacessivel", servidor="oco"), set())
    reparar_parcial, motivo = guard.deve_reparar(parcial, None, agora=10_000.0)
    assert not reparar_parcial
    assert "inacessivel" in motivo


def test_registrar_execucao_deixa_rastro_jsonl(tmp_path: pathlib.Path) -> None:
    """Toda execucao deixa rastro: uma linha JSONL valida por run, append-only."""
    log = tmp_path / "guard.jsonl"
    guard.registrar_execucao({"evento": "execucao", "ocos": [], "exit": 0}, log_path=log)
    guard.registrar_execucao({"evento": "execucao", "ocos": ["x"], "exit": 1}, log_path=log)
    linhas = [json.loads(linha) for linha in log.read_text(encoding="utf-8").splitlines()]
    assert [linha["exit"] for linha in linhas] == [0, 1]
    assert all("ts" in linha and linha["evento"] == "execucao" for linha in linhas)


def test_deve_reparar_respeita_o_intervalo_de_uma_hora() -> None:
    oco = guard.classificar(_relatorio(servidor="oco"), set())
    recente = 10_000.0 - guard.INTERVALO_REPARO_S / 2
    reparar, motivo = guard.deve_reparar(oco, recente, agora=10_000.0)
    assert not reparar
    assert "reparo recente" in motivo
    assert guard.deve_reparar(oco, 10_000.0 - guard.INTERVALO_REPARO_S - 1, agora=10_000.0)[0]
