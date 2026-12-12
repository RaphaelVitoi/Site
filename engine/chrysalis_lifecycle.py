"""Lifecycle do servico externo Chrysalis (loopback :8788): ensure idempotente.

Uso:
    ensure_chrysalis_service("http://127.0.0.1:8788")  # nunca lanca

Motivo de existir: a engine AGPL e um processo externo (Bun/Hono via npm
global) fora do runtime do Nexus — o painel degradava para OFFLINE porque
ninguem a subia. Este modulo e a adaptacao aprovada em 2026-12-09: o Nexus
passa a gerir o ciclo de vida SOMENTE do processo (nunca do codigo AGPL,
que continua intocado e acessado apenas via HTTP pelo bridge).

Contrato:
- loopback HTTP apenas; base HTTPS/remota nunca dispara spawn;
- idempotente: se a porta ja serve, nao spawna nada;
- autostart ligado por padrao quando o binario e localizado; desligar com
  CHRYSALIS_AUTOSTART=false (ambiente os.environ ou HKCU/HKLM, doutrina S3.1
  via `engine.chrysalis_bridge._env_or_reg`);
- anti-spam: falha entra em cooldown de 60s por base_url (o painel faz
  poll de 15-30s — sem cooldown cada poll tentaria um spawn);
- spawn identico ao gerenciador manual `scripts/ops/Start-ChrysalisEngine.ps1`
  (pwsh oculto, `--lan false`, `--open-browser false`), pronto em ate 10s;
- toda falha vira dict OFFLINE com `reason` nomeado — nunca excecao.
"""

from __future__ import annotations

from collections.abc import Callable
import logging
from pathlib import Path
import shutil
import socket
import subprocess
import threading
import time
from urllib.parse import urlparse

logger = logging.getLogger(__name__)

__all__ = [
    "autostart_enabled",
    "build_spawn_command",
    "ensure_chrysalis_service",
    "resolve_chrysalis_binary",
]

_LOOPBACK_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
_FALSEY = frozenset({"0", "false", "no", "off"})
_DEFAULT_PORT = 8788

_lock = threading.Lock()
_last_failure_at: dict[str, float] = {}


def autostart_enabled() -> bool:
    """Padrao ligado (decisao operacional 2026-12-09); so o falsey explicito desliga."""
    from engine.chrysalis_bridge import _env_or_reg  # noqa: PLC0415 - reuso da doutrina de ambiente sem ciclo de import no topo

    return _env_or_reg("CHRYSALIS_AUTOSTART").strip().lower() not in _FALSEY


def resolve_chrysalis_binary() -> str | None:
    """Mesma ordem do Start-ChrysalisEngine.ps1: PATH, depois npm global."""
    found = shutil.which("chrysalis")
    if found:
        return found
    appdata = Path.home() / "AppData" / "Roaming" / "npm"
    for candidate in (appdata / "chrysalis.cmd", appdata / "chrysalis.ps1", appdata / "chrysalis"):
        if candidate.exists():
            return str(candidate)
    return None


def build_spawn_command(binary: str, port: int) -> list[str]:
    """Comando de subida identico ao do gerenciador manual (pwsh oculto)."""
    inner = f"& '{binary}' start --port {port} --open-browser false --lan false"
    if shutil.which("pwsh.exe") or shutil.which("pwsh"):
        return [
            "pwsh.exe",
            "-NoProfile",
            "-NonInteractive",
            "-WindowStyle",
            "Hidden",
            "-Command",
            inner,
        ]
    return [binary, "start", "--port", str(port), "--open-browser", "false", "--lan", "false"]


def _default_spawn(cmd: list[str]) -> None:
    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    subprocess.Popen(
        cmd,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        stdin=subprocess.DEVNULL,
        creationflags=creationflags,
        close_fds=True,
    )


def _port_serving(host: str, port: int) -> bool:
    try:
        with socket.create_connection((host, port), timeout=0.5):
            return True
    except OSError:
        return False


def _offline(reason: str) -> dict[str, object]:
    return {"status": "OFFLINE", "started": False, "reason": reason}


def _await_ready(
    probe: Callable[[], bool],
    *,
    now: Callable[[], float],
    deadline: float,
    poll_interval_s: float,
) -> bool:
    while True:
        if probe():
            return True
        if now() >= deadline:
            return False
        if poll_interval_s > 0:
            time.sleep(poll_interval_s)


def _spawn_under_lock(
    base_url: str,
    port: int,
    *,
    probe: Callable[[], bool],
    resolve: Callable[[], str | None],
    spawn_fn: Callable[[list[str]], None],
    now: Callable[[], float],
    poll_interval_s: float,
    ready_timeout_s: float,
    cooldown_s: float,
) -> dict[str, object]:
    last = _last_failure_at.get(base_url)
    if last is not None and now() - last < cooldown_s:
        return _offline("spawn-cooldown")
    binary = resolve()
    if not binary:
        _last_failure_at[base_url] = now()
        return _offline("binary-not-found")
    spawn_fn(build_spawn_command(binary, port))
    if _await_ready(probe, now=now, deadline=now() + ready_timeout_s, poll_interval_s=poll_interval_s):
        _last_failure_at.pop(base_url, None)
        return {"status": "ONLINE", "started": True, "reason": "spawned"}
    _last_failure_at[base_url] = now()
    return _offline("spawn-timeout")


def ensure_chrysalis_service(
    base_url: str,
    *,
    spawn: Callable[[list[str]], None] | None = None,
    is_serving: Callable[[], bool] | None = None,
    resolve_binary: Callable[[], str | None] | None = None,
    autostart_enabled: Callable[[], bool] | None = None,
    monotonic: Callable[[], float] | None = None,
    poll_interval_s: float = 0.5,
    ready_timeout_s: float = 10.0,
    cooldown_s: float = 60.0,
) -> dict[str, object]:
    """Garante o servico no ar ou declara OFFLINE com motivo. Nunca lanca."""
    parsed = urlparse(base_url)
    host = parsed.hostname or ""
    port = parsed.port or _DEFAULT_PORT
    probe = is_serving or (lambda: _port_serving(host, port))
    enabled = autostart_enabled or globals()["autostart_enabled"]
    resolve = resolve_binary or resolve_chrysalis_binary
    spawn_fn = spawn or _default_spawn
    now = monotonic or time.monotonic

    try:
        if probe():
            return {"status": "ONLINE", "started": False, "reason": "already-serving"}
        if parsed.scheme != "http" or host not in _LOOPBACK_HOSTS:
            return _offline("non-loopback-base-url")
        if not enabled():
            return _offline("autostart-disabled")
        with _lock:
            return _spawn_under_lock(
                base_url,
                port,
                probe=probe,
                resolve=resolve,
                spawn_fn=spawn_fn,
                now=now,
                poll_interval_s=poll_interval_s,
                ready_timeout_s=ready_timeout_s,
                cooldown_s=cooldown_s,
            )
    except Exception as exc:  # lifecycle jamais derruba o chamador
        try:
            with _lock:
                _last_failure_at[base_url] = now()
        except Exception:
            logger.debug("ensure: falha ao registrar cooldown da base %s", base_url, exc_info=True)
        return {"status": "OFFLINE", "started": False, "reason": f"spawn-error:{exc}"}
