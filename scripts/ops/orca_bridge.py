"""Ponte programatica Tier 1 <-> Equipe Orca, validacao de contrato e auditoria de memoria."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess  # noqa: S404  # Record-Id: registro-2026-12-13-upgrade-equipe-orca-5-pontos
import sys
import time
from typing import Any
import uuid

REPO_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = REPO_ROOT / "schemas" / "orca_handoff_contract.schema.json"
DEFAULT_BOTS_ROOT = Path.home() / ".orca" / "bots"
TEAM_BOTS = ("Virtus", "Ars", "Artifex", "Argus", "Sentinela", "Aeris", "Kunstwollen", "Fio")
VALID_TIERS = frozenset({"L1", "L2", "L3"})
VALID_VERDICTS = frozenset({"pass", "fail", "blocked", "info"})
_REQUEST_ID_RE = re.compile(r"^req_[a-f0-9]{12}$")
_RECIPIENT_RE = re.compile(r"^bot:[A-Za-z0-9_-]+$")
_FENCED_JSON_RE = re.compile(r"```json\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)
_FROM_MARKER = "· from:"
_BULLET_DATE_RE = re.compile(r"^-\s+(\d{4}-\d{2}-\d{2})\b")
_MIN_ENFORCED_DATE = "2026-12-13"


def orca_exe() -> str:
    """Resolve o caminho do binario `orca` no PATH ou instalacao padrao Windows."""
    found = shutil.which("orca")
    if found:
        return found
    fallback = Path.home() / "AppData" / "Local" / "Programs" / "orca" / "resources" / "bin" / "orca.exe"
    if fallback.is_file():
        return str(fallback)
    raise FileNotFoundError("orca CLI nao encontrada no PATH nem em AppData/Local/Programs/orca/resources/bin/orca.exe")


def _run_orca(
    args: list[str],
    *,
    stdin_text: str | None = None,
    timeout: int = 60,
) -> dict[str, Any]:
    """Executa um subcomando `orca --json` sem shell e devolve o payload JSON parseado."""
    cmd = [orca_exe(), *args]
    proc = subprocess.run(  # noqa: S603  # Record-Id: registro-2026-12-13-upgrade-equipe-orca-5-pontos
        cmd,
        input=stdin_text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )
    raw = proc.stdout.strip()
    if raw:
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"Saida JSON invalida de {' '.join(args)}: {exc}; raw={raw[:300]}") from exc
    else:
        payload = {"ok": proc.returncode == 0, "stderr": proc.stderr.strip()}
    if proc.returncode != 0 or not payload.get("ok", False):
        err = payload.get("error") or proc.stderr.strip() or raw or f"exit={proc.returncode}"
        raise RuntimeError(f"Comando `orca {' '.join(args)}` falhou: {err}")
    return payload


def build_dispatch_envelope(
    recipient: str,
    tier: str,
    subject: str,
    task: str,
    *,
    sender: str = "tier1-antigravity",
    tier0_window: str = "active-session",
    constraints: list[str] | None = None,
    request_id: str | None = None,
) -> dict[str, Any]:
    """Constroi envelope tipado de despacho conforme `orca_handoff_contract.schema.json`."""
    if tier not in VALID_TIERS:
        raise ValueError(f"Tier invalido {tier!r}; esperado um de {sorted(VALID_TIERS)}")
    if not _RECIPIENT_RE.match(recipient):
        raise ValueError(f"Destinatario invalido {recipient!r}; esperado formato bot:<Nome>")
    clean_subject = subject.strip()
    if not clean_subject or len(clean_subject) > 160:
        raise ValueError("Subject deve ter entre 1 e 160 caracteres")
    clean_task = task.strip()
    if not clean_task:
        raise ValueError("Task nao pode ser vazia")

    rid = request_id or f"req_{uuid.uuid4().hex[:12]}"
    if not _REQUEST_ID_RE.match(rid):
        raise ValueError(f"request_id invalido {rid!r}")

    read_only = tier == "L1"
    merged_constraints = list(constraints or [])
    if read_only:
        merged_constraints.insert(0, "L1 fast-path: somente leitura, zero escrita em codigo/git/remotos.")
    return {
        "schema_version": "1.0",
        "request_id": rid,
        "tier": tier,
        "sender": sender,
        "recipient": recipient,
        "subject": clean_subject,
        "task": clean_task,
        "read_only": read_only,
        "tier0_window": tier0_window,
        "constraints": merged_constraints,
    }


def render_dispatch_body(envelope: dict[str, Any]) -> str:
    """Renderiza o corpo enviado via `--body-file -` pedindo retorno em bloco JSON estruturado."""
    response_template = {
        "schema_version": "1.0",
        "request_id": envelope["request_id"],
        "tier": envelope["tier"],
        "bot": envelope["recipient"].removeprefix("bot:"),
        "verdict": "pass | fail | blocked | info",
        "changed": [],
        "evidence": ["<comando/arquivo/numero medido>"],
        "not_verified": ["<declarar tudo que nao foi executado>"],
        "residuals": [],
        "next_action": "",
    }
    lines = [
        f"TIER1 DISPATCH [{envelope['tier']}] request_id={envelope['request_id']} read_only={envelope['read_only']}",
        f"Janela Tier 0: {envelope.get('tier0_window', 'active-session')}",
        "",
        "Missao:",
        envelope["task"],
    ]
    if envelope.get("constraints"):
        lines.extend(["", "Restricoes:"])
        lines.extend(f"- {c}" for c in envelope["constraints"])
    lines.extend(
        [
            "",
            "Responda via `orca orchestration reply` incluindo exatamente um bloco ```json neste formato:",
            "```json",
            json.dumps(response_template, ensure_ascii=False, indent=2),
            "```",
        ]
    )
    return "\n".join(lines) + "\n"


def extract_json_block(text: str) -> dict[str, Any] | None:
    """Extrai objeto JSON de bloco cercado ```json ... ``` ou texto JSON puro."""
    stripped = text.strip()
    if not stripped:
        return None
    for match in reversed(list(_FENCED_JSON_RE.finditer(stripped))):
        try:
            obj = json.loads(match.group(1))
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict):
            return obj
    if stripped.startswith("{") and stripped.endswith("}"):
        try:
            obj = json.loads(stripped)
            return obj if isinstance(obj, dict) else None
        except json.JSONDecodeError:
            return None
    return None


def validate_handoff_response(
    payload: dict[str, Any] | str,
    *,
    expected_request_id: str | None = None,
) -> tuple[bool, list[str], dict[str, Any] | None]:
    """Valida um retorno contra os campos obrigatorios de `orca_handoff_contract.schema.json`."""
    data = extract_json_block(payload) if isinstance(payload, str) else payload
    if not isinstance(data, dict):
        return False, ["Nenhum objeto JSON valido encontrado na resposta"], None

    errors: list[str] = []
    allowed_keys = {
        "schema_version",
        "request_id",
        "tier",
        "bot",
        "verdict",
        "changed",
        "evidence",
        "not_verified",
        "residuals",
        "next_action",
    }
    extra = sorted(set(data) - allowed_keys)
    if extra:
        errors.append(f"Campos fora do contrato: {extra}")

    required = ("schema_version", "request_id", "tier", "bot", "verdict", "evidence", "not_verified")
    for field in required:
        if field not in data:
            errors.append(f"Campo obrigatorio ausente: {field}")

    if data.get("schema_version") != "1.0":
        errors.append(f"schema_version invalida: {data.get('schema_version')!r}")
    rid = data.get("request_id")
    if not isinstance(rid, str) or not _REQUEST_ID_RE.match(rid):
        errors.append(f"request_id invalido: {rid!r}")
    elif expected_request_id and rid != expected_request_id:
        errors.append(f"request_id divergente: esperado {expected_request_id}, recebido {rid}")
    if data.get("tier") not in VALID_TIERS:
        errors.append(f"tier invalido: {data.get('tier')!r}")
    if not isinstance(data.get("bot"), str) or not data["bot"].strip():
        errors.append("bot deve ser string nao vazia")
    if data.get("verdict") not in VALID_VERDICTS:
        errors.append(f"verdict invalido: {data.get('verdict')!r}")

    for list_field in ("changed", "evidence", "not_verified", "residuals"):
        if list_field in data:
            val = data[list_field]
            if not isinstance(val, list) or not all(isinstance(x, str) for x in val):
                errors.append(f"{list_field} deve ser lista de strings")
    if "next_action" in data and not isinstance(data["next_action"], str):
        errors.append("next_action deve ser string")

    return not errors, errors, data


def _extract_terminal_handle(create_payload: dict[str, Any]) -> str:
    result = create_payload.get("result", {})
    term = result.get("terminal", {})
    handle = term.get("handle") or result.get("handle")
    if not isinstance(handle, str) or not handle:
        raise RuntimeError(f"orca terminal create nao retornou handle valido: {create_payload}")
    return handle


def _poll_inbox(handle: str, wait_seconds: float) -> tuple[bool, str | None]:
    """Consulta o inbox do terminal efemero com backoff crescente ate receber resposta."""
    deadline = time.monotonic() + wait_seconds
    delays = (3.0, 5.0, 10.0)
    attempt = 0
    while time.monotonic() < deadline:
        pause = min(delays[min(attempt, len(delays) - 1)], max(0.2, deadline - time.monotonic()))
        time.sleep(pause)
        attempt += 1
        inbox = _run_orca(["orchestration", "inbox", "--terminal", handle, "--json"])
        messages = inbox.get("result", {}).get("messages", [])
        if messages:
            last = messages[-1]
            text = last.get("body") or last.get("text") or json.dumps(last, ensure_ascii=False)
            return True, str(text)
    return False, None


def dispatch_to_bot(
    recipient: str,
    tier: str,
    subject: str,
    task: str,
    *,
    worktree_path: Path | None = None,
    msg_type: str | None = None,
    wait_seconds: float = 0.0,
    tier0_window: str = "active-session",
    constraints: list[str] | None = None,
) -> dict[str, Any]:
    """Despacha tarefa estruturada usando terminal efemero proprio com cleanup garantido em `finally`."""
    t0 = time.monotonic()
    envelope = build_dispatch_envelope(
        recipient,
        tier,
        subject,
        task,
        tier0_window=tier0_window,
        constraints=constraints,
    )
    resolved_msg_type = msg_type or ("question" if wait_seconds > 0 or tier == "L1" else "handoff")
    wt = (worktree_path or REPO_ROOT).resolve().as_posix()
    title = f"TIER1-BRIDGE-{envelope['request_id'][-6:]}"

    created = _run_orca(["terminal", "create", "--worktree", f"path:{wt}", "--title", title, "--keep-open", "--json"])
    handle = _extract_terminal_handle(created)

    message_id: str | None = None
    reply_received = False
    reply_text: str | None = None
    parsed_response: dict[str, Any] | None = None
    validation_errors: list[str] = []
    terminal_closed = False
    close_error: str | None = None

    try:
        send_payload = _run_orca(
            [
                "orchestration",
                "send",
                "--from",
                handle,
                "--to",
                recipient,
                "--type",
                resolved_msg_type,
                "--subject",
                envelope["subject"],
                "--body-file",
                "-",
                "--json",
            ],
            stdin_text=render_dispatch_body(envelope),
        )
        message_id = send_payload.get("result", {}).get("messageId")
        if wait_seconds > 0:
            reply_received, reply_text = _poll_inbox(handle, wait_seconds)
            if reply_text is not None:
                _, validation_errors, parsed_response = validate_handoff_response(
                    reply_text,
                    expected_request_id=envelope["request_id"],
                )
    finally:
        try:
            _run_orca(["terminal", "close", "--terminal", handle, "--tab", "--json"])
            terminal_closed = True
        except Exception as exc:  # noqa: BLE001
            close_error = str(exc)

    return {
        "ok": bool(message_id) and terminal_closed and (not reply_received or not validation_errors),
        "request_id": envelope["request_id"],
        "tier": tier,
        "recipient": recipient,
        "message_type": resolved_msg_type,
        "message_id": message_id,
        "reply_received": reply_received,
        "reply_text": reply_text,
        "parsed_response": parsed_response,
        "validation_errors": validation_errors,
        "terminal_handle": handle,
        "terminal_closed": terminal_closed,
        "close_error": close_error,
        "elapsed_s": round(time.monotonic() - t0, 2),
    }


def collect_fleet_status() -> dict[str, Any]:
    """Consolida readiness do runtime, automacoes, itens abertos por bot e runs ativos."""
    status_res = _run_orca(["status", "--json"]).get("result", {})
    auto_res = _run_orca(["automations", "list", "--json"]).get("result", {}).get("automations", [])
    automations = [
        {
            "id": a.get("id"),
            "name": a.get("name"),
            "enabled": bool(a.get("enabled")),
            "rrule": a.get("rrule"),
        }
        for a in auto_res
    ]

    bot_items: dict[str, Any] = {}
    for bot_name in TEAM_BOTS:
        res = _run_orca(["bot", "item", "list", "--bot", bot_name, "--json"]).get("result", {})
        counts = res.get("counts", {})
        open_count = sum(v for k, v in counts.items() if k not in {"done", "completed", "cancelled", "closed"})
        bot_items[bot_name] = {"counts": counts, "open": open_count}

    runs_raw = _run_orca(["orchestration", "run-list", "--json"]).get("result", {}).get("runs", [])
    open_tasks: dict[str, list[dict[str, Any]]] = {}
    for run in runs_raw:
        rid = run.get("id")
        if not rid:
            continue
        tlist = _run_orca(["orchestration", "task-list", "--run", rid, "--json"]).get("result", {}).get("tasks", [])
        active = [
            {"id": t.get("id"), "status": t.get("status"), "title": t.get("title")}
            for t in tlist
            if t.get("status") not in {"completed", "failed", "done", "cancelled", "closed"}
        ]
        if active:
            open_tasks[rid] = active

    return {
        "ok": status_res.get("runtime", {}).get("state") == "ready",
        "runtime": {
            "state": status_res.get("runtime", {}).get("state"),
            "connectionState": status_res.get("runtime", {}).get("connectionState"),
            "appVersion": status_res.get("runtime", {}).get("appVersion"),
        },
        "automations": automations,
        "bot_items": bot_items,
        "runs_total": len(runs_raw),
        "runs_with_open_tasks": open_tasks,
    }


def _has_windows_nul(bot_dir: Path) -> bool:
    """Verifica via `os.scandir` se ha entrada real `nul` no diretorio (sem alias DOS)."""
    try:
        return any(entry.name.lower() == "nul" for entry in os.scandir(bot_dir))
    except OSError:
        return False


def audit_bot_memories(bots_root: Path | None = None, *, max_line_chars: int = 240) -> dict[str, Any]:
    """Audita integridade, duplicatas, caches e teto de linhas nos homes dos bots Orca."""
    root = bots_root or DEFAULT_BOTS_ROOT
    if not root.is_dir():
        return {"status": "warn", "error": f"Diretorio nao encontrado: {root}", "bots": {}, "totals": {}}

    bots_report: dict[str, Any] = {}
    total_warnings = 0
    for d in sorted(root.iterdir()):
        if not d.is_dir() or d.name.startswith("group"):
            continue
        warnings: list[str] = []
        bot_json_path = d / "bot.json"
        if bot_json_path.is_file():
            try:
                json.loads(bot_json_path.read_text(encoding="utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                warnings.append(f"bot.json invalido: {exc}")
        else:
            warnings.append("bot.json ausente")

        caches = [name for name in (".ruff_cache", ".playwright-mcp", ".umlando") if (d / name).exists()]
        if caches:
            warnings.append(f"caches residuais: {caches}")
        if _has_windows_nul(d):
            warnings.append("arquivo reservado nul presente")

        soul_path = d / "SOUL.md"
        mem_path = d / "MEMORY.md"
        soul_bytes = soul_path.stat().st_size if soul_path.is_file() else 0
        mem_bytes = 0
        bullets: list[str] = []
        tracked_from = 0
        oversized_untracked: list[int] = []
        exact_dups = 0

        if mem_path.is_file():
            mem_raw = mem_path.read_text(encoding="utf-8")
            mem_bytes = len(mem_raw.encode("utf-8"))
            seen: set[str] = set()
            for lineno, line in enumerate(mem_raw.splitlines(), start=1):
                stripped = line.strip()
                if not stripped.startswith("- "):
                    continue
                bullets.append(stripped)
                if stripped in seen:
                    exact_dups += 1
                seen.add(stripped)
                if _FROM_MARKER in stripped:
                    tracked_from += 1
                else:
                    date_m = _BULLET_DATE_RE.match(stripped)
                    if date_m and date_m.group(1) >= _MIN_ENFORCED_DATE and len(stripped) > max_line_chars:
                        oversized_untracked.append(lineno)
        else:
            warnings.append("MEMORY.md ausente")

        if exact_dups:
            warnings.append(f"{exact_dups} linha(s) exatamente duplicada(s) em MEMORY.md")
        if oversized_untracked:
            warnings.append(f"linhas novas > {max_line_chars} chars em MEMORY.md: {oversized_untracked}")

        total_warnings += len(warnings)
        mem_files = sorted(p.name for p in (d / "memory").iterdir()) if (d / "memory").is_dir() else []
        bots_report[d.name] = {
            "soul_bytes": soul_bytes,
            "memory_bytes": mem_bytes,
            "bullets": len(bullets),
            "tracked_from_lines": tracked_from,
            "exact_duplicates": exact_dups,
            "oversized_untracked_lines": oversized_untracked,
            "memory_archive_files": len(mem_files),
            "caches": caches,
            "warnings": warnings,
        }

    return {
        "status": "ok" if total_warnings == 0 else "warn",
        "bots_root": str(root),
        "max_line_chars": max_line_chars,
        "bots": bots_report,
        "totals": {
            "bots_audited": len(bots_report),
            "warnings": total_warnings,
            "total_memory_bytes": sum(v["memory_bytes"] for v in bots_report.values()),
            "total_soul_bytes": sum(v["soul_bytes"] for v in bots_report.values()),
        },
    }


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Ponte programatica Tier 1 <-> Equipe Orca")
    sub = parser.add_subparsers(dest="command", required=True)

    p_disp = sub.add_parser("dispatch", help="Envia despacho tipado via terminal efemero proprio")
    p_disp.add_argument("--to", required=True, help="Destinatario bot:<Nome>")
    p_disp.add_argument("--tier", required=True, choices=sorted(VALID_TIERS))
    p_disp.add_argument("--subject", required=True)
    p_disp.add_argument("--task", required=True)
    p_disp.add_argument("--worktree", type=Path, default=REPO_ROOT)
    p_disp.add_argument("--type", dest="msg_type", choices=["question", "handoff"])
    p_disp.add_argument("--wait", type=float, default=0.0, help="Segundos aguardando reply")
    p_disp.add_argument("--window", default="active-session")
    p_disp.add_argument("--constraint", action="append", default=[])
    p_disp.add_argument("--json", action="store_true")

    p_st = sub.add_parser("status", help="Snapshot JSON unico da frota Orca")
    p_st.add_argument("--json", action="store_true")

    p_ma = sub.add_parser("memory-audit", help="Audita integridade e teto dos MEMORY.md")
    p_ma.add_argument("--bots-root", type=Path, default=DEFAULT_BOTS_ROOT)
    p_ma.add_argument("--max-chars", type=int, default=240)
    p_ma.add_argument("--json", action="store_true")

    p_val = sub.add_parser("validate-response", help="Valida resposta JSON vinda via stdin")
    p_val.add_argument("--request-id")
    p_val.add_argument("--json", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Ponto de entrada CLI."""
    args = _build_parser().parse_args(argv)
    if args.command == "dispatch":
        result = dispatch_to_bot(
            args.to,
            args.tier,
            args.subject,
            args.task,
            worktree_path=args.worktree,
            msg_type=args.msg_type,
            wait_seconds=args.wait,
            tier0_window=args.window,
            constraints=args.constraint,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ok"] else 1
    if args.command == "status":
        result = collect_fleet_status()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ok"] else 1
    if args.command == "memory-audit":
        result = audit_bot_memories(args.bots_root, max_line_chars=args.max_chars)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["status"] == "ok" else 1

    raw_stdin = sys.stdin.read()
    ok, errors, parsed = validate_handoff_response(raw_stdin, expected_request_id=args.request_id)
    print(json.dumps({"ok": ok, "errors": errors, "data": parsed}, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
