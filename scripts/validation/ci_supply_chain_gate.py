"""Gate de cadeia de suprimentos do CI: pip-audit com aceites documentados + SBOM CycloneDX 1.5.

Uso:
    ci_supply_chain_gate.py --audit-json pip-audit.json --acceptances data/python_cve_acceptances.json
    ci_supply_chain_gate.py --generate-sbom --requirements req.txt --output sbom.json [--commit SHA]

Fail-closed: CVE reportada so passa se (pacote, versao, id) casar com um aceite
`status == "accepted"` cuja `revisar_em` ainda nao venceu. Stdlib pura.
"""

from __future__ import annotations

import argparse
from collections.abc import Mapping
from datetime import UTC, date, datetime
import json
from pathlib import Path
import re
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


def evaluate_identity_status(catalog: Mapping[str, Any], author: str = "") -> dict[str, Any]:
    """Enforce status/allowed_scope de identidades canonicas para autoria de commits."""
    name = author.strip()
    if not name:
        return {"passed": True, "checked": False, "reason": "author_unavailable"}
    entry = next((i for i in catalog.get("canonicas", []) if str(i.get("nome", "")) == name), None)
    if entry is None:
        return {"passed": True, "checked": False, "reason": "author_not_canonical"}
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
    if status == "standby" and "supervised_executor" not in scope:
        return {
            "passed": False,
            "checked": True,
            "author": name,
            "status": status,
            "allowed_scope": scope,
            "reason": "standby_requires_supervised_executor_scope",
        }
    return {
        "passed": True,
        "checked": True,
        "author": name,
        "status": status,
        "allowed_scope": scope,
        "reason": "allowed",
    }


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
    args = ap.parse_args(argv)

    if args.author is not None:
        catalog = json.loads(args.identities.read_text(encoding="utf-8"))
        result = evaluate_identity_status(catalog, args.author)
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
