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
import queue
import shlex
import shutil
import subprocess
import threading
import time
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


def _parse_json_object_line(line: str) -> dict[str, Any] | None:
    s = line.strip()
    if not s.startswith("{"):
        return None
    try:
        ev = json.loads(s)
    except json.JSONDecodeError:
        return None
    return ev if isinstance(ev, dict) else None


def _extract_input_tokens(usage: Any) -> int:
    if not isinstance(usage, dict):
        return 0
    raw_in = usage.get("input_tokens")
    if isinstance(raw_in, (int, float)) and raw_in > 0:
        return int(raw_in)
    return 0


def _handle_step_update_event(ev: dict[str, Any], deltas: list[str], errors: list[str]) -> None:
    su = ev.get("step_update")
    if not isinstance(su, dict):
        return
    if su.get("step_type") == "agent_response" and isinstance(su.get("text_delta"), str):
        deltas.append(su["text_delta"])
    if su.get("error") or str(su.get("state", "")).upper() == "ERROR":
        errors.append(json.dumps(ev, ensure_ascii=False))


def _handle_result_event(ev: dict[str, Any], texts: list[str], errors: list[str]) -> None:
    res = ev.get("result")
    if not isinstance(res, dict):
        return
    extracted = _extract_text_value(res.get("response"))
    if extracted:
        texts[:] = [extracted]
    status = str(res.get("status", "")).upper()
    if (status and status not in {"SUCCESS", "OK"}) or res.get("error"):
        errors.append(json.dumps(ev, ensure_ascii=False))


def _handle_agy_event_schema(ev: dict[str, Any], texts: list[str], deltas: list[str], errors: list[str]) -> None:
    ev_kind = str(ev.get("event", "")).lower()
    if ev_kind == "error":
        errors.append(json.dumps(ev, ensure_ascii=False))
    elif ev_kind == "step_update":
        _handle_step_update_event(ev, deltas, errors)
    elif ev_kind == "result":
        _handle_result_event(ev, texts, errors)


def _handle_generic_result_event(ev: dict[str, Any], texts: list[str], errors: list[str]) -> None:
    resp = ev.get("response") or ev.get("result") or ev.get("text")
    extracted = _extract_text_value(resp)
    if extracted:
        texts[:] = [extracted]
    if ev.get("is_error") or ev.get("status") == "error":
        errors.append(json.dumps(ev, ensure_ascii=False))


def _append_content_block_delta(ev: dict[str, Any], deltas: list[str]) -> None:
    delta = ev.get("delta")
    if isinstance(delta, dict) and isinstance(delta.get("text"), str):
        deltas.append(delta["text"])


def _handle_generic_assistant_event(
    kind: str,
    ev: dict[str, Any],
    texts: list[str],
    deltas: list[str],
) -> None:
    if kind == "message" and ev.get("role") == "assistant":
        extracted = _extract_text_value(ev.get("content"))
        if extracted:
            target = deltas if ev.get("delta") else texts
            target.append(extracted)
        return
    if kind == "assistant":
        msg = ev.get("message")
        extracted = _extract_text_value(msg.get("content") if isinstance(msg, dict) else ev.get("content"))
        if extracted:
            texts.append(extracted)
        return
    if kind == "content_block_delta":
        _append_content_block_delta(ev, deltas)


def _handle_generic_type_schema(ev: dict[str, Any], texts: list[str], deltas: list[str], errors: list[str]) -> None:
    kind = str(ev.get("type", "")).lower()
    if kind == "error":
        errors.append(json.dumps(ev, ensure_ascii=False))
        return
    if kind == "result":
        _handle_generic_result_event(ev, texts, errors)
        return
    _handle_generic_assistant_event(kind, ev, texts, deltas)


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
        ev = _parse_json_object_line(line)
        if ev is None:
            continue
        if "event" in ev:
            saw_event = True
            _handle_agy_event_schema(ev, texts, deltas, errors)
        elif "type" in ev:
            saw_event = True
            _handle_generic_type_schema(ev, texts, deltas, errors)

    if not saw_event:
        return raw, ""
    final = "\n".join(texts) if texts else "".join(deltas)
    return final, "\n".join(errors)


def _extract_step_update_progress(su: Any, seen_step_indices: set[int]) -> tuple[int, int]:
    if not isinstance(su, dict):
        return 0, 0
    if su.get("step_type") != "agent_response" or str(su.get("state", "")).upper() != "DONE":
        return 0, 0
    idx = su.get("step_index")
    if isinstance(idx, int):
        if idx in seen_step_indices:
            return 0, 0
        seen_step_indices.add(idx)
    return 1, _extract_input_tokens(su.get("usage"))


def _extract_step_progress(line: str, seen_step_indices: set[int]) -> tuple[int, int]:
    """Return ``(delta_steps, delta_input_tokens)`` from one NDJSON stream line."""
    ev = _parse_json_object_line(line)
    if ev is None:
        return 0, 0
    if ev.get("event") == "step_update":
        return _extract_step_update_progress(ev.get("step_update"), seen_step_indices)
    kind = str(ev.get("type", "")).lower()
    if kind == "assistant" or (kind == "message" and ev.get("role") == "assistant" and not ev.get("delta")):
        return 1, _extract_input_tokens(ev.get("usage"))
    return 0, 0


def _line_indicates_print_timeout(line: str) -> bool:
    ev = _parse_json_object_line(line)
    if ev is None:
        return False
    res = ev.get("result") if isinstance(ev.get("result"), dict) else ev
    if not isinstance(res, dict):
        return False
    reason = str(res.get("finished_reason") or res.get("finish_reason") or "").strip().lower()
    status = str(res.get("status") or "").strip().upper()
    return reason == "print_timeout" or status == "TIMEOUT"


def _is_print_timeout(returncode: int, stderr: str, error_text: str, raw_out: str = "") -> bool:
    """Detect ``agy --print-timeout`` (which may exit with code 3 and ``finished_reason='print_timeout'``)."""
    for blob in (raw_out, error_text):
        if any(_line_indicates_print_timeout(line) for line in blob.splitlines()):
            return True

    combined = f"{stderr}\n{error_text}".lower()
    if any(pattern in combined for pattern in _QUOTA_AUTH_PATTERNS):
        return False
    return returncode == 3 and ("print_timeout" in combined or "timed out" in combined)


def _is_quota_or_auth_error(returncode: int, stderr: str, error_text: str, raw_out: str = "") -> bool:
    if _is_print_timeout(returncode, stderr, error_text, raw_out):
        return False
    blob = f"{stderr}\n{error_text}".lower()
    if any(pattern in blob for pattern in _QUOTA_AUTH_PATTERNS):
        return True
    return returncode == 3


def _parse_bool_env(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in ("1", "true", "yes", "on")


def _parse_int_env(name: str, default: int = 0) -> int:
    raw = os.environ.get(name, "").strip()
    if not raw:
        return default
    return max(0, int(raw))


def _try_salvage_edited_candidate(node_dir: Path, pre_program_bytes: bytes | None, reason: str) -> bool:
    """Allow upstream evaluator to score an edited candidate when stopped by budget cap/timeout."""
    program_path = node_dir / "artifact" / "program.py"
    if not program_path.is_file():
        return False
    try:
        post_bytes = program_path.read_bytes()
    except OSError:
        return False
    if not post_bytes.strip() or post_bytes == pre_program_bytes:
        return False
    proposal_path = node_dir / "proposal.md"
    try:
        if not proposal_path.is_file() or not proposal_path.read_text(encoding="utf-8", errors="replace").strip():
            proposal_path.write_text(
                f"# Partial candidate salvaged\n\nStopped by {reason}; edited `artifact/program.py` preserved for evaluation.\n",
                encoding="utf-8",
            )
    except OSError:
        return False
    return True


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
        max_steps: int = 0,
        max_input_tokens: int = 0,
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
        self.max_steps = max(0, max_steps)
        self.max_input_tokens = max(0, max_input_tokens)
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

    @staticmethod
    def _start_stream_readers(
        proc: subprocess.Popen[str],
    ) -> tuple[queue.Queue[str | None], list[str], threading.Thread, threading.Thread]:
        stdout_q: queue.Queue[str | None] = queue.Queue()
        stderr_chunks: list[str] = []

        def _read_stdout() -> None:
            try:
                if proc.stdout is not None:
                    for line in proc.stdout:
                        stdout_q.put(line)
            except (OSError, ValueError):
                pass
            finally:
                stdout_q.put(None)

        def _read_stderr() -> None:
            try:
                if proc.stderr is not None:
                    data = proc.stderr.read()
                    if data:
                        stderr_chunks.append(data)
            except (OSError, ValueError):
                pass

        t_out = threading.Thread(target=_read_stdout, daemon=True)
        t_err = threading.Thread(target=_read_stderr, daemon=True)
        t_out.start()
        t_err.start()
        return stdout_q, stderr_chunks, t_out, t_err

    def _check_budget_cap(self, steps_count: int, input_tokens_total: int) -> str | None:
        if self.max_steps > 0 and steps_count >= self.max_steps:
            return f"budget_cap: steps={steps_count}/{self.max_steps}"
        if self.max_input_tokens > 0 and input_tokens_total >= self.max_input_tokens:
            return f"budget_cap: input_tokens={input_tokens_total}/{self.max_input_tokens}"
        return None

    @staticmethod
    def _finalize_streaming_proc(
        proc: subprocess.Popen[str],
        stdout_q: queue.Queue[str | None],
        t_out: threading.Thread,
        t_err: threading.Thread,
        raw_lines: list[str],
    ) -> int:
        if proc.poll() is None:
            try:
                proc.wait(timeout=5.0)
            except subprocess.TimeoutExpired:
                _terminate_proc(proc)
        t_out.join(timeout=2.0)
        t_err.join(timeout=2.0)
        while True:
            try:
                extra = stdout_q.get_nowait()
            except queue.Empty:
                break
            if extra is not None:
                raw_lines.append(extra)
        return proc.returncode if proc.returncode is not None else -1

    @staticmethod
    def _next_wait_window(deadline: float | None) -> tuple[bool, float]:
        if deadline is None:
            return False, 0.25
        remaining = deadline - time.monotonic()
        if remaining <= 0.0:
            return True, 0.0
        return False, min(0.25, remaining)

    @staticmethod
    def _poll_stdout_item(
        proc: subprocess.Popen[str],
        stdout_q: queue.Queue[str | None],
        t_out: threading.Thread,
        wait_sec: float,
    ) -> tuple[str, str | None]:
        try:
            item = stdout_q.get(timeout=max(0.01, wait_sec))
        except queue.Empty:
            if proc.poll() is not None and not t_out.is_alive():
                return "eof", None
            return "empty", None
        if item is None:
            return "eof", None
        return "line", item

    def _spawn_streaming(
        self,
        proc: subprocess.Popen[str],
    ) -> tuple[int, str, str, bool, str | None]:
        """Read NDJSON ``stdout`` incrementally while draining ``stderr`` to enforce budget caps safely."""
        stdout_q, stderr_chunks, t_out, t_err = self._start_stream_readers(proc)
        raw_lines: list[str] = []
        seen_step_indices: set[int] = set()
        steps_count = 0
        input_tokens_total = 0
        timed_out = False
        budget_reason: str | None = None
        deadline = time.monotonic() + self.timeout_sec if self.timeout_sec > 0 else None

        while True:
            if SHUTDOWN.is_set():
                _terminate_proc(proc)
                budget_reason = "interrupted"
                break
            timed_out, wait_sec = self._next_wait_window(deadline)
            if timed_out:
                _terminate_proc(proc)
                break
            state, item = self._poll_stdout_item(proc, stdout_q, t_out, wait_sec)
            if state == "eof":
                break
            if state == "empty" or item is None:
                continue
            raw_lines.append(item)
            d_steps, d_in = _extract_step_progress(item, seen_step_indices)
            steps_count += d_steps
            input_tokens_total += d_in
            cap_hit = self._check_budget_cap(steps_count, input_tokens_total)
            if cap_hit is not None:
                budget_reason = cap_hit
                _terminate_proc(proc)
                break

        rc = self._finalize_streaming_proc(proc, stdout_q, t_out, t_err, raw_lines)
        return rc, "".join(raw_lines), "".join(stderr_chunks), timed_out, budget_reason

    def _spawn(
        self,
        cmd: list[str],
        env: dict[str, str],
        cwd: Path,
    ) -> tuple[int, str, str, bool, str | None]:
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
            if self.max_steps > 0 or self.max_input_tokens > 0:
                return self._spawn_streaming(proc)
            try:
                out, err = proc.communicate(timeout=self.timeout_sec)
                return proc.returncode or 0, out or "", err or "", False, None
            except subprocess.TimeoutExpired:
                _terminate_proc(proc)
                out, err = proc.communicate()
                return proc.returncode or -1, out or "", err or "", True, None
            except BaseException:
                _terminate_proc(proc)
                proc.wait()
                raise
        finally:
            unregister_proc(proc)

    @staticmethod
    def _snapshot_program_bytes(node_dir: Path, normalized_stage: str) -> bytes | None:
        if normalized_stage == "learning":
            return None
        program_path = node_dir / "artifact" / "program.py"
        if not program_path.is_file():
            return None
        try:
            return program_path.read_bytes()
        except OSError:
            return None

    @staticmethod
    def _salvage_or_fail(
        node_dir: Path,
        normalized_stage: str,
        pre_program_bytes: bytes | None,
        reason: str,
    ) -> AgentResult:
        if normalized_stage != "learning" and _try_salvage_edited_candidate(node_dir, pre_program_bytes, reason):
            return AgentResult(status="ok", message=f"agy {reason} (salvaged edited candidate)")
        return AgentResult(status="failed", message=f"agy {reason}")

    @staticmethod
    def _classify_process_error(
        returncode: int,
        stderr: str,
        error_text: str,
        final_text: str,
        raw_out: str,
    ) -> AgentResult | None:
        if returncode != 0:
            tail = (error_text or stderr or final_text)[:500]
            if _is_quota_or_auth_error(returncode, stderr, error_text, raw_out):
                return AgentResult(
                    status="failed",
                    message=f"agy quota/auth error (exit {returncode}, no retry): {tail}",
                )
            return AgentResult(status="failed", message=f"agy exit {returncode}: {tail}")
        if error_text and _is_quota_or_auth_error(0, "", error_text, raw_out):
            return AgentResult(
                status="failed",
                message=f"agy quota/auth error (stream, no retry): {error_text[:500]}",
            )
        return None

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
        del guide
        prompt_file = save_prompt(log_dir, prompt)

        if SHUTDOWN.is_set():
            return AgentResult(status="failed", message="interrupted")

        bin_path = resolve_agy_bin(self.agy_bin)
        if not bin_path:
            return AgentResult(
                status="failed",
                message=f"agy CLI not found ({self.agy_bin!r}). Install Antigravity CLI and run `agy login`.",
            )

        normalized_stage = (stage or "explore").strip().lower()
        pre_program_bytes = self._snapshot_program_bytes(node_dir, normalized_stage)
        cmd = self._build_command(bin_path, prompt, stage=stage, prompt_file=prompt_file)
        redacted_cmd = _redact_command(cmd)

        try:
            returncode, raw_out, stderr, timed_out, budget_reason = self._spawn(
                cmd, self._build_env(), run_cwd or workspace
            )
        except OSError as exc:
            save_run_logs(log_dir, stdout="", stderr=str(exc), command=redacted_cmd)
            return AgentResult(status="failed", message=f"failed to launch agy: {exc}")

        final_text, error_text = _parse_agy_stream(raw_out)
        log_dir.mkdir(parents=True, exist_ok=True)
        (log_dir / "events.jsonl").write_text(raw_out, encoding="utf-8")
        save_run_logs(log_dir, stdout=final_text, stderr=stderr, command=redacted_cmd)

        if budget_reason == "interrupted":
            return AgentResult(status="failed", message="interrupted")
        if budget_reason is not None:
            return self._salvage_or_fail(node_dir, normalized_stage, pre_program_bytes, budget_reason)
        if timed_out or _is_print_timeout(returncode, stderr, error_text, raw_out):
            reason = f"timeout after {self.timeout_sec}s" if timed_out else f"print_timeout (exit {returncode})"
            return self._salvage_or_fail(node_dir, normalized_stage, pre_program_bytes, reason)

        err_result = self._classify_process_error(returncode, stderr, error_text, final_text, raw_out)
        if err_result is not None:
            return err_result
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
        max_steps=_parse_int_env("AGY_MAX_STEPS", 0),
        max_input_tokens=_parse_int_env("AGY_MAX_INPUT_TOKENS", 0),
        sandbox=_parse_bool_env("AGY_SANDBOX"),
        no_server=_parse_bool_env("AGY_NO_SERVER"),
        explore_shell=_parse_bool_env("AGY_EXPLORE_SHELL"),
        extra_args=shlex.split(extra_raw) if extra_raw else [],
    )
