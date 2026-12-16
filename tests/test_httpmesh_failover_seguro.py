"""Failover de última instância — idempotência, transbordo e pré-aquecimento.

Registro aditivo do Tier 0 (2026-12-16). Verifica os 3 detalhes que definem
se o duplo motor aguenta fogo real:
  1. idempotência no failover de mutações,
  2. sessão aiohttp pré-aquecida no startup do web.Application,
  3. gatilho de concorrência (transbordo antes do PoolTimeout).
"""

from __future__ import annotations

import asyncio
from unittest.mock import AsyncMock

import httpx
import pytest
from aiohttp import web

from httpmesh import Config, ResilientGateway, UpstreamError
from httpmesh.bridge import GOVERNANCE_GATEWAY_KEY, mount_governance_bus


def _resposta() -> object:
    return type(
        "R",
        (),
        {
            "status_code": 200,
            "ok": True,
            "latencia_ms": 1.0,
            "backend": "aiohttp-failover",
        },
    )()


@pytest.mark.asyncio
async def test_failover_mutacao_sem_idempotencia_falha_fechado():
    """ReadTimeout em POST sem Idempotency-Key NÃO repete no aiohttp."""
    gw = ResilientGateway(Config(cb_failure_threshold=99, exigir_idempotencia_no_failover=True))
    await gw.start()
    try:
        err = UpstreamError("read timeout")
        err.__cause__ = httpx.ReadTimeout("chegou ao servidor, demorou para responder")
        gw._httpx_call = AsyncMock(side_effect=err)  # type: ignore[method-assign]
        gw._aiohttp_call = AsyncMock()  # type: ignore[method-assign]

        with pytest.raises(UpstreamError, match="Idempotency-Key"):
            await gw.request("POST", "http://test/ordem", json={"acao": "x"})
        gw._aiohttp_call.assert_not_awaited()
    finally:
        await gw.aclose()


@pytest.mark.asyncio
async def test_failover_connect_timeout_repete_em_mutacao():
    """ConnectTimeout prova que não chegou — repetir é seguro."""
    gw = ResilientGateway(Config(cb_failure_threshold=99))
    await gw.start()
    try:
        err = UpstreamError("connect timeout")
        err.__cause__ = httpx.ConnectTimeout("não conectou")
        gw._httpx_call = AsyncMock(side_effect=err)  # type: ignore[method-assign]
        gw._aiohttp_call = AsyncMock(return_value=_resposta())  # type: ignore[method-assign]

        r = await gw.request("POST", "http://test/ordem", json={"acao": "x"})
        assert r.status_code == 200  # type: ignore[attr-defined]
        gw._aiohttp_call.assert_awaited_once()
    finally:
        await gw.aclose()


@pytest.mark.asyncio
async def test_failover_mutacao_com_idempotency_key_repete():
    """Com Idempotency-Key explícita, repetir é seguro por contrato."""
    gw = ResilientGateway(Config(cb_failure_threshold=99))
    await gw.start()
    try:
        err = UpstreamError("read timeout")
        err.__cause__ = httpx.ReadTimeout("leu demais")
        gw._httpx_call = AsyncMock(side_effect=err)  # type: ignore[method-assign]
        gw._aiohttp_call = AsyncMock(return_value=_resposta())  # type: ignore[method-assign]

        r = await gw.request(
            "POST",
            "http://test/ordem",
            json={"acao": "x", "Idempotency-Key": "ordem-42"},
        )
        assert r.status_code == 200  # type: ignore[attr-defined]
        gw._aiohttp_call.assert_awaited_once()
    finally:
        await gw.aclose()


@pytest.mark.asyncio
async def test_transbordo_preventivo_para_aiohttp():
    """Acima do limiar de in-flight, nem tenta o HTTPX."""
    gw = ResilientGateway(Config(httpx_inflight_threshold=1))
    await gw.start()
    try:
        gw._httpx_call = AsyncMock()  # type: ignore[method-assign]
        gw._aiohttp_call = AsyncMock(return_value=_resposta())  # type: ignore[method-assign]

        gw._inflight = 1  # simula uma chamada já em voo
        r = await gw.request("GET", "http://test/x")
        assert r.status_code == 200  # type: ignore[attr-defined]
        gw._httpx_call.assert_not_awaited()
        gw._aiohttp_call.assert_awaited_once()
        assert gw._inflight == 1  # transbordo não incrementou
    finally:
        await gw.aclose()


@pytest.mark.asyncio
async def test_transbordo_nao_serializa_no_lock():
    """Transbordos concorrentes entram juntos: decisão sob lock, chamada fora dele."""
    gw = ResilientGateway(Config(httpx_inflight_threshold=1))
    await gw.start()
    entraram = 0
    todas_entraram = asyncio.Event()
    liberar = asyncio.Event()

    async def _lento(*_args: object, **_kwargs: object) -> object:
        nonlocal entraram
        entraram += 1
        if entraram == 5:
            todas_entraram.set()
        await liberar.wait()
        return _resposta()

    try:
        gw._aiohttp_call = AsyncMock(side_effect=_lento)  # type: ignore[method-assign]
        gw._inflight = 1  # todos os cinco transbordam
        tarefas = [asyncio.create_task(gw.request("GET", f"http://test/{i}")) for i in range(5)]
        try:
            await asyncio.wait_for(todas_entraram.wait(), timeout=0.5)
            serializado = False
        except TimeoutError:
            serializado = True
        liberar.set()
        respostas = await asyncio.gather(*tarefas)
        assert not serializado, "transbordo executou dentro de _inflight_lock"
        assert len(respostas) == 5
        assert entraram == 5
    finally:
        liberar.set()
        await gw.aclose()


def test_aiohttp_pre_aquecido_no_startup():
    """A sessão nasce com o web.Application — não na hora do desespero."""
    app = web.Application()
    mount_governance_bus(app)
    gw = app[GOVERNANCE_GATEWAY_KEY]
    assert gw._aiohttp is None  # ainda não iniciou
    nomes = [h.__name__ for h in app.on_startup]
    assert "_start" in nomes
    assert len(list(app.on_cleanup)) >= 1
