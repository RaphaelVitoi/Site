"""Rastro durável das chamadas da ponte Fleuma: o corpo é efêmero, o arquivo não."""

from __future__ import annotations

import json
from pathlib import Path

from engine import fleuma_mcp_server as servidor


def test_rastro_grava_uma_linha_jsonl_por_chamada(tmp_path: Path, monkeypatch) -> None:
    rastro = tmp_path / "hm2" / "fleuma_pulses.jsonl"
    monkeypatch.setattr(servidor, "RASTRO", rastro)

    servidor._registrar_rastro("fleuma_contract", {"objective": "x"}, '{"ok": true}', 12.3)
    servidor._registrar_rastro("fleuma_pulse", {"objective": "y"}, '{"verdict": "FALHOU"}', 900.0)

    linhas = [json.loads(linha) for linha in rastro.read_text(encoding="utf-8").splitlines()]
    assert [linha["tool"] for linha in linhas] == ["fleuma_contract", "fleuma_pulse"]
    assert linhas[1]["ms"] == 900.0
    assert all("ts" in linha and "entrada" in linha and "saida" in linha for linha in linhas)


def test_rastro_de_falha_de_disco_nao_derruba_a_ferramenta(tmp_path: Path, monkeypatch) -> None:
    # Caminho invalido no Windows (nome com ':' fora da unidade) forçaria OSError.
    monkeypatch.setattr(servidor, "RASTRO", tmp_path / "nao:valido" / "x.jsonl")
    servidor._registrar_rastro("fleuma_status", {}, "{}", 1.0)  # nao levanta


def test_status_real_deixa_rastro(tmp_path: Path, monkeypatch) -> None:
    rastro = tmp_path / "fleuma_pulses.jsonl"
    monkeypatch.setattr(servidor, "RASTRO", rastro)
    saida = servidor.fleuma_status()
    assert json.loads(saida)["roster"][0] == "phlegma"
    linha = json.loads(rastro.read_text(encoding="utf-8").strip())
    assert linha["tool"] == "fleuma_status"
    assert "phlegma" in linha["saida"]
