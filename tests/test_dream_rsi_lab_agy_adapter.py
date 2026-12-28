"""Testes unitarios deterministicos (zero tokens) do adaptador fino ``agy`` e bridge ``codex``."""

from __future__ import annotations

import io
import json
from pathlib import Path
import subprocess
from typing import Any
from unittest.mock import MagicMock

import pytest

pytest.importorskip("dream_rsi", reason="dream-rsi offline lab package nao instalado neste runtime")

from labs.dream_rsi.agy_agent import (  # noqa: E402
    AgyAgent,
    _parse_agy_stream,
    _terminate_proc,
    resolve_agy_bin,
)


class _FakeProc:
    def __init__(
        self,
        *,
        returncode: int = 0,
        stdout: str = "",
        stderr: str = "",
        raise_timeout: bool = False,
    ) -> None:
        self.returncode: int | None = None
        self._final_rc = returncode
        self._stdout = stdout
        self._stderr = stderr
        self._raise_timeout = raise_timeout
        self.terminated = False
        self.killed = False
        self._timed_out_once = False

    def communicate(self, input: str | None = None, timeout: float | None = None) -> tuple[str, str]:
        del input, timeout
        if self._raise_timeout and not self._timed_out_once:
            self._timed_out_once = True
            raise subprocess.TimeoutExpired(cmd="agy", timeout=1.0)
        self.returncode = self._final_rc
        return self._stdout, self._stderr

    def poll(self) -> int | None:
        return self.returncode

    def terminate(self) -> None:
        self.terminated = True
        self.returncode = -15

    def kill(self) -> None:
        self.killed = True
        self.returncode = -9

    def wait(self, timeout: float | None = None) -> int:
        del timeout
        return self.returncode if self.returncode is not None else -1


@pytest.mark.unit
@pytest.mark.pmev
def test_build_command_stages_flags_and_long_prompt(tmp_path: Path) -> None:
    agent = AgyAgent(
        agy_bin="agy",
        model="gemini-4-neon",
        effort="medium",
        timeout_sec=120.0,
        sandbox=True,
        no_server=True,
    )
    explore_cmd = agent._build_command("C:/bin/agy.exe", "Optimize FGS", stage="explore")
    assert explore_cmd[0] == "C:/bin/agy.exe"
    assert explore_cmd[-2:] == ["-p", "Optimize FGS"]
    assert "--output-format" in explore_cmd
    assert "stream-json" in explore_cmd
    assert "--disable-slash-commands" in explore_cmd
    assert explore_cmd[explore_cmd.index("--mode") + 1] == "accept-edits"
    assert explore_cmd[explore_cmd.index("--model") + 1] == "gemini-4-neon"
    assert explore_cmd[explore_cmd.index("--effort") + 1] == "medium"
    assert explore_cmd[explore_cmd.index("--print-timeout") + 1] == "120s"
    assert "--sandbox" in explore_cmd
    assert "--no-server" in explore_cmd

    prompt_file = tmp_path / "prompt.txt"
    long_cmd = agent._build_command("C:/bin/agy.exe", "x" * 25_000, stage="learning", prompt_file=prompt_file)
    assert long_cmd[long_cmd.index("--mode") + 1] == "auto"
    assert long_cmd[-2] == "-p"
    assert str(prompt_file) in long_cmd[-1]


@pytest.mark.unit
@pytest.mark.pmev
def test_env_strips_gemini_api_keys(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "secret-1")
    monkeypatch.setenv("GEMINI_API_KEYS", "secret-2,secret-3")
    monkeypatch.setenv("GOOGLE_API_KEY", "secret-4")
    monkeypatch.setenv("UNRELATED_FLAG", "keep-me")

    env = AgyAgent()._build_env()
    assert "GEMINI_API_KEY" not in env
    assert "GEMINI_API_KEYS" not in env
    assert "GOOGLE_API_KEY" not in env
    assert env["UNRELATED_FLAG"] == "keep-me"


@pytest.mark.unit
@pytest.mark.pmev
def test_parse_agy_stream_real_164_and_fallback() -> None:
    real_stream = "\n".join(
        [
            json.dumps({"event": "init", "conversation_id": "abc", "init": {"cwd": "."}}),
            json.dumps(
                {
                    "event": "step_update",
                    "step_update": {"step_type": "agent_response", "state": "ACTIVE", "text_delta": "OK"},
                }
            ),
            json.dumps(
                {
                    "event": "step_update",
                    "step_update": {"step_type": "agent_response", "state": "DONE", "text_delta": "\n"},
                }
            ),
            json.dumps(
                {
                    "event": "result",
                    "result": {"status": "SUCCESS", "response": "OK\n", "duration_seconds": 1.2},
                }
            ),
        ]
    )
    final_text, error_text = _parse_agy_stream(real_stream)
    assert final_text == "OK\n"
    assert error_text == ""

    err_stream = json.dumps({"event": "result", "result": {"status": "ERROR", "response": "", "error": "quota"}})
    _, err_out = _parse_agy_stream(err_stream)
    assert "quota" in err_out

    plain_text, plain_err = _parse_agy_stream("just plain output")
    assert plain_text == "just plain output"
    assert plain_err == ""


@pytest.mark.unit
@pytest.mark.pmev
def test_run_success_writes_audit_artifacts(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_bin = tmp_path / "agy.exe"
    fake_bin.write_text("", encoding="utf-8")
    stream = "\n".join(
        [
            json.dumps(
                {
                    "event": "step_update",
                    "step_update": {"step_type": "agent_response", "state": "ACTIVE", "text_delta": "Done"},
                }
            ),
            json.dumps({"event": "result", "result": {"status": "SUCCESS", "response": "Done\n"}}),
        ]
    )
    captured: dict[str, Any] = {}

    def _fake_popen(cmd: list[str], **kwargs: Any) -> _FakeProc:
        captured["cmd"] = cmd
        captured["env"] = kwargs["env"]
        captured["stdin"] = kwargs["stdin"]
        return _FakeProc(returncode=0, stdout=stream, stderr="")

    monkeypatch.setenv("GEMINI_API_KEY", "must-not-leak")
    monkeypatch.setattr("labs.dream_rsi.agy_agent.subprocess.Popen", _fake_popen)
    log_dir = tmp_path / "logs"

    res = AgyAgent(agy_bin=str(fake_bin), timeout_sec=30.0).run(
        prompt="Optimize init_program.py",
        workspace=tmp_path,
        node_dir=tmp_path,
        log_dir=log_dir,
        guide={},
        stage="explore",
    )
    assert res.status == "ok"
    assert "GEMINI_API_KEY" not in captured["env"]
    assert captured["stdin"] is subprocess.DEVNULL
    assert captured["cmd"][-2:] == ["-p", "Optimize init_program.py"]
    assert (log_dir / "prompt.txt").read_text(encoding="utf-8") == "Optimize init_program.py"
    saved_cmd = json.loads((log_dir / "command.json").read_text(encoding="utf-8"))
    assert saved_cmd[-2:] == ["-p", "<prompt in prompt.txt>"]
    assert (log_dir / "events.jsonl").read_text(encoding="utf-8") == stream
    assert (log_dir / "stdout.txt").read_text(encoding="utf-8") == "Done\n"
    assert (log_dir / "stderr.txt").exists()


@pytest.mark.unit
@pytest.mark.pmev
def test_run_quota_exit3_fails_fast_without_retry(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_bin = tmp_path / "agy.exe"
    fake_bin.write_text("", encoding="utf-8")
    calls = 0

    def _fake_popen(cmd: list[str], **kwargs: Any) -> _FakeProc:
        nonlocal calls
        del cmd, kwargs
        calls += 1
        return _FakeProc(returncode=3, stdout="", stderr="quota limit reached")

    monkeypatch.setattr("labs.dream_rsi.agy_agent.subprocess.Popen", _fake_popen)
    res = AgyAgent(agy_bin=str(fake_bin)).run(
        prompt="hi",
        workspace=tmp_path,
        node_dir=tmp_path,
        log_dir=tmp_path / "logs",
        guide={},
    )
    assert calls == 1
    assert res.status == "failed"
    assert "quota/auth error" in res.message
    assert "exit 3" in res.message


@pytest.mark.unit
@pytest.mark.pmev
def test_run_auth_error_fails_fast(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_bin = tmp_path / "agy.exe"
    fake_bin.write_text("", encoding="utf-8")
    monkeypatch.setattr(
        "labs.dream_rsi.agy_agent.subprocess.Popen",
        lambda *_a, **_kw: _FakeProc(returncode=1, stdout="", stderr="Not logged in. Please run agy login."),
    )
    res = AgyAgent(agy_bin=str(fake_bin)).run(
        prompt="hi",
        workspace=tmp_path,
        node_dir=tmp_path,
        log_dir=tmp_path / "logs",
        guide={},
    )
    assert res.status == "failed"
    assert "quota/auth error" in res.message


@pytest.mark.unit
@pytest.mark.pmev
def test_run_timeout_terminates_without_killpg(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_bin = tmp_path / "agy.exe"
    fake_bin.write_text("", encoding="utf-8")
    proc_holder: dict[str, _FakeProc] = {}

    def _fake_popen(cmd: list[str], **kwargs: Any) -> _FakeProc:
        del cmd, kwargs
        proc = _FakeProc(raise_timeout=True)
        proc_holder["proc"] = proc
        return proc

    monkeypatch.setattr("labs.dream_rsi.agy_agent.subprocess.Popen", _fake_popen)
    monkeypatch.setattr("labs.dream_rsi.agy_agent.os.name", "nt")

    res = AgyAgent(agy_bin=str(fake_bin), timeout_sec=5.0).run(
        prompt="slow prompt",
        workspace=tmp_path,
        node_dir=tmp_path,
        log_dir=tmp_path / "logs",
        guide={},
    )
    assert res.status == "failed"
    assert "timeout" in res.message
    assert proc_holder["proc"].terminated is True


@pytest.mark.unit
@pytest.mark.pmev
def test_resolve_agy_bin_local_appdata(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("labs.dream_rsi.agy_agent.shutil.which", lambda _n: None)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    exe = tmp_path / "agy" / "bin" / "agy.exe"
    exe.parent.mkdir(parents=True)
    exe.write_text("", encoding="utf-8")
    assert resolve_agy_bin("agy") == str(exe)


@pytest.mark.unit
@pytest.mark.pmev
def test_terminate_proc_noop_when_already_exited() -> None:
    mock_proc = MagicMock()
    mock_proc.poll.return_value = 0
    _terminate_proc(mock_proc)
    mock_proc.terminate.assert_not_called()
    mock_proc.kill.assert_not_called()


@pytest.mark.unit
@pytest.mark.pmev
def test_cli_bridge_registers_agy_in_memory(monkeypatch: pytest.MonkeyPatch) -> None:
    import dream_rsi.agents as agents_mod  # noqa: PLC0415
    import dream_rsi.cli.evolve as evolve_cli  # noqa: PLC0415
    import dream_rsi.learning.discover as discover_mod  # noqa: PLC0415

    from labs.dream_rsi.cli_bridge import register_agy_agent  # noqa: PLC0415

    register_agy_agent()
    assert "agy" in agents_mod.AGENTS
    loaded = agents_mod.load_agent("agy")
    assert isinstance(loaded, AgyAgent)

    monkeypatch.setattr("labs.dream_rsi.agy_agent.resolve_agy_bin", lambda _b="agy": "C:/fake/agy.exe")
    assert discover_mod.preflight("agy") is None

    parser = evolve_cli.build_parser()
    parsed = parser.parse_args(["-w", ".", "-a", "agy"])
    assert parsed.agent == "agy"


@pytest.mark.unit
@pytest.mark.pmev
def test_cli_bridge_rewrites_codex_full_auto(monkeypatch: pytest.MonkeyPatch) -> None:
    from labs.dream_rsi import cli_bridge  # noqa: PLC0415

    monkeypatch.setitem(cli_bridge._CODEX_FULL_AUTO_CACHE, "C:/fake/codex.exe", False)
    monkeypatch.setitem(cli_bridge._CODEX_FOCUSED_FLAGS_CACHE, "C:/fake/codex.exe", True)
    monkeypatch.delenv("CODEX_FOCUSED_CLI", raising=False)
    raw_cmd = ["C:/fake/codex.exe", "exec", "--skip-git-repo-check", "-C", ".", "--json", "--full-auto", "-o", "x", "p"]
    rewritten = cli_bridge._rewrite_codex_command(raw_cmd)
    assert "--full-auto" not in rewritten
    assert "--approve-for-me" in rewritten
    assert "--ignore-user-config" in rewritten
    assert "--no-subagents" in rewritten
    assert rewritten[1] == "exec"
    assert rewritten[2] == "--ignore-user-config"
    assert "--sandbox" not in rewritten
    assert "--json" in rewritten


@pytest.mark.unit
@pytest.mark.pmev
def test_cli_bridge_codex_focused_cli_opt_out(monkeypatch: pytest.MonkeyPatch) -> None:
    from labs.dream_rsi import cli_bridge  # noqa: PLC0415

    monkeypatch.setitem(cli_bridge._CODEX_FULL_AUTO_CACHE, "C:/fake/codex.exe", False)
    monkeypatch.setitem(cli_bridge._CODEX_FOCUSED_FLAGS_CACHE, "C:/fake/codex.exe", True)
    monkeypatch.setenv("CODEX_FOCUSED_CLI", "0")
    raw_cmd = ["C:/fake/codex.exe", "exec", "--json", "--full-auto", "p"]
    rewritten = cli_bridge._rewrite_codex_command(raw_cmd)
    assert "--approve-for-me" in rewritten
    assert "--ignore-user-config" not in rewritten


@pytest.mark.unit
@pytest.mark.pmev
def test_agy_agent_focused_cli_flag_and_env(monkeypatch: pytest.MonkeyPatch) -> None:
    from labs.dream_rsi.agy_agent import from_env  # noqa: PLC0415

    cmd = AgyAgent(agy_bin="agy.exe", agent="cli-executor")._build_command("agy.exe", "hello")
    assert "--agent" in cmd
    idx = cmd.index("--agent")
    assert cmd[idx + 1] == "cli-executor"
    assert cmd[-2:] == ["-p", "hello"]

    cmd_none = AgyAgent(agy_bin="agy.exe", agent="none")._build_command("agy.exe", "hello")
    assert "--agent" not in cmd_none

    monkeypatch.setenv("AGY_AGENT", "none")
    assert from_env().agent is None

    monkeypatch.setenv("AGY_AGENT", "custom-exec")
    assert from_env().agent == "custom-exec"


@pytest.mark.unit
@pytest.mark.pmev
def test_cli_bridge_patched_codex_run_uses_devnull_and_kills_on_timeout(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import asyncio  # noqa: PLC0415

    from dream_rsi.agents.codex import CodexAgent  # noqa: PLC0415

    from labs.dream_rsi import cli_bridge  # noqa: PLC0415

    captured: dict[str, Any] = {"killed": False, "waited": False, "stdin": None}

    class _FakeAsyncProc:
        def __init__(self, *, timeout_mode: bool) -> None:
            self.returncode: int | None = 0 if not timeout_mode else None
            self._timeout_mode = timeout_mode

        async def communicate(self) -> tuple[bytes, None]:
            if self._timeout_mode:
                await asyncio.sleep(5)
            return b'{"type":"thread.started"}\n', None

        def kill(self) -> None:
            captured["killed"] = True
            self.returncode = -9

        async def wait(self) -> int:
            captured["waited"] = True
            return self.returncode if self.returncode is not None else -1

    async def _fake_exec_ok(*_args: Any, **kwargs: Any) -> _FakeAsyncProc:
        captured["stdin"] = kwargs.get("stdin")
        return _FakeAsyncProc(timeout_mode=False)

    monkeypatch.setattr(asyncio, "create_subprocess_exec", _fake_exec_ok)
    monkeypatch.setattr(
        CodexAgent,
        "_build_command",
        lambda _self, _ws, _prompt, _lm: ["codex.exe", "exec", "--json", "--approve-for-me", "hi"],
    )

    agent = CodexAgent(timeout_sec=1.0)
    ok_res = cli_bridge._patched_codex_run(
        agent,
        prompt="hi",
        workspace=tmp_path,
        node_dir=tmp_path,
        log_dir=tmp_path / "ok_logs",
        guide={},
    )
    assert ok_res.status == "ok"
    assert captured["stdin"] is asyncio.subprocess.DEVNULL

    async def _fake_exec_timeout(*_args: Any, **kwargs: Any) -> _FakeAsyncProc:
        captured["stdin"] = kwargs.get("stdin")
        return _FakeAsyncProc(timeout_mode=True)

    monkeypatch.setattr(asyncio, "create_subprocess_exec", _fake_exec_timeout)
    fast_agent = CodexAgent(timeout_sec=0.05)
    to_res = cli_bridge._patched_codex_run(
        fast_agent,
        prompt="slow",
        workspace=tmp_path,
        node_dir=tmp_path,
        log_dir=tmp_path / "to_logs",
        guide={},
    )
    assert to_res.status == "failed"
    assert "timeout" in to_res.message
    assert captured["killed"] is True
    assert captured["waited"] is True


class _FakeStreamingProc:
    def __init__(self, lines: list[str], *, stderr: str = "", returncode: int = 0) -> None:
        self.stdout = io.StringIO("".join(lines))
        self.stderr = io.StringIO(stderr)
        self.returncode: int | None = None
        self._final_rc = returncode
        self.terminated = False
        self.killed = False

    def poll(self) -> int | None:
        return self.returncode

    def terminate(self) -> None:
        self.terminated = True
        self.returncode = -15

    def kill(self) -> None:
        self.killed = True
        self.returncode = -9

    def wait(self, timeout: float | None = None) -> int:
        del timeout
        if self.returncode is None:
            self.returncode = self._final_rc
        return self.returncode


def _make_step_done(step_index: int, input_tokens: int) -> str:
    return (
        json.dumps(
            {
                "event": "step_update",
                "step_update": {
                    "step_index": step_index,
                    "step_type": "agent_response",
                    "state": "DONE",
                    "usage": {"input_tokens": input_tokens, "output_tokens": 100, "total_tokens": input_tokens + 100},
                },
            }
        )
        + "\n"
    )


@pytest.mark.unit
@pytest.mark.pmev
def test_agy_max_steps_terminates_cleanly_and_salvages_edited_explore_candidate(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    fake_bin = tmp_path / "agy.exe"
    fake_bin.write_text("", encoding="utf-8")
    lines = [_make_step_done(2, 5_000), _make_step_done(4, 6_000), _make_step_done(6, 7_000)]

    # Case 1: no candidate edited -> fails cleanly at step 2/2
    proc1 = _FakeStreamingProc(lines)
    monkeypatch.setattr("labs.dream_rsi.agy_agent.subprocess.Popen", lambda *_a, **_kw: proc1)
    node_empty = tmp_path / "node_empty"
    node_empty.mkdir()
    res1 = AgyAgent(agy_bin=str(fake_bin), max_steps=2, timeout_sec=30.0).run(
        prompt="optimize",
        workspace=tmp_path,
        node_dir=node_empty,
        log_dir=node_empty / "logs",
        guide={},
        stage="explore",
    )
    assert res1.status == "failed"
    assert "budget_cap: steps=2/2" in res1.message
    assert proc1.terminated is True
    assert (node_empty / "logs" / "events.jsonl").is_file()

    # Case 2: candidate edited on disk during run -> salvaged as status="ok" with synthetic proposal.md
    node_edited = tmp_path / "node_edited"
    (node_edited / "artifact").mkdir(parents=True)
    (node_edited / "artifact" / "program.py").write_text("# baseline\n", encoding="utf-8")

    def _popen_and_edit(*_a: Any, **_kw: Any) -> _FakeStreamingProc:
        (node_edited / "artifact" / "program.py").write_text("# optimized candidate\n", encoding="utf-8")
        return _FakeStreamingProc(lines)

    monkeypatch.setattr("labs.dream_rsi.agy_agent.subprocess.Popen", _popen_and_edit)
    res2 = AgyAgent(agy_bin=str(fake_bin), max_steps=2, timeout_sec=30.0).run(
        prompt="optimize",
        workspace=tmp_path,
        node_dir=node_edited,
        log_dir=node_edited / "logs",
        guide={},
        stage="explore",
    )
    assert res2.status == "ok"
    assert "salvaged edited candidate" in res2.message
    assert (node_edited / "proposal.md").is_file()
    assert "budget_cap: steps=2/2" in (node_edited / "proposal.md").read_text(encoding="utf-8")

    # Case 3: learning stage never salvages on budget cap
    monkeypatch.setattr("labs.dream_rsi.agy_agent.subprocess.Popen", _popen_and_edit)
    res3 = AgyAgent(agy_bin=str(fake_bin), max_steps=2, timeout_sec=30.0).run(
        prompt="learn",
        workspace=tmp_path,
        node_dir=node_edited,
        log_dir=node_edited / "logs_learn",
        guide={},
        stage="learning",
    )
    assert res3.status == "failed"
    assert "budget_cap: steps=2/2" in res3.message


@pytest.mark.unit
@pytest.mark.pmev
def test_agy_max_input_tokens_stops_cleanly(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_bin = tmp_path / "agy.exe"
    fake_bin.write_text("", encoding="utf-8")
    lines = [_make_step_done(2, 40_000), _make_step_done(4, 45_000), _make_step_done(6, 50_000)]
    proc = _FakeStreamingProc(lines)
    monkeypatch.setattr("labs.dream_rsi.agy_agent.subprocess.Popen", lambda *_a, **_kw: proc)

    res = AgyAgent(agy_bin=str(fake_bin), max_input_tokens=80_000, timeout_sec=30.0).run(
        prompt="optimize",
        workspace=tmp_path,
        node_dir=tmp_path,
        log_dir=tmp_path / "logs_tok",
        guide={},
        stage="explore",
    )
    assert res.status == "failed"
    assert "budget_cap: input_tokens=85000/80000" in res.message
    assert proc.terminated is True


@pytest.mark.unit
@pytest.mark.pmev
def test_exit3_print_timeout_not_classified_as_quota_error(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_bin = tmp_path / "agy.exe"
    fake_bin.write_text("", encoding="utf-8")
    timeout_stream = json.dumps(
        {
            "event": "result",
            "result": {"status": "ERROR", "finished_reason": "print_timeout", "response": "partial"},
        }
    )
    monkeypatch.setattr(
        "labs.dream_rsi.agy_agent.subprocess.Popen",
        lambda *_a, **_kw: _FakeProc(returncode=3, stdout=timeout_stream, stderr=""),
    )
    res = AgyAgent(agy_bin=str(fake_bin), timeout_sec=60.0).run(
        prompt="slow",
        workspace=tmp_path,
        node_dir=tmp_path,
        log_dir=tmp_path / "logs_pt",
        guide={},
        stage="explore",
    )
    assert res.status == "failed"
    assert "print_timeout" in res.message
    assert "quota/auth" not in res.message


@pytest.mark.unit
@pytest.mark.pmev
def test_from_env_parses_budget_caps_and_defaults_to_unlimited(monkeypatch: pytest.MonkeyPatch) -> None:
    from labs.dream_rsi.agy_agent import from_env  # noqa: PLC0415

    monkeypatch.delenv("AGY_MAX_STEPS", raising=False)
    monkeypatch.delenv("AGY_MAX_INPUT_TOKENS", raising=False)
    default_agent = from_env()
    assert default_agent.max_steps == 0
    assert default_agent.max_input_tokens == 0

    monkeypatch.setenv("AGY_MAX_STEPS", "18")
    monkeypatch.setenv("AGY_MAX_INPUT_TOKENS", "120000")
    capped = from_env()
    assert capped.max_steps == 18
    assert capped.max_input_tokens == 120_000
