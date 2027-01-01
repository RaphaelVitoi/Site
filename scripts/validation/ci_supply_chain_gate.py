"""Gate de cadeia de suprimentos do CI: pip-audit com aceites documentados + SBOM CycloneDX 1.5.

Uso:
    ci_supply_chain_gate.py --audit-json pip-audit.json --acceptances data/python_cve_acceptances.json
    ci_supply_chain_gate.py --generate-sbom --requirements req.txt --output sbom.json [--commit SHA]
    ci_supply_chain_gate.py --identities data/agent_identities.json --author "Nome" [--author-email EMAIL]
    ci_supply_chain_gate.py --identities data/agent_identities.json --range "BASE..HEAD"

Fail-closed: CVE reportada so passa se (pacote, versao, id) casar com um aceite
`status == "accepted"` cuja `revisar_em` ainda nao venceu. Identidade: autor ausente,
fora do catalogo, `retired`, com e-mail divergente ou `standby` sem
`supervisao=assistida` no trailer `Assinatura:` reprova; `--range` avalia TODOS os
commits do intervalo (push e PR), nao apenas o head. Stdlib pura.
"""

from __future__ import annotations

import argparse
from collections.abc import Mapping
from datetime import UTC, date, datetime
import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Any
import uuid

_REQ_LINE = re.compile(r"^([A-Za-z0-9_.\-]+)(?:\[[^\]]*\])?==([^\s;#]+)")


def _norm(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def load_acceptances(path: Path) -> dict[tuple[str, str, str], str]:
    """Indexa aceites ativos por (pacote, versao, vuln_id) -> revisar_em (ISO)."""
    raw = json.loads(path.read_text(encoding="utf-8"))
    index: dict[tuple[str, str, str], str] = {}
    for item in raw.get("acceptances", []):
        if item.get("status") != "accepted":
            continue
        for vid in item.get("vulnerability_ids", []):
            index[(_norm(str(item["package"])), str(item["version"]), str(vid))] = str(item.get("revisar_em", ""))
    return index


def evaluate_audit(audit: dict[str, Any], acceptances: dict[tuple[str, str, str], str], today: date) -> dict[str, Any]:
    """Classifica vulnerabilidades em aceitas, expiradas e nao aceitas."""
    accepted: list[str] = []
    expired: list[str] = []
    unaccepted: list[str] = []
    deps = audit.get("dependencies")
    if not isinstance(deps, list) or not deps:
        # Uma auditoria sem dependencias e evidencia ausente, nao aprovacao:
        # pip-audit pode ter falhado ou exportado um requirements vazio.
        return {
            "accepted_cves": [],
            "expired_acceptances": [],
            "unaccepted_cves": [],
            "empty_audit": True,
            "passed": False,
        }
    for dep in deps:
        name, version = _norm(str(dep.get("name", ""))), str(dep.get("version", ""))
        for vuln in dep.get("vulns", []):
            ids = [str(vuln.get("id", "")), *[str(a) for a in vuln.get("aliases", [])]]
            label = f"{name}=={version}:{ids[0]}"
            hit = next((acceptances[(name, version, i)] for i in ids if (name, version, i) in acceptances), None)
            if hit is None:
                unaccepted.append(label)
                continue
            try:
                vencida = date.fromisoformat(hit) < today
            except ValueError:
                vencida = True
            (expired if vencida else accepted).append(label)
    return {
        "accepted_cves": sorted(accepted),
        "expired_acceptances": sorted(expired),
        "unaccepted_cves": sorted(unaccepted),
        "empty_audit": False,
        "passed": not expired and not unaccepted,
    }


def parse_requirements(text: str) -> list[tuple[str, str]]:
    """Extrai pares (nome, versao) de linhas `nome==versao` de um requirements congelado."""
    pares: dict[str, str] = {}
    for line in text.splitlines():
        m = _REQ_LINE.match(line.strip())
        if m:
            pares[_norm(m.group(1))] = m.group(2)
    return sorted(pares.items())


def build_sbom(components: list[tuple[str, str]], commit: str = "") -> dict[str, Any]:
    """Monta documento CycloneDX 1.5 minimo e valido."""
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.5",
        "serialNumber": f"urn:uuid:{uuid.uuid4()}",
        "version": 1,
        "metadata": {
            "timestamp": datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
            "tools": {"components": [{"type": "application", "name": "ci_supply_chain_gate.py"}]},
            "properties": [{"name": "git.commit", "value": commit}],
        },
        "components": [
            {"type": "library", "name": n, "version": v, "purl": f"pkg:pypi/{n}@{v}"} for n, v in components
        ],
    }


def _assinatura_field(commit_message: str, field: str) -> str:
    """Extrai `campo=valor` da linha `Assinatura:` do commit (ou string vazia)."""
    for line in commit_message.splitlines():
        if "Assinatura:" not in line:
            continue
        m = re.search(rf"\b{re.escape(field)}=([^\s]+)", line)
        if m:
            return m.group(1).strip()
    return ""


def evaluate_identity_status(
    catalog: Mapping[str, Any],
    author: str = "",
    *,
    author_email: str = "",
    commit_message: str = "",
) -> dict[str, Any]:
    """Enforce status/allowed_scope de identidades canonicas para autoria de commits.

    Fail-closed: autor ausente ou fora do catalogo REPROVA. O bootstrap de um condutor
    novo continua possivel porque o catalogo e lido da mesma arvore do commit que o
    registra (`data/agent_identities.json` no HEAD do push).
    """
    name = author.strip()
    if not name:
        return {"passed": False, "checked": False, "reason": "author_unavailable"}
    entry = next((i for i in catalog.get("canonicas", []) if str(i.get("nome", "")) == name), None)
    if entry is None:
        # `canonicas` lista apenas agentes. Tier 0 (humano) e bots nativos do GitHub
        # vivem em `autores_sistema` na mesma fonte unica, com nome + e-mail exatos.
        sistema = next((i for i in catalog.get("autores_sistema", []) if str(i.get("nome", "")) == name), None)
        if sistema is None:
            return {"passed": False, "checked": False, "reason": "author_not_canonical"}
        aceitos = [
            str(e).strip().lower() for e in (sistema.get("emails") or [sistema.get("email", "")]) if str(e).strip()
        ]
        candidato = author_email.strip().lower()
        # Entrada iniciada por '@' casa por dominio (ex.: web UI do GitHub
        # com endereco `<id>+RaphaelVitoi@users.noreply.github.com`).
        dominio_aceito = any(aceito.startswith("@") and candidato.endswith(aceito) for aceito in aceitos)
        if candidato and aceitos and candidato not in aceitos and not dominio_aceito:
            return {
                "passed": False,
                "checked": True,
                "author": name,
                "status": "sistema",
                "reason": "system_author_email_mismatch",
            }
        return {
            "passed": True,
            "checked": True,
            "author": name,
            "status": "sistema",
            "papel": str(sistema.get("papel", "")),
            "reason": "allowed_system_author",
        }
    status = str(entry.get("status", ""))
    scope = [str(s) for s in (entry.get("allowed_scope") or [])]
    if status == "retired" or scope == ["historical_attribution_only"]:
        return {
            "passed": False,
            "checked": True,
            "author": name,
            "status": status,
            "allowed_scope": scope,
            "reason": "retired_identity_cannot_author_commits",
        }
    if status not in {"active", "standby"} or not scope:
        return {
            "passed": False,
            "checked": True,
            "author": name,
            "status": status,
            "allowed_scope": scope,
            "reason": "invalid_status_or_scope",
        }
    canonical_email = str(entry.get("email", "")).strip().lower()
    if author_email and canonical_email and author_email.strip().lower() != canonical_email:
        return {
            "passed": False,
            "checked": True,
            "author": name,
            "status": status,
            "allowed_scope": scope,
            "reason": "author_email_mismatch",
        }
    if status == "standby" and "supervised_executor" not in scope:
        return {
            "passed": False,
            "checked": True,
            "author": name,
            "status": status,
            "allowed_scope": scope,
            "reason": "standby_requires_supervised_executor_scope",
        }
    if status == "standby" and commit_message and _assinatura_field(commit_message, "supervisao") != "assistida":
        return {
            "passed": False,
            "checked": True,
            "author": name,
            "status": status,
            "allowed_scope": scope,
            "reason": "standby_requires_supervisao_assistida_trailer",
        }
    return {
        "passed": True,
        "checked": True,
        "author": name,
        "status": status,
        "allowed_scope": scope,
        "reason": "allowed",
    }


def evaluate_commit_series(catalog: Mapping[str, Any], commits: list[dict[str, str]]) -> dict[str, Any]:
    """Avalia TODOS os commits do push/PR -- nao apenas o head_commit."""
    results: list[dict[str, Any]] = []
    for commit in commits:
        res = evaluate_identity_status(
            catalog,
            str(commit.get("author", "")),
            author_email=str(commit.get("email", "")),
            commit_message=str(commit.get("message", "")),
        )
        results.append({"sha": str(commit.get("sha", ""))[:12], **res})
    failed = [r for r in results if not r["passed"]]
    return {
        "passed": bool(results) and not failed,
        "checked": len(results),
        "failed": len(failed),
        "commits": results,
    }


def _commits_from_range(
    rev_range: str,
    cwd: str | None = None,
    env: Mapping[str, str] | None = None,
    max_count: int | None = None,
) -> list[dict[str, str]]:
    """Le commits de um intervalo git (`A..B`, `HEAD~1..HEAD`, `HEAD`)."""
    fmt = "%H%x00%an%x00%ae%x00%B%x1e"
    cmd = ["git", "log"]
    if max_count is not None:
        cmd.append(f"--max-count={max_count}")
    cmd.extend([f"--format={fmt}", rev_range])
    proc = subprocess.run(
        cmd,
        cwd=cwd,
        env=dict(env) if env is not None else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if proc.returncode != 0:
        return []
    commits: list[dict[str, str]] = []
    for record in proc.stdout.split("\x1e"):
        parts = record.strip("\n").split("\x00")
        if len(parts) < 4:
            continue
        commits.append({"sha": parts[0], "author": parts[1], "email": parts[2], "message": parts[3]})
    return commits


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--audit-json", type=Path)
    ap.add_argument("--acceptances", type=Path, default=Path("data/python_cve_acceptances.json"))
    ap.add_argument("--today", type=date.fromisoformat, default=None)
    ap.add_argument("--generate-sbom", action="store_true")
    ap.add_argument("--requirements", type=Path)
    ap.add_argument("--output", type=Path)
    ap.add_argument("--commit", default="")
    ap.add_argument("--identities", type=Path, default=Path("data/agent_identities.json"))
    ap.add_argument("--author", default=None, help="Autor do commit a conferir contra status/allowed_scope")
    ap.add_argument("--author-email", default="", help="E-mail do autor; quando dado, tem de casar com o do catalogo")
    ap.add_argument("--message", default="", help="Mensagem do commit (para exigir supervisao=assistida de standby)")
    ap.add_argument(
        "--range", dest="rev_range", default=None, help="Intervalo git (A..B) com TODOS os commits a conferir"
    )
    args = ap.parse_args(argv)

    if args.rev_range is not None:
        catalog = json.loads(args.identities.read_text(encoding="utf-8"))
        rev = args.rev_range
        if rev.split("..")[0].strip("0") == "":
            rev = "HEAD~1..HEAD"  # push de branch novo: before = 0000...0
        commits = _commits_from_range(rev)
        if not commits:
            # workflow_dispatch, schedule, force-push ou historico raso: a base nao
            # resolve. Avalia APENAS o commit de HEAD (--max-count=1) -- nunca
            # `git log HEAD` sem limite, que varreria todo o historico do repo.
            commits = _commits_from_range("HEAD", max_count=1)
        if not commits:
            result = {"passed": False, "checked": 0, "reason": "empty_commit_range", "range": args.rev_range}
        else:
            result = evaluate_commit_series(catalog, commits)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["passed"] else 1

    if args.author is not None:
        catalog = json.loads(args.identities.read_text(encoding="utf-8"))
        result = evaluate_identity_status(
            catalog, args.author, author_email=args.author_email, commit_message=args.message
        )
        print(json.dumps(result, indent=2))
        return 0 if result["passed"] else 1

    if args.generate_sbom:
        if not args.requirements or not args.output:
            ap.error("--generate-sbom exige --requirements e --output")
        comps = parse_requirements(args.requirements.read_text(encoding="utf-8"))
        if not comps:
            print("SBOM vazio: nenhuma dependencia congelada encontrada", file=sys.stderr)
            return 1
        args.output.write_text(json.dumps(build_sbom(comps, args.commit), indent=2) + "\n", encoding="utf-8")
        print(f"SBOM CycloneDX 1.5 gerado: {len(comps)} componentes -> {args.output}")
        return 0

    if not args.audit_json:
        ap.error("informe --audit-json ou --generate-sbom")
    audit = json.loads(args.audit_json.read_text(encoding="utf-8"))
    report = evaluate_audit(audit, load_acceptances(args.acceptances), args.today or datetime.now(UTC).date())
    print(json.dumps(report, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
