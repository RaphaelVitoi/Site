"""MCPServer tool registration for the 4 minimal-surface Code Mode endpoints (`cm_*`)."""

from __future__ import annotations

from collections.abc import Callable
import json
import logging
from typing import Any

from code_mode.config import CodeModeConfig
from code_mode.service import CodeModeService

logger = logging.getLogger(__name__)

_DEFAULT_SERVICE: CodeModeService | None = None


def get_code_mode_service(config: CodeModeConfig | None = None) -> CodeModeService:
    """Return singleton CodeModeService unless an explicit config is passed."""
    global _DEFAULT_SERVICE  # noqa: PLW0603
    if config is not None:
        return CodeModeService(config=config)
    if _DEFAULT_SERVICE is None:
        _DEFAULT_SERVICE = CodeModeService()
    return _DEFAULT_SERVICE


def _safe_json(fn: Callable[[], dict[str, Any]]) -> str:
    try:
        return json.dumps(fn(), indent=2, ensure_ascii=True, default=str)
    except Exception as exc:  # noqa: BLE001
        logger.exception("Code Mode MCP tool error: %s", exc)
        return json.dumps({"status": "ERROR", "message": str(exc)}, indent=2, ensure_ascii=True)


def _parse_names_input(names_json: str) -> list[str]:
    raw = names_json.strip()
    if not raw:
        return []
    if raw.startswith("["):
        parsed = json.loads(raw)
        if isinstance(parsed, list):
            return [str(item).strip() for item in parsed if str(item).strip()]
    return [part.strip() for part in raw.split(",") if part.strip()]


def register_code_mode_tools(server: Any, service: CodeModeService | None = None) -> dict[str, Any]:
    """Register the 4 Code Mode tools (`cm_*`) on an MCPServer/FastMCP instance."""

    def _svc() -> CodeModeService:
        return service or get_code_mode_service()

    @server.tool(
        name="cm_search_tools",
        description=(
            "Search Code Mode domain tools by keyword or service prefix, returning lightweight "
            "summaries only (no parameter schemas)."
        ),
    )
    def cm_search_tools(
        query: str,
        service_filter: str = "",
        include_mutating: bool = True,
        limit: int = 15,
    ) -> str:
        return _safe_json(
            lambda: _svc().search_tools(
                query,
                service=service_filter,
                include_mutating=include_mutating,
                limit=limit,
            )
        )

    @server.tool(
        name="cm_describe_tools",
        description="Return exact Python signatures and parameter schemas for the requested tool names.",
    )
    def cm_describe_tools(names_json: str) -> str:
        return _safe_json(lambda: _svc().describe_tools(_parse_names_input(names_json)))

    @server.tool(
        name="cm_run_code",
        description=(
            "Execute a Python script inside an isolated Code Mode sandbox with access to discovered "
            "domain tools, returning only bounded stdout aggregates."
        ),
    )
    def cm_run_code(
        python_code: str,
        allow_mutating: bool = False,
        approval_token: str = "",
        timeout_s: float = 20.0,
        max_tool_calls: int = 50,
        max_stdout_chars: int = 4000,
    ) -> str:
        return _safe_json(
            lambda: _svc().run_code(
                python_code,
                allow_mutating=allow_mutating,
                approval_token=approval_token,
                timeout_s=timeout_s,
                max_tool_calls=max_tool_calls,
                max_stdout_chars=max_stdout_chars,
            )
        )

    @server.tool(
        name="cm_slice_document",
        description=(
            "Selectively inspect a PDF (toc/pages), XLSX (toc/cell_range), or text/JSONL file "
            "within workspace roots, flagging pages or sheets with charts/images."
        ),
    )
    def cm_slice_document(
        path: str,
        mode: str = "toc",
        pages: str = "",
        sheet: str = "",
        cell_range: str = "",
        start_line: int = 1,
        end_line: int = 100,
        max_chars: int = 4000,
    ) -> str:
        return _safe_json(
            lambda: _svc().slice_document(
                path,
                mode=mode,
                pages=pages,
                sheet=sheet,
                cell_range=cell_range,
                start_line=start_line,
                end_line=end_line,
                max_chars=max_chars,
            )
        )

    return {
        "cm_search_tools": cm_search_tools,
        "cm_describe_tools": cm_describe_tools,
        "cm_run_code": cm_run_code,
        "cm_slice_document": cm_slice_document,
    }
