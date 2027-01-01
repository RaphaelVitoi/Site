"""Configuration for the Code Mode Gateway, sandbox, and Tool Retrieval."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import secrets
from typing import Literal

SITE_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = SITE_ROOT.parent
DEFAULT_TELEMETRY_PATH = SITE_ROOT / "data" / "code_mode_telemetry.jsonl"


@dataclass(frozen=True, slots=True)
class CodeModeConfig:
    """Immutable runtime settings for Code Mode execution and guardrails."""

    gateway_base_url: str = "http://127.0.0.1:8933"
    default_timeout_s: float = 20.0
    max_timeout_s: float = 60.0
    max_memory_mb: int = 256
    max_tool_calls: int = 50
    max_stdout_chars: int = 4000
    max_stderr_chars: int = 2000
    prompt_caching_defer_threshold: int = 20
    allowed_doc_roots: tuple[Path, ...] = (SITE_ROOT, WORKSPACE_ROOT)
    telemetry_path: Path = DEFAULT_TELEMETRY_PATH
    approval_secret: str = field(default_factory=lambda: secrets.token_hex(32))
    execution_backend: Literal["auto", "docker", "win32_job"] = "auto"
    strict_container_required: bool = False
    docker_image: str = "nexus-codemode-sandbox:py312"
    memory_limit: str = "512m"
    pids_limit: int = 64
    cpu_quota: float = 1.0
