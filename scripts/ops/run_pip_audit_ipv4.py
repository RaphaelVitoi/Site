#!/usr/bin/env python3
"""Executa ``pip_audit`` com resolucao DNS IPv4-first, timeout e retry controlado.

Equivalente Python ao ``--dns-result-order=ipv4first`` usado no ``npm audit`` em
``scripts/ops/cwv_gate.ps1``: evita stalls de TCP IPv6 contra PyPI/Fastly sem
afrouxar verificacao (falha sempre fechado com exit 124 se esgotar tentativas).
"""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile

_SITECUSTOMIZE_SOURCE = """import importlib.util
import os
import socket
import sys

_orig_getaddrinfo = socket.getaddrinfo


def _ipv4_first_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    results = _orig_getaddrinfo(host, port, family, type, proto, flags)
    return sorted(results, key=lambda entry: 0 if entry[0] == socket.AF_INET else 1)


socket.getaddrinfo = _ipv4_first_getaddrinfo

# Encadeia qualquer outro sitecustomize.py existente adiante no sys.path para nao sombrea-lo.
_self_dir = os.path.normcase(os.path.realpath(os.path.dirname(__file__)))
for _entry in sys.path:
    if not _entry:
        continue
    _norm_entry = os.path.normcase(os.path.realpath(_entry))
    if _norm_entry == _self_dir:
        continue
    _candidate = os.path.join(_entry, "sitecustomize.py")
    if os.path.isfile(_candidate):
        _spec = importlib.util.spec_from_file_location("_chained_sitecustomize", _candidate)
        if _spec is not None and _spec.loader is not None:
            _mod = importlib.util.module_from_spec(_spec)
            _spec.loader.exec_module(_mod)
        break
"""


def _parse_wrapper_args(argv: list[str]) -> tuple[float, int, list[str]]:
    wall_timeout = 120.0
    retries = 1
    passthrough: list[str] = []
    idx = 0
    while idx < len(argv):
        token = argv[idx]
        if token == "--wall-timeout" and idx + 1 < len(argv):
            wall_timeout = float(argv[idx + 1])
            idx += 2
            continue
        if token == "--retries" and idx + 1 < len(argv):
            retries = max(0, int(argv[idx + 1]))
            idx += 2
            continue
        passthrough.append(token)
        idx += 1
    return wall_timeout, retries, passthrough


def _build_env(patch_dir: str) -> dict[str, str]:
    env = dict(os.environ)
    prev_py = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = f"{patch_dir}{os.pathsep}{prev_py}" if prev_py else patch_dir
    env.setdefault("PIP_DEFAULT_TIMEOUT", "30")
    return env


def _terminate_proc(proc: subprocess.Popen[bytes]) -> None:
    if proc.poll() is not None:
        return
    try:
        proc.terminate()
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait(timeout=5)
    except OSError:
        pass


def _run_attempt(cmd: list[str], env: dict[str, str], wall_timeout: float) -> tuple[int | None, bytes, bytes]:
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    try:
        out, err = proc.communicate(timeout=wall_timeout)
        return int(proc.returncode or 0), out, err
    except subprocess.TimeoutExpired:
        _terminate_proc(proc)
        return None, b"", b""


def _write_stdout_stderr(out: bytes, err: bytes) -> None:
    if out:
        sys.stdout.buffer.write(out)
        sys.stdout.buffer.flush()
    if err:
        sys.stderr.buffer.write(err)
        sys.stderr.buffer.flush()


def main(argv: list[str] | None = None) -> int:
    wall_timeout, retries, passthrough = _parse_wrapper_args(list(sys.argv[1:] if argv is None else argv))
    cmd = [sys.executable, "-m", "pip_audit", *passthrough]

    with tempfile.TemporaryDirectory(prefix="pip_audit_ipv4_") as tmp_dir:
        (Path(tmp_dir) / "sitecustomize.py").write_text(_SITECUSTOMIZE_SOURCE, encoding="utf-8")
        env = _build_env(tmp_dir)
        attempts = retries + 1
        for attempt in range(1, attempts + 1):
            rc, out, err = _run_attempt(cmd, env, wall_timeout)
            if rc is not None:
                _write_stdout_stderr(out, err)
                return rc
            print(
                f"[pip_audit_ipv4] timeout apos {wall_timeout:.0f}s (tentativa {attempt}/{attempts}).",
                file=sys.stderr,
                flush=True,
            )
    print("[pip_audit_ipv4] falhou fechado: todas as tentativas excederam o timeout.", file=sys.stderr, flush=True)
    return 124


if __name__ == "__main__":
    raise SystemExit(main())
