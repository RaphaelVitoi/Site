"""Ponte do barramento aiohttp.web — fluxo autopoiético da pirâmide SOTA.

O aiohttp.web (`api/v1/server.py`) é o barramento nervoso central: move
pacotes entre tiers sem validar regras de negócio pesadas. FastAPI são as
salas de cirurgia (`gemma_server.py`, `hybrid_router`). HTTPX é o mensageiro
para os tiers superiores. LanceDB é a memória da base.

SUBIDA (Base -> Topo, comprime sinal):
    eventos brutos -> /governance/ascend -> LanceDB (contexto) -> resumo denso

DESCIDA (Topo -> Base, expande execução verificada):
    ordem validada -> /governance/descend -> fan-out aiohttp (asyncio.gather)
                   -> resultado gravado de volta no LanceDB (loop autopoiético)

Contrato público (congelado):
    mount_governance_bus(app: web.Application) -> web.Application
    app[GOVERNANCE_STORE_KEY] -> GovernanceStore
    app[GOVERNANCE_GATEWAY_KEY] -> ResilientGateway

Nenhum handler de `api/v1/handlers.py` é alterado: a ponte é aditiva.
"""

from __future__ import annotations

import asyncio
import hashlib
import ipaddress
import json
import os
import socket
import time
from typing import Any
from urllib.parse import urlparse

from aiohttp import web

from .clients import ResilientGateway
from .config import Config
from .lancedb_store import GovernanceStore

_METADATA_HOSTS = frozenset({"metadata.google.internal", "metadata.goog", str(ipaddress.IPv4Address(0xA9FEA9FE))})
_LOOPBACK_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})


def _loopback_permitted() -> bool:
    """Permite loopback em estacao local; bloqueia por padrao no Cloud Run."""
    override = os.getenv("HTTPMESH_ALLOW_LOOPBACK", "").strip().lower()
    if override in {"1", "true", "yes"}:
        return True
    if override in {"0", "false", "no"}:
        return False
    return not bool(os.getenv("K_SERVICE") or os.getenv("CLOUD_RUN_JOB"))


def _resolve_host_ips(host: str) -> list[ipaddress.IPv4Address | ipaddress.IPv6Address]:
    """Resolve todos os enderecos IP do hostname (fail-closed em erro de DNS)."""
    try:
        infos = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    except OSError as exc:
        raise ValueError(f"falha ao resolver DNS do host bloqueado: {host}") from exc
    resolved: list[ipaddress.IPv4Address | ipaddress.IPv6Address] = []
    for _family, _socktype, _proto, _canonname, sockaddr in infos:
        addr_str = str(sockaddr[0]).split("%", 1)[0]
        resolved.append(ipaddress.ip_address(addr_str))
    if not resolved:
        raise ValueError(f"host sem registros DNS bloqueado: {host}")
    return resolved


def _assert_safe_ip(ip: ipaddress.IPv4Address | ipaddress.IPv6Address, host: str, *, allow_loopback: bool) -> None:
    """Rejeita IPs link-local, privados, reservados, loopback restrito e IPv4-mapped equivalentes."""
    effective = ip.ipv4_mapped if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None else ip
    if effective.is_link_local:
        raise ValueError(f"IP link-local bloqueado: {host} ({effective})")
    if effective.is_loopback:
        if not allow_loopback:
            raise ValueError(f"IP loopback bloqueado em ambiente gerenciado: {host} ({effective})")
        return
    if effective.is_private or effective.is_reserved or effective.is_multicast or effective.is_unspecified:
        raise ValueError(f"IP privado/reservado bloqueado fora da allowlist: {host} ({effective})")


def _validate_outbound_url(raw_url: str) -> str:
    """Valida URL de saida (esquema, host e IPs resolvidos pre-voo) contra SSRF/metadata GCP; nao fixa o IP no transporte contra DNS rebinding pos-validacao."""
    url = str(raw_url).strip()
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        raise ValueError(f"esquema nao permitido: {parsed.scheme!r}")
    host = (parsed.hostname or "").strip().lower().rstrip(".")
    if not host:
        raise ValueError("host ausente na URL de destino")
    if host in _METADATA_HOSTS:
        raise ValueError(f"host de metadata bloqueado: {host}")

    allowed_env = {
        h.strip().lower().rstrip(".") for h in os.getenv("HTTPMESH_ALLOWED_HOSTS", "").split(",") if h.strip()
    }
    if host in allowed_env:
        return url

    allow_loopback = _loopback_permitted()
    if host in _LOOPBACK_HOSTS:
        if not allow_loopback:
            raise ValueError(f"host loopback bloqueado fora da allowlist em Cloud Run: {host}")
        return url

    try:
        literal_ip = ipaddress.ip_address(host)
    except ValueError:
        for resolved_ip in _resolve_host_ips(host):
            _assert_safe_ip(resolved_ip, host, allow_loopback=allow_loopback)
        return url

    _assert_safe_ip(literal_ip, host, allow_loopback=allow_loopback)
    return url


GOVERNANCE_STORE_KEY = web.AppKey("governance_store", GovernanceStore)
GOVERNANCE_GATEWAY_KEY = web.AppKey("governance_gateway", ResilientGateway)
GOVERNANCE_CONFIG_KEY = web.AppKey("governance_config", Config)


def _store(request: web.Request) -> GovernanceStore:
    return request.app[GOVERNANCE_STORE_KEY]


def _gateway(request: web.Request) -> ResilientGateway:
    return request.app[GOVERNANCE_GATEWAY_KEY]


async def handle_ascend(request: web.Request) -> web.Response:
    """Compressão: eventos brutos + pergunta -> contexto LanceDB denso.

    Não chama LLM aqui (isso e papel do FastAPI/gemma_server). Devolve o
    contexto recuperado para o chamador decidir para onde escalar.
    """
    t0 = time.perf_counter()
    try:
        corpo: dict[str, Any] = await request.json()
    except Exception:
        return web.json_response({"detail": "corpo JSON invalido"}, status=400)

    pergunta = str(corpo.get("pergunta", "")).strip()
    eventos = corpo.get("eventos") or []
    if not pergunta and not eventos:
        return web.json_response({"detail": "informe 'pergunta' ou 'eventos'"}, status=422)

    # Contexto da base: o que ja se sabe sobre estes eventos.
    chave = pergunta or " ".join(str(e) for e in eventos[:8])
    contexto = await _store(request).query(chave, n_results=int(corpo.get("n_resultados", 5)))

    # Compressao deterministica: deduplica e limita o volume que sobe.
    vistos: set[str] = set()
    denso: list[str] = []
    for item in contexto:
        texto = str(item.get("doc", "")).strip()
        if texto and texto not in vistos:
            vistos.add(texto)
            denso.append(texto)
    limite = int(corpo.get("max_itens", 12))
    sinal = denso[:limite]
    resposta: dict[str, Any] = {
        "direcao": "subida",
        "eventos_recebidos": len(eventos),
        "contexto_comprimido": sinal,
        "comprimido_para": len(sinal),
        "latencia_ms": round((time.perf_counter() - t0) * 1000, 3),
        "backend": "lancedb",
    }

    # A compressão sobe de fato quando há destino declarado. O mensageiro é o
    # gateway (HTTPX por default); a chave derivada do próprio sinal tornam a
    # repetição no failover segura, inclusive para POST.
    destino = str(corpo.get("destino", "")).strip()
    if destino:
        try:
            destino = _validate_outbound_url(destino)
        except ValueError as exc:
            return web.json_response({"detail": f"destino recusado: {exc}"}, status=400)
        chave = hashlib.sha256(
            json.dumps({"pergunta": pergunta, "sinal": sinal}, sort_keys=True).encode("utf-8")
        ).hexdigest()[:24]
        try:
            escalado = await _gateway(request).request(
                "POST",
                destino,
                json={
                    "pergunta": pergunta,
                    "eventos_recebidos": len(eventos),
                    "contexto_comprimido": sinal,
                    "Idempotency-Key": chave,
                },
            )
            resposta["escalado"] = True
            resposta["status_destino"] = escalado.status_code
            resposta["backend"] = "+".join(sorted({"lancedb", escalado.backend}))
        except Exception as exc:  # degradado, mas visível — nunca silencioso
            resposta["escalado"] = False
            resposta["erro_escalonamento"] = str(exc)[:200]

    return web.json_response(resposta)


async def handle_descend(request: web.Request) -> web.Response:
    """Expansão: uma ordem -> N subtarefas concorrentes + retromemoria.

    Usa o fan-out aiohttp do gateway (asyncio.gather + semaphore) e grava o
    resultado de volta no LanceDB, fechando o loop autopoiético.
    """
    t0 = time.perf_counter()
    try:
        corpo: dict[str, Any] = await request.json()
    except Exception:
        return web.json_response({"detail": "corpo JSON invalido"}, status=400)

    ordem = str(corpo.get("ordem", "")).strip()
    alvos = corpo.get("alvos") or []
    if not ordem or not alvos:
        return web.json_response({"detail": "informe 'ordem' e 'alvos'"}, status=422)
    gw = _gateway(request)
    conc = int(corpo.get("concorrencia", gw.config.fanout_default_concurrency))
    if conc < 1:
        return web.json_response({"detail": "concorrencia >= 1"}, status=422)

    alvos_validados: list[str] = []
    for alvo in alvos[:200]:
        try:
            alvos_validados.append(_validate_outbound_url(str(alvo)))
        except ValueError as exc:
            return web.json_response({"detail": f"alvo recusado: {exc}"}, status=400)

    # Uma ordem validada -> varias acoes no mesmo event loop. O semaphore é
    # aplicado DE VERDADE: `concorrencia` limita as chamadas simultâneas, e o
    # limiar de in-flight do gateway continua como válvula de pressão abaixo
    # desse teto (padrão 50 no barramento, 40 no gateway).
    sem = asyncio.Semaphore(conc)

    async def uma(alvo: str) -> Any:
        async with sem:
            return await gw.request("GET", url=alvo)

    resultados = await asyncio.gather(
        *(uma(alvo) for alvo in alvos_validados),
        return_exceptions=True,
    )

    sucessos = sum(1 for r in resultados if bool(getattr(r, "ok", False)))
    falhas = len(resultados) - sucessos
    # Observabilidade honesta: o backend e o que o gateway REALMENTE usou.
    # Rotular sempre como aiohttp-failover esconderia o HTTPX titular abaixo
    # do limiar de transbordo (default 40) e o transbordo acima dele.
    backends = sorted({b for r in resultados if isinstance(b := getattr(r, "backend", None), str)})
    backend = "+".join(backends) if backends else "nenhum"

    # Retroalimentacao: a execucao vira memoria para a proxima subida.
    await _store(request).ingest(
        ids=[f"descend-{int(time.time() * 1000)}"],
        texts=[f"Ordem: {ordem}. Resultado: {sucessos} sucessos, {falhas} falhas."],
        metadatas=[
            {
                "agent": "governance-bus",
                "source": "httpmesh/bridge.py:handle_descend",
            }
        ],
    )

    return web.json_response(
        {
            "direcao": "descida",
            "ordem": ordem,
            "expandida_para": len(resultados),
            "concorrencia": conc,
            "sucessos": sucessos,
            "falhas": falhas,
            "retroalimentado_lancedb": True,
            "latencia_ms": round((time.perf_counter() - t0) * 1000, 3),
            "backend": backend,
        }
    )


async def handle_bus_health(  # NOSONAR S7503: aiohttp exige coroutine nas rotas; o corpo e sincrono por contrato
    request: web.Request,
) -> web.Response:
    store = _store(request)
    gw = _gateway(request)
    return web.json_response(
        {
            "status": "ok",
            "barramento": "aiohttp.web",
            "operadores": {
                "servidor_especialista": "fastapi",
                "mensageiro": "httpx",
                "barramento_e_fanout": "aiohttp",
                "memoria": "lancedb",
            },
            "lancedb": store.health(),
            "gateway": gw.metrics.snapshot(),
            "circuito": gw.circuit.snapshot(),
        }
    )


async def _close_governance(app: web.Application) -> None:
    await app[GOVERNANCE_GATEWAY_KEY].aclose()
    app[GOVERNANCE_STORE_KEY].close()


def mount_governance_bus(app: web.Application, config: Config | None = None) -> web.Application:
    """Injeta os quatro operadores no barramento aiohttp.web, de forma aditiva."""
    cfg = config or Config()
    store = GovernanceStore(config=cfg)
    gateway = ResilientGateway(cfg)

    async def _start(app: web.Application) -> None:
        gateway.start()
        # Mesmo pre-heating dos pools: abrir a tabela no startup tira ~1,4 s
        # da primeira subida. Usa o store corrente do app (substituível em
        # testes), não uma referência capturada na montagem.
        await app[GOVERNANCE_STORE_KEY].warmup()

    app.on_startup.append(_start)
    app.on_cleanup.append(_close_governance)
    app[GOVERNANCE_STORE_KEY] = store
    app[GOVERNANCE_GATEWAY_KEY] = gateway
    app[GOVERNANCE_CONFIG_KEY] = cfg

    app.add_routes(
        [
            web.post("/governance/ascend", handle_ascend),
            web.post("/governance/descend", handle_descend),
            web.get("/governance/bus", handle_bus_health),
        ]
    )
    return app
