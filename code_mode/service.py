"""High-level Code Mode service facade combining discovery, sandbox execution, slicing, and telemetry."""

from __future__ import annotations

from datetime import UTC, datetime
import json
import os
from typing import Any

from code_mode.config import CodeModeConfig
from code_mode.ecosystem_tools import build_default_registry
from code_mode.file_slicing import slice_document
from code_mode.registry import ToolRegistry
from code_mode.sandbox import CodeModeSandbox, SandboxResult


class CodeModeService:
    """Cohesive orchestrator for Code Mode tool discovery, execution, and telemetry."""

    def __init__(
        self,
        *,
        config: CodeModeConfig | None = None,
        registry: ToolRegistry | None = None,
    ) -> None:
        self.config = config or CodeModeConfig()
        self.registry = registry or build_default_registry(self.config)
        self.sandbox = CodeModeSandbox(self.registry, self.config)

    def search_tools(
        self,
        query: str,
        *,
        service: str = "",
        include_mutating: bool = True,
        limit: int = 15,
    ) -> dict[str, Any]:
        """Search tools by keyword/service returning concise summaries without schemas."""
        matches = self.registry.search(query, service=service, include_mutating=include_mutating, limit=limit)
        return {
            "status": "OK",
            "total_catalog_tools": self.registry.count(),
            "match_count": len(matches),
            "matches": matches,
        }

    def describe_tools(self, names: list[str]) -> dict[str, Any]:
        """Return exact Python signatures and parameter schemas for selected tools."""
        detail = self.registry.describe(names)
        return {
            "status": "OK",
            "found_count": len(detail["found"]),
            "found": detail["found"],
            "missing": detail["missing"],
        }

    def run_code(
        self,
        python_code: str,
        *,
        allow_mutating: bool = False,
        approval_token: str = "",
        timeout_s: float | None = None,
        max_tool_calls: int | None = None,
        max_stdout_chars: int | None = None,
    ) -> dict[str, Any]:
        """Execute a Python program inside the isolated Code Mode sandbox."""
        result = self.sandbox.execute(
            python_code,
            allow_mutating=allow_mutating,
            approval_token=approval_token,
            timeout_s=timeout_s,
            max_tool_calls=max_tool_calls,
            max_stdout_chars=max_stdout_chars,
        )
        self._record_telemetry(result)
        return result.to_dict()

    def slice_document(
        self,
        path: str,
        *,
        mode: str = "toc",
        pages: str = "",
        sheet: str = "",
        cell_range: str = "",
        start_line: int = 1,
        end_line: int = 100,
        max_chars: int = 4000,
    ) -> dict[str, Any]:
        """Selectively slice a PDF, XLSX, or text file within allowed workspace roots."""
        payload = slice_document(
            path,
            allowed_roots=self.config.allowed_doc_roots,
            mode=mode,
            pages=pages,
            sheet=sheet,
            cell_range=cell_range,
            start_line=start_line,
            end_line=end_line,
            max_chars=max_chars,
        )
        return {"status": "OK", **payload}

    def _record_telemetry(self, result: SandboxResult) -> None:
        if os.environ.get("PYTEST_CURRENT_TEST") and self.config.telemetry_path == CodeModeConfig().telemetry_path:
            return
        record = {
            "timestamp": datetime.now(UTC).isoformat(),
            "status": result.status,
            "tool_calls_count": result.tool_calls_count,
            "raw_tool_bytes": result.raw_tool_bytes,
            "stdout_bytes": result.stdout_bytes,
            "estimated_tokens_saved": result.estimated_tokens_saved,
            "duration_ms": round(result.duration_ms, 2),
            "sandbox_backend": result.sandbox_backend,
        }
        try:
            self.config.telemetry_path.parent.mkdir(parents=True, exist_ok=True)
            with self.config.telemetry_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(record, ensure_ascii=True) + "\n")
        except OSError:
            return
