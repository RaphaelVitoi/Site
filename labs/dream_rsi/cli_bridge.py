"""Thin CLI bridge registering ``agy`` and patching ``codex-cli 0.180+`` compatibility.

Avoids forking or vendoring ``google-research/dream-rsi``. Patches only in memory:
1. ``dream_rsi.agents.AGENTS`` (and ``dream_rsi.cli.evolve.AGENTS`` if already imported);
2. ``dream_rsi.agents.load_agent``;
3. ``dream_rsi.learning.discover.preflight``;
4. ``dream_rsi.agents.base.kill_proc_group`` on Windows (no ``os.killpg``);
5. ``dream_rsi.agents.codex.CodexAgent._build_command`` (replaces removed
   ``--full-auto`` with ``--approve-for-me``) and ``CodexAgent.run`` (passes
   ``stdin=DEVNULL`` to avoid the ``codex-cli 0.180`` EOF hang and kills the
   child cleanly on timeout).
"""

from __future__ import annotations

import asyncio
import contextlib
import os
from pathlib import Path
import subprocess
import sys
from typing import Any

_LAB_ROOT = Path(__file__).resolve().parent
_REPO_ROOT = _LAB_ROOT.parents[1]
for _p in (str(_REPO_ROOT), str(_LAB_ROOT)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

_REGISTERED = False
_CODEX_PATCHED = False
_CODEX_FULL_AUTO_CACHE: dict[str, bool] = {}
_CODEX_FOCUSED_FLAGS_CACHE: dict[str, bool] = {}
_CODEX_FOCUSED_CLI_ARGS: tuple[str, ...] = (
    "--ignore-user-config",
    "--ephemeral",
    "--web-search",
    "disabled",
    "--no-read-memories",
    "--no-subagents",
    "--disable",
    "apps",
    "--disable",
    "browser_use",
    "--disable",
    "browser_use_external",
    "--disable",
    "browser_use_full_cdp_access",
)


def _windows_safe_kill_proc_group(proc: Any) -> None:
    if proc.poll() is not None:
        return
    try:
        proc.terminate()
        proc.wait(timeout=3)
    except Exception:
        with contextlib.suppress(OSError):
            proc.kill()


def _codex_help_text(codex_path: str) -> str:
    try:
        cp = subprocess.run(
            [codex_path, "exec", "--help"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
            check=False,
        )
        return f"{cp.stdout or ''}\n{cp.stderr or ''}"
    except (OSError, subprocess.SubprocessError):
        return ""


def _codex_supports_full_auto(codex_path: str) -> bool:
    if codex_path in _CODEX_FULL_AUTO_CACHE:
        return _CODEX_FULL_AUTO_CACHE[codex_path]
    help_text = _codex_help_text(codex_path)
    supported = True if not help_text else "--full-auto" in help_text
    _CODEX_FULL_AUTO_CACHE[codex_path] = supported
    return supported


def _codex_supports_focused_flags(codex_path: str) -> bool:
    if codex_path in _CODEX_FOCUSED_FLAGS_CACHE:
        return _CODEX_FOCUSED_FLAGS_CACHE[codex_path]
    help_text = _codex_help_text(codex_path)
    supported = bool(help_text and "--ignore-user-config" in help_text and "--no-subagents" in help_text)
    _CODEX_FOCUSED_FLAGS_CACHE[codex_path] = supported
    return supported


def _codex_focused_cli_enabled() -> bool:
    raw = os.environ.get("CODEX_FOCUSED_CLI", "1").strip().lower()
    return raw not in {"0", "false", "no", "off"}


def _rewrite_codex_command(cmd: list[str]) -> list[str]:
    if not cmd:
        return cmd
    rewritten = list(cmd)
    if "--full-auto" in rewritten and not _codex_supports_full_auto(rewritten[0]):
        rewritten = ["--approve-for-me" if token == "--full-auto" else token for token in rewritten]
    if (
        _codex_focused_cli_enabled()
        and len(rewritten) >= 2
        and rewritten[1] == "exec"
        and "--ignore-user-config" not in rewritten
        and _codex_supports_focused_flags(rewritten[0])
    ):
        rewritten = [*rewritten[:2], *_CODEX_FOCUSED_CLI_ARGS, *rewritten[2:]]
    return rewritten


def _patched_codex_run(
    self: Any,
    *,
    prompt: str,
    workspace: Path,
    node_dir: Path,
    log_dir: Path,
    guide: dict[str, Any],
    run_cwd: Path | None = None,
    stage: str | None = None,
) -> Any:
    """Run ``CodexAgent`` with ``stdin=DEVNULL`` and clean timeout kill."""
    del node_dir, guide, stage
    from dream_rsi.agents.base import AgentResult, save_prompt, save_run_logs  # noqa: PLC0415

    save_prompt(log_dir, prompt)
    last_message = log_dir / "codex_last_message.txt"
    cwd = run_cwd or workspace

    try:
        cmd = self._build_command(cwd, prompt, last_message)
    except (FileNotFoundError, RuntimeError) as exc:
        return AgentResult(status="failed", message=str(exc))

    async def _run() -> subprocess.CompletedProcess[str]:
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdin=asyncio.subprocess.DEVNULL,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT,
            cwd=str(cwd),
            env=os.environ.copy(),
        )
        try:
            if self.timeout_sec:
                stdout, _ = await asyncio.wait_for(proc.communicate(), timeout=self.timeout_sec)
            else:
                stdout, _ = await proc.communicate()
        except TimeoutError:
            with contextlib.suppress(ProcessLookupError, OSError):
                proc.kill()
            with contextlib.suppress(Exception):
                await proc.wait()
            raise
        return subprocess.CompletedProcess(
            cmd,
            proc.returncode or 0,
            (stdout or b"").decode("utf-8", errors="replace"),
        )

    try:
        cp = asyncio.run(_run())
    except TimeoutError:
        return AgentResult(status="failed", message=f"codex timeout after {self.timeout_sec}s")
    except Exception as exc:
        return AgentResult(status="failed", message=str(exc))

    save_run_logs(log_dir, stdout=cp.stdout or "", command=cmd)
    if cp.returncode != 0:
        return AgentResult(status="failed", message=f"codex exit {cp.returncode}")
    return AgentResult(message="codex finished")


def patch_codex_compat() -> None:
    """Patch ``CodexAgent`` for ``codex-cli >= 0.180`` (no ``--full-auto``, stdin EOF, timeout kill)."""
    global _CODEX_PATCHED
    if _CODEX_PATCHED:
        return

    import dream_rsi.agents.codex as codex_mod  # noqa: PLC0415

    orig_build_command = codex_mod.CodexAgent._build_command

    def _wrapped_build_command(self: Any, workspace: Path, prompt: str, last_message: Path) -> list[str]:
        cmd = list(orig_build_command(self, workspace, prompt, last_message))
        return _rewrite_codex_command(cmd)

    codex_mod.CodexAgent._build_command = _wrapped_build_command  # type: ignore[method-assign]
    codex_mod.CodexAgent.run = _patched_codex_run  # type: ignore[method-assign]
    _CODEX_PATCHED = True


def _make_agy_load_agent(orig_load_agent: Any, agy_agent_mod: Any) -> Any:
    def _wrapped_load_agent(name: str, *, explore_shell: bool | None = None) -> Any:
        if name.strip().lower() == "agy":
            agent = agy_agent_mod.from_env()
            if explore_shell is not None:
                agent.explore_shell = explore_shell
            return agent
        return orig_load_agent(name, explore_shell=explore_shell)

    return _wrapped_load_agent


def _make_agy_preflight(orig_preflight: Any, agy_agent_mod: Any) -> Any:
    def _wrapped_preflight(agent: str) -> str | None:
        if agent.strip().lower() == "agy":
            agy_bin = os.environ.get("AGY_BIN", "agy").strip() or "agy"
            if agy_agent_mod.resolve_agy_bin(agy_bin) is None:
                return f"agy CLI not found: {agy_bin} (run `agy login` after installing)"
            return None
        return orig_preflight(agent)

    return _wrapped_preflight


def register_agy_agent() -> None:
    """Register the ``agy`` backend inside the installed ``dream_rsi`` package in memory."""
    global _REGISTERED
    if _REGISTERED:
        patch_codex_compat()
        return

    import dream_rsi.agents as agents_mod  # noqa: PLC0415
    import dream_rsi.agents.base as base_mod  # noqa: PLC0415
    import dream_rsi.learning.discover as discover_mod  # noqa: PLC0415

    from labs.dream_rsi import agy_agent as agy_agent_mod  # noqa: PLC0415

    if "agy" not in agents_mod.AGENTS:
        setattr(agents_mod, "AGENTS", (*agents_mod.AGENTS, "agy"))  # noqa: B010

    evolve_mod = sys.modules.get("dream_rsi.cli.evolve")
    if evolve_mod is not None and hasattr(evolve_mod, "AGENTS") and "agy" not in evolve_mod.AGENTS:
        evolve_mod.AGENTS = agents_mod.AGENTS  # type: ignore[attr-defined]

    agents_mod.load_agent = _make_agy_load_agent(agents_mod.load_agent, agy_agent_mod)  # type: ignore[assignment]
    discover_mod.preflight = _make_agy_preflight(discover_mod.preflight, agy_agent_mod)  # type: ignore[assignment]

    if os.name == "nt":
        base_mod.kill_proc_group = _windows_safe_kill_proc_group  # type: ignore[assignment]

    patch_codex_compat()
    _REGISTERED = True


def main(argv: list[str] | None = None) -> int:
    register_agy_agent()
    patch_codex_compat()
    from dream_rsi.cli.main import main as drsi_main  # noqa: PLC0415

    return drsi_main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
