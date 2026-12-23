"""Testes hermeticos da ponte Fleuma (allowlist de prova + fachada + MCP)."""

from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Any

import pytest

from engine.fleuma_bridge import (
    BridgePolicyError,
    FleumaBridge,
    validate_proof_argv,
)
from engine.fleuma_pulse import VERDICT_SUCESSO


class FakeResponse:
    def __init__(self, text: str) -> None:
        self.text = text
        self.tier = "fake"
        self.model = "fake-model"
        self.key_sha8 = "deadbeef"
        self.raw_parts: list[dict[str, Any]] = []
        self.finish_reason = "STOP"
        self.usage: dict[str, Any] = {}


class FakeClient:
    def __init__(self) -> None:
        self.calls: list[str] = []

    async def pulse(self, agent_role: str, prompt: str, system: str = "", **kwargs: Any) -> FakeResponse:
        self.calls.append(agent_role)
        if agent_role == "phlegma":
            return FakeResponse(
                json.dumps(
                    {
                        "v1_phlegma": {"invariante": "soma(a,b)==a+b", "criterio_de_sucesso": "teste passa"},
                        "v2_scintilla": {"foco": [{"arquivo": "mod.py", "linhas": [1, 2]}], "resumo": "soma"},
                        "v3_acies": {
                            "diagnostico": "sinal trocado",
                            "causa_raiz": "return a - b",
                            "edge_cases": [],
                            "invariantes": ["soma"],
                            "antevisao": 0.9,
                            "plano": "trocar sinal",
                        },
                        "v4_cauter": {
                            "edits": [
                                {"arquivo": "mod.py", "search": "    return a - b", "replace": "    return a + b"}
                            ],
                            "resumo": "troca",
                        },
                        "v6_cinis_candidata": {
                            "tipo": "teste_regressao",
                            "resumo": "ok",
                            "conteudo": "assert",
                            "arquivo_sugerido": "",
                        },
                    }
                )
            )
        return FakeResponse(
            json.dumps(
                {
                    "v5_crux": {"aprova": True, "veredito_sugerido": "SUCESSO", "motivo": "ok"},
                    "v6_cinis": {
                        "cinza_fertil": {
                            "tipo": "teste_regressao",
                            "resumo": "ok",
                            "conteudo": "assert",
                            "arquivo_sugerido": "",
                        },
                        "devolutorio": {"mudou": [], "verificado": [], "nao_verificado": [], "resta": []},
                    },
                }
            )
        )


def _repo(tmp_path: Path) -> Path:
    (tmp_path / "mod.py").write_text("def soma(a, b):\n    return a - b\n", encoding="utf-8")
    tests = tmp_path / "tests"
    tests.mkdir()
    (tests / "test_soma.py").write_text(
        "import mod\n\n\ndef test_soma():\n    assert mod.soma(5, 3) == 8\n",
        encoding="utf-8",
    )
    return tmp_path


def test_proof_allowlist_accepts_only_safe_argv(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    assert validate_proof_argv(["pytest", "tests/test_soma.py", "-q"], repo)[0] == "pytest"
    assert validate_proof_argv(["python", "-m", "pytest", "-q", "tests/test_soma.py"], repo)[0] == "python"
    assert validate_proof_argv(["ruff", "check", "mod.py"], repo)[0] == "ruff"
    assert validate_proof_argv(["python", "-m", "ruff", "check", "--no-cache", "mod.py"], repo)[0] == "python"
    for bad in (
        [],
        ["python", "-c", "print(1)"],
        ["python", "script.py"],
        ["pytest", "-p", "evil", "tests/test_soma.py"],
        ["pytest", "../fora.py"],
        ["pytest", "C:/Windows/win.ini"],
        ["pytest", "-k", "a;b"],
        ["ruff", "format", "mod.py"],
        ["bash", "-c", "ls"],
        ["pytest", "nao_existe.py"],
    ):
        with pytest.raises(BridgePolicyError):
            validate_proof_argv(bad, repo)


def test_cli_check_enforces_same_proof_allowlist(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """O CLI da casa nao pode aceitar a prova que a ponte recusa (sem shell)."""
    from scripts.ops.fleuma_pulse import main as cli_main

    repo = _repo(tmp_path)
    base = ["--repo", str(repo), "--objective", "x", "--target-lock", "mod.py", "--check"]
    assert cli_main([*base, "--proof-cmd", '["bash", "-c", "ls"]']) == 4
    allowed = json.dumps([sys.executable, "-m", "pytest", "-q", "tests/test_soma.py"])
    assert cli_main([*base, "--proof-cmd", allowed]) == 0


def test_bridge_contract_and_status_are_llm_free(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    bridge = FleumaBridge(repo_root=repo)
    contract = bridge.contract(
        "corrigir soma",
        ["mod.py"],
        [sys.executable, "-m", "pytest", "-q", "tests/test_soma.py"],
        budget_s=30.0,
    )
    assert contract["target_lock"] == ["mod.py"]
    assert contract["orcamento_s"] == 30.0
    status = bridge.status()
    assert status["schema"] == "fleuma-bridge/v1"
    assert status["roster"] == ["phlegma", "scintilla", "acies", "cauter", "crux", "cinis"]
    assert status["policy"]["max_arquivos"] == 4


def test_bridge_rejects_more_than_four_files(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    for i in range(4):
        (repo / f"extra{i}.py").write_text("x = 1\n", encoding="utf-8")
    bridge = FleumaBridge(repo_root=repo)
    with pytest.raises(BridgePolicyError):
        bridge.contract(
            "x",
            ["mod.py", "extra0.py", "extra1.py", "extra2.py", "extra3.py"],
            [sys.executable, "-m", "pytest", "-q", "tests/test_soma.py"],
        )


@pytest.mark.asyncio
async def test_bridge_pulse_end_to_end_with_fake_llm(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    client = FakeClient()
    bridge = FleumaBridge(repo_root=repo, client=client)
    result = await bridge.pulse_async(
        "corrigir soma",
        ["mod.py"],
        [sys.executable, "-m", "pytest", "-q", "--no-cov", "tests/test_soma.py"],
        budget_s=45.0,
    )
    assert result["verdict"] == VERDICT_SUCESSO
    assert result["changed_files"] == ["mod.py"]
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a + b\n"
    # Micro-patch limpo: via seca da Diastole, uma unica chamada HTTP (Sistole).
    assert client.calls == ["phlegma"]


@pytest.mark.asyncio
async def test_mcp_tools_expose_bridge(tmp_path: Path) -> None:
    from engine import fleuma_mcp_server as mcp_mod

    repo = _repo(tmp_path)
    mcp_mod._bridge = FleumaBridge(repo_root=repo, client=FakeClient())
    status = json.loads(mcp_mod.fleuma_status())
    assert status["service"] == "fleuma-bridge"
    contract = json.loads(
        mcp_mod.fleuma_contract(
            "corrigir soma",
            ["mod.py"],
            [sys.executable, "-m", "pytest", "-q", "tests/test_soma.py"],
        )
    )
    assert contract["target_lock"] == ["mod.py"]
    refused = json.loads(mcp_mod.fleuma_contract("x", ["mod.py"], ["bash", "-c", "ls"]))
    assert refused["ok"] is False
    result = json.loads(
        await mcp_mod.fleuma_pulse(
            "corrigir soma",
            ["mod.py"],
            [sys.executable, "-m", "pytest", "-q", "--no-cov", "tests/test_soma.py"],
        )
    )
    assert result["verdict"] == VERDICT_SUCESSO
