"""Testes hermeticos do motor de pulso Fleuma (sem rede, sem LLM real)."""

from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Any, cast

import pytest

from engine.fleuma_pulse import (
    ROSTER,
    VERDICT_FALHOU,
    VERDICT_FRAGIL,
    VERDICT_SUCESSO,
    PulseContractError,
    _PulseLock,
    build_target_lock,
    run_pulse,
)


async def run_pulse_legacy(*args: Any, **kwargs: Any) -> Any:
    """Os testes abaixo guardam o pipeline serial de 6 nos (modo legado)."""
    return await run_pulse(*args, mode="legacy", **kwargs)


class FakeResponse:
    def __init__(self, text: str, tier: str = "fake", model: str = "fake-model") -> None:
        self.text = text
        self.tier = tier
        self.model = model


class FakeClient:
    def __init__(self, responses: dict[str, Any], *, clock: Any = None, step: float = 0.0) -> None:
        self.responses = responses
        self.calls: list[str] = []
        self.clock = clock
        self.step = step

    async def pulse(self, agent_role: str, prompt: str, system: str = "", **kwargs: Any) -> FakeResponse:
        self.calls.append(agent_role)
        if self.clock is not None and self.step:
            self.clock.t += self.step
        value: Any = self.responses[agent_role]
        text = cast(str, value(prompt) if callable(value) else value)
        return FakeResponse(text)


def _responses(
    *,
    antevisao: float = 0.9,
    edit: dict[str, Any] | None = None,
    crux_aprova: bool = True,
) -> dict[str, Any]:
    default_edit = {
        "arquivo": "mod.py",
        "search": "    return a - b",
        "replace": "    return a + b",
    }
    return {
        "phlegma": json.dumps({"invariante": "soma(a,b)==a+b", "criterio_de_sucesso": "teste de soma passa"}),
        "scintilla": json.dumps(
            {
                "foco": [{"arquivo": "mod.py", "linhas": [1, 2], "simbolos": ["soma"], "callers": [], "testes": []}],
                "resumo": "funcao soma em mod.py",
            }
        ),
        "acies": json.dumps(
            {
                "diagnostico": "sinal trocado",
                "causa_raiz": "return a - b",
                "edge_cases": ["negativos"],
                "invariantes": ["soma(a,b)==a+b"],
                "antevisao": antevisao,
                "plano": "trocar - por +",
            }
        ),
        "cauter": json.dumps({"edits": [edit or default_edit], "resumo": "troca de sinal"}),
        "crux": json.dumps(
            {"aprova": crux_aprova, "veredito_sugerido": "SUCESSO" if crux_aprova else "FALHOU", "motivo": "auditoria"}
        ),
        "cinis": json.dumps(
            {
                "cinza_fertil": {
                    "tipo": "teste_regressao",
                    "resumo": "soma coberta",
                    "conteudo": "assert soma(5,3)==8",
                    "arquivo_sugerido": None,
                },
                "devolutorio": {
                    "mudou": [],
                    "verificado": ["prova passou"],
                    "nao_verificado": [],
                    "resta": [],
                },
            }
        ),
    }


def _make_repo(tmp_path: Path) -> Path:
    (tmp_path / "mod.py").write_text("def soma(a, b):\n    return a - b\n", encoding="utf-8")
    (tmp_path / "outro.py").write_text("VALOR = 1\n", encoding="utf-8")
    return tmp_path


def _proof(ok: bool = True) -> list[str]:
    code = "import mod; assert mod.soma(5,3)==8" if ok else "raise SystemExit(1)"
    return [sys.executable, "-c", code]


def _contract(repo: Path, *, proof_ok: bool = True, budget_s: float = 30.0) -> Any:
    return build_target_lock(
        repo,
        ["mod.py"],
        "corrigir soma para somar",
        _proof(proof_ok),
        budget_s=budget_s,
    )


@pytest.mark.parametrize(
    ("files", "objective", "proof_argv", "budget_s"),
    [
        pytest.param(["../fora.py"], "x", _proof(), None, id="escape-relativo"),
        pytest.param(["{repo}/mod.py"], "x", _proof(), None, id="caminho-absoluto"),
        pytest.param(["nao_existe.py"], "x", _proof(), None, id="arquivo-inexistente"),
        pytest.param(["mod.py"] * 5, "x", _proof(), None, id="excesso-de-arquivos"),
        pytest.param(["mod.py"], "", _proof(), None, id="objetivo-vazio"),
        pytest.param(["mod.py"], "x", _proof(), 5.0, id="orcamento-abaixo-do-minimo"),
        pytest.param(["mod.py"], "x", _proof(), 120.0, id="orcamento-acima-do-maximo"),
        pytest.param(["mod.py"], "x", [], None, id="prova-vazia"),
    ],
)
def test_contract_rejects_escape_excess_and_bad_budget(
    tmp_path: Path,
    files: list[str],
    objective: str,
    proof_argv: list[str],
    budget_s: float | None,
) -> None:
    repo = _make_repo(tmp_path)
    resolved = [item.replace("{repo}", str(repo)) for item in files]
    opcoes = {} if budget_s is None else {"budget_s": budget_s}
    with pytest.raises(PulseContractError):
        build_target_lock(repo, resolved, objective, proof_argv, **opcoes)


@pytest.mark.asyncio
async def test_pulse_success_applies_edit_and_runs_six_nodes(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    client = FakeClient(_responses())
    result = await run_pulse_legacy(_contract(repo), client)
    data = result.to_dict()
    assert data["verdict"] == VERDICT_SUCESSO
    assert data["changed_files"] == ["mod.py"]
    assert data["rolled_back"] is False
    assert data["error"] is None
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a + b\n"
    assert (repo / "outro.py").read_text(encoding="utf-8") == "VALOR = 1\n"
    assert client.calls == list(ROSTER)
    assert [item["node"] for item in data["timeline"]] == list(ROSTER)
    assert set(data["devolutorio"]) == {"mudou", "verificado", "nao_verificado", "resta"}
    assert data["devolutorio"]["mudou"] == ["mod.py"]
    assert data["cinza_fertil"]["tipo"] == "teste_regressao"
    assert data["schema"] == "fleuma-pulse/v1"


@pytest.mark.asyncio
async def test_pulse_proof_failure_rolls_back(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    original = (repo / "mod.py").read_text(encoding="utf-8")
    client = FakeClient(_responses())
    result = await run_pulse_legacy(_contract(repo, proof_ok=False), client)
    assert result.verdict == VERDICT_FALHOU
    assert result.rolled_back is True
    assert result.changed_files == []
    assert (repo / "mod.py").read_text(encoding="utf-8") == original
    assert result.devolutorio["mudou"] == []
    assert "crux" not in client.calls  # prova vermelha encerra antes da auditoria LLM


@pytest.mark.asyncio
async def test_pulse_repara_incisao_com_prova_vermelha(tmp_path: Path) -> None:
    """Prova vermelha volta ao Cauter com o erro real; a 2a incisao fecha verde."""
    repo = _make_repo(tmp_path)
    tentativas = {"n": 0}

    def cauter(prompt: str) -> str:
        tentativas["n"] += 1
        if tentativas["n"] == 1:
            return json.dumps(
                {
                    "edits": [{"arquivo": "mod.py", "search": "    return a - b", "replace": "    return a * b"}],
                    "resumo": "errado",
                }
            )
        assert "FALHOU na tentativa anterior" in prompt
        assert "    return a * b" in prompt  # o conteudo ja editado e o insumo
        return json.dumps(
            {
                "edits": [{"arquivo": "mod.py", "search": "    return a * b", "replace": "    return a + b"}],
                "resumo": "corrigido",
            }
        )

    respostas = _responses()
    respostas["cauter"] = cauter
    result = await run_pulse_legacy(_contract(repo), FakeClient(respostas))
    assert result.verdict == VERDICT_SUCESSO
    assert result.changed_files == ["mod.py"]
    assert result.rolled_back is False
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a + b\n"
    assert tentativas["n"] == 2


@pytest.mark.asyncio
async def test_pulse_reparo_esgotado_reverte(tmp_path: Path) -> None:
    """Duas incisões erradas: o reparo esgota e o rollback continua sendo o piso."""
    repo = _make_repo(tmp_path)
    original = (repo / "mod.py").read_text(encoding="utf-8")

    def cauter(_prompt: str) -> str:
        atual = (repo / "mod.py").read_text(encoding="utf-8")
        if "a - b" in atual:
            troca = {"search": "    return a - b", "replace": "    return a * b"}
        else:
            troca = {"search": "    return a * b", "replace": "    return a - c"}
        return json.dumps({"edits": [{"arquivo": "mod.py", **troca}], "resumo": "errado de novo"})

    respostas = _responses()
    respostas["cauter"] = cauter
    result = await run_pulse_legacy(_contract(repo), FakeClient(respostas))
    assert result.verdict == VERDICT_FALHOU
    assert result.rolled_back is True
    assert result.changed_files == []
    assert (repo / "mod.py").read_text(encoding="utf-8") == original


@pytest.mark.asyncio
async def test_pulse_reparo_que_anula_a_incisao_reverte(tmp_path: Path) -> None:
    """Reparo que desfaz a tentativa 1 nao pode deixar o disco sujo com veredito FRAGIL."""
    repo = _make_repo(tmp_path)
    original = (repo / "mod.py").read_text(encoding="utf-8")

    def cauter(_prompt: str) -> str:
        atual = (repo / "mod.py").read_text(encoding="utf-8")
        troca = (
            {"search": "    return a - b", "replace": "    return a * b"}
            if "a - b" in atual
            else {"search": "    return a * b", "replace": "    return a - b"}
        )
        return json.dumps({"edits": [{"arquivo": "mod.py", **troca}], "resumo": "anula"})

    respostas = _responses()
    respostas["cauter"] = cauter
    result = await run_pulse_legacy(_contract(repo), FakeClient(respostas))
    assert result.verdict == VERDICT_FALHOU
    assert result.rolled_back is True
    assert result.changed_files == []
    assert (repo / "mod.py").read_text(encoding="utf-8") == original


@pytest.mark.asyncio
async def test_pulse_reparo_sem_edits_reverte_a_incisao_anterior(tmp_path: Path) -> None:
    """Prova vermelha + reparo vazio: a tentativa 1 nao pode ficar no disco."""
    repo = _make_repo(tmp_path)
    original = (repo / "mod.py").read_text(encoding="utf-8")
    chamadas = {"n": 0}

    def cauter(_prompt: str) -> str:
        chamadas["n"] += 1
        if chamadas["n"] == 1:
            return json.dumps(
                {"edits": [{"arquivo": "mod.py", "search": "    return a - b", "replace": "    return a + b"}]}
            )
        return json.dumps({"edits": []})

    respostas = _responses()
    respostas["cauter"] = cauter
    result = await run_pulse_legacy(_contract(repo, proof_ok=False), FakeClient(respostas))
    assert result.verdict == VERDICT_FALHOU
    assert result.rolled_back is True
    assert result.changed_files == []
    assert (repo / "mod.py").read_text(encoding="utf-8") == original
    assert chamadas["n"] == 2


@pytest.mark.asyncio
async def test_pulse_crux_veto_rolls_back(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    original = (repo / "mod.py").read_text(encoding="utf-8")
    client = FakeClient(_responses(crux_aprova=False))
    result = await run_pulse_legacy(_contract(repo), client)
    assert result.verdict == VERDICT_FRAGIL
    assert result.rolled_back is True
    assert result.changed_files == []
    assert (repo / "mod.py").read_text(encoding="utf-8") == original
    assert result.error
    assert "vetou" in result.error


@pytest.mark.asyncio
async def test_pulse_low_anticipation_skips_incision(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    original = (repo / "mod.py").read_text(encoding="utf-8")
    client = FakeClient(_responses(antevisao=0.5))
    result = await run_pulse_legacy(_contract(repo), client)
    assert result.verdict == VERDICT_FRAGIL
    assert result.rolled_back is False
    assert result.changed_files == []
    assert (repo / "mod.py").read_text(encoding="utf-8") == original
    assert "cauter" not in client.calls
    assert result.nodes_called == ["phlegma", "scintilla", "acies", "cinis"]


@pytest.mark.asyncio
async def test_pulse_rejects_edit_outside_target_lock(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    edit = {"arquivo": "outro.py", "search": "VALOR = 1", "replace": "VALOR = 2"}
    client = FakeClient(_responses(edit=edit))
    result = await run_pulse_legacy(_contract(repo), client)
    assert result.verdict == VERDICT_FALHOU
    assert result.error
    assert "fora do Target Lock" in result.error
    assert (repo / "outro.py").read_text(encoding="utf-8") == "VALOR = 1\n"
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a - b\n"


@pytest.mark.asyncio
async def test_pulse_rejects_signature_change(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    edit = {
        "arquivo": "mod.py",
        "search": "def soma(a, b):\n    return a - b",
        "replace": "def soma(a, b, c=0):\n    return a + b + c",
    }
    client = FakeClient(_responses(edit=edit))
    result = await run_pulse_legacy(_contract(repo), client)
    assert result.verdict == VERDICT_FALHOU
    assert result.error
    assert "assinatura" in result.error
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a - b\n"


@pytest.mark.asyncio
async def test_pulse_rejects_ambiguous_search(tmp_path: Path) -> None:
    repo = tmp_path
    (repo / "mod.py").write_text(
        "def soma(a, b):\n    return a - b\n\ndef sub(a, b):\n    return a - b\n",
        encoding="utf-8",
    )
    client = FakeClient(_responses())
    result = await run_pulse_legacy(_contract(repo), client)
    assert result.verdict == VERDICT_FALHOU
    assert result.error
    assert "exatamente 1" in result.error
    assert (repo / "mod.py").read_text(encoding="utf-8").count("return a - b") == 2


@pytest.mark.asyncio
async def test_pulse_budget_exceeded_aborts_without_edits(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)

    class FakeClock:
        def __init__(self) -> None:
            self.t = 100.0

        def __call__(self) -> float:
            return self.t

    clock = FakeClock()
    client = FakeClient(_responses(), clock=clock, step=5.5)
    result = await run_pulse_legacy(_contract(repo, budget_s=10.0), client, clock=clock)
    assert result.verdict == VERDICT_FALHOU
    assert result.error
    assert "orcamento" in result.error
    assert "cauter" not in client.calls
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a - b\n"


@pytest.mark.asyncio
async def test_pulse_busy_lock_refuses_without_touching_repo(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    lock = _PulseLock(repo)
    lock.acquire()
    try:
        client = FakeClient(_responses())
        result = await run_pulse_legacy(_contract(repo), client)
    finally:
        lock.release()
    assert result.verdict == VERDICT_FRAGIL
    assert result.error
    assert "lock" in result.error
    assert client.calls == []
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a - b\n"


@pytest.mark.asyncio
async def test_pulse_cauter_recovers_from_truncated_json_with_compact_retry(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    responses = _responses()
    valid_cauter = responses["cauter"]
    attempts = 0

    def flaky_cauter(_prompt: str) -> str:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            return '{"edits": [{"arquivo": "mod.py", "search": "    return a - b"'  # truncado
        return valid_cauter

    responses["cauter"] = flaky_cauter
    client = FakeClient(responses)
    result = await run_pulse_legacy(_contract(repo), client)
    assert result.verdict == VERDICT_SUCESSO
    assert attempts == 2
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a + b\n"
