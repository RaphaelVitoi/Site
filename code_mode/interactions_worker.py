"""Via B: Native Gemini Interactions API Tool Retrieval (tool_search + defer_loading) + Code Mode Worker."""

from __future__ import annotations

from collections.abc import Callable
import json
import os
import re
from typing import Any, Literal

from code_mode.registry import ToolRegistry
from code_mode.service import CodeModeService

CODE_MODE_SYSTEM_DIRECTIVE = (
    "You are operating in Code Mode. Use tool_search strictly to inspect exact function "
    "signatures and parameters. NEVER invoke deferred domain tools sequentially in chat to pull "
    "paginated lists or raw payloads into context. Always write a single concise Python script "
    "calling those functions inside cm_run_code and print ONLY the final aggregated metrics or summary."
)


def _find_mentioned_tools(system_instruction: str, tool_names: list[str]) -> set[str]:
    if not system_instruction:
        return set()
    mentioned: set[str] = set()
    for name in tool_names:
        if re.search(rf"\b{re.escape(name)}\b", system_instruction):
            mentioned.add(name)
    return mentioned


def build_interactions_tools(
    registry: ToolRegistry,
    *,
    system_instruction: str = "",
    run_code_tool_name: str = "cm_run_code",
    force_defer: bool = False,
    search_execution: Literal["server", "client"] = "server",
    defer_threshold: int = 20,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Build Gemini Interactions API `tools` payload respecting Prompt Caching and Prompt-Pinning rules.

    - Tools below `defer_threshold` skip defer_loading (unless `force_defer=True`) to preserve prompt caching.
    - Tools named explicitly in `system_instruction` (and `run_code_tool_name`) are never deferred.
    """
    specs = registry.list_specs()
    pinned_from_prompt = _find_mentioned_tools(system_instruction, [s.name for s in specs])
    deferrable_count = sum(1 for s in specs if not s.high_frequency and s.name not in pinned_from_prompt)
    defer_active = force_defer or (deferrable_count >= defer_threshold)

    tools: list[dict[str, Any]] = []
    if defer_active:
        if search_execution == "client":
            tools.append(
                {
                    "type": "tool_search",
                    "execution": "client",
                    "name": "cm_client_tool_search",
                    "description": "Search available domain tools and return their exact schemas.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string"},
                            "names": {"type": "array", "items": {"type": "string"}},
                        },
                    },
                }
            )
        else:
            tools.append({"type": "tool_search"})

    # Always keep the Code Mode runner permanently loaded (never deferred).
    tools.append(
        {
            "type": "function",
            "name": run_code_tool_name,
            "description": (
                "Execute a Python script inside the isolated sandbox with access to all discovered "
                "domain functions and print only aggregated output."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "python_code": {"type": "string"},
                    "allow_mutating": {"type": "boolean"},
                    "approval_token": {"type": "string"},
                },
                "required": ["python_code"],
            },
        }
    )

    deferred_names: list[str] = []
    eager_names: list[str] = [run_code_tool_name]
    for spec in specs:
        should_defer = defer_active and (not spec.high_frequency) and (spec.name not in pinned_from_prompt)
        entry: dict[str, Any] = {
            "type": "function",
            "name": spec.name,
            "description": spec.description,
            "parameters": spec.parameters_schema,
        }
        if should_defer:
            entry["defer_loading"] = True
            entry["short_description"] = spec.short_description
            deferred_names.append(spec.name)
        else:
            eager_names.append(spec.name)
        tools.append(entry)

    meta = {
        "defer_active": defer_active,
        "defer_threshold": defer_threshold,
        "total_domain_tools": len(specs),
        "deferred_count": len(deferred_names),
        "eager_count": len(eager_names),
        "pinned_from_system_prompt": sorted(pinned_from_prompt),
        "reason": (
            "active" if defer_active else f"below_prompt_caching_threshold ({deferrable_count} < {defer_threshold})"
        ),
    }
    return tools, meta


def _extract_attr(obj: Any, key: str, default: Any = None) -> Any:
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def _create_default_genai_client() -> Any:
    from google import genai  # noqa: PLC0415

    from utils.env_loader import load_env  # noqa: PLC0415

    env_map = load_env()
    api_key = (
        env_map.get("GEMINI_API_KEY")
        or env_map.get("GOOGLE_API_KEY")
        or os.environ.get("GEMINI_API_KEY")
        or os.environ.get("GOOGLE_API_KEY")
    )
    if not api_key:
        raise RuntimeError("Missing GEMINI_API_KEY / GOOGLE_API_KEY in Windows Registry or environment.")
    return genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})


class InteractionsCodeModeWorker:
    """Multi-turn Interactions API runner delegating cm_run_code & client tool_search locally."""

    def __init__(
        self,
        service: CodeModeService,
        *,
        client_factory: Callable[[], Any] | None = None,
        model: str = "gemini-3.8-flash",
    ) -> None:
        self.service = service
        self.client_factory = client_factory or _create_default_genai_client
        self.model = model

    def _process_outputs(
        self, outputs: Any, turns: int
    ) -> tuple[list[str], list[dict[str, Any]], list[dict[str, Any]]]:
        pending_results: list[dict[str, Any]] = []
        text_parts: list[str] = []
        events: list[dict[str, Any]] = []
        for item in outputs:
            item_type = str(_extract_attr(item, "type", ""))
            if item_type == "text":
                txt = str(_extract_attr(item, "text", ""))
                if txt:
                    text_parts.append(txt)
                continue
            if item_type not in {"function_call", "tool_search_call"}:
                continue
            call_id = str(_extract_attr(item, "id", f"call_{turns}"))
            fn_name = str(_extract_attr(item, "name", "cm_client_tool_search"))
            args = _extract_attr(item, "arguments", {}) or {}
            if isinstance(args, str):
                args = json.loads(args)
            res_payload = self._dispatch_call(item_type, fn_name, args)
            events.append({"turn": turns, "name": fn_name, "type": item_type})
            pending_results.append(
                {
                    "type": "function_result",
                    "call_id": call_id,
                    "name": fn_name,
                    "result": json.dumps(res_payload, ensure_ascii=True, default=str),
                }
            )
        return text_parts, pending_results, events

    def run(
        self,
        task: str,
        *,
        system_instruction: str = CODE_MODE_SYSTEM_DIRECTIVE,
        force_defer: bool = False,
        search_execution: Literal["server", "client"] = "server",
        max_turns: int = 8,
    ) -> dict[str, Any]:
        """Run an Interactions API loop until completion or max_turns."""
        tools, tools_meta = build_interactions_tools(
            self.service.registry,
            system_instruction=system_instruction,
            force_defer=force_defer,
            search_execution=search_execution,
        )
        client = self.client_factory()
        prev_id: str | None = None
        next_input: Any = task
        turns = 0
        tool_events: list[dict[str, Any]] = []
        final_text = ""

        while turns < max(1, max_turns):
            turns += 1
            kwargs: dict[str, Any] = {
                "model": self.model,
                "input": next_input,
                "tools": tools,
                "system_instruction": system_instruction,
            }
            if prev_id is not None:
                kwargs["previous_interaction_id"] = prev_id

            interaction = client.interactions.create(**kwargs)
            prev_id = _extract_attr(interaction, "id")
            outputs = _extract_attr(interaction, "outputs", None)
            if outputs is None:
                outputs = _extract_attr(interaction, "steps", []) or []

            text_parts, pending_results, turn_events = self._process_outputs(outputs, turns)
            tool_events.extend(turn_events)
            if text_parts:
                final_text = "\n".join(text_parts)

            if not pending_results:
                return {
                    "status": "OK",
                    "turns": turns,
                    "interaction_id": prev_id,
                    "text": final_text,
                    "tool_events": tool_events,
                    "tools_meta": tools_meta,
                }
            next_input = pending_results

        return {
            "status": "MAX_TURNS",
            "turns": turns,
            "interaction_id": prev_id,
            "text": final_text,
            "tool_events": tool_events,
            "tools_meta": tools_meta,
        }

    def _dispatch_call(self, item_type: str, fn_name: str, args: dict[str, Any]) -> dict[str, Any]:
        if item_type == "tool_search_call" or fn_name == "cm_client_tool_search":
            query = str(args.get("query", ""))
            names = args.get("names", [])
            if isinstance(names, list) and names:
                return self.service.describe_tools([str(n) for n in names])
            return self.service.search_tools(query)
        if fn_name == "cm_run_code":
            return self.service.run_code(
                python_code=str(args.get("python_code", "")),
                allow_mutating=bool(args.get("allow_mutating", False)),
                approval_token=str(args.get("approval_token", "")),
            )
        spec = self.service.registry.get(fn_name)
        if spec is None:
            return {"status": "ERROR", "message": f"Unknown tool {fn_name!r}"}
        if spec.mutating:
            return {
                "status": "APPROVAL_REQUIRED",
                "message": f"Mutating tool {fn_name!r} must execute via cm_run_code with Tier 0 approval_token.",
            }
        return {"status": "OK", "result": spec.handler(**args)}
