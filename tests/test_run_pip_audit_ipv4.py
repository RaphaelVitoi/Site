"""Testes unitarios para scripts/ops/run_pip_audit_ipv4.py."""

from __future__ import annotations

import os
from pathlib import Path
import socket
import subprocess
import sys

import pytest

from scripts.ops import run_pip_audit_ipv4 as wrapper


@pytest.mark.unit
def test_sitecustomize_sorts_ipv4_before_ipv6(tmp_path: Path) -> None:
    (tmp_path / "sitecustomize.py").write_text(wrapper._SITECUSTOMIZE_SOURCE, encoding="utf-8")
    code = (
        "import socket; "
        "orig = lambda *a, **k: ["
        "(socket.AF_INET6, socket.SOCK_STREAM, 6, '', ('::1', 443, 0, 0)), "
        "(socket.AF_INET, socket.SOCK_STREAM, 6, '', ('127.0.0.1', 443)), "
        "(socket.AF_INET6, socket.SOCK_STREAM, 6, '', ('2a04::1', 443, 0, 0)), "
        "]; "
        "import sitecustomize; "
        "sitecustomize._orig_getaddrinfo = orig; "
        "res = socket.getaddrinfo('pypi.org', 443); "
        "assert [r[0] for r in res] == [socket.AF_INET, socket.AF_INET6, socket.AF_INET6]"
    )
    env = dict(os.environ)
    env["PYTHONPATH"] = str(tmp_path)
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=False)
    assert proc.returncode == 0, proc.stderr
    assert socket.AF_INET != socket.AF_INET6


@pytest.mark.unit
def test_passthrough_args_and_stdout(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    seen: list[list[str]] = []

    def _fake_run(cmd: list[str], env: dict[str, str], wall_timeout: float) -> tuple[int | None, bytes, bytes]:
        seen.append(cmd)
        assert wall_timeout == 45.0
        assert "PYTHONPATH" in env
        assert env["PIP_DEFAULT_TIMEOUT"] == "30"
        return 0, b'{"dependencies": []}', b""

    monkeypatch.setattr(wrapper, "_run_attempt", _fake_run)
    rc = wrapper.main(["--wall-timeout", "45", "--retries", "1", "-r", "requirements.txt", "--format", "json"])
    assert rc == 0
    assert seen == [[sys.executable, "-m", "pip_audit", "-r", "requirements.txt", "--format", "json"]]
    assert capsys.readouterr().out == '{"dependencies": []}'


@pytest.mark.unit
def test_retries_after_timeout_and_succeeds(monkeypatch: pytest.MonkeyPatch) -> None:
    results = iter([(None, b"", b""), (0, b"ok", b"")])
    monkeypatch.setattr(wrapper, "_run_attempt", lambda _c, _e, _t: next(results))
    assert wrapper.main(["--wall-timeout", "1", "--retries", "1"]) == 0


@pytest.mark.unit
def test_fails_closed_when_all_retries_timeout(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(wrapper, "_run_attempt", lambda _c, _e, _t: (None, b"", b""))
    rc = wrapper.main(["--wall-timeout", "1", "--retries", "1"])
    assert rc == 124
    assert "falhou fechado" in capsys.readouterr().err


@pytest.mark.unit
def test_sitecustomize_chains_existing_pythonpath_sitecustomize(tmp_path: Path) -> None:
    patch_dir = tmp_path / "ipv4_patch"
    downstream_dir = tmp_path / "downstream"
    marker = tmp_path / "chained.ok"
    patch_dir.mkdir()
    downstream_dir.mkdir()

    (patch_dir / "sitecustomize.py").write_text(wrapper._SITECUSTOMIZE_SOURCE, encoding="utf-8")
    (downstream_dir / "sitecustomize.py").write_text(
        f"from pathlib import Path\nPath({str(marker)!r}).write_text('chained', encoding='utf-8')\n",
        encoding="utf-8",
    )

    env = dict(os.environ)
    env["PYTHONPATH"] = f"{patch_dir}{os.pathsep}{downstream_dir}"
    code = (
        "import socket, sitecustomize; "
        "assert hasattr(sitecustomize, '_ipv4_first_getaddrinfo'); "
        "assert socket.getaddrinfo is sitecustomize._ipv4_first_getaddrinfo"
    )
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=False)
    assert proc.returncode == 0, proc.stderr
    assert marker.read_text(encoding="utf-8") == "chained"
