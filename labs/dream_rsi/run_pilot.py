"""Wrapper multiplataforma para o piloto offline Dream-RSI (`pmev_fgs_speed`).

Modos:
  - ``--dry-run``: valida pacote `dream_rsi`, arquivos do task pack, `.gitignore`,
    contrato de avaliacao direta e via subprocesso upstream (`__DRSI_RESULT__`),
    disponibilidade de CLIs de agente (`gemini`/`claude`/`codex`) e imprime o(s)
    comando(s) `python -m dream_rsi ...` sem gastar 1 token.
  - ``--mode e0``: executa rodada inicial E0 congelada com politica fixa.
  - ``--mode dream_rsi``: executa loop completo Dream-RSI (a partir de E0 se informado).
  - ``--mode baseline``: executa Recursive Fixed Exploration (a partir de E0 se informado).
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

_REPO_ROOT = Path(__file__).resolve().parents[2]
_LAB_ROOT = Path(__file__).resolve().parent
_CLI_BRIDGE_FILE = _LAB_ROOT / "cli_bridge.py"
_TASK_DIR = _LAB_ROOT / "tasks" / "pmev_fgs_speed"
_PROBLEM_FILE = _TASK_DIR / "pmev_fgs_speed.txt"
_INIT_PROGRAM_FILE = _TASK_DIR / "init_program.py"
_EVALUATOR_FILE = _TASK_DIR / "evaluator.py"
_WORKSPACES_ROOT = _LAB_ROOT / "workspaces"
_GITIGNORE_FILE = _REPO_ROOT / ".gitignore"
_REQUIRED_IGNORE_LINE = "labs/dream_rsi/workspaces/"

_REPLAY_BETA_GRID = "0,0.25,0.5,0.75,1"
_REPLAY_PARALLELISM_PENALTY = "0.05"


def _resolve_native_codex_exe(cmd_path: str) -> str:
    """Prefer native ``codex.exe`` over npm ``codex.cmd`` shim on Windows."""
    if os.name != "nt" or not cmd_path.lower().endswith(".cmd"):
        return cmd_path
    appdata = os.environ.get("APPDATA", "").strip()
    if appdata:
        native = (
            Path(appdata)
            / "npm"
            / "node_modules"
            / "@openai"
            / "codex"
            / "node_modules"
            / "@openai"
            / "codex-win32-x64"
            / "vendor"
            / "x86_64-pc-windows-msvc"
            / "bin"
            / "codex.exe"
        )
        if native.is_file():
            return str(native)
    return cmd_path


def _find_env_bin(env_var: str) -> str | None:
    env_bin = os.environ.get(env_var, "").strip()
    if env_bin and Path(env_bin).is_file():
        return str(Path(env_bin).resolve())
    return None


def _find_agy_cli() -> str | None:
    env_path = _find_env_bin("AGY_BIN")
    if env_path:
        return env_path
    found = shutil.which("agy")
    if found:
        return found
    local_appdata = os.environ.get("LOCALAPPDATA", "").strip()
    if local_appdata:
        candidate = Path(local_appdata) / "agy" / "bin" / "agy.exe"
        if candidate.is_file():
            return str(candidate)
    return None


def _search_cli_in_dirs(name: str, candidate_dirs: list[Path]) -> str | None:
    suffixes = (".exe", ".cmd", "") if os.name == "nt" else ("",)
    for directory in candidate_dirs:
        if not directory.is_dir():
            continue
        for suffix in suffixes:
            candidate = directory / f"{name}{suffix}"
            if candidate.is_file():
                path_str = str(candidate)
                return _resolve_native_codex_exe(path_str) if name == "codex" else path_str
    return None


def _find_agent_cli(name: str) -> str | None:
    if name == "agy":
        return _find_agy_cli()

    if name == "codex":
        env_path = _find_env_bin("CODEX_BIN")
        if env_path:
            return env_path

    found = shutil.which(name)
    if found:
        return _resolve_native_codex_exe(found) if name == "codex" else found

    candidate_dirs: list[Path] = [Path.home() / ".local" / "bin"]
    appdata = os.environ.get("APPDATA", "").strip()
    if appdata:
        candidate_dirs.append(Path(appdata) / "npm")
    return _search_cli_in_dirs(name, candidate_dirs)


def _build_env(agent: str) -> dict[str, str]:
    env = os.environ.copy()
    env["DRSI_REPLAY_BETA_GRID"] = _REPLAY_BETA_GRID
    env["DRSI_REPLAY_PARALLELISM_PENALTY"] = _REPLAY_PARALLELISM_PENALTY
    env["DRSI_EVAL_PYTHON"] = sys.executable
    cli_path = _find_agent_cli(agent)
    venv_bin = str(Path(sys.executable).parent)
    current_path = env.get("PATH", "")
    path_parts = current_path.split(os.pathsep) if current_path else []
    if venv_bin.lower() not in {p.lower() for p in path_parts}:
        current_path = f"{venv_bin}{os.pathsep}{current_path}" if current_path else venv_bin
        path_parts.insert(0, venv_bin)
        env["PATH"] = current_path
    if cli_path is not None:
        if agent == "codex" and cli_path.lower().endswith(".exe") and not env.get("CODEX_BIN"):
            env["CODEX_BIN"] = cli_path
        elif agent == "agy" and not env.get("AGY_BIN"):
            env["AGY_BIN"] = cli_path
        cli_dir = str(Path(cli_path).parent)
        if cli_dir.lower() not in {p.lower() for p in path_parts}:
            env["PATH"] = f"{cli_dir}{os.pathsep}{current_path}" if current_path else cli_dir
    return env


def _load_local_evaluator() -> object:
    spec = importlib.util.spec_from_file_location("pmev_fgs_speed_evaluator", _EVALUATOR_FILE)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load evaluator module from {_EVALUATOR_FILE}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.modules.pop(spec.name, None)
    return mod


def _check_gitignore() -> bool:
    if not _GITIGNORE_FILE.is_file():
        return False
    lines = {line.strip() for line in _GITIGNORE_FILE.read_text(encoding="utf-8").splitlines()}
    return _REQUIRED_IGNORE_LINE in lines


def _effective_max_workers(args: argparse.Namespace) -> int:
    if args.agent == "agy" and args.max_workers > 1 and not args.allow_parallel_agy:
        print(
            "[pilot] WARNING: agy.exe -p lacks --no-plugins (each parallel worker multiplies MCP/Node processes). "
            "Clamping --max-workers to 1 (pass --allow-parallel-agy to override).",
            file=sys.stderr,
        )
        return 1
    return int(args.max_workers)


def _drsi_prefix(agent: str) -> list[str]:
    if agent in {"agy", "codex"}:
        return [sys.executable, str(_CLI_BRIDGE_FILE)]
    return [sys.executable, "-m", "dream_rsi"]


def _build_commands(args: argparse.Namespace, workspace: Path) -> list[list[str]]:
    prefix = _drsi_prefix(args.agent)
    max_workers = _effective_max_workers(args)
    common_task = [
        "--problem",
        str(_PROBLEM_FILE),
        "--evaluator",
        str(_EVALUATOR_FILE),
        "--init-program",
        str(_INIT_PROGRAM_FILE),
    ]
    if args.mode == "e0":
        return [
            [
                *prefix,
                "explore",
                "init",
                "-w",
                str(workspace),
                "--problem",
                str(_PROBLEM_FILE),
            ],
            [
                *prefix,
                "explore",
                "run",
                "-w",
                str(workspace),
                "-a",
                args.agent,
                "--branches",
                str(args.branches),
                "--refine",
                str(args.refine),
                "--max-workers",
                str(max_workers),
                "--eval-timeout",
                str(args.eval_timeout),
                *common_task,
            ],
        ]

    if args.mode == "dream_rsi":
        start_cycle = 0
        from_stage = "learning" if args.e0_workspace else "explore"
        return [
            [
                *prefix,
                "evolve",
                "-w",
                str(workspace),
                "-a",
                args.agent,
                "--cycles",
                str(args.rounds),
                "--start-cycle",
                str(start_cycle),
                "--from",
                from_stage,
                "--branches",
                str(args.branches),
                "--refine",
                str(args.refine),
                "--max-workers",
                str(max_workers),
                "--explore-eval-timeout",
                str(args.eval_timeout),
                "--discover-rounds",
                str(args.discover_rounds),
                "--eval-timeout",
                "3600",
                "--target",
                "run_best",
                "--no-update-baseline-champion",
                *common_task,
            ]
        ]

    # baseline (Recursive Fixed Exploration)
    cmds: list[list[str]] = []
    for cycle in range(args.rounds):
        if not (cycle == 0 and args.e0_workspace):
            cmds.append(
                [
                    *prefix,
                    "explore",
                    "run",
                    "-w",
                    str(workspace),
                    "-a",
                    args.agent,
                    "--branches",
                    str(args.branches),
                    "--refine",
                    str(args.refine),
                    "--max-workers",
                    str(max_workers),
                    "--eval-timeout",
                    str(args.eval_timeout),
                    "--cycle",
                    str(cycle),
                    *common_task,
                ]
            )
        cmds.append([*prefix, "explore", "archive", "-w", str(workspace), "--cycle", str(cycle)])
    return cmds


def _check_dry_run_agent_clis(selected_agent: str) -> None:
    print("[dry-run] Checking agent CLI availability:")
    cli_status: dict[str, str | None] = {}
    for name in ("gemini", "claude", "codex", "agy"):
        found = _find_agent_cli(name)
        cli_status[name] = found
        print(f"  - {name}: {found or 'NOT FOUND'}")
    if cli_status.get(selected_agent) is None:
        print(f"[dry-run] WARNING: selected agent '{selected_agent}' CLI not found on PATH or standard user bin dirs.")

    if selected_agent != "agy":
        return
    if str(_REPO_ROOT) not in sys.path:
        sys.path.insert(0, str(_REPO_ROOT))
    import dream_rsi.agents as drsi_agents  # noqa: PLC0415
    import dream_rsi.learning.discover as drsi_discover  # noqa: PLC0415

    from labs.dream_rsi.cli_bridge import register_agy_agent  # noqa: PLC0415

    register_agy_agent()
    loaded = drsi_agents.load_agent("agy")
    pf_err = drsi_discover.preflight("agy")
    print(f"[dry-run] agy bridge check: loaded={type(loaded).__name__}, preflight={pf_err or 'OK'}")
    if pf_err is not None:
        print(f"[dry-run] WARNING: {pf_err}")


def _print_dry_run_env_and_plan(args: argparse.Namespace, workspace: Path) -> None:
    env = _build_env(args.agent)
    print("[dry-run] Env configuration:")
    print(f"  DRSI_REPLAY_BETA_GRID={_REPLAY_BETA_GRID}")
    print(f"  DRSI_REPLAY_PARALLELISM_PENALTY={_REPLAY_PARALLELISM_PENALTY}")
    print(f"  DRSI_EVAL_PYTHON={sys.executable}")
    if args.agent == "codex" and env.get("CODEX_BIN"):
        print(f"  CODEX_BIN={env['CODEX_BIN']}")
    if args.agent == "agy" and env.get("AGY_BIN"):
        print(f"  AGY_BIN={env['AGY_BIN']}")
    print(f"  workspace={workspace}")

    print(f"[dry-run] Planned command(s) for mode={args.mode}:")
    for cmd in _build_commands(args, workspace):
        print("  " + " ".join(cmd))


def _run_dry_run(args: argparse.Namespace, workspace: Path) -> int:
    from dream_rsi.exploration.evaluate import run_evaluator  # noqa: PLC0415

    print("[dry-run] Checking task pack files...")
    missing = [str(p) for p in (_PROBLEM_FILE, _INIT_PROGRAM_FILE, _EVALUATOR_FILE) if not p.is_file()]
    if missing:
        print(f"[dry-run] ERROR: missing files: {missing}")
        return 1

    gitignore_ok = _check_gitignore()
    print(f"[dry-run] .gitignore covers {_REQUIRED_IGNORE_LINE}: {gitignore_ok}")
    if not gitignore_ok:
        print(f"[dry-run] ERROR: add {_REQUIRED_IGNORE_LINE} to {_GITIGNORE_FILE}")
        return 1

    _check_dry_run_agent_clis(args.agent)

    print("[dry-run] Direct evaluator.evaluate(init_program.py):")
    eval_mod = _load_local_evaluator()
    direct_result = eval_mod.evaluate(str(_INIT_PROGRAM_FILE))  # type: ignore[attr-defined]
    print(json.dumps(direct_result, indent=2))
    if not direct_result.get("valid"):
        print("[dry-run] ERROR: direct evaluation failed!")
        return 1

    print("[dry-run] Upstream subprocess dream_rsi.exploration.evaluate.run_evaluator:")
    sub_result = run_evaluator(
        _EVALUATOR_FILE,
        _INIT_PROGRAM_FILE,
        timeout_sec=float(args.eval_timeout),
        python_executable=sys.executable,
    )
    print(json.dumps(sub_result, indent=2))
    if not sub_result.get("valid") or float(sub_result.get("score", 0.0)) <= 0.0:
        print("[dry-run] ERROR: upstream subprocess evaluation failed!")
        return 1

    _print_dry_run_env_and_plan(args, workspace)
    print("[dry-run] OK (zero tokens spent).")
    return 0


def _copy_e0_workspace(src: Path, dst: Path) -> None:
    if not src.is_dir():
        raise FileNotFoundError(f"E0 workspace not found: {src}")
    if dst.exists():
        raise FileExistsError(f"Destination workspace already exists: {dst} (use --resume or a new --workspace)")
    shutil.copytree(src, dst)
    print(f"[pilot] Copied frozen E0 workspace {src} -> {dst}")


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Dream-RSI Offline Lab pilot runner (pmev_fgs_speed)")
    parser.add_argument("--mode", choices=("e0", "dream_rsi", "baseline"), default="dream_rsi")
    parser.add_argument("--dry-run", action="store_true", help="Validate everything without spending tokens")
    parser.add_argument("--agent", choices=("gemini", "claude", "codex", "agy"), default="gemini")
    parser.add_argument(
        "--allow-parallel-agy",
        action="store_true",
        help="Allow --max-workers > 1 with --agent agy (multiplies MCP/Node plugin processes)",
    )
    parser.add_argument("--branches", type=int, default=4)
    parser.add_argument("--refine", type=int, default=3)
    parser.add_argument("--max-workers", type=int, default=4)
    parser.add_argument("--rounds", type=int, default=3)
    parser.add_argument("--discover-rounds", type=int, default=3)
    parser.add_argument("--eval-timeout", type=int, default=120)
    parser.add_argument("--workspace", type=Path, default=None)
    parser.add_argument("--e0-workspace", type=Path, default=None)
    parser.add_argument("--resume", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    workspace = (args.workspace or (_WORKSPACES_ROOT / args.mode / "pmev_fgs_speed")).resolve()

    if args.dry_run:
        return _run_dry_run(args, workspace)

    if _find_agent_cli(args.agent) is None:
        print(
            f"[pilot] ERROR: agent CLI '{args.agent}' not found on PATH or standard user bin dirs.",
            file=sys.stderr,
        )
        return 2

    if args.e0_workspace is not None and not args.resume:
        _copy_e0_workspace(args.e0_workspace.resolve(), workspace)
    elif workspace.exists() and not args.resume:
        print(f"[pilot] ERROR: workspace already exists: {workspace} (pass --resume to continue).", file=sys.stderr)
        return 2

    env = _build_env(args.agent)
    for cmd in _build_commands(args, workspace):
        print("[pilot] Running:", " ".join(cmd), flush=True)
        proc = subprocess.run(cmd, cwd=str(_REPO_ROOT), env=env, stdin=subprocess.DEVNULL, check=False)
        if proc.returncode != 0:
            # Mirror upstream scripts/run_dream_rsi.sh: rc=1 after final round is archived is benign.
            final_iter = workspace / "history" / f"iter{args.rounds - 1:03d}"
            if args.mode == "dream_rsi" and proc.returncode == 1 and final_iter.is_dir():
                print("[pilot] Final learning step selected no policy; all rounds are complete.")
                return 0
            return proc.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
