"""Code Mode + Tool Retrieval package for the NEXUS SOTA ecosystem."""

from __future__ import annotations

from code_mode.benchmark import run_code_mode_benchmark
from code_mode.config import CodeModeConfig
from code_mode.interactions_worker import (
    CODE_MODE_SYSTEM_DIRECTIVE,
    InteractionsCodeModeWorker,
    build_interactions_tools,
)
from code_mode.mcp_tools import get_code_mode_service, register_code_mode_tools
from code_mode.registry import ToolRegistry, ToolSpec, compute_approval_token, verify_approval_token
from code_mode.sandbox import CodeModeSandbox, SandboxResult, audit_python_ast
from code_mode.service import CodeModeService

__all__ = [
    "CODE_MODE_SYSTEM_DIRECTIVE",
    "CodeModeConfig",
    "CodeModeSandbox",
    "CodeModeService",
    "InteractionsCodeModeWorker",
    "SandboxResult",
    "ToolRegistry",
    "ToolSpec",
    "audit_python_ast",
    "build_interactions_tools",
    "compute_approval_token",
    "get_code_mode_service",
    "register_code_mode_tools",
    "run_code_mode_benchmark",
    "verify_approval_token",
]
