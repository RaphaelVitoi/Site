"""Gate A do pulso fluido: P0 imutavel, bifurcacao de KV cache e fechamento deterministico."""

from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Any

import pytest

from engine.fleuma_pulse import (
    VERDICT_FALHOU,
    VERDICT_FRAGIL,
    VERDICT_SUCESSO,
    PulseError,
    _assert_no_test_weakening,
    build_target_lock,
    run_pulse,
)

EDIT = {"arquivo": "mod.py", "search": "    return a - b", "replace": "    return a + b"}


class FluidResponse:
    def __init__(
        self,
        text: str,
        *,
        tier: str = "gemini",
        raw_parts: list[dict[str, Any]] | None = None,
        key_sha8: str = "deadbeef",
    ) -> None:
        self.text = text
        self.tier = tier
        self.model = "gemini-3.5-flash-lite"
        self.raw_parts = (
            raw_parts
            if raw_parts is not None
            else [{"text": "pensamento", "thought": True, "thoughtSignature": "sig-abc"}]
        )
        self.key_sha8 = key_sha8
        self.usage: dict[str, Any] = {}
        self.finish_reason = "STOP"


class FluidFakeClient:
    """Cliente hermetico: devolve respostas roteirizadas e registra os kwargs de cada chamada."""

    def __init__(self, respostas: list[Any], *, tier: str = "gemini") -> None:
        self.respostas = list(respostas)
        self.calls: list[dict[str, Any]] = []
        self.tier = tier

    async def pulse(self, agent_role: str, prompt: str, system: str = "", **kwargs: Any) -> FluidResponse:
        self.calls.append({"role": agent_role, "prompt": prompt, "system": system, **kwargs})
        valor = self.respostas.pop(0)
        text = valor if isinstance(valor, str) else json.dumps(valor)
        return FluidResponse(text, tier=self.tier, key_sha8=f"k{len(self.calls):07d}")


def _make_repo(tmp_path: Path) -> Path:
    (tmp_path / "mod.py").write_text("def soma(a, b):\n    return a - b\n", encoding="utf-8")
    (tmp_path / "outro.py").write_text("VALOR = 1\n", encoding="utf-8")
    return tmp_path


def _proof(ok: bool = True) -> list[str]:
    code = "import mod; assert mod.soma(5,3)==8" if ok else "raise SystemExit(1)"
    return [sys.executable, "-c", code]


def _contract(repo: Path, *, proof_ok: bool = True, files: list[str] | None = None) -> Any:
    return build_target_lock(repo, files or ["mod.py"], "corrigir soma para somar", _proof(proof_ok))


def _ida(
    edits: list[dict[str, Any]],
    *,
    antevisao: float = 0.9,
    foco: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    return {
        "v1_phlegma": {"invariante": "soma(a,b)==a+b", "criterio_de_sucesso": "prova passa"},
        "v2_scintilla": {"foco": foco or [{"arquivo": "mod.py", "linhas": [1, 2]}], "resumo": "soma"},
        "v3_acies": {
            "diagnostico": "sinal trocado",
            "causa_raiz": "return a - b",
            "edge_cases": ["negativos"],
            "invariantes": ["soma(a,b)==a+b"],
            "antevisao": antevisao,
            "plano": "trocar - por +",
        },
        "v4_cauter": {"edits": edits, "resumo": "incisao"},
        "v6_cinis_candidata": {
            "tipo": "teste_regressao",
            "resumo": "soma coberta",
            "conteudo": "assert soma(5,3)==8",
            "arquivo_sugerido": "",
        },
    }


def _volta(*, aprova: bool = True) -> dict[str, Any]:
    return {
        "v5_crux": {
            "aprova": aprova,
            "veredito_sugerido": "SUCESSO" if aprova else "FRAGIL",
            "motivo": "auditoria independente",
        },
        "v6_cinis": {
            "cinza_fertil": {
                "tipo": "teste_regressao",
                "resumo": "fork ok",
                "conteudo": "assert",
                "arquivo_sugerido": "",
            },
            "devolutorio": {"mudou": [], "verificado": ["fork ok"], "nao_verificado": [], "resta": []},
        },
    }


@pytest.mark.asyncio
async def test_p0_identico_byte_a_byte_entre_ida_e_volta(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    contract = _contract(repo, files=["outro.py", "mod.py"])
    fake = FluidFakeClient([_ida([EDIT]), _volta()])

    result = await run_pulse(contract, fake, crux_mode="fork")

    assert result.verdict == VERDICT_SUCESSO
    ida, volta = fake.calls[0], fake.calls[-1]
    assert ida["system"] == volta["system"]
    assert contract.objective not in ida["system"]
    assert "Antevisao" not in ida["system"]
    assert "Prova:" not in ida["system"]
    # Target Lock em ordem lexicografica, independente da ordem de entrada.
    assert ida["system"].index("mod.py") < ida["system"].index("outro.py")
    assert ida["thinking_level"] == volta["thinking_level"]


@pytest.mark.asyncio
async def test_volta_nao_carrega_historico_nem_thought_signature(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    fake = FluidFakeClient([_ida([EDIT]), _volta()])

    await run_pulse(_contract(repo), fake, crux_mode="fork")

    volta = fake.calls[-1]
    assert volta["role"] == "crux"
    assert volta["contents"] is None
    assert "thoughtSignature" not in json.dumps(volta)


@pytest.mark.asyncio
async def test_reparo_reenvia_thought_signature_so_no_gemini(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    reparo = {"v1_phlegma": {"invariante": "i", "criterio_de_sucesso": "c"}, "v4_cauter": {"edits": []}}

    fake_gem = FluidFakeClient([_ida([EDIT]), reparo], tier="gemini")
    await run_pulse(_contract(repo, proof_ok=False), fake_gem)
    contents = fake_gem.calls[1]["contents"]
    assert isinstance(contents, list)
    assert contents[1]["role"] == "model"
    assert contents[1]["parts"][0]["thoughtSignature"] == "sig-abc"

    fake_or = FluidFakeClient([_ida([EDIT]), reparo], tier="openrouter")
    await run_pulse(_contract(repo, proof_ok=False), fake_or)
    assert fake_or.calls[1]["contents"] is None


@pytest.mark.asyncio
async def test_via_seca_fecha_em_uma_chamada_e_fork_em_duas(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    seco = FluidFakeClient([_ida([EDIT])])
    result = await run_pulse(_contract(repo), seco, crux_mode="deterministic")
    assert result.verdict == VERDICT_SUCESSO
    assert len(seco.calls) == 1

    (tmp_path / "mod.py").write_text("def soma(a, b):\n    return a - b\n", encoding="utf-8")
    auto = FluidFakeClient([_ida([EDIT])])
    result_auto = await run_pulse(_contract(repo), auto, crux_mode="auto")
    assert result_auto.verdict == VERDICT_SUCESSO
    assert len(auto.calls) == 1

    (tmp_path / "mod.py").write_text("def soma(a, b):\n    return a - b\n", encoding="utf-8")
    fork = FluidFakeClient([_ida([EDIT]), _volta()])
    await run_pulse(_contract(repo), fork, crux_mode="fork")
    assert len(fork.calls) == 2


@pytest.mark.asyncio
async def test_fork_veta_e_reverte(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    original = (repo / "mod.py").read_text(encoding="utf-8")
    fake = FluidFakeClient([_ida([EDIT]), _volta(aprova=False)])

    result = await run_pulse(_contract(repo), fake, crux_mode="fork")

    assert result.verdict == VERDICT_FRAGIL
    assert result.rolled_back is True
    assert (repo / "mod.py").read_text(encoding="utf-8") == original


@pytest.mark.asyncio
async def test_aborto_nao_chama_cinis_extra(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)

    baixa = FluidFakeClient([_ida([EDIT], antevisao=0.1)])
    r1 = await run_pulse(_contract(repo), baixa)
    assert r1.verdict == VERDICT_FRAGIL
    assert [c["role"] for c in baixa.calls] == ["phlegma"]

    vazia = FluidFakeClient([_ida([])])
    r2 = await run_pulse(_contract(repo), vazia)
    assert r2.verdict == VERDICT_FRAGIL
    assert [c["role"] for c in vazia.calls] == ["phlegma"]

    vermelha = FluidFakeClient(
        [_ida([EDIT]), {"v1_phlegma": {"invariante": "i", "criterio_de_sucesso": "c"}, "v4_cauter": {"edits": []}}]
    )
    r3 = await run_pulse(_contract(repo, proof_ok=False), vermelha)
    assert r3.verdict == VERDICT_FALHOU
    assert "cinis" not in [c["role"] for c in vermelha.calls]
    assert any(t["node"] == "cinis:deterministico" for t in r3.timeline)


@pytest.mark.asyncio
async def test_sticky_key_da_ida_chega_a_volta_com_o_mesmo_sha8(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    fake = FluidFakeClient([_ida([EDIT]), _volta()])

    await run_pulse(_contract(repo), fake, crux_mode="fork")

    assert fake.calls[0]["sticky_key"] is None
    assert fake.calls[-1]["sticky_key"] == "k0000001"


def _assert_mesmo_prefixo(calls: list[dict[str, Any]]) -> None:
    """Só o turno user/contents pode variar: P0, schema, thinking, teto e sticky são fixos."""
    assert len(calls) >= 2
    primeiro = calls[0]
    assert primeiro["sticky_key"] is None
    for chamada in calls[1:]:
        assert chamada["system"] == primeiro["system"]
        assert chamada["response_schema"] == primeiro["response_schema"]
        assert chamada["thinking_level"] == primeiro["thinking_level"]
        assert chamada["max_tokens"] == primeiro["max_tokens"]
        assert chamada["sticky_key"] == "k0000001"


@pytest.mark.asyncio
async def test_generation_config_identico_entre_ida_reparo_e_volta(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)

    fork = FluidFakeClient([_ida([EDIT]), _volta()])
    await run_pulse(_contract(repo), fork, crux_mode="fork")
    _assert_mesmo_prefixo(fork.calls)

    (tmp_path / "mod.py").write_text("def soma(a, b):\n    return a - b\n", encoding="utf-8")
    reparo = FluidFakeClient([_ida([EDIT]), {"v4_cauter": {"edits": []}}])
    await run_pulse(_contract(repo, proof_ok=False), reparo)
    _assert_mesmo_prefixo(reparo.calls)


def test_guarda_intercepta_enfraquecimento_de_teste() -> None:
    normalized = {"tests/test_x.py": "def test_a():\n    assert soma(1, 2) == 3\n"}
    sem_assert = {"tests/test_x.py": "def test_a():\n    pass\n"}
    with pytest.raises(PulseError, match="enfraquece"):
        _assert_no_test_weakening(["tests/test_x.py"], normalized, sem_assert, "corrigir soma")

    com_skip = {"tests/test_x.py": "import pytest\ndef test_a():\n    pytest.skip('x')\n    assert soma(1, 2) == 3\n"}
    with pytest.raises(PulseError, match="enfraquece"):
        _assert_no_test_weakening(["tests/test_x.py"], normalized, com_skip, "corrigir soma")
    _assert_no_test_weakening(["tests/test_x.py"], normalized, com_skip, "desativar teste instavel por skip")
