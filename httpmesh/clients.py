"""Cliente HTTP resiliente — HTTPX primário, aiohttp reservado.

Política (declarada, não inferida):
  - HTTPX AsyncClientKeptAlive é o cliente PRIMARY: pool persistente, retry
    com backoff, timeouts por fase, circuit breaker na frente.
  - aiohttp ClientSession é SECONDARY: assume quando o circuito abre e é o
    motor exclusivo do fan-out de alta concorrência (connector com limite
    próprio, maior que o do HTTPX).
  - Nenhuma dependência nova, nenhuma abstração extra: dois clientes, um
    contrato, uma decisão explícita por requisição.

Contrato público (congelado):
    GatewayResponse.status_code: int
    GatewayResponse.body: bytes
    GatewayResponse.headers: dict[str, str]
    GatewayResponse.backend: str   # 'httpx' | 'httpx-retry' | 'aiohttp-failover'
    ResilientGateway.request(method, url, *, path=None, json=None, params=None) -> GatewayResponse
    ResilientGateway.fanout(method, paths, *, concurrency=None) -> list[GatewayResponse]
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
import time
from typing import Any
from urllib.parse import urljoin, urlparse

import aiohttp
import httpx

from .circuit import CircuitBreaker
from .config import Config
from .metrics import Metrics


class UpstreamError(Exception):
    """Falha de transporte ou status 5xx depois de esgotado o retry."""


@dataclass(frozen=True)
class GatewayResponse:
    """Resposta normalizada — os dois clientes convergem para este tipo."""

    status_code: int
    body: bytes
    headers: dict[str, str]
    backend: str
    latencia_ms: float

    @property
    def ok(self) -> bool:
        return 200 <= self.status_code < 400

    def text(self, encoding: str = "utf-8") -> str:
        return self.body.decode(encoding, errors="replace")


class ResilientGateway:
    """Orquestra HTTPX (primário) e aiohttp (failover/alta concorrência)."""

    def __init__(
        self,
        config: Config | None = None,
        *,
        metrics: Metrics | None = None,
        circuit: CircuitBreaker | None = None,
    ) -> None:
        self.config = config or Config()
        self.metrics = metrics or Metrics(self.config.metrics_window)
        self.circuit = circuit or CircuitBreaker(
            failure_threshold=self.config.cb_failure_threshold,
            recovery_timeout_s=self.config.cb_recovery_timeout_s,
            half_open_max_calls=self.config.cb_half_open_max_calls,
        )
        self._httpx: httpx.AsyncClient | None = None
        self._aiohttp: aiohttp.ClientSession | None = None
        self._fechado = False
        # Contador de chamadas HTTPX em voo — transbordo preventivo para o
        # aiohttp antes do PoolTimeout. Incrementado/decrementado em request().
        self._inflight = 0
        self._inflight_lock = asyncio.Lock()

    async def __aenter__(self) -> ResilientGateway:
        self.start()
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.aclose()

    def start(self) -> None:
        """Instancia os pools uma vez — reutilização é a fonte do ROI."""
        if self._httpx is not None:
            return
        timeout = httpx.Timeout(
            connect=self.config.httpx_connect_timeout_s,
            read=self.config.httpx_read_timeout_s,
            write=self.config.httpx_write_timeout_s,
            pool=self.config.httpx_pool_timeout_s,
        )
        limits = httpx.Limits(
            max_connections=self.config.httpx_pool_max_connections,
            max_keepalive_connections=self.config.httpx_pool_max_keepalive,
        )
        self._httpx = httpx.AsyncClient(
            timeout=timeout,
            limits=limits,
            http2=self.config.httpx_http2,
            follow_redirects=False,
        )
        # enable_cleanup_closed removido: ignorado em Python >= 3.13
        # (bpo/gh-118960 corrigido). Mantê-lo gera DeprecationWarning no venv
        # do Site (3.15) e consome a tolerância do guarda SOTA.
        connector = aiohttp.TCPConnector(
            limit=self.config.aiohttp_pool_max_connections,
            limit_per_host=self.config.aiohttp_pool_max_connections,
        )
        aio_timeout = aiohttp.ClientTimeout(
            total=self.config.aiohttp_total_timeout_s,
            connect=self.config.aiohttp_connect_timeout_s,
            sock_connect=self.config.aiohttp_sock_connect_timeout_s,
        )
        self._aiohttp = aiohttp.ClientSession(
            connector=connector,
            timeout=aio_timeout,
            raise_for_status=False,
        )

    async def aclose(self) -> None:
        self._fechado = True
        if self._httpx is not None:
            await self._httpx.aclose()
            self._httpx = None
        if self._aiohttp is not None:
            await self._aiohttp.close()
            self._aiohttp = None

    def _url(self, path: str | None) -> str:
        """Resolve `path` SOB o upstream configurado -- a origem nunca muda.

        `urljoin(base, path)` sozinho aceita URL absoluta no segundo argumento:
        `_url("http://169.254.169.254/latest/meta-data")` devolvia o host de
        fora, e a rota /proxy/{path} repassa o path cru. Rejeitar esquema ou
        host no relativo fecha esse SSRF sem mudar o contrato: `path` e
        caminho, nao destino -- quem precisa de outra origem usa `url=`.
        """
        base = self.config.upstream_base_url.rstrip("/") + "/"
        if not path:
            return base
        alvo = urljoin(base, path.lstrip("/"))
        origem_base, origem_alvo = urlparse(base), urlparse(alvo)
        if (origem_alvo.scheme, origem_alvo.netloc) != (origem_base.scheme, origem_base.netloc):
            raise ValueError(f"path escapa do upstream configurado: {path!r}")
        return alvo

    async def _httpx_call(
        self,
        method: str,
        url: str,
        *,
        json: Any = None,
        params: dict[str, Any] | None = None,
    ) -> GatewayResponse:
        """Primário com retry limitado. 5xx conta como falha de upstream."""
        if self._httpx is None:
            self.start()
        tentativas = self.config.httpx_retries + 1
        ultima: Exception | None = None
        backend_tentativa = "httpx"  # primeira; retries viram httpx-retry
        for tentativa in range(tentativas):
            t0 = time.perf_counter()
            try:
                assert self._httpx is not None
                r = await self._httpx.request(method, url, json=json, params=params)
                lat = (time.perf_counter() - t0) * 1000
                if r.status_code >= 500:
                    # 5xx é falha observável do primário — registrar ANTES de
                    # levantar, para o incidente aparecer nas métricas.
                    self.metrics.observe(lat, backend_tentativa, erro=True)
                    raise UpstreamError(f"upstream 5xx: {r.status_code}")
                self.metrics.observe(lat, backend_tentativa, erro=False)
                return GatewayResponse(
                    status_code=r.status_code,
                    body=r.content,
                    headers=dict(r.headers),
                    backend=backend_tentativa,
                    latencia_ms=round(lat, 3),
                )
            except (httpx.HTTPError, UpstreamError) as exc:
                ultima = exc
                if isinstance(exc, httpx.HTTPError) and not isinstance(exc, UpstreamError):
                    self.metrics.observe((time.perf_counter() - t0) * 1000, backend_tentativa, erro=True)
                backend_tentativa = "httpx-retry"
                if tentativa < tentativas - 1:
                    await asyncio.sleep(self.config.httpx_retry_backoff_s * (2**tentativa))
        raise UpstreamError(f"HTTPX esgotou {tentativas} tentativa(s): {ultima}") from ultima

    async def _aiohttp_call(
        self,
        method: str,
        url: str,
        *,
        json: Any = None,
        params: dict[str, Any] | None = None,
    ) -> GatewayResponse:
        """Failover / alta concorrência — cliente distinto, pool próprio."""
        if self._aiohttp is None:
            self.start()
        t0 = time.perf_counter()
        assert self._aiohttp is not None
        async with self._aiohttp.request(method, url, json=json, params=params) as r:
            body = await r.read()
            lat = (time.perf_counter() - t0) * 1000
            if r.status >= 500:
                raise UpstreamError(f"upstream 5xx (aiohttp): {r.status}")
            return GatewayResponse(
                status_code=r.status,
                body=body,
                headers=dict(r.headers),
                backend="aiohttp-failover",
                latencia_ms=round(lat, 3),
            )

    async def request(
        self,
        method: str,
        url: str | None = None,
        *,
        path: str | None = None,
        json: Any = None,
        params: dict[str, Any] | None = None,
    ) -> GatewayResponse:
        """Ponto de decisão: circuito permite primário? senão failover.

        A URL pode ser absoluta (benchmarks) ou relativa a upstream_base_url.
        Toda saída — sucesso ou falha — é observada em Metrics.
        """
        alvo = url or self._url(path or "")
        metodo = method.upper()
        mutavel = metodo in {"POST", "PUT", "PATCH", "DELETE"}
        limite = self.config.httpx_inflight_threshold

        # Transbordo preventivo: se o pool do HTTPX está sob pressão, vai
        # direto para a pilha independente antes de esperar PoolTimeout.
        # Decisão sob lock, execução FORA dele. Manter a chamada aiohttp dentro
        # do lock serializava todos os transbordos: medido em 140 concorrentes,
        # p50 subia de 321 ms para 582 ms. O contador não é incrementado no
        # transbordo, então não há decremento a fazer neste ramo.
        if limite > 0:
            async with self._inflight_lock:
                transbordar = self._inflight >= limite
                if not transbordar:
                    self._inflight += 1
        else:
            transbordar = False
            self._inflight += 1

        if transbordar:
            resp = await self._aiohttp_call(metodo, alvo, json=json, params=params)
            self.metrics.observe(resp.latencia_ms, "aiohttp-failover", erro=not resp.ok)
            return resp

        try:
            # Circuito aberto: só aiohttp (pilha separada).
            if not self.circuit.permite_primario():
                resp = await self._aiohttp_call(metodo, alvo, json=json, params=params)
                self.metrics.observe(resp.latencia_ms, resp.backend, erro=not resp.ok)
                return resp

            try:
                # _httpx_call já observa cada tentativa (inclusive a final).
                resp = await self._httpx_call(metodo, alvo, json=json, params=params)
                self.circuit.registra_sucesso()
                return resp
            except UpstreamError as exc:
                self.circuit.registra_falha()
                # Idempotência: ConnectTimeout/ConnectError provam que a
                # requisição não chegou ao servidor — repetir é seguro.
                # ReadTimeout/5xx em mutação pode ter aplicado a ordem; sem
                # Idempotency-Key, NÃO repetimos (falha fechada, sem duplicata).
                causa = exc.__cause__
                connects = isinstance(causa, (httpx.ConnectTimeout, httpx.ConnectError))
                chave = bool(json and isinstance(json, dict) and "Idempotency-Key" in json)
                pode_repetir = not mutavel or connects or chave or not self.config.exigir_idempotencia_no_failover
                if not pode_repetir:
                    self.metrics.observe(0.0, "httpx", erro=True)
                    raise UpstreamError(
                        "mutação sem Idempotency-Key não repetida no failover (possível efeito parcial no primário)"
                    ) from exc
                resp = await self._aiohttp_call(metodo, alvo, json=json, params=params)
                self.metrics.observe(resp.latencia_ms, resp.backend, erro=not resp.ok)
                return resp
        except Exception:
            # aiohttp falhou por transporte/5xx e ainda não foi observado aqui.
            self.metrics.observe(0.0, "aiohttp-failover", erro=True)
            raise
        finally:
            self._inflight = max(0, self._inflight - 1)

    async def fanout(
        self,
        method: str,
        paths: list[str],
        *,
        concurrency: int | None = None,
    ) -> list[GatewayResponse]:
        """Alta concorrência: aiohttp exclusivamente, com semaphore explícito.

        Exceções são convertidas em None pelo chamador via return_exceptions;
        aqui cada item é observado para manter as métricas honestas.
        """
        conc = concurrency or self.config.fanout_default_concurrency
        if conc < 1:
            raise ValueError("concurrency deve ser >= 1")
        sem = asyncio.Semaphore(conc)

        async def uma(path: str) -> GatewayResponse:
            async with sem:
                alvo = self._url(path)
                t0 = time.perf_counter()
                try:
                    r = await self._aiohttp_call(method, alvo)
                    self.metrics.observe(r.latencia_ms, "aiohttp-failover", erro=not r.ok)
                    return r
                except Exception:
                    lat = (time.perf_counter() - t0) * 1000
                    self.metrics.observe(lat, "aiohttp-failover", erro=True)
                    raise

        return await asyncio.gather(*(uma(p) for p in paths))
