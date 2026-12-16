# pylint: disable=import-outside-toplevel
"""
Exports explicitos de task_executor para sub-modulos.
Populado por task_executor.py durante o startup e em cada hot-reload.

Sub-modulos usam:
    import core.runtime as te
em vez do padrao _get_te() / import task_executor as te.
core.runtime nao importa de task_executor -- sem circularidade.
"""

import asyncio
import threading
from typing import Any

import core.config as _config

_RAG_INSTANCE = None
_RAG_INIT_LOCK = threading.Lock()


def __getattr__(name: str) -> Any:
    """Delega variaveis de estado (VALID_AGENTS, etc) nativamente para core.config"""
    if hasattr(_config, name):
        return getattr(_config, name)
    if name == "PID_FILE":
        return _config.PATH_PID_FILE
    raise AttributeError(
        f"module '{__name__}' tem Friccao Zero e delegou a prop '{name}', que tambem nao existe no config."
    )


def get_rag() -> Any:
    """Instancia ou retorna o motor RAG em memoria. Thread-safe."""
    # pylint: disable=global-statement
    global _RAG_INSTANCE
    if _RAG_INSTANCE is None:
        with _RAG_INIT_LOCK:
            if _RAG_INSTANCE is None:
                from memory_rag import MemoryRAG  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

                _RAG_INSTANCE = MemoryRAG()
    return _RAG_INSTANCE


async def get_rag_async() -> Any:
    """Instancia ou retorna o motor RAG de forma assincrona."""
    # SOTA: O Singleton e injetado via thread isolada para nao asfixiar o Event Loop principal
    return await asyncio.to_thread(get_rag)


async def start_worker_and_api() -> Any:
    """Unwired na Etapa 3B: o worker legado foi desconectado de core.runtime.

    O entrypoint direto e `main.py` (API-only). Manter esta funcao como stub
    nomeado preserva o reexport de core/__init__ sem importar worker.startup.
    """
    raise RuntimeError(
        "core.runtime.start_worker_and_api unwired (Etapa 3B): worker.startup removido; "
        "use o entrypoint API-only em main.py"
    )


def _maybe_reload_config() -> bool:
    """Verifica necessidade de hot-reload da config base."""
    return _config.maybe_reload_config()


async def _maybe_reload_config_async() -> bool:
    return await asyncio.to_thread(_config.maybe_reload_config)


def _feature_enabled(flag: str) -> bool:
    return _config.feature_enabled(flag)


def _heuristic_terms(group: str) -> dict[str, int]:
    return _config.heuristic_terms(group)


def _agent_sla_value(agent: str, key: str, default: int) -> int:
    return _config.agent_sla_value(agent, key, default)


def _health_gate_value(key: str, default: Any) -> Any:
    return _config.health_gate_value(key, default)


def _c(agent: str) -> str:
    return _config.get_agent_color(agent)


if __name__ == "__main__":
    import logging
    import sys

    from utils.event_loop import run_asyncio

    logging.basicConfig(
        level=logging.INFO,
        stream=sys.stdout,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )
    logger = logging.getLogger(__name__)
    logger.info("[NEXUS SOTA] Inicializando Master Core Runtime (AioHTTP / Worker)...")
    try:
        run_asyncio(start_worker_and_api())
    except KeyboardInterrupt:
        logger.info("[NEXUS SOTA] Desligamento Gracioso (SIGINT).")
