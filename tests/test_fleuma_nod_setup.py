"""Testes hermeticos do setup da casa Nod da Equipe Fleuma (sem tocar no app real)."""

from __future__ import annotations

import hashlib
import json
from typing import Any

import pytest

from scripts.ops import fleuma_nod_setup as setup


class FakeNodApi:
    """Motor Nod em memoria com o subconjunto de rotas usado pelo setup."""

    def __init__(self) -> None:
        self.apps: list[dict[str, Any]] = []
        self.proposals: dict[str, dict[str, Any]] = {}
        self.skills: dict[str, dict[str, Any]] = {}
        self.bots: list[dict[str, Any]] = [
            {
                "id": "bot-phlegma",
                "name": "Phlegma",
                "job": "",
                "instructions": "",
                "avatar": "clay:fox:pink",
                "model": {"effort": "medium", "modelId": "modelo-x", "connectionId": "conn-1"},
            }
        ]
        self.bot_patches: list[tuple[str, dict[str, Any]]] = []
        self.calls: list[tuple[str, str]] = []
        self._seq = 0

    @staticmethod
    def _hash(text: str) -> str:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    def _preview(self, text: str) -> dict[str, Any]:
        name = "sota-delegation"
        preview_hash = self._hash(text)
        existing = self.skills.get(name)
        if existing is not None:
            if existing["hash"] == preview_hash:
                raise setup.NodApiError(
                    "POST", "/api/memory/added-skills/preview", 409, "This skill is already added as it is."
                )
            composite = self._hash(f"{preview_hash}:{existing['hash']}")
            return {
                "name": name,
                "description": "desc",
                "body": text,
                "source": "Pasted in Settings",
                "hash": composite,
                "replaces": {"body": existing["text"], "description": "desc", "source": "Pasted in Settings"},
                "leftOut": [],
                "notes": [],
                "warnings": [],
            }
        return {
            "name": name,
            "description": "desc",
            "body": text,
            "source": "Pasted in Settings",
            "hash": preview_hash,
            "leftOut": [],
            "notes": [],
            "warnings": [],
        }

    def request(self, method: str, path: str, body: dict[str, Any] | None = None, *, timeout: float = 30.0) -> Any:
        self.calls.append((method, path))
        if method == "GET" and path == "/api/state":
            return {"bots": [dict(bot) for bot in self.bots]}
        if method == "PATCH" and path.startswith("/api/bots/"):
            bot_id = path.rsplit("/", 1)[-1]
            assert body is not None
            self.bot_patches.append((bot_id, dict(body)))
            for bot in self.bots:
                if bot["id"] == bot_id:
                    bot.update(body)
                    return dict(bot)
            raise setup.NodApiError(method, path, 404, "This bot was removed.")
        if method == "GET" and path == "/api/apps":
            return [dict(app) for app in self.apps]
        if method == "POST" and path == "/api/apps/mcp":
            assert body is not None
            self._seq += 1
            pid = f"prop-{self._seq}"
            self.proposals[pid] = dict(body)
            return {"id": pid, "name": body["name"]}
        if method == "POST" and path.startswith("/api/apps/discovery/") and path.endswith("/complete"):
            pid = path.split("/")[4]
            assert body is not None
            proposal = self.proposals.pop(pid)
            assert body["token"]
            assert body["accountName"]
            self.apps.append(
                {
                    "slug": setup.mcp_service_name(proposal["endpoint"]),
                    "name": proposal["name"],
                    "status": "connected",
                    "canRename": True,
                    "accessPaths": [{"id": "path-1", "kind": "mcp", "endpoint": proposal["endpoint"]}],
                }
            )
            return {"ok": True, "continued": False}
        if method == "PATCH" and path.startswith("/api/apps/mcp/"):
            slug = path.rsplit("/", 1)[-1]
            assert body is not None
            for app in self.apps:
                if app["slug"] == slug:
                    app["name"] = body["name"]
                    return {"name": body["name"]}
            raise setup.NodApiError(method, path, 404, "This custom MCP server is unavailable.")
        if method == "GET" and path == "/api/memory":
            return {
                "addedSkills": [
                    {
                        "name": name,
                        "description": item["description"],
                        "body": item["text"],
                        "source": "Pasted in Settings",
                        "hash": item["hash"],
                        "inUse": True,
                    }
                    for name, item in self.skills.items()
                ]
            }
        if method == "POST" and path == "/api/memory/added-skills/preview":
            assert body is not None
            return self._preview(body["text"])
        if method == "POST" and path == "/api/memory/added-skills":
            assert body is not None
            preview = self._preview(body["text"])
            if preview["hash"] != body["hash"]:
                raise setup.NodApiError(method, path, 409, "The skill changed after you reviewed it.")
            self.skills[preview["name"]] = {
                "text": body["text"],
                "hash": self._hash(body["text"]),
                "description": preview["description"],
            }
            return {"added": preview["name"]}
        raise AssertionError(f"rota inesperada: {method} {path}")


def test_mcp_service_name_e_deterministico() -> None:
    assert setup.mcp_service_name() == setup.mcp_service_name(setup.GATEWAY_URL)
    assert setup.mcp_service_name().startswith("mcp-")
    assert len(setup.mcp_service_name()) == 28


def test_find_mcp_connection_por_endpoint_ou_slug() -> None:
    app = {
        "slug": setup.mcp_service_name(),
        "name": "fleuma-bridge",
        "accessPaths": [{"kind": "mcp", "endpoint": setup.GATEWAY_URL}],
    }
    assert setup.find_mcp_connection([app]) is app
    sem_endpoint = {"slug": setup.mcp_service_name(), "name": "outro", "accessPaths": []}
    assert setup.find_mcp_connection([sem_endpoint]) is sem_endpoint
    assert setup.find_mcp_connection([{"slug": "mcp-x", "accessPaths": []}]) is None


def test_check_relata_pendencia_sem_mexer_no_nod() -> None:
    api = FakeNodApi()
    resultado = setup.run_setup(api, apply=False)
    assert [item["state"] for item in resultado] == ["pendente", "pendente", "pendente"]
    assert api.apps == []
    assert api.skills == {}
    assert api.bot_patches == []
    assert all(method == "GET" or path.endswith("/preview") for method, path in api.calls)


def test_apply_registra_e_segunda_passada_converge() -> None:
    api = FakeNodApi()
    primeira = setup.run_setup(api, apply=True)
    assert [item["state"] for item in primeira] == ["aplicado", "aplicado", "aplicado"]
    assert len(api.apps) == 1
    assert api.apps[0]["name"] == "fleuma-bridge"
    assert api.apps[0]["accessPaths"][0]["endpoint"] == setup.GATEWAY_URL
    assert "sota-delegation" in api.skills
    segunda = setup.run_setup(api, apply=True)
    assert [item["state"] for item in segunda] == ["convergido", "convergido", "convergido"]
    assert len(api.apps) == 1
    assert len(api.skills) == 1
    assert len(api.bot_patches) == 1


def test_ensure_phlegma_bot_pendente_sem_mexer_no_nod() -> None:
    api = FakeNodApi()
    resultado = setup.ensure_phlegma_bot(api, apply=False)
    assert resultado["state"] == "pendente"
    assert api.bot_patches == []
    assert api.bots[0]["job"] == ""


def test_ensure_phlegma_bot_apply_converge_so_job_e_instructions() -> None:
    api = FakeNodApi()
    antes = dict(api.bots[0])
    aplicado = setup.ensure_phlegma_bot(api, apply=True)
    assert aplicado["state"] == "aplicado"
    assert len(api.bot_patches) == 1
    bot_id, body = api.bot_patches[0]
    assert bot_id == "bot-phlegma"
    assert set(body) == {"job", "instructions"}
    bot = api.bots[0]
    assert bot["job"] == setup.PHLEGMA_JOB
    assert bot["instructions"] == setup.PHLEGMA_INSTRUCTIONS
    assert bot["name"] == antes["name"]
    assert bot["avatar"] == antes["avatar"]
    assert bot["model"] == antes["model"]
    assert setup.ensure_phlegma_bot(api, apply=True)["state"] == "convergido"


def test_ensure_phlegma_bot_ausente_reporta_pendente() -> None:
    api = FakeNodApi()
    api.bots.clear()
    resultado = setup.ensure_phlegma_bot(api, apply=True)
    assert resultado["state"] == "pendente"
    assert "ausente" in resultado["detail"]
    assert api.bot_patches == []


def test_apply_atualiza_skill_existente() -> None:
    api = FakeNodApi()
    api.skills["sota-delegation"] = {
        "text": "conteudo antigo",
        "hash": FakeNodApi._hash("conteudo antigo"),
        "description": "desc",
    }
    resultado = setup.run_setup(api, apply=True)
    assert resultado[1]["state"] == "aplicado"
    assert "atualizada" in resultado[1]["detail"]
    assert api.skills["sota-delegation"]["text"] == setup.SKILL_PATH.read_text(encoding="utf-8")


def test_apply_renomeia_conexao_existente_com_nome_divergente() -> None:
    api = FakeNodApi()
    api.apps.append(
        {
            "slug": setup.mcp_service_name(),
            "name": "nome-antigo",
            "status": "connected",
            "canRename": True,
            "accessPaths": [{"id": "p", "kind": "mcp", "endpoint": setup.GATEWAY_URL}],
        }
    )
    check = setup.ensure_connection(api, apply=False)
    assert check["state"] == "pendente"
    assert "nome-antigo" in check["detail"]
    aplicado = setup.ensure_connection(api, apply=True)
    assert aplicado["state"] == "aplicado"
    assert api.apps[0]["name"] == "fleuma-bridge"


def test_main_sem_motor_nod_falha_com_erro_claro(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(setup, "_candidate_engines", list)
    assert setup.main(["--check"]) == 1
    capturado = capsys.readouterr()
    assert "ERRO:" in capturado.err
    assert "motor Nod nao encontrado" in capturado.err


def test_main_check_retorna_1_quando_pendente(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    api = FakeNodApi()
    monkeypatch.setattr(setup, "discover_nod_engine", lambda: setup.NodEngine("http://127.0.0.1:1", "tok", "owner"))
    monkeypatch.setattr(setup, "NodApi", lambda base_url, token: api)
    assert setup.main(["--check", "--json"]) == 1
    saida = json.loads(capsys.readouterr().out)
    assert saida["modo"] == "check"
    assert all(item["state"] == "pendente" for item in saida["itens"])
