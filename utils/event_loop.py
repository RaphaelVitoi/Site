"""Utilitario de inicializacao do event loop com suporte a winloop no Windows."""

from __future__ import annotations

import asyncio
from collections.abc import Coroutine
import os
import sys
from typing import Any


def _should_use_winloop() -> bool:
    """Retorna True quando winloop deve ser usado no Windows 11/Win32."""
    if sys.platform != "win32":
        return False
    return os.environ.get("NEXUS_DISABLE_WINLOOP", "").strip().lower() not in {"1", "true", "yes"}


def _silence_proactor_reset(loop: asyncio.AbstractEventLoop, context: dict[str, Any]) -> None:
    """Silencia WinError 10054 inofensivo durante _call_connection_lost no Windows."""
    exc = context.get("exception")
    if isinstance(exc, (ConnectionResetError, OSError)) and getattr(exc, "winerror", None) == 10054:
        return
    handle_str = str(context.get("handle", ""))
    message_str = str(context.get("message", ""))
    if "_call_connection_lost" in handle_str or "_call_connection_lost" in message_str:
        return
    loop.default_exception_handler(context)


def run_asyncio[T](coro: Coroutine[Any, Any, T]) -> T:
    """Executa uma corrotina raiz com winloop (libuv) no Windows quando disponivel."""
    if _should_use_winloop():
        try:
            import winloop  # type: ignore[import-not-found]  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

            return winloop.run(coro)
        except ImportError:
            pass
    return asyncio.run(coro)
