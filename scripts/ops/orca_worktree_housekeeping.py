"""Housekeeping de worktrees Orca — politica versionada (preview-first).

Aplica a regra de cleanup que o runtime do Orca mantem apenas em settings
de UI (sem chave no orca.yaml e sem comando de escrita de regras na CLI):
remove SOMENTE worktrees-filho de git que satisfaçam TODAS as travas —
branch provadamente contida no base remoto, working tree limpa, inativa
ha >= N dias (padrao 7) e zero agentes anexados. Nunca remove: worktree
principal, folder workspaces, homes de bot (~/.orca/bots/*), nem apaga a
branch (sem --delete-branch: ref local preservada).

Padrao (sem --apply): imprime candidatos e motivos de retencao por linha.
Uso: python scripts/ops/orca_worktree_housekeeping.py [--apply] [--min-age-days N]
Agendamento: tarefa diaria SOTA_Orca_Worktree_Housekeeping (04:00, --apply).
"""

from __future__ import annotations

import argparse
from datetime import UTC, datetime
import json
from pathlib import Path
import shutil
import subprocess
import sys

BOT_HOME_PREFIX = ".orca" + chr(92) + "bots" + chr(92)


class OrcaRuntimeUnavailableError(RuntimeError):
    """Runtime do Orca esta fechado/indisponivel; nao e erro operacional de housekeeping."""


def orca_exe() -> str:
    found = shutil.which("orca")
    if found:
        return found
    fallback = Path.home() / "AppData" / "Local" / "Programs" / "orca" / "resources" / "bin" / "orca.exe"
    if fallback.is_file():
        return str(fallback)
    raise SystemExit("orca CLI nao encontrada no PATH nem no caminho padrao de instalacao")


def orca_json(args: list[str]) -> dict:
    proc = subprocess.run([orca_exe(), *args], capture_output=True, text=True, timeout=300)
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout)[:400]
        if "runtime_unavailable" in detail or "Orca is not running" in detail:
            raise OrcaRuntimeUnavailableError(detail)
        raise SystemExit(f"orca {' '.join(args)} falhou ({proc.returncode}): {detail}")
    return json.loads(proc.stdout)


def git_out(path: str, *args: str) -> str:
    proc = subprocess.run(["git", "-C", path, *args], capture_output=True, text=True, timeout=300)
    return proc.stdout.strip()


def base_ref(path: str) -> str:
    ref = git_out(path, "symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD")
    return ref or "origin/main"


def evaluate(worktree: dict, agents_by_path: dict, min_age_days: int, now_ms: int) -> tuple[str, list[str]]:
    """Retorna (action, reasons): remove somente com todas as travas satisfeitas."""
    path = str(worktree.get("path") or "")
    reasons: list[str] = []
    if worktree.get("isMainWorktree"):
        reasons.append("main worktree")
    if not worktree.get("branch"):
        reasons.append("sem branch git (folder workspace)")
    if BOT_HOME_PREFIX in path.replace("/", chr(92)):
        reasons.append("bot home")
    if reasons:
        return "keep", reasons

    branch = str(worktree["branch"]).removeprefix("refs/heads/")
    base = base_ref(path)
    merged = subprocess.run(
        ["git", "-C", path, "merge-base", "--is-ancestor", branch, base],
        capture_output=True,
        text=True,
        timeout=120,
    )
    if merged.returncode != 0:
        reasons.append(f"branch nao contida em {base}")
    if git_out(path, "status", "--porcelain"):
        reasons.append("working tree suja")
    last_activity = worktree.get("lastActivityAt") or 0
    age_days = (now_ms - int(last_activity)) / 86_400_000 if last_activity else 0.0
    if age_days < min_age_days:
        reasons.append(f"inativa ha {age_days:.1f}d (< {min_age_days}d)")
    if agents_by_path.get(path):
        reasons.append(f"{len(agents_by_path[path])} agente(s) anexado(s)")
    return ("remove" if not reasons else "keep"), reasons


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="executa a remocao dos candidatos (padrao: preview)")
    parser.add_argument("--min-age-days", type=int, default=7)
    args = parser.parse_args()

    try:
        listed = orca_json(["worktree", "list", "--limit", "10000", "--json"])["result"]["worktrees"]
        ps = orca_json(["worktree", "ps", "--json"])["result"]["worktrees"]
    except OrcaRuntimeUnavailableError as exc:
        print(f"[SKIP] Orca runtime indisponivel (app fechado); housekeeping adiado: {exc}")
        return 0
    agents_by_path = {str(w.get("path")): (w.get("agents") or []) for w in ps if isinstance(w, dict)}
    now_ms = int(datetime.now(UTC).timestamp() * 1000)

    candidates = []
    for wt in listed:
        if not isinstance(wt, dict):
            continue
        action, reasons = evaluate(wt, agents_by_path, args.min_age_days, now_ms)
        path = wt.get("path")
        print(f"{action.upper():6} {path} branch={wt.get('branch')} motivos={reasons or 'todas as travas satisfeitas'}")
        if action == "remove":
            candidates.append(wt)

    print(f"\ncandidatos: {len(candidates)} (min-age-days={args.min_age_days}, apply={args.apply})")
    if not args.apply:
        return 0
    failures = 0
    for wt in candidates:
        selector = f"id:{wt['id']}"
        proc = subprocess.run(
            [orca_exe(), "worktree", "rm", "--worktree", selector, "--force", "--json"],
            capture_output=True,
            text=True,
            timeout=600,
        )
        if proc.returncode != 0:
            failures += 1
        print(f"rm {wt.get('path')}: exit={proc.returncode} {proc.stdout[:220]}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
