"""Hardened Python sandbox for Code Mode with AST policy gate, Win32 Job Object limits,
sanitized child environment, and an out-of-process authenticated capability broker.
"""

from __future__ import annotations

import ast
import ctypes
from ctypes import wintypes
from dataclasses import dataclass, field
import http.server
import json
import logging
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import threading
import time
from typing import Any

from code_mode.config import CodeModeConfig
from code_mode.registry import ToolRegistry, compute_approval_token, verify_approval_token

logger = logging.getLogger(__name__)

ALLOWED_IMPORTS: frozenset[str] = frozenset(
    {
        "bisect",
        "collections",
        "csv",
        "dataclasses",
        "datetime",
        "decimal",
        "fractions",
        "functools",
        "heapq",
        "io",
        "itertools",
        "json",
        "math",
        "operator",
        "re",
        "statistics",
        "string",
        "textwrap",
        "typing",
    }
)

FORBIDDEN_NAMES: frozenset[str] = frozenset(
    {
        "__import__",
        "breakpoint",
        "compile",
        "delattr",
        "dir",
        "eval",
        "exec",
        "getattr",
        "globals",
        "help",
        "input",
        "locals",
        "memoryview",
        "open",
        "setattr",
        "vars",
    }
)

_CHILD_BOOTSTRAP_SCRIPT = '''"""Isolated Code Mode child runner (zero host credentials)."""
from __future__ import annotations

import builtins as _py_builtins
import json as _json
import os as _os
import sys as _sys
import urllib.error as _urllib_error
import urllib.request as _urllib_request

_ALLOWED_IMPORTS = frozenset(_json.loads(_os.environ["CM_ALLOWED_IMPORTS"]))
_BROKER_URL = _os.environ["CM_BROKER_URL"]
_BROKER_TOKEN = _os.environ["CM_BROKER_TOKEN"]
_TOOL_NAMES = _json.loads(_os.environ["CM_TOOL_NAMES"])
_USER_CODE_FILE = _os.environ["CM_USER_CODE_FILE"]


class ToolCallError(RuntimeError):
    """Raised when a brokered Code Mode tool call fails or requires approval."""


def _safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    root = name.split(".", 1)[0]
    if level != 0 or root not in _ALLOWED_IMPORTS:
        raise ImportError(f"Import blocked by Code Mode sandbox policy: {name!r}")
    return _py_builtins.__import__(name, globals, locals, fromlist, level)


def _make_stub(tool_name):
    def _stub(*args, **kwargs):
        payload = _json.dumps({"tool": tool_name, "args": list(args), "kwargs": kwargs}).encode("utf-8")
        req = _urllib_request.Request(
            _BROKER_URL,
            data=payload,
            method="POST",
            headers={
                "Content-Type": "application/json",
                "X-CodeMode-Token": _BROKER_TOKEN,
            },
        )
        try:
            with _urllib_request.urlopen(req, timeout=30.0) as resp:
                body = _json.loads(resp.read().decode("utf-8"))
        except _urllib_error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                err_obj = _json.loads(raw)
                msg = err_obj.get("error", raw)
            except Exception:
                msg = raw
            raise ToolCallError(msg) from None
        if not body.get("ok"):
            raise ToolCallError(str(body.get("error", "Unknown tool error")))
        return body.get("result")

    _stub.__name__ = tool_name
    return _stub


def _build_safe_builtins():
    safe = {}
    for key in (
        "abs", "all", "any", "ascii", "bin", "bool", "bytearray", "bytes",
        "callable", "chr", "complex", "dict", "divmod", "enumerate", "filter",
        "float", "format", "frozenset", "hash", "hex", "int", "isinstance",
        "issubclass", "iter", "len", "list", "map", "max", "min", "next",
        "object", "oct", "ord", "pow", "print", "range", "repr", "reversed",
        "round", "set", "slice", "sorted", "str", "sum", "tuple", "type", "zip",
        "Exception", "ValueError", "TypeError", "KeyError", "IndexError",
        "RuntimeError", "PermissionError", "StopIteration", "ZeroDivisionError",
        "AssertionError", "ImportError",
    ):
        safe[key] = getattr(_py_builtins, key)
    safe["__import__"] = _safe_import
    return safe


def _main():
    with open(_USER_CODE_FILE, "r", encoding="utf-8") as fh:
        user_code = fh.read()

    # Drop bootstrap references before executing user code.
    _os.environ.pop("CM_BROKER_TOKEN", None)
    user_globals = {
        "__name__": "__main__",
        "__builtins__": _build_safe_builtins(),
        "ToolCallError": ToolCallError,
    }
    for tname in _TOOL_NAMES:
        user_globals[tname] = _make_stub(tname)

    compiled = compile(user_code, "<code_mode_job>", "exec")
    exec(compiled, user_globals, user_globals)


if __name__ == "__main__":
    _main()
'''


def _audit_ast_node(node: ast.AST) -> list[str]:
    if isinstance(node, ast.Import):
        return [
            f"Blocked import {alias.name!r} (outside whitelist)"
            for alias in node.names
            if alias.name.split(".", 1)[0] not in ALLOWED_IMPORTS
        ]
    if isinstance(node, ast.ImportFrom):
        if node.level != 0 or not node.module:
            return ["Blocked relative import"]
        if node.module.split(".", 1)[0] not in ALLOWED_IMPORTS:
            return [f"Blocked from-import {node.module!r} (outside whitelist)"]
        return []
    if isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
        return [f"Blocked builtin/name {node.id!r}"]
    if isinstance(node, ast.Attribute) and node.attr.startswith("__") and node.attr.endswith("__"):
        return [f"Blocked dunder attribute access '.{node.attr}'"]
    return []


def audit_python_ast(code: str) -> list[str]:
    """Validate user script AST against strict sandbox policy rules."""
    if not code or not code.strip():
        return ["python_code must not be empty"]
    try:
        tree = ast.parse(code, mode="exec")
    except SyntaxError as exc:
        return [f"SyntaxError at line {exc.lineno}: {exc.msg}"]

    violations: list[str] = []
    for node in ast.walk(tree):
        violations.extend(_audit_ast_node(node))
    return sorted(set(violations))


@dataclass(frozen=True, slots=True)
class SandboxResult:
    """Structured execution result from CodeModeSandbox."""

    status: str
    exit_code: int
    stdout: str
    stderr: str
    stdout_truncated: bool
    stderr_truncated: bool
    tool_calls_count: int
    raw_tool_bytes: int
    stdout_bytes: int
    estimated_tokens_saved: int
    duration_ms: float
    sandbox_backend: str
    policy_violations: tuple[str, ...] = ()
    pending_mutations: tuple[dict[str, Any], ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, Any]:
        """Serialize execution result to JSON-safe dict."""
        return {
            "status": self.status,
            "exit_code": self.exit_code,
            "stdout": self.stdout,
            "stderr": self.stderr,
            "stdout_truncated": self.stdout_truncated,
            "stderr_truncated": self.stderr_truncated,
            "tool_calls_count": self.tool_calls_count,
            "raw_tool_bytes": self.raw_tool_bytes,
            "stdout_bytes": self.stdout_bytes,
            "estimated_tokens_saved": self.estimated_tokens_saved,
            "duration_ms": round(self.duration_ms, 2),
            "sandbox_backend": self.sandbox_backend,
            "policy_violations": list(self.policy_violations),
            "pending_mutations": list(self.pending_mutations),
        }


class _BrokerState:
    def __init__(
        self,
        *,
        registry: ToolRegistry,
        auth_token: str,
        approval_secret: str,
        allow_mutating: bool,
        approval_token: str,
        max_tool_calls: int,
    ) -> None:
        self.registry = registry
        self.auth_token = auth_token
        self.approval_secret = approval_secret
        self.allow_mutating = allow_mutating
        self.approval_token = approval_token
        self.max_tool_calls = max_tool_calls
        self.lock = threading.Lock()
        self.tool_calls_count = 0
        self.raw_tool_bytes = 0
        self.pending_mutations: list[dict[str, Any]] = []


def _make_broker_handler(state: _BrokerState) -> type[http.server.BaseHTTPRequestHandler]:
    class _Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002, ARG002
            return

        def _send_json(self, code: int, payload: dict[str, Any]) -> None:
            raw = json.dumps(payload, ensure_ascii=True, default=str).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_POST(self) -> None:  # noqa: N802
            if self.path != "/rpc":
                self._send_json(404, {"ok": False, "error": "Not found"})
                return
            token = self.headers.get("X-CodeMode-Token", "")
            if not secrets.compare_digest(token, state.auth_token):
                self._send_json(403, {"ok": False, "error": "Forbidden"})
                return
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 2_000_000:
                self._send_json(400, {"ok": False, "error": "Invalid payload size"})
                return
            try:
                req = json.loads(self.rfile.read(length).decode("utf-8"))
            except json.JSONDecodeError:
                self._send_json(400, {"ok": False, "error": "Invalid JSON"})
                return

            tool_name = str(req.get("tool", ""))
            args = req.get("args", [])
            kwargs = req.get("kwargs", {})
            if not isinstance(args, list) or not isinstance(kwargs, dict):
                self._send_json(400, {"ok": False, "error": "args must be list and kwargs must be dict"})
                return

            spec = state.registry.get(tool_name)
            if spec is None:
                self._send_json(404, {"ok": False, "error": f"Unknown tool: {tool_name}"})
                return

            with state.lock:
                if state.tool_calls_count >= state.max_tool_calls:
                    self._send_json(
                        429,
                        {"ok": False, "error": f"max_tool_calls limit reached ({state.max_tool_calls})"},
                    )
                    return
                state.tool_calls_count += 1

            if spec.mutating:
                required_tok = compute_approval_token(tool_name, args, kwargs, state.approval_secret)
                authorized = state.allow_mutating and verify_approval_token(
                    tool_name, args, kwargs, state.approval_secret, state.approval_token
                )
                if not authorized:
                    with state.lock:
                        state.pending_mutations.append(
                            {
                                "tool": tool_name,
                                "args": args,
                                "kwargs": kwargs,
                                "required_approval_token": required_tok,
                                "reason": "Explicit Tier 0 confirmation with matching approval_token required.",
                            }
                        )
                    self._send_json(
                        403,
                        {
                            "ok": False,
                            "error": (
                                f"APPROVAL_REQUIRED for mutating tool {tool_name}. "
                                f"Present payload to user and retry with allow_mutating=True and "
                                f"approval_token={required_tok!r}."
                            ),
                        },
                    )
                    return

            try:
                result = spec.handler(*args, **kwargs)
                encoded = json.dumps({"ok": True, "result": result}, ensure_ascii=True, default=str)
                with state.lock:
                    state.raw_tool_bytes += len(encoded.encode("utf-8"))
                self._send_json(200, {"ok": True, "result": result})
            except Exception as exc:  # noqa: BLE001
                self._send_json(500, {"ok": False, "error": f"{type(exc).__name__}: {exc}"})

    return _Handler


def _resolve_sandbox_python() -> str:
    """Resolve the direct CPython binary bypassing uv/venv trampoline wrappers."""
    base_dir = Path(sys.base_prefix)
    candidates = (
        [base_dir / "python.exe", base_dir / "Scripts" / "python.exe"]
        if sys.platform == "win32"
        else [base_dir / "bin" / "python3", base_dir / "bin" / "python"]
    )
    for cand in candidates:
        if cand.is_file():
            return str(cand)
    return sys.executable


def _win32_configure_job(pid_handle: int, max_memory_mb: int) -> Any | None:
    """Attach a Windows Job Object enforcing memory cap, active process limit, and kill-on-close."""
    if sys.platform != "win32":
        return None
    try:
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

        class _IoCounters(ctypes.Structure):
            _fields_ = [
                ("ReadOperationCount", ctypes.c_uint64),
                ("WriteOperationCount", ctypes.c_uint64),
                ("OtherOperationCount", ctypes.c_uint64),
                ("ReadTransferCount", ctypes.c_uint64),
                ("WriteTransferCount", ctypes.c_uint64),
                ("OtherTransferCount", ctypes.c_uint64),
            ]

        class _JobObjectBasicLimitInfo(ctypes.Structure):
            _fields_ = [
                ("PerProcessUserTimeLimit", ctypes.c_int64),
                ("PerJobUserTimeLimit", ctypes.c_int64),
                ("LimitFlags", wintypes.DWORD),
                ("MinimumWorkingSetSize", ctypes.c_size_t),
                ("MaximumWorkingSetSize", ctypes.c_size_t),
                ("ActiveProcessLimit", wintypes.DWORD),
                ("Affinity", ctypes.c_size_t),
                ("PriorityClass", wintypes.DWORD),
                ("SchedulingClass", wintypes.DWORD),
            ]

        class _JobObjectExtendedLimitInfo(ctypes.Structure):
            _fields_ = [
                ("BasicLimitInformation", _JobObjectBasicLimitInfo),
                ("IoInfo", _IoCounters),
                ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t),
                ("PeakProcessMemoryUsed", ctypes.c_size_t),
                ("PeakJobMemoryUsed", ctypes.c_size_t),
            ]

        kernel32.CreateJobObjectW.argtypes = [wintypes.LPVOID, wintypes.LPCWSTR]
        kernel32.CreateJobObjectW.restype = wintypes.HANDLE
        kernel32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, wintypes.LPVOID, wintypes.DWORD]
        kernel32.SetInformationJobObject.restype = wintypes.BOOL
        kernel32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
        kernel32.AssignProcessToJobObject.restype = wintypes.BOOL
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        kernel32.CloseHandle.restype = wintypes.BOOL

        job = kernel32.CreateJobObjectW(None, None)
        if not job:
            return None

        # JOB_OBJECT_LIMIT_ACTIVE_PROCESS (0x8) | PROCESS_MEMORY (0x100) | KILL_ON_JOB_CLOSE (0x2000)
        info = _JobObjectExtendedLimitInfo()
        info.BasicLimitInformation.LimitFlags = 0x00000008 | 0x00000100 | 0x00002000
        info.BasicLimitInformation.ActiveProcessLimit = 1
        info.ProcessMemoryLimit = max(32, max_memory_mb) * 1024 * 1024

        job_info_class = 9  # Win32 JobObjectExtendedLimitInformation class ID
        ok_set = kernel32.SetInformationJobObject(
            job, job_info_class, ctypes.byref(info), ctypes.sizeof(_JobObjectExtendedLimitInfo)
        )
        ok_assign = ok_set and kernel32.AssignProcessToJobObject(job, wintypes.HANDLE(pid_handle))
        if not ok_assign:
            kernel32.CloseHandle(job)
            return None
        return (kernel32, job)
    except Exception as exc:  # noqa: BLE001
        logger.debug("Win32 Job Object fallback to standard subprocess: %s", exc)
        return None


def _build_sanitized_env(
    *,
    broker_url: str,
    broker_token: str,
    tool_names: list[str],
    user_code_file: Path,
    temp_dir: Path,
) -> dict[str, str]:
    env: dict[str, str] = {
        "PYTHONUTF8": "1",
        "PYTHONNOUSERSITE": "1",
        "PYTHONSAFEPATH": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "TEMP": str(temp_dir),
        "TMP": str(temp_dir),
        "CM_ALLOWED_IMPORTS": json.dumps(sorted(ALLOWED_IMPORTS)),
        "CM_BROKER_URL": broker_url,
        "CM_BROKER_TOKEN": broker_token,
        "CM_TOOL_NAMES": json.dumps(tool_names),
        "CM_USER_CODE_FILE": str(user_code_file),
    }
    for win_var in ("SYSTEMROOT", "COMSPEC"):
        val = os.environ.get(win_var)
        if val:
            env[win_var] = val
    return env


class CodeModeSandbox:
    """Isolated Python execution sandbox backed by AST Gate, Job Object, and RPC Broker."""

    def __init__(self, registry: ToolRegistry, config: CodeModeConfig | None = None) -> None:
        self.registry = registry
        self.config = config or CodeModeConfig()

    def _run_subprocess(
        self,
        python_code: str,
        *,
        port: int,
        auth_token: str,
        eff_timeout: float,
        state: _BrokerState,
    ) -> tuple[str, int, str, str, str]:
        job_handle: Any | None = None
        backend_label = "subprocess_isolated"
        status = "OK"
        exit_code = 0
        raw_stdout = ""
        raw_stderr = ""
        try:
            with tempfile.TemporaryDirectory(prefix="cm_sandbox_") as tmp_str:
                tmp_dir = Path(tmp_str)
                bootstrap_path = tmp_dir / "_cm_bootstrap.py"
                user_code_path = tmp_dir / "agent_job.py"
                bootstrap_path.write_text(_CHILD_BOOTSTRAP_SCRIPT, encoding="utf-8")
                user_code_path.write_text(python_code, encoding="utf-8")

                env = _build_sanitized_env(
                    broker_url=f"http://127.0.0.1:{port}/rpc",
                    broker_token=auth_token,
                    tool_names=self.registry.list_names(),
                    user_code_file=user_code_path,
                    temp_dir=tmp_dir,
                )
                creationflags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
                proc = subprocess.Popen(
                    [_resolve_sandbox_python(), "-I", "-B", str(bootstrap_path)],
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    cwd=str(tmp_dir),
                    env=env,
                    creationflags=creationflags,
                )
                proc_handle = getattr(proc, "_handle", None) if sys.platform == "win32" else None
                if proc_handle is not None:
                    job_handle = _win32_configure_job(int(proc_handle), self.config.max_memory_mb)
                    if job_handle is not None:
                        backend_label = "win32_job_object"
                try:
                    raw_stdout, raw_stderr = proc.communicate(timeout=eff_timeout)
                    exit_code = int(proc.returncode or 0)
                    if exit_code != 0:
                        status = "APPROVAL_REQUIRED" if state.pending_mutations else "RUNTIME_ERROR"
                except subprocess.TimeoutExpired:
                    proc.kill()
                    raw_stdout, raw_stderr = proc.communicate()
                    exit_code = -9
                    status = "TIMEOUT"
                    raw_stderr = f"Sandbox execution timed out after {eff_timeout:.1f}s.\n{raw_stderr}".strip()
        finally:
            if job_handle is not None:
                kernel32, job = job_handle
                kernel32.CloseHandle(job)
        return status, exit_code, raw_stdout, raw_stderr, backend_label

    def execute(
        self,
        python_code: str,
        *,
        allow_mutating: bool = False,
        approval_token: str = "",
        timeout_s: float | None = None,
        max_tool_calls: int | None = None,
        max_stdout_chars: int | None = None,
    ) -> SandboxResult:
        """Validate AST, spin up authenticated broker, execute isolated script, and collect metrics."""
        t0 = time.perf_counter()
        violations = audit_python_ast(python_code)
        if violations:
            return SandboxResult(
                status="POLICY_VIOLATION",
                exit_code=-1,
                stdout="",
                stderr="AST policy blocked script execution:\n- " + "\n- ".join(violations),
                stdout_truncated=False,
                stderr_truncated=False,
                tool_calls_count=0,
                raw_tool_bytes=0,
                stdout_bytes=0,
                estimated_tokens_saved=0,
                duration_ms=(time.perf_counter() - t0) * 1000.0,
                sandbox_backend="ast_gate",
                policy_violations=tuple(violations),
            )

        eff_timeout = min(
            max(0.5, timeout_s if timeout_s is not None else self.config.default_timeout_s),
            self.config.max_timeout_s,
        )
        eff_max_calls = max(1, max_tool_calls if max_tool_calls is not None else self.config.max_tool_calls)
        eff_stdout_cap = max(200, max_stdout_chars if max_stdout_chars is not None else self.config.max_stdout_chars)
        eff_stderr_cap = self.config.max_stderr_chars

        auth_token = secrets.token_hex(32)
        state = _BrokerState(
            registry=self.registry,
            auth_token=auth_token,
            approval_secret=self.config.approval_secret,
            allow_mutating=allow_mutating,
            approval_token=approval_token,
            max_tool_calls=eff_max_calls,
        )
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _make_broker_handler(state))
        server.daemon_threads = True
        port = int(server.server_address[1])
        broker_thread = threading.Thread(target=server.serve_forever, daemon=True)
        broker_thread.start()

        try:
            status, exit_code, raw_stdout, raw_stderr, backend_label = self._run_subprocess(
                python_code,
                port=port,
                auth_token=auth_token,
                eff_timeout=eff_timeout,
                state=state,
            )
        finally:
            server.shutdown()
            server.server_close()
            broker_thread.join(timeout=2.0)

        stdout_truncated = len(raw_stdout) > eff_stdout_cap
        stderr_truncated = len(raw_stderr) > eff_stderr_cap
        stdout = raw_stdout[:eff_stdout_cap]
        stderr = raw_stderr[:eff_stderr_cap]
        stdout_bytes = len(stdout.encode("utf-8"))
        saved_tokens = max(0, (state.raw_tool_bytes - stdout_bytes) // 4)

        return SandboxResult(
            status=status,
            exit_code=exit_code,
            stdout=stdout,
            stderr=stderr,
            stdout_truncated=stdout_truncated,
            stderr_truncated=stderr_truncated,
            tool_calls_count=state.tool_calls_count,
            raw_tool_bytes=state.raw_tool_bytes,
            stdout_bytes=stdout_bytes,
            estimated_tokens_saved=saved_tokens,
            duration_ms=(time.perf_counter() - t0) * 1000.0,
            sandbox_backend=backend_label,
            pending_mutations=tuple(state.pending_mutations),
        )
