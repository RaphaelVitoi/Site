"""Configuração tipada — fronteira única de ajuste.

Presuposto explícito: sem métrica declarada no pedido ("ROI+" subdeterminado),
os limiares abaixo são DEFAULTs operacionais medidos no benchmark deste pacote,
 não verdades universais. Ajustar por carga real antes de produção.
"""

from __future__ import annotations

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Configuração do gateway, sobreponível por env HTTPMESH_*."""

    model_config = SettingsConfigDict(
        env_prefix="HTTPMESH_",
        case_sensitive=False,
        extra="ignore",
    )

    # Servidor FastAPI (edge)
    host: str = "127.0.0.1"
    port: int = 8731

    # Upstream de destino (cliente HTTPX)
    upstream_base_url: str = "http://127.0.0.1:8732"

    # HTTPX — cliente primário: pool + retry + timeout
    httpx_pool_max_connections: int = 100
    httpx_pool_max_keepalive: int = 50
    httpx_connect_timeout_s: float = 2.0
    httpx_read_timeout_s: float = 5.0
    httpx_write_timeout_s: float = 5.0
    httpx_pool_timeout_s: float = 2.0
    httpx_retries: int = 2
    httpx_retry_backoff_s: float = 0.05
    httpx_http2: bool = False
    # Transbordo preventivo: acima de N chamadas HTTPX em voo, usa aiohttp
    # direto antes de esperar PoolTimeout. 0 desliga o transbordo.
    # 40 é o default arbitrado em 2026-12-16: abaixo dele o HTTPX permanece
    # titular; em 90 concorrentes o total cai 469 -> 340 ms e em 140 cai
    # 1545 -> 597 ms (p50 500 -> 50 ms), zero erros. Ver REGISTRO-2026-12-16-
    # arbitragem-do-limiar-de-transbordo.md.
    httpx_inflight_threshold: int = 40
    # Failover seguro de mutações: quando True, metodos que alteram estado
    # não repetem no aiohttp sem Idempotency-Key. ConnectTimeout é sempre
    # seguro (não chegou ao servidor); ReadTimeout em POST não é.
    exigir_idempotencia_no_failover: bool = True

    # Circuit breaker — protege o upstream e dispara failover
    cb_failure_threshold: int = 5
    cb_recovery_timeout_s: float = 10.0
    cb_half_open_max_calls: int = 2

    # aiohttp — reservado para alta concorrência / failover
    aiohttp_pool_max_connections: int = 300
    aiohttp_connect_timeout_s: float = 2.0
    aiohttp_sock_connect_timeout_s: float = 2.0
    aiohttp_total_timeout_s: float = 10.0
    fanout_default_concurrency: int = 50

    # Métricas — janela deslizante
    metrics_window: int = 5000

    @field_validator(
        "httpx_pool_max_connections",
        "httpx_pool_max_keepalive",
        "httpx_retries",
        "cb_failure_threshold",
        "aiohttp_pool_max_connections",
        "fanout_default_concurrency",
        "metrics_window",
        "port",
    )
    @classmethod
    def positivo(cls, v: int) -> int:
        if v < 1:
            raise ValueError("deve ser >= 1")
        return v
