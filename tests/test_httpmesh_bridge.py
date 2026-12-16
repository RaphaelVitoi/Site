"""Testes do barramento autopoiético aiohttp.web (subida/descida).

Garante que a ponte aditiva em `api/v1/server.py` conecta os quatro
operadores sem alterar handlers existentes, e que o loop fecha: a descida
grava resultado de volta no LanceDB.

Roda com aiohttp.test_utils — sem servidor externo.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from unittest.mock import AsyncMock

import pytest
from aiohttp.test_utils import TestClient, TestServer

from api.v1.server import create_app
from database.queue_manager import QueueManager
from httpmesh.bridge import (
    GOVERNANCE_GATEWAY_KEY,
    GOVERNANCE_STORE_KEY,
)


@pytest.fixture
def auth_headers(monkeypatch: pytest.MonkeyPatch) -> dict[str, str]:
    """Mesmo padrao de tests/test_api_pmev_frontier_e2e.py."""
    token = "test-governance-bus-token-12345"
    monkeypatch.setenv("API_SECRET_TOKEN", token)
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}


@pytest.fixture
def app_com_ponte(tmp_path: Path):
    app = create_app(QueueManager())
    # Substitui o store real por um de temp dir para nao tocar data/lancedb.
    from httpmesh import GovernanceStore

    app[GOVERNANCE_STORE_KEY] = GovernanceStore(db_path=tmp_path / "lancedb")
    # Gateway nao precisa de upstream nestes testes (descend usa mocks).
    return app


def test_rotas_governanca_montadas(app_com_ponte):
    canonicas = {r.resource.canonical for r in app_com_ponte.router.routes() if r.resource}
    assert "/governance/ascend" in canonicas
    assert "/governance/descend" in canonicas
    assert "/governance/bus" in canonicas
    # Handlers preexistentes preservados.
    assert "/" in canonicas
    assert "/health" in canonicas
    assert "/rag/query" in canonicas


def test_chaves_de_estado_injetadas(app_com_ponte):
    assert GOVERNANCE_STORE_KEY in app_com_ponte
    assert GOVERNANCE_GATEWAY_KEY in app_com_ponte


@pytest.mark.asyncio
async def test_ascend_comprime_contexto(app_com_ponte, auth_headers):
    store = app_com_ponte[GOVERNANCE_STORE_KEY]
    # Sem dados, compressao devolve lista vazia mas contrato responde 200.
    async with TestClient(TestServer(app_com_ponte)) as client:
        r = await client.post(
            "/governance/ascend",
            json={"pergunta": "soberania Tier 0", "eventos": ["a", "b"]},
            headers=auth_headers,
        )
        assert r.status == 200
        body = await r.json()
        assert body["direcao"] == "subida"
        assert body["eventos_recebidos"] == 2
        assert isinstance(body["contexto_comprimido"], list)
        assert body["backend"] == "lancedb"
    assert store is not None


@pytest.mark.asyncio
async def test_ascend_valida_corpo(app_com_ponte, auth_headers):
    async with TestClient(TestServer(app_com_ponte)) as client:
        r = await client.post("/governance/ascend", json={}, headers=auth_headers)
        assert r.status == 422


@pytest.mark.asyncio
async def test_descend_expandir_e_retroalimentar(app_com_ponte, auth_headers):
    gw = app_com_ponte[GOVERNANCE_GATEWAY_KEY]
    store = app_com_ponte[GOVERNANCE_STORE_KEY]

    class _Resp:
        ok = True
        backend = "httpx"

    gw.request = AsyncMock(return_value=_Resp())
    store.ingest = AsyncMock(return_value=1)

    async with TestClient(TestServer(app_com_ponte)) as client:
        r = await client.post(
            "/governance/descend",
            json={
                "ordem": "verificar integridade dos nos",
                "alvos": [
                    "http://127.0.0.1:1/a",
                    "http://127.0.0.1:1/b",
                    "http://127.0.0.1:1/c",
                ],
                "concorrencia": 3,
            },
            headers=auth_headers,
        )
        assert r.status == 200
        body = await r.json()
        assert body["direcao"] == "descida"
        assert body["expandida_para"] == 3
        assert body["sucessos"] == 3
        assert body["retroalimentado_lancedb"] is True
        # O backend reportado vem do gateway, nao de rotulo fixo no handler.
        assert body["backend"] == "httpx"

    assert gw.request.await_count == 3
    store.ingest.assert_awaited_once()


@pytest.mark.asyncio
async def test_descend_respeita_concorrencia(app_com_ponte, auth_headers):
    """O campo concorrencia limita as chamadas simultaneas de verdade."""
    gw = app_com_ponte[GOVERNANCE_GATEWAY_KEY]
    ativas = 0
    pico = 0

    async def _lenta(method, url, **kwargs):
        nonlocal ativas, pico
        ativas += 1
        pico = max(pico, ativas)
        await asyncio.sleep(0)
        ativas -= 1

        class _Resp:
            ok = True
            backend = "httpx"

        return _Resp()

    gw.request = _lenta  # type: ignore[method-assign]
    app_com_ponte[GOVERNANCE_STORE_KEY].ingest = AsyncMock(return_value=1)

    async with TestClient(TestServer(app_com_ponte)) as client:
        r = await client.post(
            "/governance/descend",
            json={
                "ordem": "testar semaphore",
                "alvos": [f"http://127.0.0.1:1/{i}" for i in range(12)],
                "concorrencia": 3,
            },
            headers=auth_headers,
        )
        body = await r.json()
        assert r.status == 200
        assert body["concorrencia"] == 3
        assert body["sucessos"] == 12
        assert pico == 3, f"pico de concorrencia foi {pico}, esperado 3"


@pytest.mark.asyncio
async def test_ascend_escala_com_chave_de_idempotencia(app_com_ponte, auth_headers):
    """Com destino, a subida usa o gateway e protege o POST contra duplicata."""
    gw = app_com_ponte[GOVERNANCE_GATEWAY_KEY]

    class _Resp:
        status_code = 202
        backend = "httpx"

    gw.request = AsyncMock(return_value=_Resp())  # type: ignore[method-assign]

    async with TestClient(TestServer(app_com_ponte)) as client:
        r = await client.post(
            "/governance/ascend",
            json={
                "pergunta": "soberania Tier 0",
                "eventos": ["e1", "e2"],
                "destino": "http://127.0.0.1:1/tier1",
            },
            headers=auth_headers,
        )
        body = await r.json()
        assert r.status == 200
        assert body["escalado"] is True
        assert body["status_destino"] == 202
        assert body["backend"] == "httpx+lancedb"

    chamada = gw.request.await_args
    assert chamada.args == ("POST", "http://127.0.0.1:1/tier1")
    assert chamada.kwargs["json"]["Idempotency-Key"]


@pytest.mark.asyncio
async def test_lancedb_pre_aquecido_no_startup(app_com_ponte, auth_headers):
    """A tabela abre no startup, não no primeiro pedido de subida."""
    store = app_com_ponte[GOVERNANCE_STORE_KEY]
    assert (await store.health())["inicializado"] is False
    async with TestClient(TestServer(app_com_ponte)) as client:
        r = await client.get("/governance/bus", headers=auth_headers)
        assert r.status == 200
        assert (await store.health())["inicializado"] is True


@pytest.mark.asyncio
async def test_bus_health_declara_quatro_operadores(app_com_ponte, auth_headers):
    async with TestClient(TestServer(app_com_ponte)) as client:
        r = await client.get("/governance/bus", headers=auth_headers)
        assert r.status == 200
        body = await r.json()
        assert body["barramento"] == "aiohttp.web"
        ops = body["operadores"]
        assert ops["servidor_especialista"] == "fastapi"
        assert ops["mensageiro"] == "httpx"
        assert ops["barramento_e_fanout"] == "aiohttp"
        assert ops["memoria"] == "lancedb"
