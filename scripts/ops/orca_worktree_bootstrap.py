"""Bootstrap deterministico e validacao de worktrees efemeros do Site para a Equipe Orca."""

from __future__ import annotations

import argparse
from collections.abc import Mapping
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess  # noqa: S404  # Record-Id: registro-2026-12-13-upgrade-equipe-orca-5-pontos
from typing import Any

VENV_DIRNAME = ".venv"
DEV_DB_FILENAME = "dev.db"

GIT_HOOK_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_COMMON_DIR",
    "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_PREFIX",
    "GIT_SUPER_PREFIX",
    "GIT_QUARANTINE_PATH",
)


def sanitized_env(worktree_root: Path, base_env: Mapping[str, str] | None = None) -> dict[str, str]:
    """Remove variaveis `GIT_*` herdadas de hooks e trava `UV_PROJECT_ENVIRONMENT` no worktree."""
    env = dict(os.environ if base_env is None else base_env)
    for var in GIT_HOOK_VARS:
        env.pop(var, None)
    env["UV_PROJECT_ENVIRONMENT"] = str(worktree_root.resolve() / VENV_DIRNAME)
    return env


def _git(worktree_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # Record-Id: registro-2026-12-13-upgrade-equipe-orca-5-pontos
        ["git", "-C", str(worktree_root), *args],
        env=sanitized_env(worktree_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )


def resolve_main_repo_root(worktree_root: Path) -> Path | None:
    """Resolve a raiz do checkout principal a partir de `--git-common-dir`."""
    proc = _git(worktree_root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if proc.returncode != 0:
        proc = _git(worktree_root, "rev-parse", "--git-common-dir")
        if proc.returncode != 0:
            return None
        common = (worktree_root / proc.stdout.strip()).resolve()
    else:
        common = Path(proc.stdout.strip()).resolve()
    return common.parent if common.name == ".git" else None


def _sqlite_has_content_table(db_path: Path) -> bool:
    if not db_path.is_file() or db_path.stat().st_size == 0:
        return False
    try:
        conn = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)
        try:
            row = conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='Content'").fetchone()
            return row is not None
        finally:
            conn.close()
    except sqlite3.Error:
        return False


def clone_sqlite_db(src: Path, dst: Path) -> dict[str, Any]:
    """Clona um banco SQLite via API online `backup()` (WAL-safe e atomica)."""
    if not src.is_file() or src.stat().st_size == 0:
        raise FileNotFoundError(f"Banco SQLite de origem ausente ou vazio: {src}")

    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_dst = dst.with_name(f".{dst.name}.tmp.{os.getpid()}")
    if tmp_dst.exists():
        tmp_dst.unlink()

    src_conn = sqlite3.connect(f"file:{src.resolve().as_posix()}?mode=ro", uri=True)
    try:
        dst_conn = sqlite3.connect(str(tmp_dst))
        try:
            src_conn.backup(dst_conn)
            dst_conn.commit()
        finally:
            dst_conn.close()
    finally:
        src_conn.close()

    for suffix in ("-shm", "-wal"):
        stale = dst.with_name(dst.name + suffix)
        if stale.exists():
            stale.unlink()
    os.replace(tmp_dst, dst)
    return {
        "src": str(src),
        "dst": str(dst),
        "bytes": dst.stat().st_size,
        "has_content_table": _sqlite_has_content_table(dst),
    }


def ensure_dev_db(worktree_root: Path, main_root: Path | None = None) -> dict[str, Any]:
    """Garante `frontend/prisma/dev.db` integro e populado no worktree."""
    dst = worktree_root / "frontend" / "prisma" / DEV_DB_FILENAME
    if _sqlite_has_content_table(dst):
        return {"action": "kept", "dst": str(dst), "bytes": dst.stat().st_size, "has_content_table": True}

    resolved_main = main_root or resolve_main_repo_root(worktree_root)
    src = (resolved_main / "frontend" / "prisma" / DEV_DB_FILENAME) if resolved_main else None
    if src is None or not src.is_file() or src.stat().st_size == 0:
        return {
            "action": "missing_source",
            "src": str(src) if src else None,
            "dst": str(dst),
            "has_content_table": False,
        }
    cloned = clone_sqlite_db(src, dst)
    return {"action": "cloned", **cloned}


def check_worktree(worktree_root: Path) -> dict[str, Any]:
    """Audita pre-condicoes deterministicas de um worktree (`Site`)."""
    wt = worktree_root.resolve()
    venv_py = wt / VENV_DIRNAME / "Scripts" / "python.exe"
    if not venv_py.is_file():
        venv_py = wt / VENV_DIRNAME / "bin" / "python"
    root_nm = wt / "node_modules"
    fe_nm = wt / "frontend" / "node_modules"
    db_path = wt / "frontend" / "prisma" / DEV_DB_FILENAME

    bare_proc = _git(wt, "config", "--get", "core.bare")
    core_bare = bare_proc.stdout.strip().lower() if bare_proc.returncode == 0 else "unknown"
    leaked_git_vars = [v for v in GIT_HOOK_VARS if v in os.environ]
    has_content = _sqlite_has_content_table(db_path)

    issues: list[str] = []
    if not venv_py.is_file():
        issues.append(f".venv ausente em {wt}")
    if not root_nm.exists() or not fe_nm.exists():
        issues.append("node_modules ausente na raiz ou em frontend/")
    if not has_content:
        issues.append("frontend/prisma/dev.db ausente, 0B ou sem tabela Content")
    if core_bare == "true":
        issues.append("git core.bare=true")

    return {
        "ok": not issues,
        "worktree": str(wt),
        "venv_python": str(venv_py) if venv_py.is_file() else None,
        "node_modules_root": root_nm.exists(),
        "node_modules_frontend": fe_nm.exists(),
        "dev_db_bytes": db_path.stat().st_size if db_path.is_file() else 0,
        "dev_db_has_content": has_content,
        "core_bare": core_bare,
        "leaked_git_env_in_caller": leaked_git_vars,
        "issues": issues,
    }


def _run_install_step(cmd: list[str], cwd: Path, env: dict[str, str]) -> dict[str, Any]:
    proc = subprocess.run(  # noqa: S603  # Record-Id: registro-2026-12-13-upgrade-equipe-orca-5-pontos
        cmd,
        cwd=str(cwd),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=900,
    )
    return {
        "cmd": cmd,
        "returncode": proc.returncode,
        "stdout_tail": proc.stdout.strip()[-400:],
        "stderr_tail": proc.stderr.strip()[-400:],
    }


def _seed_dev_db(worktree_root: Path, env: dict[str, str], npm_bin: str) -> dict[str, Any]:
    """Cria `frontend/prisma/dev.db` do zero via `prisma db push`.

    Um clone remoto efemero (sandbox) nao tem o dev.db do checkout principal
    (arquivo gitignored): sem esta etapa, `check_worktree` reprova todo setup
    remoto. So roda quando nao ha fonte local para clonar (`missing_source`).

    O `npm run seed` NAO e invocado de proposito: hoje ele esta morto de
    tres formas (ts-node 10 quebra contra o TypeScript atual; o Prisma 7
    exige driver adapter e o seed.ts constroi `PrismaClient()` sem adapter;
    e as duas funcoes de seed sao no-op de log). Ate o seed virar escrita
    real (adapter-libsql + runner compativel), o schema criado pelo
    `db push` e o estado correto. O path e `./prisma/dev.db` relativo ao
    `frontend/` porque e la que o `prisma.config.ts` resolve o default --
    `file:./dev.db` criaria um arquivo vazio em `frontend/dev.db`.
    """
    seed_env = dict(env)
    seed_env["DATABASE_URL"] = "file:./prisma/dev.db"
    steps = [
        _run_install_step(
            [npm_bin, "--workspace", "frontend", "exec", "--", "prisma", "db", "push"],
            worktree_root,
            seed_env,
        ),
    ]
    db_path = worktree_root / "frontend" / "prisma" / DEV_DB_FILENAME
    ok = all(step["returncode"] == 0 for step in steps) and _sqlite_has_content_table(db_path)
    return {
        "action": "created_schema" if ok else "create_schema_failed",
        "dst": str(db_path),
        "has_content_table": _sqlite_has_content_table(db_path),
        "steps": steps,
    }


def _install_worktree_dependencies(
    worktree_root: Path,
    env: dict[str, str],
    db_result: dict[str, Any],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    npm_bin = shutil.which("npm")
    if not npm_bin:
        raise FileNotFoundError("npm nao encontrado no PATH")
    lock_ok = (worktree_root / "package-lock.json").is_file()
    npm_args = [npm_bin, "ci", "--prefer-offline"] if lock_ok else [npm_bin, "install"]
    npm_result = _run_install_step(npm_args, worktree_root, env)
    if npm_result["returncode"] != 0 and lock_ok:
        npm_result = _run_install_step([npm_bin, "install"], worktree_root, env)
    install_steps = [npm_result]

    uv_bin = shutil.which("uv")
    if not uv_bin:
        raise FileNotFoundError("uv nao encontrado no PATH")
    install_steps.append(
        _run_install_step(
            [uv_bin, "sync", "--frozen", "--all-groups", "--all-extras"],
            worktree_root,
            env,
        )
    )

    if db_result.get("action") == "missing_source":
        seeded = _seed_dev_db(worktree_root, env, npm_bin)
        install_steps.extend(seeded["steps"])
        db_result = {key: value for key, value in seeded.items() if key != "steps"}
    return install_steps, db_result


def bootstrap_worktree(
    worktree_root: Path,
    *,
    install: bool = False,
    dry_run: bool = False,
    main_root: Path | None = None,
) -> dict[str, Any]:
    """Executa provisionamento deterministico completo do worktree."""
    wt = worktree_root.resolve()
    env = sanitized_env(wt)
    db_result = (
        {
            "action": "dry_run",
            "would_keep": _sqlite_has_content_table(wt / "frontend" / "prisma" / DEV_DB_FILENAME),
        }
        if dry_run
        else ensure_dev_db(wt, main_root=main_root)
    )

    install_steps: list[dict[str, Any]] = []
    if install and not dry_run:
        install_steps, db_result = _install_worktree_dependencies(wt, env, db_result)

    post_check = check_worktree(wt)
    steps_ok = all(step["returncode"] == 0 for step in install_steps)
    return {
        "ok": steps_ok and (post_check["ok"] if not dry_run else True),
        "worktree": str(wt),
        "uv_project_environment": env["UV_PROJECT_ENVIRONMENT"],
        "dev_db": db_result,
        "install_steps": install_steps,
        "check": post_check,
    }


def main(argv: list[str] | None = None) -> int:
    """Ponto de entrada CLI."""
    parser = argparse.ArgumentParser(description="Bootstrap deterministico de worktree do Site")
    parser.add_argument("--worktree", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--check", action="store_true", help="Somente audita pre-condicoes")
    parser.add_argument("--install", action="store_true", help="Instala npm + uv sync + clona dev.db")
    parser.add_argument("--dry-run", action="store_true", help="Nao escreve nem executa instalacao")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    result = (
        check_worktree(args.worktree)
        if args.check
        else bootstrap_worktree(args.worktree, install=args.install, dry_run=args.dry_run)
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
