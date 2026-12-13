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
DEFAULT_OPENCODE_CONFIG = Path.home() / ".config" / "opencode" / "opencode.json"
TEAM_BOTS = ("Virtus", "Ars", "Artifex", "Argus", "Sentinela", "Aeris", "Kunstwollen", "Fio")
VALID_TIERS = frozenset({"L1", "L2", "L3"})
VALID_VERDICTS = frozenset({"pass", "fail", "blocked", "info"})
VALID_CONDUCTORS = frozenset(
    {"antigravity", "claude-code", "codex", "devin", "copilot", "opencode", "hermes", "orca-bot"}
)
DEFAULT_LEASES_PATH = Path.home() / ".orca" / "worktree-leases.json"
DEFAULT_LEASE_TTL_SECONDS = 1800
_REQUEST_ID_RE = re.compile(r"^req_[a-f0-9]{12}$")
_RECIPIENT_RE = re.compile(r"^bot:[A-Za-z0-9_-]+$")
_FENCED_JSON_RE = re.compile(r"```json\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)
_FROM_MARKER = "· from:"
_BULLET_DATE_RE = re.compile(r"^-\s+(\d{4}-\d{2}-\d{2})\b")
_MIN_ENFORCED_DATE = "2026-12-13"
_GH_PR_REF_RE = re.compile(
    r"^(?:[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#\d+|https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/pull/\d+)$"
)
EXPECTED_RUNNING_PLUGINS_MAX = 7
MAX_OWN_MCPS_PER_BOT = 4

FLEET_MODEL_PROFILES: dict[str, dict[str, tuple[str, str]]] = {
    "optimized": {
        "Virtus": ("opencode/muse-ember-1.1-free", "max"),
        "Ars": ("opencode/deepseek-v4.1-flash-free", "max"),
        "Artifex": ("opencode/muse-ember-1.1-free", "max"),
        "Sentinela": ("opencode/nemotron-3.5-super-vl-free", "xhigh"),
        "Argus": ("opencode/hy4-flash-free", "high"),
        "Aeris": ("opencode/deepseek-v4.1-flash-free", "max"),
        "Kunstwollen": ("opencode/muse-ember-1.1-free", "max"),
        "Fio": ("opencode/deepseek-v4.1-flash-free", "max"),
    },
    "fallback-no-promo": {
        "Virtus": ("opencode/deepseek-v4.1-flash-free", "max"),
        "Ars": ("opencode/deepseek-v4.1-flash-free", "max"),
        "Artifex": ("opencode/deepseek-v4.1-flash-free", "max"),
        "Sentinela": ("opencode/nemotron-3.5-super-vl-free", "xhigh"),
        "Argus": ("opencode/hy4-flash-free", "high"),
        "Aeris": ("opencode/deepseek-v4.1-flash-free", "max"),
        "Kunstwollen": ("opencode/nemotron-3.5-super-vl-free", "xhigh"),
        "Fio": ("opencode/deepseek-v4.1-flash-free", "max"),
    },
}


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
    raw = proc.stdout.lstrip("\ufeff").strip()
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
    origin_conductor: str = "antigravity",
    hop_count: int = 0,
    max_hops: int | None = None,
    via_mailbox: str | None = None,
    worktree_path: str | None = None,
    write_owner: str | None = None,
) -> dict[str, Any]:
    """Constroi envelope tipado de despacho conforme `orca_handoff_contract.schema.json`."""
    if tier not in VALID_TIERS:
        raise ValueError(f"Tier invalido {tier!r}; esperado um de {sorted(VALID_TIERS)}")
    if not _RECIPIENT_RE.match(recipient):
        raise ValueError(f"Destinatario invalido {recipient!r}; esperado formato bot:<Nome>")
    if origin_conductor not in VALID_CONDUCTORS:
        raise ValueError(f"origin_conductor invalido {origin_conductor!r}; validos: {sorted(VALID_CONDUCTORS)}")
    resolved_max_hops = max_hops if max_hops is not None else (5 if tier == "L3" else 3)
    if not (1 <= resolved_max_hops <= 6):
        raise ValueError(f"max_hops fora da faixa [1, 6]: {resolved_max_hops}")
    if hop_count < 0 or hop_count >= resolved_max_hops:
        raise ValueError(f"Trava anti-loop: hop_count={hop_count} atingiu ou excedeu max_hops={resolved_max_hops}")
    if via_mailbox is not None and not _RECIPIENT_RE.match(via_mailbox):
        raise ValueError(f"via_mailbox invalido {via_mailbox!r}; esperado formato bot:<Nome>")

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
    envelope: dict[str, Any] = {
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
        "origin_conductor": origin_conductor,
        "hop_count": hop_count,
        "max_hops": resolved_max_hops,
    }
    if via_mailbox is not None:
        envelope["via_mailbox"] = via_mailbox
    if worktree_path is not None:
        envelope["worktree_path"] = worktree_path
    if write_owner is not None:
        envelope["write_owner"] = write_owner
    return envelope


def render_dispatch_body(envelope: dict[str, Any], *, reply_mode: str = "orchestration") -> str:
    """Renderiza o corpo enviado via `--body-file -` ou chat pedindo bloco JSON estruturado."""
    response_template: dict[str, Any] = {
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
        "conductor": "orca-bot",
        "hop_count": int(envelope.get("hop_count", 0)) + 1,
    }
    header_parts = [
        f"TIER1 DISPATCH [{envelope['tier']}] request_id={envelope['request_id']} read_only={envelope['read_only']}",
        (
            f"Condutor={envelope.get('origin_conductor', 'antigravity')} "
            f"hop={envelope.get('hop_count', 0)}/{envelope.get('max_hops', 3)} "
            f"Janela Tier 0={envelope.get('tier0_window', 'active-session')}"
        ),
    ]
    if envelope.get("via_mailbox"):
        header_parts.append(f"Mailbox={envelope['via_mailbox']} -> Alvo={envelope['recipient']}")
    if envelope.get("worktree_path"):
        header_parts.append(
            f"Worktree={envelope['worktree_path']} write_owner={envelope.get('write_owner') or 'read-only'}"
        )
    lines = [
        *header_parts,
        "",
        "Missao:",
        envelope["task"],
    ]
    if envelope.get("constraints"):
        lines.extend(["", "Restricoes:"])
        lines.extend(f"- {c}" for c in envelope["constraints"])
    reply_instruction = (
        "Responda DIRETAMENTE neste chat (NAO use `orca orchestration reply`) incluindo exatamente um bloco ```json neste formato:"
        if reply_mode == "chat"
        else "Responda via `orca orchestration reply` incluindo exatamente um bloco ```json neste formato:"
    )
    lines.extend(
        [
            "",
            reply_instruction,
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
        "conductor",
        "hop_count",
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
    if "conductor" in data and data["conductor"] not in VALID_CONDUCTORS:
        errors.append(f"conductor invalido: {data['conductor']!r}")
    if "hop_count" in data:
        hc = data["hop_count"]
        if isinstance(hc, bool) or not isinstance(hc, int) or not (0 <= hc <= 6):
            errors.append(f"hop_count invalido: {hc!r}")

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


def _normalize_worktree_key(worktree_path: Path | str) -> str:
    return Path(worktree_path).resolve().as_posix().lower()


def _load_active_leases(leases_path: Path, *, now: float | None = None) -> dict[str, dict[str, Any]]:
    current = time.time() if now is None else now
    if not leases_path.is_file():
        return {}
    try:
        raw = json.loads(leases_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    if not isinstance(raw, dict):
        return {}
    return {k: v for k, v in raw.items() if isinstance(v, dict) and float(v.get("expires_at", 0.0)) > current}


def check_worktree_write_lock(
    worktree_path: Path | str,
    owner: str,
    *,
    read_only: bool = False,
    leases_path: Path = DEFAULT_LEASES_PATH,
    now: float | None = None,
) -> dict[str, Any]:
    """Trava de 1 escritor por worktree (Lei Zero-Interferencia); leitores nunca bloqueiam."""
    wt_key = _normalize_worktree_key(worktree_path)
    if read_only:
        return {"allowed": True, "read_only": True, "worktree_key": wt_key, "holder": None}
    active = _load_active_leases(leases_path, now=now)
    holder = active.get(wt_key)
    if holder and holder.get("owner") != owner:
        return {
            "allowed": False,
            "read_only": False,
            "worktree_key": wt_key,
            "holder": holder,
            "reason": (
                f"Worktree '{wt_key}' bloqueado para escrita por '{holder.get('owner')}' "
                "(request_id="
                f"{holder.get('request_id')}); crie um worktree filho via `orca worktree create` + "
                "`orca_worktree_bootstrap.py`."
            ),
        }
    return {"allowed": True, "read_only": False, "worktree_key": wt_key, "holder": holder}


def acquire_worktree_lease(
    worktree_path: Path | str,
    owner: str,
    *,
    ttl_seconds: int = DEFAULT_LEASE_TTL_SECONDS,
    request_id: str | None = None,
    leases_path: Path = DEFAULT_LEASES_PATH,
    now: float | None = None,
) -> dict[str, Any]:
    """Adquire lease exclusivo de escrita em um worktree apos checar colisao."""
    current = time.time() if now is None else now
    lock = check_worktree_write_lock(worktree_path, owner, read_only=False, leases_path=leases_path, now=current)
    if not lock["allowed"]:
        raise RuntimeError(lock["reason"])
    active = _load_active_leases(leases_path, now=current)
    wt_key = lock["worktree_key"]
    entry = {
        "owner": owner,
        "request_id": request_id or "",
        "acquired_at": round(current, 3),
        "expires_at": round(current + max(1, ttl_seconds), 3),
    }
    active[wt_key] = entry
    leases_path.parent.mkdir(parents=True, exist_ok=True)
    leases_path.write_text(json.dumps(active, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"ok": True, "worktree_key": wt_key, "lease": entry}


def release_worktree_lease(
    worktree_path: Path | str,
    *,
    owner: str | None = None,
    force: bool = False,
    leases_path: Path = DEFAULT_LEASES_PATH,
    now: float | None = None,
) -> dict[str, Any]:
    """Libera o lease de escrita de um worktree (somente pelo dono, salvo `--force`)."""
    wt_key = _normalize_worktree_key(worktree_path)
    active = _load_active_leases(leases_path, now=now)
    holder = active.get(wt_key)
    if not holder:
        return {"ok": True, "released": False, "worktree_key": wt_key}
    if not force and owner and holder.get("owner") != owner:
        raise RuntimeError(f"Lease pertence a '{holder.get('owner')}', nao a '{owner}'.")
    del active[wt_key]
    leases_path.parent.mkdir(parents=True, exist_ok=True)
    leases_path.write_text(json.dumps(active, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"ok": True, "released": True, "worktree_key": wt_key}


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
    origin_conductor: str = "antigravity",
    hop_count: int = 0,
    max_hops: int | None = None,
    via_mailbox: str | None = None,
    write_owner: str | None = None,
    leases_path: Path = DEFAULT_LEASES_PATH,
) -> dict[str, Any]:
    """Despacha tarefa estruturada usando terminal efemero proprio com cleanup garantido em `finally`."""
    t0 = time.monotonic()
    wt_resolved = (worktree_path or REPO_ROOT).resolve()
    wt = wt_resolved.as_posix()
    resolved_owner = write_owner or f"{origin_conductor}:{recipient}"
    envelope = build_dispatch_envelope(
        recipient,
        tier,
        subject,
        task,
        tier0_window=tier0_window,
        constraints=constraints,
        origin_conductor=origin_conductor,
        hop_count=hop_count,
        max_hops=max_hops,
        via_mailbox=via_mailbox,
        worktree_path=wt,
        write_owner=None if tier == "L1" else resolved_owner,
    )
    if not envelope["read_only"]:
        lock = check_worktree_write_lock(wt_resolved, resolved_owner, read_only=False, leases_path=leases_path)
        if not lock["allowed"]:
            raise RuntimeError(lock["reason"])
    resolved_msg_type = msg_type or ("question" if wait_seconds > 0 or tier == "L1" else "handoff")
    title = f"TIER1-BRIDGE-{envelope['request_id'][-6:]}"
    send_recipient = via_mailbox or recipient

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
                send_recipient,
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


def _audit_opencode_config(cfg_path: Path) -> tuple[dict[str, Any], list[str]]:
    """Audita regras globais de subagentes, compaction, tool_output e vazamento TINSEL.md."""
    warnings: list[str] = []
    if not cfg_path.is_file():
        return {"exists": False, "path": str(cfg_path)}, [f"opencode.json ausente: {cfg_path}"]

    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    instructions = data.get("instructions") or []
    leaked_tinsel = [str(item) for item in instructions if "tinsel.md" in str(item).lower()]
    if leaked_tinsel:
        warnings.append(f"TINSEL.md global vazado em instructions: {leaked_tinsel}")

    exp = data.get("experimental") or {}
    subagent_depth = exp.get("subagent_depth")
    if not isinstance(subagent_depth, int) or subagent_depth > 1:
        warnings.append(f"subagent_depth fora do teto <=1: {subagent_depth!r}")

    tool_output = data.get("tool_output") or {}
    max_bytes = tool_output.get("max_bytes")
    if not isinstance(max_bytes, int) or max_bytes > 32768:
        warnings.append(f"tool_output.max_bytes acima de 32768: {max_bytes!r}")

    agents_raw = data.get("agents") or {}
    agents_ci = {str(k).lower(): v for k, v in agents_raw.items() if isinstance(v, dict)}
    for required_agent in ("explore", "general"):
        cfg = agents_ci.get(required_agent)
        if not cfg or not cfg.get("model") or not cfg.get("steps"):
            warnings.append(f"subagente OpenCode '{required_agent}' sem model/steps configurados")
    explore_steps = (agents_ci.get("explore") or {}).get("steps")
    if isinstance(explore_steps, int) and explore_steps > 24:
        warnings.append(f"subagente 'explore' com steps excessivos: {explore_steps}")

    summary = {
        "exists": True,
        "path": str(cfg_path),
        "global_instructions_count": len(instructions),
        "leaked_tinsel": leaked_tinsel,
        "subagent_depth": subagent_depth,
        "location_idle_timeout": exp.get("location_idle_timeout"),
        "tool_output_max_lines": tool_output.get("max_lines"),
        "tool_output_max_bytes": max_bytes,
        "compaction_keep_tokens": ((data.get("compaction") or {}).get("keep") or {}).get("tokens"),
        "configured_agents": sorted(agents_ci.keys()),
    }
    return summary, warnings


def _audit_live_orca_surface() -> tuple[dict[str, Any], list[str]]:
    """Audita plugins ativos, MCPs por bot, hooks, repos e snapshot de memoria no runtime Orca."""
    warnings: list[str] = []
    status_res = _run_orca(["status", "--json"]).get("result", {})
    app_version = (status_res.get("runtime") or {}).get("appVersion")

    plugins_payload = _run_orca(["plugin", "list", "--json"]).get("result", {})
    plugins = plugins_payload.get("plugins", [])
    running_plugins = sorted(str(p.get("pluginKey")) for p in plugins if p.get("status") == "running")
    if len(running_plugins) > EXPECTED_RUNNING_PLUGINS_MAX:
        warnings.append(f"plugins running ({len(running_plugins)}) acima do teto {EXPECTED_RUNNING_PLUGINS_MAX}")

    bot_mcps: dict[str, list[str]] = {}
    for bot in TEAM_BOTS:
        tools_res = _run_orca(["bot", "tools", "--bot", bot, "--json"]).get("result", {})
        own_names = [str(item.get("name")) for item in tools_res.get("own", [])]
        bot_mcps[bot] = own_names
        if "context7" in own_names:
            warnings.append(f"context7 duplicado nos MCPs proprios de {bot}")
        if len(own_names) > MAX_OWN_MCPS_PER_BOT:
            warnings.append(f"{bot} com {len(own_names)} MCPs proprios (teto {MAX_OWN_MCPS_PER_BOT})")

    hooks_res = _run_orca(["agent", "hooks", "status", "--json"]).get("result", {})
    hook_notes = [
        f"{item.get('agent')}: {item.get('detail')}" for item in hooks_res.get("statuses", []) if item.get("detail")
    ]

    repos_raw = _run_orca(["repo", "list", "--json"]).get("result", {}).get("repos", [])
    repos_info: list[dict[str, Any]] = []
    repo_notes: list[str] = []
    for repo in repos_raw:
        display = str(repo.get("displayName") or "")
        repo_path_str = str(repo.get("path") or "")
        setup_cmd = ((repo.get("hookSettings") or {}).get("scripts") or {}).get("setup") or ""
        base_ref = repo.get("worktreeBaseRef")
        gh_key = (repo.get("gitRemoteIdentity") or {}).get("canonicalKey")
        repos_info.append(
            {
                "displayName": display,
                "path": repo_path_str,
                "worktreeBaseRef": base_ref,
                "setup_script": setup_cmd,
                "github_remote": gh_key,
            }
        )
        if setup_cmd and repo_path_str and (Path(repo_path_str) / "orca.yaml").is_file():
            repo_notes.append(
                f"repo '{display}' possui hookSettings.scripts.setup='{setup_cmd}' coexistindo com orca.yaml"
            )

    mem_res = _run_orca(["diagnostics", "memory", "--json"]).get("result", {})
    host_mem = mem_res.get("host") or {}
    live_summary = {
        "app_version": app_version,
        "running_plugins": running_plugins,
        "running_plugins_count": len(running_plugins),
        "bot_own_mcps": bot_mcps,
        "hook_notes": hook_notes,
        "repos": repos_info,
        "repo_notes": repo_notes,
        "memory_mb": round((mem_res.get("totalMemory") or 0) / 1048576, 2),
        "private_memory_mb": round((mem_res.get("totalPrivateMemory") or 0) / 1048576, 2),
        "cpu_pct": round(float(mem_res.get("totalCpu") or 0.0), 2),
        "host_memory_pct": round(float(host_mem.get("memoryUsagePercent") or 0.0), 2),
    }
    return live_summary, warnings


def audit_harness(
    opencode_config_path: Path = DEFAULT_OPENCODE_CONFIG,
    bots_root: Path = DEFAULT_BOTS_ROOT,
    *,
    include_live: bool = True,
) -> dict[str, Any]:
    """Audita integridade enxuta do harness OpenCode + Orca (configs, residuos e runtime)."""
    opencode_summary, warnings = _audit_opencode_config(Path(opencode_config_path))

    residual_hermes: list[str] = []
    root = Path(bots_root)
    if root.is_dir():
        for d in sorted(root.iterdir()):
            if d.is_dir() and not d.name.startswith("group-") and (d / ".hermes.md").exists():
                residual_hermes.append(d.name)
    if residual_hermes:
        warnings.append(f".hermes.md residual encontrado em: {residual_hermes}")

    live_summary: dict[str, Any] | None = None
    if include_live:
        live_summary, live_warnings = _audit_live_orca_surface()
        warnings.extend(live_warnings)

    return {
        "status": "ok" if not warnings else "warn",
        "warnings": warnings,
        "opencode": opencode_summary,
        "residual_hermes_md": residual_hermes,
        "live": live_summary,
    }


def apply_fleet_models(profile: str, *, dry_run: bool = False) -> dict[str, Any]:
    """Aplica via `orca bot set` o perfil de modelos free para os 8 bots da Equipe Orca."""
    if profile not in FLEET_MODEL_PROFILES:
        raise ValueError(f"Perfil desconhecido: {profile!r}. Validos: {sorted(FLEET_MODEL_PROFILES)}")

    mapping = FLEET_MODEL_PROFILES[profile]
    changes: list[dict[str, Any]] = []
    for bot, (model, effort) in mapping.items():
        if dry_run:
            changes.append({"bot": bot, "model": model, "effort": effort, "applied": False})
            continue
        try:
            _run_orca(["bot", "set", "--bot", bot, "--model", model, "--effort", effort, "--json"])
            applied_effort: str | None = effort
        except RuntimeError:
            _run_orca(["bot", "set", "--bot", bot, "--model", model, "--json"])
            applied_effort = None
        changes.append({"bot": bot, "model": model, "effort": applied_effort, "applied": True})

    return {
        "ok": True,
        "profile": profile,
        "dry_run": dry_run,
        "changes": changes,
    }


def dispatch_via_fio_mailbox(
    target: str,
    tier: str,
    subject: str,
    task: str,
    *,
    origin_conductor: str = "antigravity",
    hop_count: int = 0,
    max_hops: int | None = None,
    worktree_path: Path | None = None,
    write_owner: str | None = None,
    wait_seconds: float = 0.0,
    tier0_window: str = "active-session",
    constraints: list[str] | None = None,
    dry_run: bool = False,
    leases_path: Path = DEFAULT_LEASES_PATH,
) -> dict[str, Any]:
    """Roteia despacho cross-CLI via `bot:Fio` impondo anti-loop, trava de escrita e contrato unico."""
    wt_resolved = (worktree_path or REPO_ROOT).resolve()
    resolved_owner = write_owner or f"{origin_conductor}:{target}"
    envelope = build_dispatch_envelope(
        target,
        tier,
        subject,
        task,
        sender=f"conductor:{origin_conductor}",
        tier0_window=tier0_window,
        constraints=constraints,
        origin_conductor=origin_conductor,
        hop_count=hop_count,
        max_hops=max_hops,
        via_mailbox="bot:Fio",
        worktree_path=wt_resolved.as_posix(),
        write_owner=None if tier == "L1" else resolved_owner,
    )
    lock = check_worktree_write_lock(
        wt_resolved, resolved_owner, read_only=envelope["read_only"], leases_path=leases_path
    )
    if not lock["allowed"]:
        raise RuntimeError(lock["reason"])
    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "via_mailbox": "bot:Fio",
            "envelope": envelope,
            "lease_check": lock,
            "body": render_dispatch_body(envelope),
        }
    return dispatch_to_bot(
        target,
        tier,
        subject,
        task,
        worktree_path=wt_resolved,
        wait_seconds=wait_seconds,
        tier0_window=tier0_window,
        constraints=constraints,
        origin_conductor=origin_conductor,
        hop_count=hop_count,
        max_hops=max_hops,
        via_mailbox="bot:Fio",
        write_owner=resolved_owner,
        leases_path=leases_path,
    )


def resolve_bot_session_id(bot_name: str) -> str:
    """Resolve `orca_session_id:<id>` ativo de chat para o bot informado via `orca agent list --json`."""
    clean_name = bot_name.removeprefix("bot:").strip()
    payload = _run_orca(["agent", "list", "--json"]).get("result", {})
    for entry in payload.get("agents", []):
        if entry.get("kind") == "chat" and str(entry.get("workspace") or "").lower() == clean_name.lower():
            sid = str(entry.get("orcaSessionId") or "")
            if sid:
                return sid if sid.startswith("orca_session_id:") else f"orca_session_id:{sid}"
    raise RuntimeError(f"Sessao de chat ativa nao encontrada para '{clean_name}' em `orca agent list --json`")


def _extract_agent_read_text(
    read_payload: dict[str, Any],
    *,
    expected_request_id: str | None = None,
) -> str | None:
    result = read_payload.get("result", {})
    entries = result.get("messages") or result.get("entries") or result.get("turns") or []
    candidates: list[str] = []
    for entry in reversed(entries):
        if isinstance(entry, str) and entry.strip():
            candidates.append(entry)
            continue
        if isinstance(entry, dict):
            kind = entry.get("kind")
            if kind is not None and kind != "message":
                continue
            role = str(entry.get("role") or entry.get("sender") or "").lower()
            if role in {"user", "human"}:
                continue
            text = entry.get("text") or entry.get("body") or entry.get("content")
            if isinstance(text, str) and text.strip():
                candidates.append(text)
    if expected_request_id:
        for text in candidates:
            parsed = extract_json_block(text)
            if (parsed and parsed.get("request_id") == expected_request_id) or (expected_request_id in text):
                return text
        return None
    for text in candidates:
        if extract_json_block(text) is not None:
            return text
    return candidates[0] if candidates else None


def _wait_and_read_chat(
    session_id: str,
    send_request_id: str,
    expected_request_id: str,
    wait_seconds: int,
    *,
    read_limit: int = 8,
) -> tuple[dict[str, Any], str | None, dict[str, Any] | None, list[str]]:
    """Aguarda turno de chat (tolerando `unproven` com polling limitado ate `expected_request_id`)."""
    deadline = time.monotonic() + max(1, int(wait_seconds))
    wait_result: dict[str, Any]
    try:
        wait_res = _run_orca(
            ["agent", "wait", str(send_request_id), "--timeout", str(int(wait_seconds)), "--json"],
            timeout=int(wait_seconds) + 30,
        )
        wait_result = wait_res.get("result", wait_res)
    except RuntimeError as exc:
        wait_result = {"status": "wait_fallback", "detail": str(exc)}

    reply_text: str | None = None
    delays = (5.0, 10.0, 15.0)
    attempt = 0
    while True:
        read_res = _run_orca(["agent", "read", session_id, "--limit", str(read_limit), "--json"])
        reply_text = _extract_agent_read_text(read_res, expected_request_id=expected_request_id)
        if reply_text is not None:
            break
        state = str((read_res.get("result") or {}).get("state") or "").lower()
        remaining = deadline - time.monotonic()
        if remaining <= 0 or (wait_result.get("status") == "done" and state and state != "working"):
            reply_text = _extract_agent_read_text(read_res)
            break
        pause = min(delays[min(attempt, len(delays) - 1)], max(0.5, remaining))
        time.sleep(pause)
        attempt += 1

    validation_errors: list[str] = []
    parsed_response: dict[str, Any] | None = None
    if reply_text is not None:
        _, validation_errors, parsed_response = validate_handoff_response(
            reply_text, expected_request_id=expected_request_id
        )
    return wait_result, reply_text, parsed_response, validation_errors


def chat_send_to_bot(
    recipient: str,
    tier: str,
    subject: str,
    task: str,
    *,
    origin_conductor: str = "antigravity",
    hop_count: int = 0,
    max_hops: int | None = None,
    worktree_path: Path | None = None,
    write_owner: str | None = None,
    wait_seconds: int = 0,
    steer_now: bool = False,
    retry_request_id: str | None = None,
    tier0_window: str = "active-session",
    constraints: list[str] | None = None,
    session_id: str | None = None,
    dry_run: bool = False,
    leases_path: Path = DEFAULT_LEASES_PATH,
) -> dict[str, Any]:
    """Envia despacho estruturado diretamente para o chat do bot (zero-PTY, `orca agent send/wait/read`)."""
    wt_resolved = (worktree_path or REPO_ROOT).resolve()
    resolved_owner = write_owner or f"{origin_conductor}:{recipient}"
    envelope = build_dispatch_envelope(
        recipient,
        tier,
        subject,
        task,
        sender=f"conductor:{origin_conductor}",
        tier0_window=tier0_window,
        constraints=constraints,
        origin_conductor=origin_conductor,
        hop_count=hop_count,
        max_hops=max_hops,
        worktree_path=wt_resolved.as_posix(),
        write_owner=None if tier == "L1" else resolved_owner,
    )
    lock = check_worktree_write_lock(
        wt_resolved, resolved_owner, read_only=envelope["read_only"], leases_path=leases_path
    )
    if not lock["allowed"]:
        raise RuntimeError(lock["reason"])

    resolved_sid = session_id or resolve_bot_session_id(recipient)
    body = render_dispatch_body(envelope, reply_mode="chat")
    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "transport": "agent-chat",
            "session_id": resolved_sid,
            "envelope": envelope,
            "lease_check": lock,
            "body": body,
        }

    send_args = ["agent", "send", resolved_sid, body]
    if steer_now:
        send_args.append("--now")
    if retry_request_id:
        send_args.extend(["--retry-request", retry_request_id])
    send_args.append("--json")
    send_res = _run_orca(send_args)
    send_result = send_res.get("result", {})
    send_request_id = send_result.get("requestId") or send_res.get("id")

    wait_result: dict[str, Any] | None = None
    reply_text: str | None = None
    parsed_response: dict[str, Any] | None = None
    validation_errors: list[str] = []
    if wait_seconds > 0 and send_request_id:
        wait_result, reply_text, parsed_response, validation_errors = _wait_and_read_chat(
            resolved_sid,
            str(send_request_id),
            envelope["request_id"],
            int(wait_seconds),
            read_limit=5,
        )

    return {
        "ok": bool(send_request_id) and (reply_text is None or not validation_errors),
        "transport": "agent-chat",
        "request_id": envelope["request_id"],
        "send_request_id": send_request_id,
        "session_id": resolved_sid,
        "wait_result": wait_result,
        "reply_text": reply_text,
        "parsed_response": parsed_response,
        "validation_errors": validation_errors,
    }


def chat_fanout(
    dispatches: list[dict[str, Any]],
    *,
    max_parallel: int = 2,
    wait_seconds: int = 240,
    leases_path: Path = DEFAULT_LEASES_PATH,
) -> list[dict[str, Any]]:
    """Executa fan-out paralelo via chat em lotes de no maximo 2 bots (§6.3), medindo `elapsed_s`."""
    if max_parallel < 1 or max_parallel > 2:
        raise ValueError(f"max_parallel={max_parallel} viola o teto §6.3 [1, 2]")
    results: list[dict[str, Any]] = []
    for offset in range(0, len(dispatches), max_parallel):
        batch = dispatches[offset : offset + max_parallel]
        in_flight: list[tuple[dict[str, Any], float, dict[str, Any]]] = []
        for item in batch:
            t_start = time.monotonic()
            sent = chat_send_to_bot(
                item["recipient"],
                item["tier"],
                item["subject"],
                item["task"],
                origin_conductor=item.get("origin_conductor", "antigravity"),
                hop_count=int(item.get("hop_count", 0)),
                max_hops=item.get("max_hops"),
                worktree_path=item.get("worktree_path"),
                write_owner=item.get("write_owner"),
                wait_seconds=0,
                steer_now=bool(item.get("steer_now", False)),
                tier0_window=item.get("tier0_window", "active-session"),
                constraints=item.get("constraints"),
                session_id=item.get("session_id"),
                leases_path=leases_path,
            )
            in_flight.append((item, t_start, sent))

        deadline = time.monotonic() + wait_seconds
        for item, t_start, sent in in_flight:
            sid = sent["session_id"]
            send_req_id = sent.get("send_request_id")
            req_id = sent["request_id"]
            wait_result: dict[str, Any] | None = None
            reply_text: str | None = None
            parsed_response: dict[str, Any] | None = None
            validation_errors: list[str] = []
            if wait_seconds > 0 and send_req_id:
                rem = max(1, int(deadline - time.monotonic()))
                wait_result, reply_text, parsed_response, validation_errors = _wait_and_read_chat(
                    sid,
                    str(send_req_id),
                    req_id,
                    rem,
                    read_limit=6,
                )
            results.append(
                {
                    "ok": bool(send_req_id) and (reply_text is not None) and not validation_errors,
                    "recipient": item["recipient"],
                    "tier": item["tier"],
                    "request_id": req_id,
                    "send_request_id": send_req_id,
                    "session_id": sid,
                    "wait_result": wait_result,
                    "reply_text": reply_text,
                    "parsed_response": parsed_response,
                    "validation_errors": validation_errors,
                    "elapsed_s": round(time.monotonic() - t_start, 2),
                }
            )
    return results


def watch_github_pr(
    pr_ref: str,
    *,
    bot: str = "Fio",
    duration: str = "2h",
    prompt: str | None = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Cria automacao efemera `orca automations watch-pr` em modo read-only com contrato JSON."""
    clean_ref = pr_ref.strip()
    if not _GH_PR_REF_RE.match(clean_ref):
        raise ValueError(
            f"pr_ref invalido {pr_ref!r}; esperado 'owner/repo#N' ou 'https://github.com/owner/repo/pull/N'"
        )
    resolved_prompt = (
        prompt.strip()
        if prompt and prompt.strip()
        else (
            f"Monitorar {clean_ref} em modo read-only via gh (checks, conflitos e reviews). "
            "Diagnosticar falhas com evidencias no contrato schemas/orca_handoff_contract.schema.json; "
            "nunca executar merge ou escrita em PR/codigo sem ordem expressa do Tier 0."
        )
    )
    cmd_args = [
        "automations",
        "watch-pr",
        clean_ref,
        "--bot",
        bot,
        "--for",
        duration,
        "--prompt",
        resolved_prompt,
        "--json",
    ]
    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "pr_ref": clean_ref,
            "bot": bot,
            "duration": duration,
            "prompt": resolved_prompt,
            "command": ["orca", *cmd_args],
        }
    res = _run_orca(cmd_args)
    return {
        "ok": True,
        "dry_run": False,
        "pr_ref": clean_ref,
        "bot": bot,
        "duration": duration,
        "result": res.get("result", res),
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

    p_mb = sub.add_parser("mailbox", help="Roteia despacho cross-CLI pelo mailbox bot:Fio")
    p_mb.add_argument("--to", required=True, help="Alvo final bot:<Nome>")
    p_mb.add_argument("--tier", required=True, choices=sorted(VALID_TIERS))
    p_mb.add_argument("--subject", required=True)
    p_mb.add_argument("--task", required=True)
    p_mb.add_argument("--origin", default="antigravity", choices=sorted(VALID_CONDUCTORS))
    p_mb.add_argument("--hop", type=int, default=0)
    p_mb.add_argument("--max-hops", type=int)
    p_mb.add_argument("--worktree", type=Path, default=REPO_ROOT)
    p_mb.add_argument("--write-owner")
    p_mb.add_argument("--wait", type=float, default=0.0)
    p_mb.add_argument("--window", default="active-session")
    p_mb.add_argument("--constraint", action="append", default=[])
    p_mb.add_argument("--dry-run", action="store_true")
    p_mb.add_argument("--json", action="store_true")

    p_lc = sub.add_parser("lease-check", help="Verifica trava de 1 escritor por worktree")
    p_lc.add_argument("--worktree", type=Path, default=REPO_ROOT)
    p_lc.add_argument("--owner", required=True)
    p_lc.add_argument("--read-only", action="store_true")
    p_lc.add_argument("--json", action="store_true")

    p_lr = sub.add_parser("lease-release", help="Libera lease de escrita de um worktree")
    p_lr.add_argument("--worktree", type=Path, default=REPO_ROOT)
    p_lr.add_argument("--owner")
    p_lr.add_argument("--force", action="store_true")
    p_lr.add_argument("--json", action="store_true")

    p_st = sub.add_parser("status", help="Snapshot JSON unico da frota Orca")
    p_st.add_argument("--json", action="store_true")

    p_ma = sub.add_parser("memory-audit", help="Audita integridade e teto dos MEMORY.md")
    p_ma.add_argument("--bots-root", type=Path, default=DEFAULT_BOTS_ROOT)
    p_ma.add_argument("--max-chars", type=int, default=240)
    p_ma.add_argument("--json", action="store_true")

    p_ha = sub.add_parser("harness-audit", help="Audita higiene do harness OpenCode e Orca")
    p_ha.add_argument("--opencode-config", type=Path, default=DEFAULT_OPENCODE_CONFIG)
    p_ha.add_argument("--bots-root", type=Path, default=DEFAULT_BOTS_ROOT)
    p_ha.add_argument("--offline", action="store_true", help="Pula consultas vivas no runtime Orca")
    p_ha.add_argument("--json", action="store_true")

    p_fm = sub.add_parser("apply-fleet-models", help="Aplica perfil de modelos free nos 8 bots")
    p_fm.add_argument("--profile", required=True, choices=sorted(FLEET_MODEL_PROFILES))
    p_fm.add_argument("--dry-run", action="store_true")
    p_fm.add_argument("--json", action="store_true")

    p_cs = sub.add_parser("chat-send", help="Envia despacho zero-PTY direto ao chat via orca agent send")
    p_cs.add_argument("--to", required=True, help="Destinatario bot:<Nome>")
    p_cs.add_argument("--tier", required=True, choices=sorted(VALID_TIERS))
    p_cs.add_argument("--subject", required=True)
    p_cs.add_argument("--task", required=True)
    p_cs.add_argument("--origin", default="antigravity", choices=sorted(VALID_CONDUCTORS))
    p_cs.add_argument("--hop", type=int, default=0)
    p_cs.add_argument("--max-hops", type=int)
    p_cs.add_argument("--worktree", type=Path, default=REPO_ROOT)
    p_cs.add_argument("--write-owner")
    p_cs.add_argument("--wait", type=int, default=0)
    p_cs.add_argument("--now", action="store_true")
    p_cs.add_argument("--retry-request")
    p_cs.add_argument("--session-id")
    p_cs.add_argument("--window", default="active-session")
    p_cs.add_argument("--constraint", action="append", default=[])
    p_cs.add_argument("--dry-run", action="store_true")
    p_cs.add_argument("--json", action="store_true")

    p_wp = sub.add_parser("watch-pr", help="Monitora PR GitHub via orca automations watch-pr")
    p_wp.add_argument("--pr", required=True, help="owner/repo#N ou URL do PR")
    p_wp.add_argument("--bot", default="Fio")
    p_wp.add_argument("--for", dest="duration", default="2h")
    p_wp.add_argument("--prompt")
    p_wp.add_argument("--dry-run", action="store_true")
    p_wp.add_argument("--json", action="store_true")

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
    if args.command == "mailbox":
        result = dispatch_via_fio_mailbox(
            args.to,
            args.tier,
            args.subject,
            args.task,
            origin_conductor=args.origin,
            hop_count=args.hop,
            max_hops=args.max_hops,
            worktree_path=args.worktree,
            write_owner=args.write_owner,
            wait_seconds=args.wait,
            tier0_window=args.window,
            constraints=args.constraint,
            dry_run=args.dry_run,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ok"] else 1
    if args.command == "lease-check":
        result = check_worktree_write_lock(args.worktree, args.owner, read_only=args.read_only)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["allowed"] else 1
    if args.command == "lease-release":
        result = release_worktree_lease(args.worktree, owner=args.owner, force=args.force)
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
    if args.command == "harness-audit":
        result = audit_harness(
            args.opencode_config,
            args.bots_root,
            include_live=not args.offline,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["status"] == "ok" else 1
    if args.command == "apply-fleet-models":
        result = apply_fleet_models(args.profile, dry_run=args.dry_run)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ok"] else 1
    if args.command == "chat-send":
        result = chat_send_to_bot(
            args.to,
            args.tier,
            args.subject,
            args.task,
            origin_conductor=args.origin,
            hop_count=args.hop,
            max_hops=args.max_hops,
            worktree_path=args.worktree,
            write_owner=args.write_owner,
            wait_seconds=args.wait,
            steer_now=args.now,
            retry_request_id=args.retry_request,
            tier0_window=args.window,
            constraints=args.constraint,
            session_id=args.session_id,
            dry_run=args.dry_run,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ok"] else 1
    if args.command == "watch-pr":
        result = watch_github_pr(
            args.pr,
            bot=args.bot,
            duration=args.duration,
            prompt=args.prompt,
            dry_run=args.dry_run,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ok"] else 1

    raw_stdin = sys.stdin.read()
    ok, errors, parsed = validate_handoff_response(raw_stdin, expected_request_id=args.request_id)
    print(json.dumps({"ok": ok, "errors": errors, "data": parsed}, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
