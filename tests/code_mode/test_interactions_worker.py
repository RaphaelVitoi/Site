"""Tests for Via B Gemini Interactions API Tool Retrieval + Code Mode Worker (100% mocked, $0)."""

from __future__ import annotations

import json
from types import SimpleNamespace
from typing import Any

from code_mode.interactions_worker import (
    CODE_MODE_SYSTEM_DIRECTIVE,
    InteractionsCodeModeWorker,
    build_interactions_tools,
)
from code_mode.registry import ToolRegistry, ToolSpec
from code_mode.service import CodeModeService


def _make_registry(count: int) -> ToolRegistry:
    reg = ToolRegistry()
    for i in range(count):
        name = f"svc_tool_{i:02d}"
        reg.register(
            ToolSpec(
                name=name,
                service="svc",
                short_description=f"Run svc operation {i:02d}.",
                description=f"Detailed description for {name}.",
                signature=f"{name}(n: int = 1) -> dict",
                parameters_schema={"type": "object", "properties": {"n": {"type": "integer"}}},
                handler=lambda n=1, idx=i: {"idx": idx, "n": n},
            )
        )
    return reg


def test_build_interactions_tools_respects_caching_threshold_and_prompt_pinning() -> None:
    small_reg = _make_registry(5)
    tools_small, meta_small = build_interactions_tools(small_reg, defer_threshold=20)
    assert meta_small["defer_active"] is False
    assert all(t.get("type") != "tool_search" for t in tools_small)
    assert all(not t.get("defer_loading") for t in tools_small)

    large_reg = _make_registry(25)
    sys_prompt = f"{CODE_MODE_SYSTEM_DIRECTIVE}\nAlways check svc_tool_03 directly if needed."
    tools_large, meta_large = build_interactions_tools(
        large_reg,
        system_instruction=sys_prompt,
        search_execution="client",
        defer_threshold=20,
    )
    assert meta_large["defer_active"] is True
    assert "svc_tool_03" in meta_large["pinned_from_system_prompt"]

    by_name = {t.get("name"): t for t in tools_large if t.get("type") == "function"}
    assert "defer_loading" not in by_name["cm_run_code"]
    assert "defer_loading" not in by_name["svc_tool_03"]
    assert by_name["svc_tool_00"]["defer_loading"] is True
    assert by_name["svc_tool_00"]["short_description"] == "Run svc operation 00."

    search_tools = [t for t in tools_large if t.get("type") == "tool_search"]
    assert len(search_tools) == 1
    assert search_tools[0]["execution"] == "client"


def test_interactions_worker_dispatches_tool_search_and_run_code_turns() -> None:
    reg = _make_registry(22)
    svc = CodeModeService(registry=reg)
    recorded_calls: list[dict[str, Any]] = []

    class _FakeInteractions:
        def __init__(self) -> None:
            self._step = 0

        def create(self, **kwargs: Any) -> Any:
            recorded_calls.append(kwargs)
            self._step += 1
            if self._step == 1:
                return SimpleNamespace(
                    id="int_1",
                    outputs=[
                        {
                            "type": "tool_search_call",
                            "id": "call_search_1",
                            "name": "cm_client_tool_search",
                            "arguments": {"names": ["svc_tool_01"]},
                        }
                    ],
                )
            if self._step == 2:
                return SimpleNamespace(
                    id="int_2",
                    outputs=[
                        {
                            "type": "function_call",
                            "id": "call_code_1",
                            "name": "cm_run_code",
                            "arguments": {
                                "python_code": "import json\nprint(json.dumps(svc_tool_01(n=7)))",
                            },
                        }
                    ],
                )
            return SimpleNamespace(
                id="int_3",
                outputs=[{"type": "text", "text": "Computed idx=1, n=7 inside sandbox."}],
            )

    fake_client = SimpleNamespace(interactions=_FakeInteractions())
    worker = InteractionsCodeModeWorker(svc, client_factory=lambda: fake_client)
    res = worker.run("Compute svc_tool_01(7)", search_execution="client")

    assert res["status"] == "OK"
    assert res["turns"] == 3
    assert "Computed idx=1, n=7" in res["text"]
    assert len(res["tool_events"]) == 2
    # Verify previous_interaction_id chaining and sandbox result passed back
    assert recorded_calls[1]["previous_interaction_id"] == "int_1"
    search_res = json.loads(recorded_calls[1]["input"][0]["result"])
    assert "svc_tool_01" in search_res["found"]
    code_res = json.loads(recorded_calls[2]["input"][0]["result"])
    assert json.loads(code_res["stdout"]) == {"idx": 1, "n": 7}
