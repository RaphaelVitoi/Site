"""Ponte programatica Tier 1 <-> Equipe Orca, validacao de contrato e auditoria de memoria."""

from __future__ import annotations

import argparse
import contextlib
from dataclasses import dataclass
from datetime import UTC, datetime
import hashlib
import json
import math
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
DEFAULT_REGISTRY_PATH = REPO_ROOT / "docs" / "orca-arcabouco-registros.md"
DEFAULT_BOTS_ROOT = Path.home() / ".orca" / "bots"
DEFAULT_OPENCODE_CONFIG = Path.home() / ".config" / "opencode" / "opencode.json"

try:
    from scripts.ops import orca_rl
except ImportError:  # pragma: no cover - invocacao direta `python scripts/ops/orca_bridge.py`
    import orca_rl  # type: ignore[import-not-found,no-redef]
TEAM_BOTS = ("Virtus", "Ars", "Artifex", "Argus", "Sentinela", "Aeris", "Kunstwollen", "Fio")
VALID_TIERS = frozenset({"L1", "L2", "L3"})
VALID_VERDICTS = frozenset({"pass", "fail", "blocked", "info"})
VALID_CONDUCTORS = frozenset(
    {"antigravity", "claude-code", "codex", "devin", "copilot", "opencode", "hermes", "orca-bot", "workbuddy"}
)
DEFAULT_LEASES_PATH = Path.home() / ".orca" / "worktree-leases.json"
DEFAULT_LEASE_TTL_SECONDS = 1800
_REQUEST_ID_RE = re.compile(r"^req_[a-f0-9]{12}$")
_RECIPIENT_RE = re.compile(r"^bot:[A-Za-z0-9_-]+$")
_FENCED_JSON_START_RE = re.compile(r"```json[ \t]*\r?\n?", re.IGNORECASE)
_FROM_MARKER = "· from:"
_BULLET_DATE_RE = re.compile(r"^-\s+(\d{4}-\d{2}-\d{2})\b")
_MIN_ENFORCED_DATE = "2026-12-13"
_GH_PR_REF_RE = re.compile(
    r"^(?:[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#\d+|https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/pull/\d+)$"
)
EXPECTED_RUNNING_PLUGINS_MAX = 7
MAX_OWN_MCPS_PER_BOT = 4

MODEL_MUSE_EMBER_FREE = "opencode/muse-ember-1.1-free"
MODEL_DEEPSEEK_V41_FLASH_FREE = "opencode/deepseek-v4.1-flash-free"
MODEL_NEMOTRON_35_SUPER_VL_FREE = "opencode/nemotron-3.5-super-vl-free"
FIO_MAILBOX = "bot:Fio"

FLEET_MODEL_PROFILES: dict[str, dict[str, tuple[str, str]]] = {
    "optimized": {
        "Virtus": (MODEL_MUSE_EMBER_FREE, "max"),
        "Ars": (MODEL_DEEPSEEK_V41_FLASH_FREE, "max"),
        "Artifex": (MODEL_MUSE_EMBER_FREE, "max"),
        "Sentinela": (MODEL_MUSE_EMBER_FREE, "xhigh"),
        "Argus": ("opencode/hy4-flash-free", "high"),
        "Aeris": (MODEL_DEEPSEEK_V41_FLASH_FREE, "max"),
        "Kunstwollen": (MODEL_MUSE_EMBER_FREE, "max"),
        "Fio": (MODEL_MUSE_EMBER_FREE, "max"),
    },
    "fallback-no-promo": {
        "Virtus": (MODEL_DEEPSEEK_V41_FLASH_FREE, "max"),
        "Ars": (MODEL_DEEPSEEK_V41_FLASH_FREE, "max"),
        "Artifex": (MODEL_DEEPSEEK_V41_FLASH_FREE, "max"),
        "Sentinela": (MODEL_MUSE_EMBER_FREE, "xhigh"),
        "Argus": ("opencode/hy4-flash-free", "high"),
        "Aeris": (MODEL_DEEPSEEK_V41_FLASH_FREE, "max"),
        "Kunstwollen": (MODEL_NEMOTRON_35_SUPER_VL_FREE, "xhigh"),
        "Fio": (MODEL_MUSE_EMBER_FREE, "max"),
    },
}

# Tempos recomendados de wait (segundos) calibrados na estreia live cross-harness (2026-12-13)
FAMILY_RECOMMENDED_WAIT_S: dict[str, int] = {
    "Sentinela": 60,
    "Argus": 120,
    "Kunstwollen": 120,
    "Virtus": 120,
    "Artifex": 120,
    "Aeris": 120,
    "Fio": 120,
    "Ars": 240,
}

EPHEMERAL_BOT_CACHE_DIRS: tuple[str, ...] = (
    ".ruff_cache",
    ".playwright-mcp",
    ".umlando",
    ".pytest_cache",
    "__pycache__",
)


def recommended_wait_for_bot(recipient: str) -> int:
    """Retorna o timeout de wait recomendado (s) para um bot conforme telemetria por familia."""
    name = recipient.removeprefix("bot:").strip()
    for key, val in FAMILY_RECOMMENDED_WAIT_S.items():
        if key.lower() == name.lower():
            return val
    return 120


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


@dataclass(slots=True)
class DispatchRequest:
    """Opcoes de contrato/transporte de um despacho (DTO unico dos `dispatch_*`)."""

    sender: str = "tier1-antigravity"
    tier0_window: str = "active-session"
    constraints: list[str] | None = None
    request_id: str | None = None
    origin_conductor: str = "antigravity"
    hop_count: int = 0
    max_hops: int | None = None
    via_mailbox: str | None = None
    worktree_path: Path | str | None = None
    write_owner: str | None = None
    msg_type: str | None = None
    wait_seconds: float = 0.0
    leases_path: Path = DEFAULT_LEASES_PATH
    dry_run: bool = False
    steer_now: bool = False
    retry_request_id: str | None = None
    session_id: str | None = None
    eta_s: float | None = None


def _resolve_max_hops(tier: str, max_hops: int | None) -> int:
    if max_hops is not None:
        return max_hops
    return 5 if tier == "L3" else 3


def _validate_dispatch_request(recipient: str, tier: str, request: DispatchRequest, resolved_max_hops: int) -> None:
    if tier not in VALID_TIERS:
        raise ValueError(f"Tier invalido {tier!r}; esperado um de {sorted(VALID_TIERS)}")
    if not _RECIPIENT_RE.match(recipient):
        raise ValueError(f"Destinatario invalido {recipient!r}; esperado formato bot:<Nome>")
    if request.origin_conductor not in VALID_CONDUCTORS:
        raise ValueError(f"origin_conductor invalido {request.origin_conductor!r}; validos: {sorted(VALID_CONDUCTORS)}")
    if not (1 <= resolved_max_hops <= 6):
        raise ValueError(f"max_hops fora da faixa [1, 6]: {resolved_max_hops}")
    if request.hop_count < 0 or request.hop_count >= resolved_max_hops:
        raise ValueError(
            f"Trava anti-loop: hop_count={request.hop_count} atingiu ou excedeu max_hops={resolved_max_hops}"
        )
    if request.via_mailbox is not None and not _RECIPIENT_RE.match(request.via_mailbox):
        raise ValueError(f"via_mailbox invalido {request.via_mailbox!r}; esperado formato bot:<Nome>")


def _clean_subject_task(subject: str, task: str) -> tuple[str, str]:
    clean_subject = subject.strip()
    if not clean_subject or len(clean_subject) > 160:
        raise ValueError("Subject deve ter entre 1 e 160 caracteres")
    clean_task = task.strip()
    if not clean_task:
        raise ValueError("Task nao pode ser vazia")
    return clean_subject, clean_task


def build_dispatch_envelope(
    recipient: str,
    tier: str,
    subject: str,
    task: str,
    request: DispatchRequest | None = None,
) -> dict[str, Any]:
    """Constroi envelope tipado de despacho conforme `orca_handoff_contract.schema.json`."""
    req = request or DispatchRequest()
    resolved_max_hops = _resolve_max_hops(tier, req.max_hops)
    _validate_dispatch_request(recipient, tier, req, resolved_max_hops)
    clean_subject, clean_task = _clean_subject_task(subject, task)

    rid = req.request_id or f"req_{uuid.uuid4().hex[:12]}"
    if not _REQUEST_ID_RE.match(rid):
        raise ValueError(f"request_id invalido {rid!r}")

    read_only = tier == "L1"
    merged_constraints = list(req.constraints or [])
    if read_only:
        merged_constraints.insert(0, "L1 fast-path: somente leitura, zero escrita em codigo/git/remotos.")
    envelope: dict[str, Any] = {
        "schema_version": "1.0",
        "request_id": rid,
        "tier": tier,
        "sender": req.sender,
        "recipient": recipient,
        "subject": clean_subject,
        "task": clean_task,
        "read_only": read_only,
        "tier0_window": req.tier0_window,
        "constraints": merged_constraints,
        "origin_conductor": req.origin_conductor,
        "hop_count": req.hop_count,
        "max_hops": resolved_max_hops,
    }
    if req.via_mailbox is not None:
        envelope["via_mailbox"] = req.via_mailbox
    if req.worktree_path is not None:
        envelope["worktree_path"] = (
            req.worktree_path.as_posix() if isinstance(req.worktree_path, Path) else req.worktree_path
        )
    if req.write_owner is not None:
        envelope["write_owner"] = req.write_owner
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
        "devolutorio": {
            "aprendizado": "<sintese objetiva do que foi aprendido neste salto>",
            "ajuste_sugerido": "<calibracao concreta ou nenhum>",
            "propagacao_memoria": "<arquivo/linha atualizada na memoria do bot>",
            "gatilhos_arcabouco": ["<palavras-chave consultadas ou []>"],
        },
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
    lines.extend(
        [
            "",
            "Nota de ambiente Windows/OpenCode: ao executar scripts .ps1 locais do repo, invoque diretamente via `& <caminho.ps1>` sem `-ExecutionPolicy Bypass`.",
            "Disciplina RL e Arcabouco: consulte `memory/rl-profile.md` (aprendizado persistente) e acione `memory/arcabouco-orca.md` (`registry-query`) SOMENTE sob arbitragem, demanda, palavra-chave ou pesquisa.",
        ]
    )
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
    decoder = json.JSONDecoder()
    candidates: list[dict[str, Any]] = []
    for match in _FENCED_JSON_START_RE.finditer(stripped):
        payload = stripped[match.end() :].lstrip()
        if not payload.startswith("{"):
            continue
        try:
            obj, _end = decoder.raw_decode(payload)
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict):
            candidates.append(obj)
    if candidates:
        return candidates[-1]
    if stripped.startswith("{") and stripped.endswith("}"):
        try:
            obj = json.loads(stripped)
            return obj if isinstance(obj, dict) else None
        except json.JSONDecodeError:
            return None
    return None


def _check_response_contract_fields(data: dict[str, Any]) -> list[str]:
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
        "eta_s",
        "devolutorio",
    }
    extra = sorted(set(data) - allowed_keys)
    if extra:
        errors.append(f"Campos fora do contrato: {extra}")

    required = ("schema_version", "request_id", "tier", "bot", "verdict", "evidence", "not_verified")
    for field in required:
        if field not in data:
            errors.append(f"Campo obrigatorio ausente: {field}")
    return errors


def _check_response_identity_fields(data: dict[str, Any], expected_request_id: str | None) -> list[str]:
    errors: list[str] = []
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
    return errors


def _check_response_list_fields(data: dict[str, Any], errors: list[str]) -> None:
    for list_field in ("changed", "evidence", "not_verified", "residuals"):
        if list_field in data:
            val = data[list_field]
            if not isinstance(val, list) or not all(isinstance(x, str) for x in val):
                errors.append(f"{list_field} deve ser lista de strings")


def _check_response_hop_count(data: dict[str, Any], errors: list[str]) -> None:
    if "hop_count" in data:
        hc = data["hop_count"]
        if isinstance(hc, bool) or not isinstance(hc, int) or not (0 <= hc <= 6):
            errors.append(f"hop_count invalido: {hc!r}")


def _check_response_eta_s(data: dict[str, Any], errors: list[str]) -> None:
    if "eta_s" not in data:
        return
    eta_s = data["eta_s"]
    if isinstance(eta_s, bool) or not isinstance(eta_s, (int, float)):
        errors.append(f"eta_s invalido (esperado numero finito em [0, 86400]): {eta_s!r}")
        return
    if isinstance(eta_s, float) and not math.isfinite(eta_s):
        errors.append(f"eta_s invalido (esperado numero finito em [0, 86400]): {eta_s!r}")
        return
    if not (0 <= eta_s <= 86400):
        errors.append(f"eta_s invalido (fora de [0, 86400]): {eta_s!r}")


def _check_response_optional_fields(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    _check_response_list_fields(data, errors)
    if "next_action" in data and not isinstance(data["next_action"], str):
        errors.append("next_action deve ser string")
    if "conductor" in data and data["conductor"] not in VALID_CONDUCTORS:
        errors.append(f"conductor invalido: {data['conductor']!r}")
    _check_response_hop_count(data, errors)
    _check_response_eta_s(data, errors)
    if "devolutorio" in data:
        errors.extend(_check_devolutorio_field(data["devolutorio"]))
    return errors


def _check_devolutorio_field(dev: Any) -> list[str]:
    if not isinstance(dev, dict):
        return ["devolutorio deve ser objeto JSON"]
    errors: list[str] = []
    allowed = {"aprendizado", "ajuste_sugerido", "propagacao_memoria", "gatilhos_arcabouco"}
    extra = sorted(set(dev) - allowed)
    if extra:
        errors.append(f"Campos fora do contrato em devolutorio: {extra}")
    for key in ("aprendizado", "ajuste_sugerido", "propagacao_memoria"):
        if key not in dev:
            errors.append(f"Campo obrigatorio ausente em devolutorio: {key}")
        elif not isinstance(dev[key], str):
            errors.append(f"devolutorio.{key} deve ser string")
    if "gatilhos_arcabouco" not in dev:
        errors.append("Campo obrigatorio ausente em devolutorio: gatilhos_arcabouco")
    else:
        triggers = dev["gatilhos_arcabouco"]
        if not isinstance(triggers, list) or not all(isinstance(x, str) for x in triggers):
            errors.append("devolutorio.gatilhos_arcabouco deve ser lista de strings")
    return errors


def validate_handoff_response(
    payload: dict[str, Any] | str,
    *,
    expected_request_id: str | None = None,
    require_devolutorio: bool = False,
) -> tuple[bool, list[str], dict[str, Any] | None]:
    """Valida um retorno contra os campos obrigatorios de `orca_handoff_contract.schema.json`."""
    data = extract_json_block(payload) if isinstance(payload, str) else payload
    if not isinstance(data, dict):
        return False, ["Nenhum objeto JSON valido encontrado na resposta"], None

    errors = _check_response_contract_fields(data)
    errors.extend(_check_response_identity_fields(data, expected_request_id))
    errors.extend(_check_response_optional_fields(data))
    if require_devolutorio and "devolutorio" not in data:
        errors.append("Campo obrigatorio ausente para devolutório: devolutorio")
    return not errors, errors, data


def query_orca_registry(
    *,
    keyword: str | None = None,
    category: str | None = None,
    registry_path: Path = DEFAULT_REGISTRY_PATH,
) -> dict[str, Any]:
    """Consulta o Arcabouco Oficial da Equipe Orca sob demanda (por palavra-chave ou categoria)."""
    if not registry_path.is_file():
        return {"ok": False, "error": f"Arcabouco nao encontrado: {registry_path}", "matches": []}

    entries: list[dict[str, str]] = []
    for raw_line in registry_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line.startswith("|") or line.startswith(("| :---", "| Gatilhos")):
            continue
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) != 5:
            continue
        entries.append(
            {
                "triggers": cols[0],
                "category": cols[1],
                "source": cols[2],
                "scope": cols[3],
                "owner": cols[4],
            }
        )

    kw_lower = (keyword or "").strip().lower()
    cat_lower = (category or "").strip().lower()
    matches = [
        item
        for item in entries
        if (not cat_lower or item["category"].lower() == cat_lower)
        and (
            not kw_lower
            or kw_lower in item["triggers"].lower()
            or kw_lower in item["scope"].lower()
            or kw_lower in item["source"].lower()
            or kw_lower in item["category"].lower()
        )
    ]
    return {
        "ok": True,
        "registry_path": str(registry_path),
        "total_indexed": len(entries),
        "matched": len(matches),
        "keyword": keyword,
        "category": category,
        "matches": matches,
    }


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


def _release_dispatch_lease(
    worktree: Path | str, owner: str, request_id: str, leases_path: Path = DEFAULT_LEASES_PATH
) -> dict[str, Any] | None:
    """Devolve o lease adquirido por ESTE despacho ao fim do hop; nunca derruba o despacho.

    Sem isso cada despacho de escrita deixava a worktree bloqueada pelo TTL inteiro
    (30 min), enfileirando o proximo -- medido em 2026-12-22 ao despachar Virtus e
    Artifex em sequencia. Libera so quando o holder e o mesmo request_id: lease de
    outro despacho nao e meu para devolver.
    """
    try:
        holder = _load_active_leases(leases_path).get(_normalize_worktree_key(worktree))
        if holder and holder.get("request_id") == request_id:
            return release_worktree_lease(worktree, owner=owner, leases_path=leases_path)
    except (RuntimeError, OSError):
        pass
    return None


def _lavrar_rl_do_despacho(
    *,
    recipient: str,
    request_id: str,
    tier: str,
    origin_conductor: str,
    eta_s: float | None,
    actual_s: float,
    parsed_response: dict[str, Any] | None,
    validation_errors: list[str],
    ledger_path: Path = orca_rl.DEFAULT_RL_LEDGER,
) -> dict[str, Any] | None:
    """Lavra o evento RL do hop REAL ao fim do despacho; idempotente por request_id.

    Antes disso o `actual_s` só existia se alguém fechasse o hop a mao com
    `rl-record`, e o lote recente do ledger ficou inteiro nulo. Aqui a duração e
    medida no instante do fecho (nunca backfill tardio inflado), o `eta_s` vem
    do despacho e o request_id impede dupla lavra se o bot também registrar.
    Falha de telemetria nunca derruba o despacho.
    """
    try:
        # Guarda por (bot, request_id), a mesma da lavra: o mesmo request_id
        # despachado a bots diferentes e hop legitimo e nao pode ser suprimido.
        canonical = orca_rl.normalize_bot_name(recipient)
        if any(
            evento.get("request_id") == request_id and evento.get("bot") == canonical
            for evento in orca_rl.load_rl_events(ledger_path)
        ):
            return None
        contrato = parsed_response or {}
        verdict = str(contrato.get("verdict") or "") if not validation_errors else ""
        sinal = orca_rl.RLSignalInput(
            bot=recipient,
            request_id=request_id,
            tier=tier,
            verdict=verdict if verdict in {"pass", "fail", "blocked", "info"} else "info",
            origin_conductor=origin_conductor,
            eta_s=eta_s,
            eta_source="executor_declared" if eta_s is not None else None,
            actual_s=actual_s,
            evidence_count=len(contrato.get("evidence") or []),
            contract_valid=not validation_errors,
            devolutorio_present=bool(contrato.get("devolutorio")),
            task_kind="dispatch",
        )
        return orca_rl.record_rl_event(sinal, ledger_path=ledger_path)
    except (OSError, ValueError):
        return None


def _resolve_msg_type(request: DispatchRequest, tier: str) -> str:
    if request.msg_type:
        return request.msg_type
    if request.wait_seconds > 0 or tier == "L1":
        return "question"
    return "handoff"


def _send_dispatch_and_poll(
    handle: str,
    envelope: dict[str, Any],
    resolved_msg_type: str,
    send_recipient: str,
    wait_seconds: float,
) -> tuple[str | None, bool, str | None, dict[str, Any] | None, list[str]]:
    """Envia o despacho ao terminal efemero e (opcionalmente) aguarda/valida a resposta."""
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
    reply_received = False
    reply_text: str | None = None
    parsed_response: dict[str, Any] | None = None
    validation_errors: list[str] = []
    if wait_seconds > 0:
        reply_received, reply_text = _poll_inbox(handle, wait_seconds)
        if reply_text is not None:
            _, validation_errors, parsed_response = validate_handoff_response(
                reply_text,
                expected_request_id=envelope["request_id"],
            )
    return message_id, reply_received, reply_text, parsed_response, validation_errors


def _prepare_dispatch_envelope(
    recipient: str,
    tier: str,
    subject: str,
    task: str,
    req: DispatchRequest,
    wt_resolved: Path,
    wt: str,
    resolved_owner: str,
) -> dict[str, Any]:
    envelope = build_dispatch_envelope(
        recipient,
        tier,
        subject,
        task,
        DispatchRequest(
            sender=f"conductor:{req.origin_conductor}",
            tier0_window=req.tier0_window,
            constraints=req.constraints,
            origin_conductor=req.origin_conductor,
            hop_count=req.hop_count,
            max_hops=req.max_hops,
            via_mailbox=req.via_mailbox,
            worktree_path=wt,
            write_owner=None if tier == "L1" else resolved_owner,
        ),
    )
    if not envelope["read_only"]:
        if req.dry_run:
            lock = check_worktree_write_lock(wt_resolved, resolved_owner, read_only=False, leases_path=req.leases_path)
            if not lock["allowed"]:
                raise RuntimeError(lock["reason"])
        else:
            acquire_worktree_lease(
                wt_resolved,
                resolved_owner,
                request_id=envelope["request_id"],
                leases_path=req.leases_path,
            )
    return envelope


def _close_ephemeral_terminal(handle: str) -> tuple[bool, str | None]:
    try:
        _run_orca(["terminal", "close", "--terminal", handle, "--tab", "--json"])
        return True, None
    except Exception as exc:  # noqa: BLE001
        return False, str(exc)


def _finalizar_dispatch_terminal(
    *,
    handle: str,
    envelope: dict[str, Any],
    req: DispatchRequest,
    wt_resolved: Path,
    resolved_owner: str,
    recipient: str,
    tier: str,
    t0: float,
    reply_received: bool,
    parsed_response: dict[str, Any] | None,
    validation_errors: list[str],
) -> tuple[bool, str | None]:
    terminal_closed, close_error = _close_ephemeral_terminal(handle)
    if not envelope["read_only"] and not req.dry_run:
        # Hop encerrado: o lease nao pode continuar bloqueando a fila.
        _release_dispatch_lease(wt_resolved, resolved_owner, envelope["request_id"], req.leases_path)
    if reply_received and not req.dry_run:
        # Sinal RL do hop medido no fecho, nao em backfill tardio.
        _lavrar_rl_do_despacho(
            recipient=recipient,
            request_id=envelope["request_id"],
            tier=tier,
            origin_conductor=req.origin_conductor,
            eta_s=req.eta_s,
            actual_s=round(time.monotonic() - t0, 2),
            parsed_response=parsed_response,
            validation_errors=validation_errors,
        )
    return terminal_closed, close_error


def dispatch_to_bot(
    recipient: str,
    tier: str,
    subject: str,
    task: str,
    request: DispatchRequest | None = None,
) -> dict[str, Any]:
    """Despacha via terminal efemero proprio; fecha no `finally`, exceto com reply pendente apos `wait_seconds` (fica aberto p/ coleta via inbox do handle)."""
    req = request or DispatchRequest()
    # O estimate entra no selo: invalido aqui so quebraria o rl-record depois.
    erro_eta = _eta_invalido(req.eta_s)
    if erro_eta:
        raise ValueError(erro_eta)
    t0 = time.monotonic()
    wt_resolved = Path(req.worktree_path or REPO_ROOT).resolve()
    wt = wt_resolved.as_posix()
    resolved_owner = req.write_owner or f"{req.origin_conductor}:{recipient}"
    envelope = _prepare_dispatch_envelope(recipient, tier, subject, task, req, wt_resolved, wt, resolved_owner)
    resolved_msg_type = _resolve_msg_type(req, tier)
    title = f"TIER1-BRIDGE-{envelope['request_id'][-6:]}"
    # selo e telemetria: falha de disco nao derruba o despacho
    with contextlib.suppress(OSError):
        orca_rl.register_dispatch_stamp(envelope["request_id"], eta_s=req.eta_s)
    send_recipient = req.via_mailbox or recipient

    created = _run_orca(["terminal", "create", "--worktree", f"path:{wt}", "--title", title, "--keep-open", "--json"])
    handle = _extract_terminal_handle(created)

    message_id: str | None = None
    reply_received = False
    reply_text: str | None = None
    parsed_response: dict[str, Any] | None = None
    validation_errors: list[str] = []
    terminal_closed = False
    close_error: str | None = None
    reply_pending = False

    try:
        message_id, reply_received, reply_text, parsed_response, validation_errors = _send_dispatch_and_poll(
            handle, envelope, resolved_msg_type, send_recipient, req.wait_seconds
        )
        # Reply nao chega dentro da janela: manter o terminal aberto para coleta
        # posterior via inbox do handle — fechar aqui perde o canal e o reply
        # tardio do bot vira terminal_not_found (medido 2026-12-13: Virtus
        # respondeu em 7m32s contra poll de 90s; entrega msg_dfb3599401af).
        reply_pending = bool(req.wait_seconds > 0 and message_id and not reply_received)
    finally:
        if not reply_pending:
            terminal_closed, close_error = _finalizar_dispatch_terminal(
                handle=handle,
                envelope=envelope,
                req=req,
                wt_resolved=wt_resolved,
                resolved_owner=resolved_owner,
                recipient=recipient,
                tier=tier,
                t0=t0,
                reply_received=reply_received,
                parsed_response=parsed_response,
                validation_errors=validation_errors,
            )

    return {
        "ok": bool(message_id)
        and (reply_pending or (terminal_closed and (not reply_received or not validation_errors))),
        "request_id": envelope["request_id"],
        "tier": tier,
        "recipient": recipient,
        "message_type": resolved_msg_type,
        "message_id": message_id,
        "reply_received": reply_received,
        "reply_pending": reply_pending,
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


def _clean_single_bot_caches(bot_dir: Path) -> list[str]:
    cleaned: list[str] = []
    for cache_name in EPHEMERAL_BOT_CACHE_DIRS:
        target = bot_dir / cache_name
        if target.exists():
            if target.is_dir():
                shutil.rmtree(target, ignore_errors=True)
            else:
                target.unlink(missing_ok=True)
            if not target.exists():
                cleaned.append(cache_name)
    return cleaned


def clean_bot_ephemeral_caches(bots_root: Path | None = None) -> dict[str, list[str]]:
    """Remove caches efemeros de ferramentas em `~/.orca/bots/*` sem tocar em SOUL/MEMORY/bot.json."""
    root = bots_root or DEFAULT_BOTS_ROOT
    removed: dict[str, list[str]] = {}
    if not root.is_dir():
        return removed
    for d in sorted(root.iterdir()):
        if not d.is_dir() or d.name.startswith("group"):
            continue
        cleaned = _clean_single_bot_caches(d)
        if cleaned:
            removed[d.name] = cleaned
    return removed


def _check_bot_static_files(bot_dir: Path) -> tuple[list[str], list[str]]:
    """Warnings de bot.json/caches/nul (ordem original) + lista de caches residuais."""
    warnings: list[str] = []
    bot_json_path = bot_dir / "bot.json"
    if bot_json_path.is_file():
        try:
            json.loads(bot_json_path.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            warnings.append(f"bot.json invalido: {exc}")
    else:
        warnings.append("bot.json ausente")

    caches = [name for name in EPHEMERAL_BOT_CACHE_DIRS if (bot_dir / name).exists()]
    if caches:
        warnings.append(f"caches residuais: {caches}")
    if _has_windows_nul(bot_dir):
        warnings.append("arquivo reservado nul presente")
    return warnings, caches


def _scan_bot_memory(mem_path: Path, max_line_chars: int) -> dict[str, Any]:
    """Estatisticas de bullets do MEMORY.md; `present=False` quando o arquivo nao existe."""
    stats: dict[str, Any] = {
        "present": mem_path.is_file(),
        "memory_bytes": 0,
        "bullets": 0,
        "tracked_from_lines": 0,
        "exact_duplicates": 0,
        "oversized_untracked_lines": [],
    }
    if not stats["present"]:
        return stats

    mem_raw = mem_path.read_text(encoding="utf-8")
    stats["memory_bytes"] = len(mem_raw.encode("utf-8"))
    seen: set[str] = set()
    for lineno, line in enumerate(mem_raw.splitlines(), start=1):
        stripped = line.strip()
        if not stripped.startswith("- "):
            continue
        stats["bullets"] += 1
        if stripped in seen:
            stats["exact_duplicates"] += 1
        seen.add(stripped)
        if _FROM_MARKER in stripped:
            stats["tracked_from_lines"] += 1
        else:
            date_m = _BULLET_DATE_RE.match(stripped)
            if date_m and date_m.group(1) >= _MIN_ENFORCED_DATE and len(stripped) > max_line_chars:
                stats["oversized_untracked_lines"].append(lineno)
    return stats


def _audit_one_bot_memory(bot_dir: Path, max_line_chars: int) -> tuple[dict[str, Any], list[str]]:
    warnings, caches = _check_bot_static_files(bot_dir)
    stats = _scan_bot_memory(bot_dir / "MEMORY.md", max_line_chars)
    if not stats["present"]:
        warnings.append("MEMORY.md ausente")
    else:
        if stats["exact_duplicates"]:
            warnings.append(f"{stats['exact_duplicates']} linha(s) exatamente duplicada(s) em MEMORY.md")
        if stats["oversized_untracked_lines"]:
            warnings.append(f"linhas novas > {max_line_chars} chars em MEMORY.md: {stats['oversized_untracked_lines']}")

    soul_path = bot_dir / "SOUL.md"
    mem_files = sorted(p.name for p in (bot_dir / "memory").iterdir()) if (bot_dir / "memory").is_dir() else []
    report = {
        "soul_bytes": soul_path.stat().st_size if soul_path.is_file() else 0,
        "memory_bytes": stats["memory_bytes"],
        "bullets": stats["bullets"],
        "tracked_from_lines": stats["tracked_from_lines"],
        "exact_duplicates": stats["exact_duplicates"],
        "oversized_untracked_lines": stats["oversized_untracked_lines"],
        "memory_archive_files": len(mem_files),
        "caches": caches,
        "warnings": warnings,
    }
    return report, warnings


def audit_bot_memories(
    bots_root: Path | None = None,
    *,
    max_line_chars: int = 240,
    clean_caches: bool = False,
) -> dict[str, Any]:
    """Audita integridade, duplicatas, caches e teto de linhas nos homes dos bots Orca."""
    root = bots_root or DEFAULT_BOTS_ROOT
    if not root.is_dir():
        return {"status": "warn", "error": f"Diretorio nao encontrado: {root}", "bots": {}, "totals": {}}

    cleaned_caches = clean_bot_ephemeral_caches(root) if clean_caches else {}
    bots_report: dict[str, Any] = {}
    total_warnings = 0
    for d in sorted(root.iterdir()):
        if not d.is_dir() or d.name.startswith("group"):
            continue
        report, warnings = _audit_one_bot_memory(d, max_line_chars)
        total_warnings += len(warnings)
        bots_report[d.name] = report

    return {
        "status": "ok" if total_warnings == 0 else "warn",
        "bots_root": str(root),
        "max_line_chars": max_line_chars,
        "cleaned_caches": cleaned_caches,
        "bots": bots_report,
        "totals": {
            "bots_audited": len(bots_report),
            "warnings": total_warnings,
            "total_memory_bytes": sum(v["memory_bytes"] for v in bots_report.values()),
            "total_soul_bytes": sum(v["soul_bytes"] for v in bots_report.values()),
        },
    }


def _audit_opencode_numeric_caps(exp: dict[str, Any], tool_output: dict[str, Any]) -> tuple[list[str], Any, Any]:
    warnings: list[str] = []
    subagent_depth = exp.get("subagent_depth")
    if not isinstance(subagent_depth, int) or subagent_depth > 1:
        warnings.append(f"subagent_depth fora do teto <=1: {subagent_depth!r}")
    max_bytes = tool_output.get("max_bytes")
    if not isinstance(max_bytes, int) or max_bytes > 32768:
        warnings.append(f"tool_output.max_bytes acima de 32768: {max_bytes!r}")
    return warnings, subagent_depth, max_bytes


def _audit_opencode_agents(agents_ci: dict[str, Any]) -> list[str]:
    warnings: list[str] = []
    for required_agent in ("explore", "general"):
        cfg = agents_ci.get(required_agent)
        if not cfg or not cfg.get("model") or not cfg.get("steps"):
            warnings.append(f"subagente OpenCode '{required_agent}' sem model/steps configurados")
    explore_steps = (agents_ci.get("explore") or {}).get("steps")
    if isinstance(explore_steps, int) and explore_steps > 24:
        warnings.append(f"subagente 'explore' com steps excessivos: {explore_steps}")
    return warnings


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
    tool_output = data.get("tool_output") or {}
    cap_warnings, subagent_depth, max_bytes = _audit_opencode_numeric_caps(exp, tool_output)
    warnings.extend(cap_warnings)

    agents_raw = data.get("agents") or {}
    agents_ci = {str(k).lower(): v for k, v in agents_raw.items() if isinstance(v, dict)}
    warnings.extend(_audit_opencode_agents(agents_ci))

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


def _audit_bot_own_mcps() -> tuple[dict[str, list[str]], list[str]]:
    warnings: list[str] = []
    bot_mcps: dict[str, list[str]] = {}
    for bot in TEAM_BOTS:
        tools_res = _run_orca(["bot", "tools", "--bot", bot, "--json"]).get("result", {})
        own_names = [str(item.get("name")) for item in tools_res.get("own", [])]
        bot_mcps[bot] = own_names
        if "context7" in own_names:
            warnings.append(f"context7 duplicado nos MCPs proprios de {bot}")
        if len(own_names) > MAX_OWN_MCPS_PER_BOT:
            warnings.append(f"{bot} com {len(own_names)} MCPs proprios (teto {MAX_OWN_MCPS_PER_BOT})")
    return bot_mcps, warnings


def _audit_orca_repos() -> tuple[list[dict[str, Any]], list[str]]:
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
    return repos_info, repo_notes


def _live_memory_metrics() -> dict[str, Any]:
    mem_res = _run_orca(["diagnostics", "memory", "--json"]).get("result", {})
    host_mem = mem_res.get("host") or {}
    return {
        "memory_mb": round((mem_res.get("totalMemory") or 0) / 1048576, 2),
        "private_memory_mb": round((mem_res.get("totalPrivateMemory") or 0) / 1048576, 2),
        "cpu_pct": round(float(mem_res.get("totalCpu") or 0.0), 2),
        "host_memory_pct": round(float(host_mem.get("memoryUsagePercent") or 0.0), 2),
    }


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

    bot_mcps, mcp_warnings = _audit_bot_own_mcps()
    warnings.extend(mcp_warnings)

    hooks_res = _run_orca(["agent", "hooks", "status", "--json"]).get("result", {})
    hook_notes = [
        f"{item.get('agent')}: {item.get('detail')}" for item in hooks_res.get("statuses", []) if item.get("detail")
    ]

    repos_info, repo_notes = _audit_orca_repos()
    live_summary = {
        "app_version": app_version,
        "running_plugins": running_plugins,
        "running_plugins_count": len(running_plugins),
        "bot_own_mcps": bot_mcps,
        "hook_notes": hook_notes,
        "repos": repos_info,
        "repo_notes": repo_notes,
        **_live_memory_metrics(),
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
    request: DispatchRequest | None = None,
) -> dict[str, Any]:
    """Roteia despacho cross-CLI via `bot:Fio` impondo anti-loop, trava de escrita e contrato unico."""
    req = request or DispatchRequest()
    # Antes de qualquer efeito (lease, trava, dry-run): o mesmo eta_s que o
    # dispatch_to_bot recusaria nao pode ser aceito aqui e falhar depois.
    erro_eta = _eta_invalido(req.eta_s)
    if erro_eta:
        raise ValueError(erro_eta)
    wt_resolved = Path(req.worktree_path or REPO_ROOT).resolve()
    resolved_owner = req.write_owner or f"{req.origin_conductor}:{target}"
    envelope = build_dispatch_envelope(
        target,
        tier,
        subject,
        task,
        DispatchRequest(
            sender=f"conductor:{req.origin_conductor}",
            tier0_window=req.tier0_window,
            constraints=req.constraints,
            origin_conductor=req.origin_conductor,
            hop_count=req.hop_count,
            max_hops=req.max_hops,
            via_mailbox=FIO_MAILBOX,
            worktree_path=wt_resolved.as_posix(),
            write_owner=None if tier == "L1" else resolved_owner,
        ),
    )
    lock = check_worktree_write_lock(
        wt_resolved, resolved_owner, read_only=envelope["read_only"], leases_path=req.leases_path
    )
    if not lock["allowed"]:
        raise RuntimeError(lock["reason"])
    if req.dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "via_mailbox": FIO_MAILBOX,
            "envelope": envelope,
            "lease_check": lock,
            "body": render_dispatch_body(envelope),
        }
    if not envelope["read_only"]:
        acquire_worktree_lease(
            wt_resolved,
            resolved_owner,
            request_id=envelope["request_id"],
            leases_path=req.leases_path,
        )
    forward: DispatchRequest = DispatchRequest(
        tier0_window=req.tier0_window,
        constraints=req.constraints,
        origin_conductor=req.origin_conductor,
        hop_count=req.hop_count,
        max_hops=req.max_hops,
        via_mailbox=FIO_MAILBOX,
        worktree_path=wt_resolved,
        write_owner=resolved_owner,
        msg_type=req.msg_type,
        wait_seconds=req.wait_seconds,
        leases_path=req.leases_path,
        eta_s=req.eta_s,
    )
    return dispatch_to_bot(target, tier, subject, task, forward)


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


def _entry_candidate_text(entry: Any) -> str | None:
    """Texto util de uma entrada de leitura de agente; entradas de tool/user nao contam."""
    if isinstance(entry, str):
        return entry if entry.strip() else None
    if not isinstance(entry, dict):
        return None
    kind = entry.get("kind")
    if kind is not None and kind != "message":
        return None
    role = str(entry.get("role") or entry.get("sender") or "").lower()
    if role in {"user", "human"}:
        return None
    text = entry.get("text") or entry.get("body") or entry.get("content")
    return text if isinstance(text, str) and text.strip() else None


def _find_text_for_request(candidates: list[str], expected_request_id: str) -> str | None:
    for text in candidates:
        parsed = extract_json_block(text)
        if parsed and parsed.get("request_id") == expected_request_id:
            return text
    return None


def _first_json_candidate(candidates: list[str]) -> str | None:
    for text in candidates:
        if extract_json_block(text) is not None:
            return text
    return None


def _extract_agent_read_text(
    read_payload: dict[str, Any],
    *,
    expected_request_id: str | None = None,
) -> str | None:
    result = read_payload.get("result", {})
    entries = result.get("messages") or result.get("entries") or result.get("turns") or []
    candidates: list[str] = []
    for entry in reversed(entries):
        text = _entry_candidate_text(entry)
        if text is not None:
            candidates.append(text)
    if expected_request_id:
        return _find_text_for_request(candidates, expected_request_id)
    found = _first_json_candidate(candidates)
    if found is not None:
        return found
    return candidates[0] if candidates else None


MAX_WAIT_CHUNK_S = 300  # NENHUM wait unico acima desse teto (mitigacao KW premortem)


def _wait_for_chat_chunk(send_request_id: str, chunk: int) -> dict[str, Any]:
    try:
        wait_res = _run_orca(
            ["agent", "wait", send_request_id, "--timeout", str(chunk), "--json"],
            timeout=chunk + 30,
        )
        return wait_res.get("result", wait_res)
    except RuntimeError as exc:
        return {"status": "wait_fallback", "detail": str(exc)}


def _read_chat_reply(
    session_id: str, expected_request_id: str, read_limit: int
) -> tuple[dict[str, Any], str | None, str]:
    read_res = _run_orca(["agent", "read", session_id, "--limit", str(read_limit), "--json"])
    reply_text = _extract_agent_read_text(read_res, expected_request_id=expected_request_id)
    state = str((read_res.get("result") or {}).get("state") or "").lower()
    return read_res, reply_text, state


def _next_chat_read_limit(current_limit: int) -> int:
    if current_limit < 20:
        return 20
    if current_limit < 100:
        return 100
    return current_limit


def _wait_and_read_chat(
    session_id: str,
    send_request_id: str,
    expected_request_id: str,
    wait_seconds: int,
    *,
    read_limit: int = 20,
) -> tuple[dict[str, Any], str | None, dict[str, Any] | None, list[str]]:
    """Aguarda turno de chat em fatias <=300s/chamada ate deadline unico monotonic.

    Chunk = min(300, restante). Tolera `unproven` por fatia apenas como polling:
    peek de estado entre fatias nao declara fim. NENHUM wait unico > 300 (MAX_WAIT_CHUNK_S).
    Semantica de deadline preservada. Escalona read_limit (5->20->100) apos cada miss
    ate achar o envelope de expected_request_id ou o deadline esgotar.
    """
    deadline = time.monotonic() + max(1, wait_seconds)
    wait_result: dict[str, Any] = {"status": "not_started", "detail": ""}
    reply_text: str | None = None
    current_limit = read_limit
    delays = (5.0, 10.0, 15.0)
    attempt = 0
    while True:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        chunk = min(MAX_WAIT_CHUNK_S, max(1, int(remaining)))
        wait_result = _wait_for_chat_chunk(send_request_id, chunk)

        # Peek de estado entre fatias: nao declara fim apenas por unproven (polling tolerado).
        read_res, reply_text, state = _read_chat_reply(session_id, expected_request_id, current_limit)
        if reply_text is not None:
            break
        if wait_result.get("status") == "done" and state and state != "working":
            # R3: done sem envelope esperado nao aceita JSON alheio; segue polling/escalando.
            reply_text = _extract_agent_read_text(read_res, expected_request_id=expected_request_id)
            if reply_text is not None:
                break
        # Escalacao de leitura apos miss: limite atual -> 20 -> 100.
        current_limit = _next_chat_read_limit(current_limit)
        pause = min(delays[min(attempt, len(delays) - 1)], max(0.5, remaining))
        time.sleep(pause)
        attempt += 1

    if reply_text is None:
        # Leitura de borda no deadline, somente envelope com request_id esperado (R3).
        _, reply_text, _ = _read_chat_reply(session_id, expected_request_id, current_limit)

    validation_errors: list[str] = []
    parsed_response: dict[str, Any] | None = None
    if reply_text is not None:
        _, validation_errors, parsed_response = validate_handoff_response(
            reply_text, expected_request_id=expected_request_id
        )
    return wait_result, reply_text, parsed_response, validation_errors


def _build_chat_send_args(session_id: str, body: str, req: DispatchRequest) -> list[str]:
    send_args = ["agent", "send", session_id, body]
    if req.steer_now:
        send_args.append("--now")
    # A3 (resend idempotente): todo retry/resend de chat-send reusa --retry-request com o
    # send_request_id ORIGINAL do hop (nunca gera request_id novo para o mesmo hop).
    if req.retry_request_id:
        send_args.extend(["--retry-request", req.retry_request_id])
    send_args.append("--json")
    return send_args


def _wait_and_record_chat_reply(
    resolved_sid: str,
    send_request_id: Any,
    envelope: dict[str, Any],
    recipient: str,
    tier: str,
    req: DispatchRequest,
    t0: float,
) -> tuple[dict[str, Any] | None, str | None, dict[str, Any] | None, list[str]]:
    if not (req.wait_seconds > 0 and send_request_id):
        return None, None, None, []
    wait_result, reply_text, parsed_response, validation_errors = _wait_and_read_chat(
        resolved_sid,
        str(send_request_id),
        envelope["request_id"],
        int(req.wait_seconds),
        read_limit=5,
    )
    if reply_text is not None:
        # Hop medido no fecho, como no dispatch_to_bot; sem reply, o selo fica
        # para o rl-record posterior derivar o actual_s do despacho.
        _lavrar_rl_do_despacho(
            recipient=recipient,
            request_id=envelope["request_id"],
            tier=tier,
            origin_conductor=req.origin_conductor,
            eta_s=req.eta_s,
            actual_s=round(time.monotonic() - t0, 2),
            parsed_response=parsed_response,
            validation_errors=validation_errors,
        )
    return wait_result, reply_text, parsed_response, validation_errors


def _prepare_chat_send_envelope(
    recipient: str,
    tier: str,
    subject: str,
    task: str,
    req: DispatchRequest,
) -> tuple[Path, str, dict[str, Any], dict[str, Any]]:
    # Mesma recusa antecipada do dispatch_to_bot: eta invalido nao pode chegar ao selo.
    erro_eta = _eta_invalido(req.eta_s)
    if erro_eta:
        raise ValueError(erro_eta)
    wt_resolved = Path(req.worktree_path or REPO_ROOT).resolve()
    resolved_owner = req.write_owner or f"{req.origin_conductor}:{recipient}"
    envelope = build_dispatch_envelope(
        recipient,
        tier,
        subject,
        task,
        DispatchRequest(
            sender=f"conductor:{req.origin_conductor}",
            # A3 guarda: resend do mesmo hop deve passar request_id=original do envelope
            # junto de retry_request_id=send_request_id original; sem isso um id novo nasce.
            request_id=req.request_id,
            tier0_window=req.tier0_window,
            constraints=req.constraints,
            origin_conductor=req.origin_conductor,
            hop_count=req.hop_count,
            max_hops=req.max_hops,
            worktree_path=wt_resolved.as_posix(),
            write_owner=None if tier == "L1" else resolved_owner,
        ),
    )
    lock = check_worktree_write_lock(
        wt_resolved, resolved_owner, read_only=envelope["read_only"], leases_path=req.leases_path
    )
    if not lock["allowed"]:
        raise RuntimeError(lock["reason"])
    return wt_resolved, resolved_owner, envelope, lock


def _dispatch_and_wait_chat(
    resolved_sid: str,
    body: str,
    envelope: dict[str, Any],
    recipient: str,
    tier: str,
    req: DispatchRequest,
    t0: float,
    wt_resolved: Path,
    resolved_owner: str,
    lease_acquired: bool,
) -> tuple[Any, dict[str, Any] | None, str | None, dict[str, Any] | None, list[str]]:
    send_args = _build_chat_send_args(resolved_sid, body, req)
    try:
        send_res = _run_orca(send_args)
        send_result = send_res.get("result", {})
        send_request_id = send_result.get("requestId") or send_res.get("id")
        wait_result, reply_text, parsed_response, validation_errors = _wait_and_record_chat_reply(
            resolved_sid,
            send_request_id,
            envelope,
            recipient,
            tier,
            req,
            t0,
        )
    except Exception:
        # Falha de transporte/espera nao pode deixar a worktree bloqueada ate o TTL.
        if lease_acquired:
            _release_dispatch_lease(wt_resolved, resolved_owner, envelope["request_id"], req.leases_path)
        raise
    return send_request_id, wait_result, reply_text, parsed_response, validation_errors


def chat_send_to_bot(
    recipient: str,
    tier: str,
    subject: str,
    task: str,
    request: DispatchRequest | None = None,
) -> dict[str, Any]:
    """Envia despacho estruturado diretamente para o chat do bot (zero-PTY, `orca agent send/wait/read`)."""
    req = request or DispatchRequest()
    t0 = time.monotonic()
    wt_resolved, resolved_owner, envelope, lock = _prepare_chat_send_envelope(recipient, tier, subject, task, req)

    resolved_sid = req.session_id or resolve_bot_session_id(recipient)
    body = render_dispatch_body(envelope, reply_mode="chat")
    if req.dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "transport": "agent-chat",
            "session_id": resolved_sid,
            "envelope": envelope,
            "lease_check": lock,
            "body": body,
        }
    lease_acquired = not envelope["read_only"]
    if lease_acquired:
        acquire_worktree_lease(
            wt_resolved,
            resolved_owner,
            request_id=envelope["request_id"],
            leases_path=req.leases_path,
        )

    # Selo de telemetria como no dispatch_to_bot: sem ele o fechamento manual
    # so tinha `stamp_unavailable` e o actual_s nunca era medido neste caminho.
    with contextlib.suppress(OSError):
        orca_rl.register_dispatch_stamp(envelope["request_id"], eta_s=req.eta_s)

    send_request_id, wait_result, reply_text, parsed_response, validation_errors = _dispatch_and_wait_chat(
        resolved_sid,
        body,
        envelope,
        recipient,
        tier,
        req,
        t0,
        wt_resolved,
        resolved_owner,
        lease_acquired,
    )
    if lease_acquired and req.wait_seconds > 0:
        # Fecho sincrono devolve o lease como no dispatch_to_bot; com wait=0
        # (fire-and-forget) o lease fica com quem aguarda/fechara (fanout).
        _release_dispatch_lease(wt_resolved, resolved_owner, envelope["request_id"], req.leases_path)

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


def _dispatch_chat_fanout_item(
    item: dict[str, Any],
    leases_path: Path,
) -> tuple[dict[str, Any], float, dict[str, Any]]:
    t_start = time.monotonic()
    sent = chat_send_to_bot(
        item["recipient"],
        item["tier"],
        item["subject"],
        item["task"],
        DispatchRequest(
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
            eta_s=item.get("eta_s"),
        ),
    )
    return item, t_start, sent


def _collect_chat_fanout_result(
    item: dict[str, Any],
    t_start: float,
    sent: dict[str, Any],
    deadline: float,
    wait_seconds: int,
    leases_path: Path,
) -> dict[str, Any]:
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
    if reply_text is not None:
        # O fanout e o fecho deste caminho: lavra com a duracao ja medida
        # do envio, em vez de deixar o hop para uma lavra manual sem selo.
        _lavrar_rl_do_despacho(
            recipient=item["recipient"],
            request_id=req_id,
            tier=item["tier"],
            origin_conductor=item.get("origin_conductor", "antigravity"),
            eta_s=item.get("eta_s"),
            actual_s=round(time.monotonic() - t_start, 2),
            parsed_response=parsed_response,
            validation_errors=validation_errors,
        )
    # O chat_send com wait=0 deixou o lease com o fanout; o fecho aqui
    # o devolve (no-op seguro quando o hop nao adquiriu lease).
    _release_dispatch_lease(
        Path(item.get("worktree_path") or REPO_ROOT),
        item.get("write_owner") or f"{item.get('origin_conductor', 'antigravity')}:{item['recipient']}",
        req_id,
        leases_path,
    )
    return {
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
        in_flight = [_dispatch_chat_fanout_item(item, leases_path) for item in batch]
        deadline = time.monotonic() + wait_seconds
        results.extend(
            _collect_chat_fanout_result(item, t_start, sent, deadline, wait_seconds, leases_path)
            for item, t_start, sent in in_flight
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


def _watch_child_wake_request_id(child_request_id: str) -> str:
    """Deriva request_id deterministico do wake (idempotencia em reexecucoes do watcher)."""
    digest = hashlib.sha256(f"watch-child:{child_request_id}".encode()).hexdigest()[:12]
    return f"req_{digest}"


def _build_watch_child_wake_payload(
    child_bot: str,
    request_id: str,
    response: dict[str, Any],
) -> tuple[str, str]:
    wake_payload = {
        "request_id": request_id,
        "verdict": response.get("verdict"),
        "changed": response.get("changed", []),
        "residuals": response.get("residuals", []),
    }
    subject = f"watch-child {child_bot}: {wake_payload['verdict']} {request_id}"
    task = (
        f"Wake idempotente do watch-child: envelope de {child_bot} para {request_id}.\n\n"
        f"```json\n{json.dumps(wake_payload, ensure_ascii=False, indent=2)}\n```"
    )
    return subject, task


def watch_child(
    child_bot: str,
    request_id: str,
    *,
    wake_parent: str = "Virtus",
    max_wait: int = 900,
    poll_interval: float = 15.0,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Acompanha o chat do filho (read-only) e acorda o pai 1 vez ao achar o envelope esperado."""
    clean_child = child_bot.removeprefix("bot:").strip()
    clean_parent = wake_parent.removeprefix("bot:").strip()
    clean_request_id = request_id.strip()
    if not clean_child:
        raise ValueError("--child nao pode ser vazio")
    if not clean_parent:
        raise ValueError("--wake-parent nao pode ser vazio")
    if not _REQUEST_ID_RE.match(clean_request_id):
        raise ValueError(f"request_id invalido {request_id!r}; esperado padrao req_<12 hex>")
    if max_wait < 0:
        raise ValueError("--max-wait nao pode ser negativo")
    if poll_interval <= 0:
        raise ValueError("--poll-interval deve ser positivo")

    started = time.monotonic()
    session_id = resolve_bot_session_id(clean_child)
    deadline = started + max_wait
    read_limit = 20
    reply_text: str | None = None
    while True:
        _read_res, reply_text, _state = _read_chat_reply(session_id, clean_request_id, read_limit)
        if reply_text is not None:
            break
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        read_limit = _next_chat_read_limit(read_limit)
        time.sleep(min(poll_interval, remaining))

    elapsed_s = round(time.monotonic() - started, 2)
    if reply_text is None:
        return {
            "ok": False,
            "timed_out": True,
            "child": clean_child,
            "request_id": clean_request_id,
            "wake_parent": clean_parent,
            "session_id": session_id,
            "elapsed_s": elapsed_s,
            "wake_sent": False,
        }

    valid, validation_errors, parsed_response = validate_handoff_response(
        reply_text, expected_request_id=clean_request_id
    )
    if not valid or parsed_response is None:
        return {
            "ok": False,
            "timed_out": False,
            "error": "envelope de handoff invalido",
            "child": clean_child,
            "request_id": clean_request_id,
            "wake_parent": clean_parent,
            "session_id": session_id,
            "validation_errors": validation_errors,
            "elapsed_s": elapsed_s,
            "wake_sent": False,
        }

    wake_request_id = _watch_child_wake_request_id(clean_request_id)
    wake_subject, wake_task = _build_watch_child_wake_payload(clean_child, clean_request_id, parsed_response)
    wake_recipient = f"bot:{clean_parent}"
    if dry_run:
        wake_result: dict[str, Any] = {
            "dry_run": True,
            "skipped": True,
            "recipient": wake_recipient,
            "request_id": wake_request_id,
            "subject": wake_subject,
            "task": wake_task,
        }
        wake_sent = False
    else:
        wake_result = chat_send_to_bot(
            wake_recipient,
            "L1",
            wake_subject,
            wake_task,
            DispatchRequest(request_id=wake_request_id, wait_seconds=0),
        )
        wake_sent = bool(wake_result.get("ok"))
    return {
        "ok": True,
        "timed_out": False,
        "child": clean_child,
        "request_id": clean_request_id,
        "wake_parent": clean_parent,
        "session_id": session_id,
        "response": parsed_response,
        "validation_errors": validation_errors,
        "wake_request_id": wake_request_id,
        "wake_sent": wake_sent,
        "wake": wake_result,
        "elapsed_s": elapsed_s,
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
    p_disp.add_argument("--origin", default="opencode", choices=sorted(VALID_CONDUCTORS))
    p_disp.add_argument("--type", dest="msg_type", choices=["question", "handoff"])
    p_disp.add_argument("--wait", type=float, default=0.0, help="Segundos aguardando reply")
    p_disp.add_argument(
        "--eta-s",
        type=float,
        default=None,
        help="Estimate (s) declarado no despacho; gravado no selo e herdado pelo rl-record.",
    )
    p_disp.add_argument("--window", default="active-session")
    p_disp.add_argument("--constraint", action="append", default=[])
    p_disp.add_argument("--json", action="store_true")

    p_mb = sub.add_parser("mailbox", help="Roteia despacho cross-CLI pelo mailbox bot:Fio")
    p_mb.add_argument("--to", required=True, help="Alvo final bot:<Nome>")
    p_mb.add_argument("--tier", required=True, choices=sorted(VALID_TIERS))
    p_mb.add_argument("--subject", required=True)
    p_mb.add_argument("--task", required=True)
    p_mb.add_argument("--origin", default="opencode", choices=sorted(VALID_CONDUCTORS))
    p_mb.add_argument("--hop", type=int, default=0)
    p_mb.add_argument("--max-hops", type=int)
    p_mb.add_argument("--worktree", type=Path, default=REPO_ROOT)
    p_mb.add_argument("--write-owner")
    p_mb.add_argument("--wait", type=float, default=0.0)
    p_mb.add_argument(
        "--eta-s",
        type=float,
        default=None,
        help="Estimate (s) declarado no despacho; gravado no selo e herdado pelo rl-record.",
    )
    p_mb.add_argument("--window", default="active-session")
    p_mb.add_argument("--constraint", action="append", default=[])
    p_mb.add_argument("--dry-run", action="store_true")
    p_mb.add_argument("--json", action="store_true")

    p_lc = sub.add_parser("lease-check", help="Verifica trava de 1 escritor por worktree")
    p_lc.add_argument("--worktree", type=Path, default=REPO_ROOT)
    p_lc.add_argument("--owner", required=True)
    p_lc.add_argument("--read-only", action="store_true")
    p_lc.add_argument("--json", action="store_true")

    p_la = sub.add_parser("lease-acquire", help="Adquire lease exclusivo de escrita de um worktree")
    p_la.add_argument("--worktree", type=Path, default=REPO_ROOT)
    p_la.add_argument("--owner", required=True)
    p_la.add_argument("--ttl", type=int, default=DEFAULT_LEASE_TTL_SECONDS)
    p_la.add_argument("--request-id")
    p_la.add_argument("--json", action="store_true")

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
    p_ma.add_argument("--clean-caches", action="store_true", help="Remove caches efemeros antes da auditoria")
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
    p_cs.add_argument("--origin", default="opencode", choices=sorted(VALID_CONDUCTORS))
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

    p_wc = sub.add_parser("watch-child", help="Acompanha o chat do filho e acorda o pai ao receber o envelope")
    p_wc.add_argument("--child", required=True, help="Bot filho (nome ou bot:<Nome>)")
    p_wc.add_argument("--request-id", required=True, help="request_id do handoff esperado (req_<12 hex>)")
    p_wc.add_argument("--wake-parent", default="Virtus", help="Bot pai que recebe o wake (default: Virtus)")
    p_wc.add_argument("--max-wait", type=int, default=900, help="Segundos maximos de polling read-only (default: 900)")
    p_wc.add_argument("--poll-interval", type=float, default=15.0, help="Intervalo entre leituras (default: 15)")
    p_wc.add_argument("--dry-run", action="store_true")
    p_wc.add_argument("--json", action="store_true")

    p_val = sub.add_parser("validate-response", help="Valida resposta JSON vinda via stdin")
    p_val.add_argument("--request-id")
    p_val.add_argument("--require-devolutorio", action="store_true")
    p_val.add_argument("--json", action="store_true")

    p_rl_rec = sub.add_parser("rl-record", help="Registra evento RL persistente para um membro Orca")
    p_rl_rec.add_argument("--bot", required=True)
    p_rl_rec.add_argument("--request-id", required=True)
    p_rl_rec.add_argument("--tier", required=True, choices=sorted(VALID_TIERS))
    p_rl_rec.add_argument("--verdict", required=True, choices=sorted(VALID_VERDICTS))
    p_rl_rec.add_argument("--origin", default="opencode")
    p_rl_rec.add_argument("--eta-s", type=float, default=None)
    p_rl_rec.add_argument(
        "--eta-source",
        choices=["aeris_cell", "executor_declared"],
        help="Obrigatorio quando --eta-s for informado; gravado no registro.",
    )
    p_rl_rec.add_argument("--actual-s", type=float)
    p_rl_rec.add_argument(
        "--started-at",
        help="Timestamp ISO-8601 de inicio do despacho para calcular actual_s automaticamente quando sem selo.",
    )
    p_rl_rec.add_argument(
        "--actual-unknown-reason",
        choices=["pre_dispatch_estimate", "stamp_unavailable", "pending_close"],
        help="Usado quando nao ha actual_s medido; gravado no registro.",
    )
    p_rl_rec.add_argument("--evidence-count", type=int, default=1)
    p_rl_rec.add_argument("--not-verified-declared", action=argparse.BooleanOptionalAction, default=True)
    p_rl_rec.add_argument("--contract-valid", action=argparse.BooleanOptionalAction, default=True)
    p_rl_rec.add_argument("--devolutorio-present", action="store_true")
    p_rl_rec.add_argument("--deviation", default="")
    p_rl_rec.add_argument("--positive", default="")
    p_rl_rec.add_argument("--correction", default="")
    p_rl_rec.add_argument("--task-kind", default="general")
    p_rl_rec.add_argument("--ledger", type=Path, default=orca_rl.DEFAULT_RL_LEDGER)
    p_rl_rec.add_argument("--sync", action="store_true", help="Atualiza rl-profile.md apos registrar")
    p_rl_rec.add_argument("--json", action="store_true")

    p_rl_st = sub.add_parser("rl-status", help="Resumo dos perfis RL dos 8 bots Orca")
    p_rl_st.add_argument("--ledger", type=Path, default=orca_rl.DEFAULT_RL_LEDGER)
    p_rl_st.add_argument("--json", action="store_true")

    p_rl_sy = sub.add_parser("rl-sync", help="Projeta memory/rl-profile.md nas 8 casas Orca")
    p_rl_sy.add_argument("--bots-root", type=Path, default=DEFAULT_BOTS_ROOT)
    p_rl_sy.add_argument("--ledger", type=Path, default=orca_rl.DEFAULT_RL_LEDGER)
    p_rl_sy.add_argument("--json", action="store_true")

    p_rq = sub.add_parser("registry-query", help="Consulta Arcabouco Oficial da Equipe Orca sob demanda")
    p_rq.add_argument("--keyword")
    p_rq.add_argument("--category")
    p_rq.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY_PATH)
    p_rq.add_argument("--json", action="store_true")
    return parser


def _emit(result: dict[str, Any], is_ok: bool) -> int:
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if is_ok else 1


def _run_rl_record(args: argparse.Namespace) -> int:
    # B1/B2: validacao ANTES de gravar no ledger.
    error = _validate_rl_record_args(args)
    if error:
        return _emit({"ok": False, "error": error}, False)
    recorded = orca_rl.record_rl_event(
        orca_rl.RLSignalInput(
            bot=args.bot,
            request_id=args.request_id,
            tier=args.tier,
            verdict=args.verdict,
            origin_conductor=args.origin,
            eta_s=args.eta_s,
            eta_source=args.eta_source,
            actual_s=args.actual_s,
            actual_unknown_reason=args.actual_unknown_reason,
            evidence_count=args.evidence_count,
            not_verified_declared=args.not_verified_declared,
            contract_valid=args.contract_valid,
            devolutorio_present=args.devolutorio_present,
            deviation_class=args.deviation,
            positive_pattern=args.positive,
            correction_note=args.correction,
            task_kind=args.task_kind,
        ),
        ledger_path=args.ledger,
    )
    sync_res = orca_rl.sync_bot_rl_profiles(ledger_path=args.ledger) if args.sync else None
    out = {"ok": True, "recorded": recorded, **({"sync": sync_res} if sync_res else {})}
    return _emit(out, True)


def _eta_invalido(eta_s: float | None) -> str | None:
    """Motivo da recusa de um `eta_s`, ou None se valido -- mesma regra no despacho e no fechamento."""
    if eta_s is None:
        return None
    if not math.isfinite(eta_s) or eta_s < 0:
        return "--eta-s deve ser um numero finito nao negativo"
    return None


def _validate_eta_args(args: argparse.Namespace) -> str | None:
    erro = _eta_invalido(args.eta_s)
    if erro or args.eta_s is None:
        return erro
    if args.eta_source is None:
        return "--eta-source e obrigatorio quando --eta-s e informado"
    return None


def _validate_actual_args(args: argparse.Namespace) -> str | None:
    if args.actual_s is None:
        return None
    if not math.isfinite(args.actual_s) or args.actual_s < 0:
        return "--actual-s deve ser um numero finito nao negativo"
    if args.actual_unknown_reason is not None:
        return "--actual-s e --actual-unknown-reason sao mutuamente exclusivos"
    return None


def _parse_started_at(raw_start: object) -> float:
    normalized = str(raw_start).strip().replace("Z", "+00:00")
    parsed = datetime.fromisoformat(normalized)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=UTC)
    return round(max(0.01, (datetime.now(UTC) - parsed).total_seconds()), 2)


def _resolve_eta_s(args: argparse.Namespace) -> None:
    """Herda o `eta_s` declarado no despacho quando o fechamento nao o repete.

    O estimate e do despachante, nao do fechamento: sem esta heranca todo
    `rl-record` de uma lavra real entrava com `eta_s: None` e a dimensao de
    calibracao de eta media sempre zero.
    """
    if args.eta_s is not None:
        return
    herdado = orca_rl.eta_at_dispatch(args.request_id)
    if herdado is not None:
        args.eta_s = herdado
        # O selo nao guarda a origem do estimate: o que se sabe e que o despachante o declarou.
        args.eta_source = "executor_declared"


def _resolve_actual_s(args: argparse.Namespace) -> str | None:
    started_at = getattr(args, "started_at", None)
    if started_at and args.actual_unknown_reason is not None:
        return "--started-at e --actual-unknown-reason sao mutuamente exclusivos"
    if args.actual_s is None and started_at:
        try:
            args.actual_s = _parse_started_at(started_at)
        except ValueError:
            return f"--started-at ISO-8601 invalido: {args.started_at!r}"
        args.actual_unknown_reason = None
    if args.actual_s is None and args.actual_unknown_reason in (None, "stamp_unavailable"):
        medido = orca_rl.elapsed_since_dispatch(args.request_id)
        if medido is not None:
            args.actual_s, args.actual_unknown_reason = medido, None
    if args.actual_s is None and args.actual_unknown_reason is None:
        return "rl-record exige --actual-s ou --actual-unknown-reason {pre_dispatch_estimate, stamp_unavailable, pending_close}"
    return None


def _validate_rl_record_args(args: argparse.Namespace) -> str | None:
    if args.evidence_count < 0:
        return "--evidence-count nao pode ser negativo"
    erro = _validate_eta_args(args) or _validate_actual_args(args) or _resolve_actual_s(args)
    if erro:
        return erro
    _resolve_eta_s(args)
    return _validate_eta_args(args)


def _run_rl_family(args: argparse.Namespace) -> int | None:
    if args.command == "rl-record":
        return _run_rl_record(args)
    if args.command == "rl-status":
        summary = orca_rl.summarize_rl_profiles(args.ledger)
        return _emit({"ok": True, **summary}, True)
    if args.command == "rl-sync":
        res = orca_rl.sync_bot_rl_profiles(bots_root=args.bots_root, ledger_path=args.ledger)
        return _emit({"ok": res["status"] == "ok", **res}, res["status"] == "ok")
    return None


def _run_watch_child(args: argparse.Namespace) -> int:
    try:
        result = watch_child(
            args.child,
            args.request_id,
            wake_parent=args.wake_parent,
            max_wait=args.max_wait,
            poll_interval=args.poll_interval,
            dry_run=args.dry_run,
        )
    except (ValueError, RuntimeError) as exc:
        return _emit({"ok": False, "error": str(exc)}, False)
    return _emit(result, bool(result["ok"]))


def main(argv: list[str] | None = None) -> int:
    """Ponto de entrada CLI."""
    args = _build_parser().parse_args(argv)
    if args.command == "dispatch":
        result = dispatch_to_bot(
            args.to,
            args.tier,
            args.subject,
            args.task,
            DispatchRequest(
                origin_conductor=args.origin,
                worktree_path=args.worktree,
                msg_type=args.msg_type,
                wait_seconds=args.wait,
                tier0_window=args.window,
                constraints=args.constraint,
                eta_s=args.eta_s,
            ),
        )
        return _emit(result, bool(result["ok"]))
    if args.command == "mailbox":
        result = dispatch_via_fio_mailbox(
            args.to,
            args.tier,
            args.subject,
            args.task,
            DispatchRequest(
                origin_conductor=args.origin,
                hop_count=args.hop,
                max_hops=args.max_hops,
                worktree_path=args.worktree,
                write_owner=args.write_owner,
                wait_seconds=args.wait,
                tier0_window=args.window,
                constraints=args.constraint,
                dry_run=args.dry_run,
                eta_s=args.eta_s,
            ),
        )
        return _emit(result, bool(result["ok"]))
    if args.command == "lease-check":
        result = check_worktree_write_lock(args.worktree, args.owner, read_only=args.read_only)
        return _emit(result, bool(result["allowed"]))
    if args.command == "lease-acquire":
        result = acquire_worktree_lease(
            args.worktree,
            args.owner,
            ttl_seconds=args.ttl,
            request_id=args.request_id,
        )
        return _emit(result, bool(result["ok"]))
    if args.command == "lease-release":
        result = release_worktree_lease(args.worktree, owner=args.owner, force=args.force)
        return _emit(result, bool(result["ok"]))
    if args.command == "status":
        result = collect_fleet_status()
        return _emit(result, bool(result["ok"]))
    if args.command == "memory-audit":
        result = audit_bot_memories(args.bots_root, max_line_chars=args.max_chars, clean_caches=args.clean_caches)
        return _emit(result, result["status"] == "ok")
    if args.command == "harness-audit":
        result = audit_harness(
            args.opencode_config,
            args.bots_root,
            include_live=not args.offline,
        )
        return _emit(result, result["status"] == "ok")
    if args.command == "apply-fleet-models":
        result = apply_fleet_models(args.profile, dry_run=args.dry_run)
        return _emit(result, bool(result["ok"]))
    if args.command == "chat-send":
        result = chat_send_to_bot(
            args.to,
            args.tier,
            args.subject,
            args.task,
            DispatchRequest(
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
            ),
        )
        return _emit(result, bool(result["ok"]))
    if args.command == "watch-pr":
        result = watch_github_pr(
            args.pr,
            bot=args.bot,
            duration=args.duration,
            prompt=args.prompt,
            dry_run=args.dry_run,
        )
        return _emit(result, bool(result["ok"]))
    if args.command == "watch-child":
        return _run_watch_child(args)

    _rl_result = _run_rl_family(args)
    if _rl_result is not None:
        return _rl_result
    if args.command == "registry-query":
        res = query_orca_registry(keyword=args.keyword, category=args.category, registry_path=args.registry)
        return _emit(res, bool(res["ok"]))

    raw_stdin = sys.stdin.read()
    ok, errors, parsed = validate_handoff_response(
        raw_stdin,
        expected_request_id=args.request_id,
        require_devolutorio=args.require_devolutorio,
    )
    return _emit({"ok": ok, "errors": errors, "data": parsed}, ok)


if __name__ == "__main__":
    raise SystemExit(main())
