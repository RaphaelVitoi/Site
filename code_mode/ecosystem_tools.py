"""Ecosystem-bound tools exposed safely inside Code Mode (MCP Gateway, ICM, Control Plane, DB, Docs, Telemetry)."""

from __future__ import annotations

from datetime import UTC, datetime
import json
from pathlib import Path
import re
import sqlite3
from typing import Any

import httpx

from code_mode.config import SITE_ROOT, CodeModeConfig
from code_mode.file_slicing import slice_document
from code_mode.registry import ToolRegistry, ToolSpec

_READONLY_TOOL_PREFIXES: tuple[str, ...] = (
    "list_",
    "get_",
    "search_",
    "count_",
    "describe_",
    "read_",
    "query_",
    "inspect_",
    "check_",
    "explain_",
    "fetch",
    "web_search",
    "web_fetch",
    "icm_",
    "ok_resolve",
    "ok_search",
    "wake_",
    "grepai_",
)

_SQL_READONLY_RE = re.compile(r"^\s*(SELECT|WITH|EXPLAIN|PRAGMA\s+TABLE_INFO)\b", re.IGNORECASE)
_SERVER_NAME_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")

_KNOWN_SQLITE_DBS: dict[str, Path] = {
    "tasks": SITE_ROOT / "data" / "tasks.db",
    "discovery_tree": SITE_ROOT / "data" / "discovery_tree.db",
    "dream_history": SITE_ROOT / "data" / "dream_history.db",
    "control_plane": SITE_ROOT / "temp" / "nexus_zone" / "runtime" / "omnikernel_control_plane.db",
}


def _extract_sse_json_rpc_frame(raw: str) -> dict[str, Any]:
    for line in reversed(raw.splitlines()):
        stripped = line.strip()
        if not stripped.startswith("data:"):
            continue
        candidate = stripped[5:].strip()
        if not candidate or candidate == "[DONE]":
            continue
        parsed = json.loads(candidate)
        if isinstance(parsed, dict):
            return parsed
    raise ValueError("No JSON-RPC data frame found in SSE response")


def _parse_mcp_http_payload(resp: httpx.Response) -> dict[str, Any]:
    """Parse Streamable HTTP JSON or SSE response frames from mcp-proxy."""
    content_type = resp.headers.get("content-type", "").lower()
    raw = resp.text.strip()
    if "text/event-stream" in content_type or raw.startswith(("event:", "data:")):
        return _extract_sse_json_rpc_frame(raw)
    parsed = resp.json()
    return parsed if isinstance(parsed, dict) else {"result": parsed}


def _mcp_rpc_over_gateway(
    gateway_base_url: str,
    server_name: str,
    method: str,
    params: dict[str, Any] | None = None,
    timeout_s: float = 8.0,
) -> dict[str, Any]:
    if not _SERVER_NAME_RE.fullmatch(server_name):
        raise ValueError(f"Invalid MCP server name: {server_name!r}")
    endpoint = f"{gateway_base_url.rstrip('/')}/servers/{server_name}/mcp"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    init_body = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "nexus-code-mode", "version": "1.0.0"},
        },
    }
    with httpx.Client(timeout=timeout_s) as client:
        init_resp = client.post(endpoint, headers=headers, json=init_body)
        init_resp.raise_for_status()
        session_id = init_resp.headers.get("mcp-session-id")
        if session_id:
            headers["mcp-session-id"] = session_id

        notif_body = {"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}}
        client.post(endpoint, headers=headers, json=notif_body)

        call_body: dict[str, Any] = {"jsonrpc": "2.0", "id": 2, "method": method}
        if params is not None:
            call_body["params"] = params
        rpc_resp = client.post(endpoint, headers=headers, json=call_body)
        rpc_resp.raise_for_status()
        return _parse_mcp_http_payload(rpc_resp)


def _register_mcp_tools(registry: ToolRegistry, cfg: CodeModeConfig) -> None:
    def mcp_list_gateway_servers() -> dict[str, Any]:
        with httpx.Client(timeout=3.0) as client:
            resp = client.get(f"{cfg.gateway_base_url.rstrip('/')}/status")
            resp.raise_for_status()
            data = resp.json()
            return data if isinstance(data, dict) else {"raw": data}

    def mcp_list_server_tools(server_name: str) -> list[dict[str, str]]:
        payload = _mcp_rpc_over_gateway(cfg.gateway_base_url, server_name, "tools/list", {})
        tools = payload.get("result", {}).get("tools", [])
        return [
            {
                "name": str(item.get("name", "")),
                "description": str(item.get("description", ""))[:180],
            }
            for item in tools
            if isinstance(item, dict)
        ]

    def mcp_call_readonly(
        server_name: str,
        tool_name: str,
        arguments: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        t_clean = tool_name.strip()
        if not t_clean.startswith(_READONLY_TOOL_PREFIXES):
            raise PermissionError(
                f"Tool {t_clean!r} is not on the read-only prefix allowlist; use mcp_call_mutating with approval."
            )
        return _mcp_rpc_over_gateway(
            cfg.gateway_base_url,
            server_name,
            "tools/call",
            {"name": t_clean, "arguments": arguments or {}},
        )

    def mcp_call_mutating(
        server_name: str,
        tool_name: str,
        arguments: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return _mcp_rpc_over_gateway(
            cfg.gateway_base_url,
            server_name,
            "tools/call",
            {"name": tool_name.strip(), "arguments": arguments or {}},
        )

    registry.register(
        ToolSpec(
            name="mcp_list_gateway_servers",
            service="mcp",
            short_description="List live servers registered on Shared MCP Gateway (:8933).",
            description="Queries GET /status on the local Shared MCP Gateway and returns active server states.",
            signature="mcp_list_gateway_servers() -> dict",
            parameters_schema={"type": "object", "properties": {}},
            tags=("gateway", "mcp", "health"),
            high_frequency=True,
            handler=mcp_list_gateway_servers,
        )
    )
    registry.register(
        ToolSpec(
            name="mcp_list_server_tools",
            service="mcp",
            short_description="List tool names and summaries of a specific server on Gateway :8933.",
            description="Sends initialize + tools/list JSON-RPC to /servers/<server_name>/mcp on Gateway :8933.",
            signature="mcp_list_server_tools(server_name: str) -> list[dict]",
            parameters_schema={
                "type": "object",
                "properties": {"server_name": {"type": "string"}},
                "required": ["server_name"],
            },
            tags=("gateway", "mcp", "discovery"),
            handler=mcp_list_server_tools,
        )
    )
    registry.register(
        ToolSpec(
            name="mcp_call_readonly",
            service="mcp",
            short_description="Invoke a read-only MCP tool on Shared Gateway :8933 inside sandbox.",
            description="Calls tools/call on a Shared Gateway server when tool_name uses an approved read-only prefix.",
            signature="mcp_call_readonly(server_name: str, tool_name: str, arguments: dict | None = None) -> dict",
            parameters_schema={
                "type": "object",
                "properties": {
                    "server_name": {"type": "string"},
                    "tool_name": {"type": "string"},
                    "arguments": {"type": "object"},
                },
                "required": ["server_name", "tool_name"],
            },
            tags=("gateway", "mcp", "readonly"),
            handler=mcp_call_readonly,
        )
    )
    registry.register(
        ToolSpec(
            name="mcp_call_mutating",
            service="mcp",
            short_description="Invoke a mutating MCP tool on Gateway :8933 (requires Tier 0 approval).",
            description="Calls a state-changing downstream MCP tool; blocked unless allow_mutating and HMAC token match.",
            signature="mcp_call_mutating(server_name: str, tool_name: str, arguments: dict | None = None) -> dict",
            parameters_schema={
                "type": "object",
                "properties": {
                    "server_name": {"type": "string"},
                    "tool_name": {"type": "string"},
                    "arguments": {"type": "object"},
                },
                "required": ["server_name", "tool_name"],
            },
            mutating=True,
            tags=("gateway", "mcp", "mutating"),
            handler=mcp_call_mutating,
        )
    )


def _register_icm_tools(registry: ToolRegistry) -> None:
    def icm_list_domains() -> dict[str, Any]:
        from core.skill_router import get_skill_router  # noqa: PLC0415

        idx = get_skill_router().load_index(include_overlay=False)
        raw_domains = idx.get("domains")
        domains_map = raw_domains if isinstance(raw_domains, dict) else {}
        return {
            "stats": idx.get("stats", {}),
            "domains": {k: v.get("title") for k, v in domains_map.items() if isinstance(v, dict)},
        }

    def icm_route_task(task: str, token_budget: int = 2400) -> dict[str, Any]:
        from core.skill_router import route_and_compile_skill_context  # noqa: PLC0415

        pkt = route_and_compile_skill_context(task, token_budget=max(200, token_budget), include_content=False)
        return pkt.to_dict(include_content=False)

    def icm_evaluate_roi(candidates: list[dict[str, Any]]) -> dict[str, Any]:
        from core.decision_roi_engine import RoiCandidate, arbitrate_competition  # noqa: PLC0415

        parsed = [RoiCandidate.model_validate(item) for item in candidates]
        return arbitrate_competition(parsed, use_s1=False).model_dump()

    registry.register(
        ToolSpec(
            name="icm_list_domains",
            service="icm",
            short_description="List curated ICM skill domains and library stats.",
            description="Loads Site/skills_library index metadata without full skill markdown bodies.",
            signature="icm_list_domains() -> dict",
            parameters_schema={"type": "object", "properties": {}},
            tags=("icm", "skills"),
            handler=icm_list_domains,
        )
    )
    registry.register(
        ToolSpec(
            name="icm_route_task",
            service="icm",
            short_description="Route a task description to a single ICM domain and cookbook.",
            description="Evaluates ICM domain routing under Shannon token budget and returns selected IDs.",
            signature="icm_route_task(task: str, token_budget: int = 2400) -> dict",
            parameters_schema={
                "type": "object",
                "properties": {"task": {"type": "string"}, "token_budget": {"type": "integer"}},
                "required": ["task"],
            },
            tags=("icm", "skills", "routing"),
            handler=icm_route_task,
        )
    )
    registry.register(
        ToolSpec(
            name="icm_evaluate_roi",
            service="icm",
            short_description="Arbitrate competing candidates under the canonical +ROI framework.",
            description="Runs core.decision_roi_engine.arbitrate_competition across candidate dicts.",
            signature="icm_evaluate_roi(candidates: list[dict]) -> dict",
            parameters_schema={
                "type": "object",
                "properties": {"candidates": {"type": "array", "items": {"type": "object"}}},
                "required": ["candidates"],
            },
            tags=("roi", "decision", "curation"),
            handler=icm_evaluate_roi,
        )
    )


def _register_ok_tools(registry: ToolRegistry) -> None:
    def ok_list_buckets() -> list[str]:
        from control_plane.mcp_tools import get_control_plane_service  # noqa: PLC0415

        return get_control_plane_service().store.list_bucket_ids()

    def ok_kpis(bucket_id: str = "") -> dict[str, Any]:
        from control_plane.mcp_tools import get_control_plane_service  # noqa: PLC0415

        return get_control_plane_service().store.compute_kpis(bucket_id=bucket_id or None)

    def ok_resolve_serial(bucket_id: str, serial_uri: str) -> dict[str, Any]:
        from control_plane.mcp_tools import get_control_plane_service  # noqa: PLC0415

        return get_control_plane_service().resolve_serial(bucket_id=bucket_id, serial_uri=serial_uri)

    registry.register(
        ToolSpec(
            name="ok_list_buckets",
            service="ok",
            short_description="List registered NEXUS-OMNIKERNEL control plane buckets.",
            description="Queries ControlPlaneStore.list_bucket_ids() in Site control plane.",
            signature="ok_list_buckets() -> list[str]",
            parameters_schema={"type": "object", "properties": {}},
            tags=("control-plane", "omnikernel"),
            handler=ok_list_buckets,
        )
    )
    registry.register(
        ToolSpec(
            name="ok_kpis",
            service="ok",
            short_description="Compute Go/No-Go KPIs for the NEXUS-OMNIKERNEL control plane.",
            description="Computes delivery rate, cost ratio, cache hit, and latency KPIs optionally scoped to a bucket.",
            signature="ok_kpis(bucket_id: str = '') -> dict",
            parameters_schema={"type": "object", "properties": {"bucket_id": {"type": "string"}}},
            tags=("control-plane", "kpi"),
            handler=ok_kpis,
        )
    )
    registry.register(
        ToolSpec(
            name="ok_resolve_serial",
            service="ok",
            short_description="O(1) bi-temporal artifact lookup by bucket_id and serial_uri.",
            description="Resolves a canonical artifact with SHA-256 verification from ControlPlaneService.",
            signature="ok_resolve_serial(bucket_id: str, serial_uri: str) -> dict",
            parameters_schema={
                "type": "object",
                "properties": {"bucket_id": {"type": "string"}, "serial_uri": {"type": "string"}},
                "required": ["bucket_id", "serial_uri"],
            },
            tags=("control-plane", "artifact"),
            handler=ok_resolve_serial,
        )
    )


def _register_doc_tools(registry: ToolRegistry, cfg: CodeModeConfig) -> None:
    def doc_slice(
        path: str,
        mode: str = "toc",
        pages: str = "",
        sheet: str = "",
        cell_range: str = "",
        start_line: int = 1,
        end_line: int = 100,
        max_chars: int = 4000,
    ) -> dict[str, Any]:
        return slice_document(
            path,
            allowed_roots=cfg.allowed_doc_roots,
            mode=mode,
            pages=pages,
            sheet=sheet,
            cell_range=cell_range,
            start_line=start_line,
            end_line=end_line,
            max_chars=max_chars,
        )

    registry.register(
        ToolSpec(
            name="doc_slice",
            service="doc",
            short_description="Selectively slice PDF, XLSX, or text/JSONL files within workspace roots.",
            description="Extracts TOC, page ranges, spreadsheet cell ranges, or text line windows with chart warnings.",
            signature=(
                "doc_slice(path: str, mode: str = 'toc', pages: str = '', sheet: str = '', "
                "cell_range: str = '', start_line: int = 1, end_line: int = 100, max_chars: int = 4000) -> dict"
            ),
            parameters_schema={
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "mode": {"type": "string", "enum": ["toc", "pages", "range"]},
                    "pages": {"type": "string"},
                    "sheet": {"type": "string"},
                    "cell_range": {"type": "string"},
                    "start_line": {"type": "integer"},
                    "end_line": {"type": "integer"},
                    "max_chars": {"type": "integer"},
                },
                "required": ["path"],
            },
            tags=("pdf", "xlsx", "slicing", "documents"),
            high_frequency=True,
            handler=doc_slice,
        )
    )


def _register_db_tools(registry: ToolRegistry) -> None:
    def db_list_known() -> list[dict[str, Any]]:
        return [
            {
                "db_key": key,
                "exists": p.is_file(),
                "size_bytes": p.stat().st_size if p.is_file() else 0,
            }
            for key, p in sorted(_KNOWN_SQLITE_DBS.items())
        ]

    def db_query_readonly(
        db_key: str,
        sql: str,
        params: list[Any] | None = None,
        limit: int = 200,
    ) -> dict[str, Any]:
        db_path = _KNOWN_SQLITE_DBS.get(db_key)
        if db_path is None:
            raise ValueError(f"Unknown db_key {db_key!r}; known: {sorted(_KNOWN_SQLITE_DBS)}")
        if not db_path.is_file():
            raise FileNotFoundError(f"SQLite file not present: {db_path.name}")
        if not _SQL_READONLY_RE.match(sql or ""):
            raise PermissionError("Only SELECT, WITH, EXPLAIN, or PRAGMA table_info queries are permitted.")
        capped = max(1, min(limit, 500))
        uri = f"{db_path.resolve().as_uri()}?mode=ro"
        conn = sqlite3.connect(uri, uri=True, timeout=2.0)
        conn.row_factory = sqlite3.Row
        try:
            conn.execute("PRAGMA query_only = ON")
            cur = conn.execute(sql, tuple(params or []))
            rows = [dict(row) for row in cur.fetchmany(capped)]
            return {"db_key": db_key, "row_count": len(rows), "rows": rows}
        finally:
            conn.close()

    registry.register(
        ToolSpec(
            name="db_list_known",
            service="db",
            short_description="List known ecosystem SQLite databases and their file sizes.",
            description="Returns availability and sizes of canonical Site SQLite stores without raw host paths.",
            signature="db_list_known() -> list[dict]",
            parameters_schema={"type": "object", "properties": {}},
            tags=("sqlite", "database"),
            handler=db_list_known,
        )
    )
    registry.register(
        ToolSpec(
            name="db_query_readonly",
            service="db",
            short_description="Execute read-only SQL against a known ecosystem SQLite database.",
            description="Opens known SQLite file in ?mode=ro with PRAGMA query_only=ON and returns up to 500 rows.",
            signature="db_query_readonly(db_key: str, sql: str, params: list | None = None, limit: int = 200) -> dict",
            parameters_schema={
                "type": "object",
                "properties": {
                    "db_key": {"type": "string"},
                    "sql": {"type": "string"},
                    "params": {"type": "array"},
                    "limit": {"type": "integer"},
                },
                "required": ["db_key", "sql"],
            },
            tags=("sqlite", "sql", "readonly"),
            handler=db_query_readonly,
        )
    )


def _summarize_code_mode_telemetry(path: Path, hours: float) -> dict[str, Any]:
    if not path.is_file():
        return {"runs": 0, "total_tool_calls": 0, "estimated_tokens_saved": 0}
    now = datetime.now(UTC)
    runs = 0
    calls = 0
    saved = 0
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            stripped = line.strip()
            if not stripped:
                continue
            try:
                item = json.loads(stripped)
                ts_raw = str(item.get("timestamp", ""))
                if ts_raw:
                    ts = datetime.fromisoformat(ts_raw.replace("Z", "+00:00"))
                    if (now - ts).total_seconds() / 3600.0 > hours:
                        continue
                runs += 1
                calls += int(item.get("tool_calls_count", 0))
                saved += int(item.get("estimated_tokens_saved", 0))
            except (ValueError, TypeError):
                continue
    return {"runs": runs, "total_tool_calls": calls, "estimated_tokens_saved": saved}


def _register_telemetry_tools(registry: ToolRegistry, cfg: CodeModeConfig) -> None:
    def telemetry_mcp_pruning(hours: float = 24.0) -> dict[str, Any]:
        from llm.mcp_tool_interceptor import obter_telemetria_sessao  # noqa: PLC0415

        records = obter_telemetria_sessao(horas=hours, max_registros=200)
        avg_saved = sum(float(r.get("bytes_saved_pct", 0.0)) for r in records) / len(records) if records else 0.0
        return {"records": len(records), "avg_bytes_saved_pct": round(avg_saved, 2)}

    def telemetry_code_mode_summary(hours: float = 24.0) -> dict[str, Any]:
        return _summarize_code_mode_telemetry(cfg.telemetry_path, hours)

    registry.register(
        ToolSpec(
            name="telemetry_mcp_pruning",
            service="telemetry",
            short_description="Summarize System-1 MCP tool pruning savings over recent hours.",
            description="Reads data/mcp_tool_telemetry.jsonl via llm.mcp_tool_interceptor.obter_telemetria_sessao.",
            signature="telemetry_mcp_pruning(hours: float = 24.0) -> dict",
            parameters_schema={"type": "object", "properties": {"hours": {"type": "number"}}},
            tags=("telemetry", "tokens"),
            handler=telemetry_mcp_pruning,
        )
    )
    registry.register(
        ToolSpec(
            name="telemetry_code_mode_summary",
            service="telemetry",
            short_description="Summarize Code Mode sandbox runs and estimated token savings.",
            description="Aggregates recent entries from data/code_mode_telemetry.jsonl.",
            signature="telemetry_code_mode_summary(hours: float = 24.0) -> dict",
            parameters_schema={"type": "object", "properties": {"hours": {"type": "number"}}},
            tags=("telemetry", "code-mode", "tokens"),
            handler=telemetry_code_mode_summary,
        )
    )


def build_default_registry(config: CodeModeConfig | None = None) -> ToolRegistry:
    """Build the canonical ToolRegistry wiring ecosystem services into Code Mode."""
    cfg = config or CodeModeConfig()
    registry = ToolRegistry()
    _register_mcp_tools(registry, cfg)
    _register_icm_tools(registry)
    _register_ok_tools(registry)
    _register_doc_tools(registry, cfg)
    _register_db_tools(registry)
    _register_telemetry_tools(registry, cfg)
    return registry
