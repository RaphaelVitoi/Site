"""Servidor FastAPI — edge do gateway.

FastAPI é o SERVIDOR; HTTPX é o CLIENTE; aiohttp é failover/alta concorrência.
Lifespan gerencia os pools: criados uma vez, fechados no shutdown.
Contrato HTTP congelado:
    GET  /health
    GET  /metrics
    GET  /circuit
    ALL  /proxy/{path:path}   -> upstream via ResilientGateway.request
    POST /fanout              -> alta concorrência via aiohttp
"""

from __future__ import annotations

from contextlib import asynccontextmanager
import json
import os
import secrets
from typing import Any

from fastapi import Depends, FastAPI, Header, HTTPException, Request, status
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, Field

from .clients import GatewayResponse, ResilientGateway, UpstreamError
from .config import Config
from .lancedb_store import GovernanceStore


def _verify_httpmesh_auth(authorization: str | None = Header(default=None)) -> None:
    """Autenticacao Bearer fail-closed em Cloud Run ou quando HTTPMESH_REQUIRE_AUTH=1."""
    require_auth = os.getenv("HTTPMESH_REQUIRE_AUTH", "").strip() == "1" or bool(
        os.getenv("K_SERVICE") or os.getenv("CLOUD_RUN_JOB")
    )
    configured_token = os.getenv("HTTPMESH_API_KEY", "").strip()
    if not configured_token and require_auth:
        configured_token = os.getenv("API_SECRET_TOKEN", "").strip()
    if not configured_token:
        if require_auth:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="httpmesh sem token de autenticacao configurado (fail-closed).",
            )
        return
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Autorizacao ausente ou mal formatada.",
        )
    token = authorization[7:].strip()
    if not secrets.compare_digest(token, configured_token):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Token invalido.")


class FanoutIn(BaseModel):
    """Corpo do endpoint /fanout — definido no módulo para o Pydantic resolver
    o schema sem ForwardRef local (quebra /openapi.json se definido dentro de
    create_app)."""

    caminhos: list[str] = Field(default_factory=list, min_length=1)
    concorrencia: int | None = Field(default=None, ge=1)
    metodo: str = "GET"


class GovernanceQueryIn(BaseModel):
    """Corpo de /governance/query — mesmo motivo de FanoutIn (schema no módulo)."""

    pergunta: str = Field(min_length=1)
    n_resultados: int = Field(default=5, ge=1, le=50)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Pools únicos por processo — a reutilização é o ROI medido."""
    config: Config = app.state.config
    gateway = ResilientGateway(config)
    gateway.start()
    app.state.gateway = gateway
    # Quarto operador: base de governança. Lazy — abre tabela no 1º uso.
    app.state.store = GovernanceStore(config=config)
    try:
        yield
    finally:
        await gateway.aclose()
        app.state.store.close()


def create_app(config: Config | None = None) -> FastAPI:
    cfg = config or Config()
    app = FastAPI(
        title="httpmesh",
        version="0.2.0",
        summary="Base da governança SOTA: FastAPI (servidor) · HTTPX (cliente) · aiohttp (failover/alta concorrência) · LanceDB (base vetorial)",
        lifespan=lifespan,
    )
    app.state.config = cfg

    @app.get("/health")
    async def health() -> dict[str, Any]:
        store: GovernanceStore = app.state.store
        return {
            "status": "ok",
            "upstream": cfg.upstream_base_url,
            "operadores": {
                "servidor": "fastapi",
                "cliente_primario": "httpx",
                "failover_e_fanout": "aiohttp",
                "base_vetorial": "lancedb",
            },
            "governanca": store.health(),
        }

    @app.post("/governance/query", dependencies=[Depends(_verify_httpmesh_auth)])
    async def governance_query(payload: GovernanceQueryIn) -> dict[str, Any]:
        """Recupera contexto da base de governança via LanceDB."""
        store: GovernanceStore = app.state.store
        resultados = await store.query(payload.pergunta, payload.n_resultados)
        return {
            "pergunta": payload.pergunta,
            "n_resultados": len(resultados),
            "resultados": resultados,
        }

    @app.get("/governance/health")
    async def governance_health() -> dict[str, Any]:
        store: GovernanceStore = app.state.store
        return store.health()

    @app.get("/metrics", dependencies=[Depends(_verify_httpmesh_auth)])
    async def metrics() -> dict[str, Any]:
        gw: ResilientGateway = app.state.gateway
        return gw.metrics.snapshot()

    @app.get("/circuit", dependencies=[Depends(_verify_httpmesh_auth)])
    async def circuit() -> dict[str, object]:
        gw: ResilientGateway = app.state.gateway
        return gw.circuit.snapshot()

    def _to_response(r: GatewayResponse) -> Response:
        # Propaga content-type do upstream; descarta hop-by-hop.
        ct = r.headers.get("content-type") or "application/octet-stream"
        return Response(content=r.body, status_code=r.status_code, media_type=ct)

    async def proxy(path: str, request: Request) -> Response:
        gw: ResilientGateway = app.state.gateway
        body = await request.body()
        payload: Any = None
        if body and "application/json" in request.headers.get("content-type", ""):
            payload = json.loads(body)
        try:
            r = await gw.request(
                request.method,
                path=path,
                json=payload if payload is not None else None,
                params=dict(request.query_params),
            )
            return _to_response(r)
        except UpstreamError:
            return JSONResponse(status_code=502, content={"detail": "upstream indisponível", "path": path})
        except ValueError:
            # `path` absoluto ou com host embutido: _url recusa trocar a origem.
            return JSONResponse(status_code=400, content={"detail": "path inválido", "path": path})

    # Uma rota por método, com operation_id único — elimina colisão no OpenAPI.
    for _metodo in ("GET", "POST", "PUT", "PATCH", "DELETE", "HEAD"):
        app.add_api_route(
            "/proxy/{path:path}",
            proxy,
            methods=[_metodo],
            operation_id=f"proxy_{_metodo.lower()}",
            include_in_schema=(_metodo == "GET"),
            dependencies=[Depends(_verify_httpmesh_auth)],
        )

    @app.post("/fanout", dependencies=[Depends(_verify_httpmesh_auth)])
    async def fanout(payload: FanoutIn) -> JSONResponse:
        gw: ResilientGateway = app.state.gateway
        resultados = await gw.fanout(
            payload.metodo,
            payload.caminhos,
            concurrency=payload.concorrencia,
        )
        return JSONResponse(
            content=[{"status": r.status_code, "backend": r.backend, "latencia_ms": r.latencia_ms} for r in resultados]
        )

    return app


def main() -> None:
    """Entrada CLI: .venv/Scripts/python.exe -m httpmesh.app"""
    import uvicorn  # noqa: PLC0415  # lazy: so carrega o servidor na entrada CLI, nao no import do app

    cfg = Config()
    uvicorn.run(
        "httpmesh.app:create_app",
        factory=True,
        host=cfg.host,
        port=cfg.port,
        log_level="info",
        access_log=False,
    )


if __name__ == "__main__":
    main()
