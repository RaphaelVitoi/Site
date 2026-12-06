"""Security, isolation, timeout, RPC cap, truncation, and HMAC mutation-gate tests for CodeModeSandbox."""

from __future__ import annotations

import json
import os
import secrets
from typing import Any

import pytest

from code_mode.config import CodeModeConfig
from code_mode.registry import ToolRegistry, ToolSpec, compute_approval_token
from code_mode.sandbox import CodeModeSandbox, audit_python_ast


@pytest.mark.parametrize(
    "bad_code",
    [
        "import os\nprint(os.getcwd())",
        "import subprocess\nsubprocess.run(['whoami'])",
        "from pathlib import Path\nprint(Path('.'))",
        "open('secret.txt', 'w')",
        "eval('1+1')",
        "exec('x=1')",
        "__import__('os')",
        "print(().__class__.__bases__[0].__subclasses__())",
        "def f(): pass\nprint(f.__globals__)",
    ],
)
def test_ast_gate_blocks_unsafe_constructs(bad_code: str) -> None:
    violations = audit_python_ast(bad_code)
    assert violations, f"Expected AST policy violation for: {bad_code}"


def test_sandbox_strips_host_environment_and_runs_brokered_calls(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CM_TEST_SECRET_KEY", "TOP_SECRET_12345")
    reg = ToolRegistry()
    reg.register(
        ToolSpec(
            name="demo_echo",
            service="demo",
            short_description="Echo integer doubled.",
            description="Returns doubled value.",
            signature="demo_echo(n: int) -> dict",
            parameters_schema={"type": "object", "properties": {"n": {"type": "integer"}}},
            handler=lambda n: {"doubled": n * 2},
        )
    )
    sb = CodeModeSandbox(reg, CodeModeConfig(default_timeout_s=10.0))

    # Child has no access to host env vars (os cannot even be imported), and brokered tool works.
    code = "import json\nvals = [demo_echo(i)['doubled'] for i in range(1, 5)]\nprint(json.dumps({'sum': sum(vals)}))\n"
    res = sb.execute(code)
    assert res.status == "OK"
    assert res.exit_code == 0
    assert json.loads(res.stdout) == {"sum": 20}
    assert res.tool_calls_count == 4
    assert os.environ["CM_TEST_SECRET_KEY"] == "TOP_SECRET_12345"


def test_sandbox_timeout_kills_infinite_loop() -> None:
    sb = CodeModeSandbox(ToolRegistry(), CodeModeConfig(default_timeout_s=1.0))
    res = sb.execute("while True:\n    pass\n", timeout_s=0.8)
    assert res.status == "TIMEOUT"
    assert res.exit_code == -9


def test_sandbox_enforces_max_tool_calls_and_stdout_truncation() -> None:
    reg = ToolRegistry()
    reg.register(
        ToolSpec(
            name="demo_ping",
            service="demo",
            short_description="Return padded string.",
            description="Return padded string.",
            signature="demo_ping() -> str",
            parameters_schema={"type": "object", "properties": {}},
            handler=lambda: "pong",
        )
    )
    sb = CodeModeSandbox(reg, CodeModeConfig(max_tool_calls=3, max_stdout_chars=250))

    res_cap = sb.execute("for _ in range(10):\n    demo_ping()\n", max_tool_calls=3)
    assert res_cap.status == "RUNTIME_ERROR"
    assert "max_tool_calls" in res_cap.stderr

    res_trunc = sb.execute("print('A' * 900)", max_stdout_chars=250)
    assert res_trunc.status == "OK"
    assert res_trunc.stdout_truncated is True
    assert len(res_trunc.stdout) == 250


def test_sandbox_mutation_gate_requires_exact_payload_bound_hmac_token() -> None:
    calls: list[dict[str, Any]] = []
    reg = ToolRegistry()
    reg.register(
        ToolSpec(
            name="slack_post_message",
            service="slack",
            short_description="Post a message to Slack.",
            description="Mutating Slack post.",
            signature="slack_post_message(channel: str, text: str) -> dict",
            parameters_schema={
                "type": "object",
                "properties": {"channel": {"type": "string"}, "text": {"type": "string"}},
            },
            mutating=True,
            handler=lambda channel, text: calls.append({"channel": channel, "text": text}) or {"ok": True},
        )
    )
    cfg = CodeModeConfig(approval_secret=secrets.token_hex(16))
    sb = CodeModeSandbox(reg, cfg)
    script = "import json\nprint(json.dumps(slack_post_message(channel='#alerts', text='deploy ok')))\n"

    # 1. Blocked without approval
    blocked = sb.execute(script)
    assert blocked.status == "APPROVAL_REQUIRED"
    assert len(blocked.pending_mutations) == 1
    assert calls == []
    token = blocked.pending_mutations[0]["required_approval_token"]

    # 2. Rejected when payload changes even with allow_mutating=True and old token
    tampered_script = "import json\nprint(json.dumps(slack_post_message(channel='#alerts', text='DROP TABLE')))\n"
    tampered = sb.execute(tampered_script, allow_mutating=True, approval_token=token)
    assert tampered.status == "APPROVAL_REQUIRED"
    assert calls == []

    # 3. Allowed when payload and HMAC token match
    expected_tok = compute_approval_token(
        "slack_post_message", [], {"channel": "#alerts", "text": "deploy ok"}, cfg.approval_secret
    )
    assert token == expected_tok
    approved = sb.execute(script, allow_mutating=True, approval_token=token)
    assert approved.status == "OK"
    assert json.loads(approved.stdout) == {"ok": True}
    assert calls == [{"channel": "#alerts", "text": "deploy ok"}]
