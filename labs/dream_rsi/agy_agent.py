"""Thin Antigravity CLI (``agy``) backend for Dream-RSI Offline Lab.

Conforms to ``dream_rsi.agents.base.Agent`` without forking upstream
``google-research/dream-rsi``. Follows strict single-account ToS governance:
- invokes only the official unmodified ``agy`` / ``agy.exe`` binary;
- strips ``GEMINI_API_KEY`` / ``GEMINI_API_KEYS`` / ``GOOGLE_API_KEY`` from the
  subprocess environment (zero mixing of Antigravity OAuth and API keys);
- fails fast on quota (``exit 3``) or authentication errors with zero retries
  and zero account switching;
- terminates subprocesses cleanly on Windows without calling ``os.killpg``.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
from typing import Any

from dream_rsi.agents.base import (
    SHUTDOWN,
    AgentResult,
    register_proc,
    save_prompt,
    save_run_logs,
    unregister_proc,
)

_STRIPPED_API_ENV_KEYS = ("GEMINI_API_KEY", "GEMINI_API_KEYS", "GOOGLE_API_KEY")
_MAX_INLINE_PROMPT_CHARS = 24_000
_DEFAULT_FOCUSED_AGENT_NAME = "cli-executor"
_DISABLE_AGENT_SENTINELS = frozenset({"none", "default", "off", "harness"})

_QUOTA_AUTH_PATTERNS = (
    "quota",
    "rate limit",
    "resource_exhausted",
    "not logged in",
    "login required",
    "unauthenticated",
    "sign in",
    "please run agy login",
)


def resolve_agy_bin(agy_bin: str = "agy") -> str | None:
    """Resolve the official Antigravity CLI binary on Windows or POSIX."""
    raw = (agy_bin or "agy").strip()
    if raw and raw != "agy":
        path = Path(raw)
        if path.is_file():
            return str(path.resolve())
        return shutil.which(raw)

    found = shutil.which("agy")
    if found:
        return found

    local_appdata = os.environ.get("LOCALAPPDATA", "").strip()
    if local_appdata:
        candidate = Path(local_appdata) / "agy" / "bin" / "agy.exe"
        if candidate.is_file():
            return str(candidate)
    home_candidate = Path.home() / ".local" / "bin" / "agy"
    if home_candidate.is_file():
        return str(home_candidate)
    return None


def _terminate_proc(proc: subprocess.Popen[str]) -> None:
    """Terminate a subprocess cleanly on Windows and POSIX without raw ``os.killpg`` on Windows."""
    if proc.poll() is not None:
        return
    if os.name == "nt":
        try:
            proc.terminate()
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=5)
        except OSError:
            pass
        return
    from dream_rsi.agents.base import kill_proc_group  # noqa: PLC0415

    kill_proc_group(proc)


def _extract_text_value(value: Any) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        parts: list[str] = []
        for item in value:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict) and isinstance(item.get("text"), str):
                parts.append(item["text"])
        return "".join(parts)
    if isinstance(value, dict) and isinstance(value.get("text"), str):
        return value["text"]
    return ""


def _parse_agy_stream(raw: str) -> tuple[str, str]:
    """Extract ``(assistant_final_text, error_event_text)`` from ``agy`` NDJSON output.

    Supports both the verified ``agy.exe 1.6.4`` schema (top-level ``"event"``
    with ``step_update`` / ``result`` / ``error``) and the generic ``"type"``
    schema, falling back to plain text when no JSON events are present.
    """
    texts: list[str] = []
    deltas: list[str] = []
    errors: list[str] = []
    saw_event = False

    for line in raw.splitlines():
        s = line.strip()
        if not s.startswith("{"):
            continue
        try:
            ev = json.loads(s)
        except json.JSONDecodeError:
            continue
        if not isinstance(ev, dict):
            continue

        if "event" in ev:
            saw_event = True
            ev_kind = str(ev.get("event", "")).lower()
            if ev_kind == "error":
                errors.append(json.dumps(ev, ensure_ascii=False))
            elif ev_kind == "step_update":
                su = ev.get("step_update")
                if isinstance(su, dict):
                    if su.get("step_type") == "agent_response" and isinstance(su.get("text_delta"), str):
                        deltas.append(su["text_delta"])
                    if su.get("error") or str(su.get("state", "")).upper() == "ERROR":
                        errors.append(json.dumps(ev, ensure_ascii=False))
            elif ev_kind == "result":
                res = ev.get("result")
                if isinstance(res, dict):
                    extracted = _extract_text_value(res.get("response"))
                    if extracted:
                        texts = [extracted]
                    status = str(res.get("status", "")).upper()
                    if (status and status not in {"SUCCESS", "OK"}) or res.get("error"):
                        errors.append(json.dumps(ev, ensure_ascii=False))
            continue

        if "type" not in ev:
            continue
        saw_event = True
        kind = str(ev.get("type", "")).lower()

        if kind == "error":
            errors.append(json.dumps(ev, ensure_ascii=False))
        elif kind == "result":
            resp = ev.get("response") or ev.get("result") or ev.get("text")
            extracted = _extract_text_value(resp)
            if extracted:
                texts = [extracted]
            if ev.get("is_error") or ev.get("status") == "error":
                errors.append(json.dumps(ev, ensure_ascii=False))
        elif kind == "message" and ev.get("role") == "assistant":
            extracted = _extract_text_value(ev.get("content"))
            if extracted:
                (deltas if ev.get("delta") else texts).append(extracted)
        elif kind == "assistant":
            msg = ev.get("message")
            extracted = _extract_text_value(msg.get("content") if isinstance(msg, dict) else ev.get("content"))
            if extracted:
                texts.append(extracted)
        elif kind == "content_block_delta":
            delta = ev.get("delta")
            if isinstance(delta, dict) and isinstance(delta.get("text"), str):
                deltas.append(delta["text"])

    if not saw_event:
        return raw, ""
    final = "\n".join(texts) if texts else "".join(deltas)
    return final, "\n".join(errors)


def _is_quota_or_auth_error(returncode: int, stderr: str, error_text: str) -> bool:
    if returncode == 3:
        return True
    blob = f"{stderr}\n{error_text}".lower()
    return any(pattern in blob for pattern in _QUOTA_AUTH_PATTERNS)


def _parse_bool_env(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in ("1", "true", "yes", "on")


def _redact_command(cmd: list[str]) -> list[str]:
    if len(cmd) >= 2 and cmd[-2] == "-p":
        return [*cmd[:-1], "<prompt in prompt.txt>"]
    return list(cmd)


class AgyAgent:
    """Dream-RSI coding agent backed by the official Antigravity CLI (``agy``)."""

    name = "agy"

    def __init__(
        self,
        *,
        agy_bin: str = "agy",
        model: str | None = None,
        effort: str | None = None,
        agent: str | None = None,
        timeout_sec: float = 600.0,
        sandbox: bool = False,
        no_server: bool = False,
        explore_shell: bool = False,
        extra_args: list[str] | None = None,
    ) -> None:
        self.agy_bin = agy_bin
        self.model = model
        self.effort = effort
        self.agent = agent
        self.timeout_sec = timeout_sec
        self.sandbox = sandbox
        self.no_server = no_server
        self.explore_shell = explore_shell
        self.extra_args = list(extra_args) if extra_args else []

    def _build_command(
        self,
        bin_path: str,
        prompt: str,
        *,
        stage: str | None = None,
        prompt_file: Path | None = None,
    ) -> list[str]:
        normalized_stage = (stage or "explore").strip().lower()
        mode = "auto" if normalized_stage == "learning" or self.explore_shell else "accept-edits"
        cmd = [
            bin_path,
            "--output-format",
            "stream-json",
            "--disable-slash-commands",
            "--mode",
            mode,
        ]
        if self.model:
            cmd.extend(["--model", self.model])
        if self.effort:
            cmd.extend(["--effort", self.effort])
        if self.agent and self.agent.strip().lower() not in _DISABLE_AGENT_SENTINELS:
            cmd.extend(["--agent", self.agent.strip()])
        if self.timeout_sec > 0:
            cmd.extend(["--print-timeout", f"{max(1, int(self.timeout_sec))}s"])
        if self.sandbox:
            cmd.append("--sandbox")
        if self.no_server:
            cmd.append("--no-server")
        cmd.extend(self.extra_args)

        effective_prompt = prompt
        if len(prompt) > _MAX_INLINE_PROMPT_CHARS and prompt_file is not None:
            effective_prompt = f"Read and follow all instructions in {prompt_file}"
        cmd.extend(["-p", effective_prompt])
        return cmd

    def _build_env(self) -> dict[str, str]:
        env = os.environ.copy()
        for key in _STRIPPED_API_ENV_KEYS:
            env.pop(key, None)
        return env

    def _spawn(
        self,
        cmd: list[str],
        env: dict[str, str],
        cwd: Path,
    ) -> tuple[int, str, str, bool]:
        popen_kwargs: dict[str, Any] = {
            "stdin": subprocess.DEVNULL,
            "stdout": subprocess.PIPE,
            "stderr": subprocess.PIPE,
            "text": True,
            "encoding": "utf-8",
            "errors": "replace",
            "env": env,
            "cwd": str(cwd),
        }
        if os.name != "nt":
            popen_kwargs["start_new_session"] = True
        proc = subprocess.Popen(cmd, **popen_kwargs)
        register_proc(proc)
        try:
            try:
                out, err = proc.communicate(timeout=self.timeout_sec)
                return proc.returncode or 0, out or "", err or "", False
            except subprocess.TimeoutExpired:
                _terminate_proc(proc)
                out, err = proc.communicate()
                return proc.returncode or -1, out or "", err or "", True
            except BaseException:
                _terminate_proc(proc)
                proc.wait()
                raise
        finally:
            unregister_proc(proc)

    def run(
        self,
        *,
        prompt: str,
        workspace: Path,
        node_dir: Path,
        log_dir: Path,
        guide: dict[str, Any],
        run_cwd: Path | None = None,
        stage: str | None = None,
    ) -> AgentResult:
        del node_dir, guide
        prompt_file = save_prompt(log_dir, prompt)

        if SHUTDOWN.is_set():
            return AgentResult(status="failed", message="interrupted")

        bin_path = resolve_agy_bin(self.agy_bin)
        if not bin_path:
            return AgentResult(
                status="failed",
                message=f"agy CLI not found ({self.agy_bin!r}). Install Antigravity CLI and run `agy login`.",
            )

        cwd = run_cwd or workspace
        cmd = self._build_command(bin_path, prompt, stage=stage, prompt_file=prompt_file)
        redacted_cmd = _redact_command(cmd)
        env = self._build_env()

        try:
            returncode, raw_out, stderr, timed_out = self._spawn(cmd, env, cwd)
        except OSError as exc:
            save_run_logs(log_dir, stdout="", stderr=str(exc), command=redacted_cmd)
            return AgentResult(status="failed", message=f"failed to launch agy: {exc}")

        final_text, error_text = _parse_agy_stream(raw_out)
        log_dir.mkdir(parents=True, exist_ok=True)
        (log_dir / "events.jsonl").write_text(raw_out, encoding="utf-8")
        save_run_logs(log_dir, stdout=final_text, stderr=stderr, command=redacted_cmd)

        if timed_out:
            return AgentResult(status="failed", message=f"agy timeout after {self.timeout_sec}s")

        if returncode != 0:
            tail = (error_text or stderr or final_text)[:500]
            if _is_quota_or_auth_error(returncode, stderr, error_text):
                return AgentResult(
                    status="failed",
                    message=f"agy quota/auth error (exit {returncode}, no retry): {tail}",
                )
            return AgentResult(status="failed", message=f"agy exit {returncode}: {tail}")

        if error_text and _is_quota_or_auth_error(0, "", error_text):
            return AgentResult(
                status="failed",
                message=f"agy quota/auth error (stream, no retry): {error_text[:500]}",
            )

        return AgentResult(status="ok", message="agy finished")


def _resolve_default_agent() -> str | None:
    if "AGY_AGENT" in os.environ:
        raw = os.environ.get("AGY_AGENT", "").strip()
        if not raw or raw.lower() in _DISABLE_AGENT_SENTINELS:
            return None
        return raw
    candidate = Path.home() / ".gemini" / "config" / "agents" / _DEFAULT_FOCUSED_AGENT_NAME / "agent.md"
    if candidate.is_file():
        return _DEFAULT_FOCUSED_AGENT_NAME
    return None


def from_env() -> AgyAgent:
    raw_timeout = os.environ.get("AGY_TIMEOUT_SEC", "600").strip()
    timeout_sec = float(raw_timeout) if raw_timeout else 600.0
    extra_raw = os.environ.get("AGY_EXTRA_ARGS", "").strip()
    return AgyAgent(
        agy_bin=os.environ.get("AGY_BIN", "agy").strip() or "agy",
        model=os.environ.get("AGY_MODEL", "").strip() or None,
        effort=os.environ.get("AGY_EFFORT", "").strip() or None,
        agent=_resolve_default_agent(),
        timeout_sec=timeout_sec,
        sandbox=_parse_bool_env("AGY_SANDBOX"),
        no_server=_parse_bool_env("AGY_NO_SERVER"),
        explore_shell=_parse_bool_env("AGY_EXPLORE_SHELL"),
        extra_args=shlex.split(extra_raw) if extra_raw else [],
    )
