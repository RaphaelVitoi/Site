"""Amostragem declarada de TTFB e degradação de perfil no gate CWV.

MEDIDO EM 2026-12-07. O gate media UMA navegação por commit. No mesmo alvo e
na mesma máquina, a primeira requisição após idle deu:

    :9223 -> 11032 / 304 / 128 / 208 / 188 ms
    :9226 ->   644 / 159 / 161 / 198 / 155 ms
    curl  ->  0,73 s na primeira, ~0,16 s nas seguintes

O pico não era o app: era o aquecimento do instrumento e, no fallback, a carga
de abas e extensões do perfil Admin. Uma navegação única transformava esse pico
em veredito — o gate chegou a reprovar com TTFB 1919 ms logo após o perfil
Measure ter estabilizado em 155–198 ms em quatro medições seguidas.

A correção tem duas partes, e nenhuma esconde medição ruim:

1. o probe coleta N navegações, publica TODAS em `samples` e usa a MEDIANA no
   campo `runtime`. Mediana não é "melhor amostra" nem média disfarçada;
2. o gate declara quando mediu fora do perfil Measure (`:9226`), porque o
   fallback não é equivalente ao perfil isolado.

Este módulo guarda os dois contratos. O teste funcional só roda quando há CDP
em :9226; sem navegador, os testes estáticos continuam protegendo o código.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import socket
import statistics
import subprocess  # noqa: S404  # Record-Id: registro-2026-10-19-saneamento-linters-markdown-e-conformidade-tipagem

import pytest

RAIZ = Path(__file__).resolve().parent.parent
GATE = RAIZ / "scripts" / "ops" / "cwv_gate.ps1"
PROBE = RAIZ / "scripts" / "ops" / "runtime_quality_probe.mjs"


@pytest.fixture(scope="module")
def gate_texto() -> str:
    assert GATE.is_file(), f"portao nao encontrado em {GATE}"
    return GATE.read_text(encoding="utf-8-sig")


@pytest.fixture(scope="module")
def probe_texto() -> str:
    assert PROBE.is_file(), f"probe nao encontrado em {PROBE}"
    return PROBE.read_text(encoding="utf-8")


def _cdp_ativo(porta: int = 9226) -> bool:
    with socket.socket() as sock:
        sock.settimeout(0.4)
        return sock.connect_ex(("127.0.0.1", porta)) == 0


def test_probe_coleta_amostras_e_publica_mediana(probe_texto: str):
    """Nenhuma amostra pode ser descartada em silencio a favor de uma unica leitura."""
    assert "--samples" in probe_texto, "o probe perdeu a opcao de amostragem multipla."
    assert "samplesRequested" in probe_texto, "a variavel de amostragem sumiu do probe."
    assert "samplesRequested > 10" in probe_texto, (
        "a quantidade de amostras precisa ser limitada; caso contrario um valor invalido poderia gerar zero navegacoes."
    )
    assert "function median(" in probe_texto, "a mediana sumiu do probe."
    assert "samples.push(" in probe_texto, "as amostras nao estao sendo preservadas."
    assert "sampleCount: samplesRequested" in probe_texto, (
        "o artefato deixou de declarar quantas navegacoes compuseram o veredito."
    )
    assert "result = { runtime, axe, samples, sampleCount: samplesRequested }" in probe_texto, (
        "o contrato do probe deve manter runtime/axe e acrescentar as amostras."
    )
    chaves = ("lcpMs", "cls", "eventLatencyMs", "ttfbMs", "longTaskBlockingMs", "maxHeapMb")
    for chave in chaves:
        assert f'"{chave}"' in probe_texto or f"{chave}:" in probe_texto


def test_probe_valida_identidade_em_toda_amostra(probe_texto: str):
    """Aquecimento nao pode medir a pagina de erro do Chrome em silencio."""
    assert "await confirmarDocumento(client, sessionId, target);" in probe_texto, (
        "a checagem de identidade saiu do loop de amostragem. "
        "Uma navegacao de aquecimento poderia then medir ERR_CONNECTION_REFUSED."
    )
    assert "navegacao.errorText" in probe_texto
    assert "erroChrome" in probe_texto


def test_gate_pede_amostragem_e_a_declara(gate_texto: str):
    """O veredito precisa dizer que vem de mediana, nao de uma leitura unica."""
    assert "[int]$CwvSampleCount = 5" in gate_texto
    assert "--samples $CwvSampleCount" in gate_texto, "o gate nao repassou a amostragem ao probe."
    assert "[AMOSTRAGEM]" in gate_texto
    assert "mediana de $CwvSampleCount navegacoes" in gate_texto
    assert "CdpSamples" in gate_texto, "as amostras brutas nao chegaram ao artefato JSON."
    assert "CdpSampleCount" in gate_texto, "a quantidade de amostras precisa sobreviver ao artefato, nao so ao console."
    assert "**CDP:** $cdpResumoMarkdown" in gate_texto, "o relatorio markdown precisa declarar a porta e a amostragem."


def test_fallback_de_perfil_e_declarado_com_causa_e_acao(gate_texto: str):
    """Cair para :9223 nao pode ser tratado como medicao equivalente a :9226."""
    assert "$cdpFallback = $cdpActive -and ($cdpPort -ne $CdpPorts[0])" in gate_texto
    assert "FALLBACK em" in gate_texto
    assert "cwv.perfil" in gate_texto, "a degradação de perfil nao gera finding."
    assert "-Perfil Measure" in gate_texto, "a acao recomendada nao diz como restaurar o perfil isolado."
    assert "CdpFallback" in gate_texto


@pytest.mark.suite_amarela
@pytest.mark.skipif(
    not _cdp_ativo() or bool(os.environ.get("PYTEST_XDIST_WORKER")),
    reason="perfil Measure (:9226) ausente ou suite xdist com CDP concorrente",
)
def test_mediana_e_exata_e_todas_as_amostras_sao_publicadas():
    """Contra-prova real: um pico de aquecimento nao altera o veredito, mas aparece."""
    resultado = subprocess.run(
        ["node", str(PROBE), "--cdp", "http://127.0.0.1:9226", "--url", "http://localhost:3000", "--samples", "3"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=90,
        check=False,
    )
    assert resultado.returncode == 0, resultado.stderr
    dados = json.loads(resultado.stdout)
    assert "error" not in dados, dados.get("error")

    amostras = dados["samples"]
    assert dados["sampleCount"] == 3
    assert len(amostras) == 3
    valores = [amostra["ttfbMs"] for amostra in amostras]
    assert all(isinstance(valor, (int, float)) for valor in valores)
    assert dados["runtime"]["ttfbMs"] == pytest.approx(statistics.median(valores))

    # Nenhuma amostra e suprimida: o maior valor continua no artefato.
    assert max(valores) in valores
    assert dados["runtime"]["lcpMs"] is not None
    assert dados["axe"]["violations"] == 0
