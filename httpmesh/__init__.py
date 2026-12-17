"""httpmesh — quatro operadores da base da governança SOTA.

    FastAPI  — servidor (edge)
    HTTPX    — cliente primário (pool + retry + timeout por fase)
    aiohttp  — alta concorrência e failover de circuito aberto
    LanceDB  — base vetorial/lexical (persistência e recuperação)

Registro canônico: Site/data/governance_operators.json.
Contrato público estável (não alterar sem arbitragem):
    ResilientGateway.request(method, url, **kwargs) -> GatewayResponse
    ResilientGateway.fanout(paths, ...) -> list[GatewayResponse]
    GovernanceStore.query(question, n_results) -> list[dict]
    Metrics.snapshot() -> dict
    CircuitBreaker.state -> CircuitState
"""

from .circuit import CircuitBreaker, CircuitState
from .clients import GatewayResponse, ResilientGateway, UpstreamError
from .config import Config
from .lancedb_store import GovernanceStore
from .metrics import Metrics

__all__ = [
    "Config",
    "Metrics",
    "CircuitBreaker",
    "CircuitState",
    "GatewayResponse",
    "ResilientGateway",
    "UpstreamError",
    "GovernanceStore",
]

__version__ = "0.2.0"
