"""Gate pip-audit com aceites, SBOM CycloneDX 1.5 e catalogo de identidades enriquecido."""

from __future__ import annotations

from datetime import date
import json
from pathlib import Path

from scripts.validation import ci_supply_chain_gate as gate

RAIZ = Path(__file__).resolve().parent.parent
ACEITES = RAIZ / "data" / "python_cve_acceptances.json"
HOJE = date(2026, 12, 31)


def _audit(name: str, version: str, vid: str, aliases: list[str] | None = None) -> dict:
    return {"dependencies": [{"name": name, "version": version, "vulns": [{"id": vid, "aliases": aliases or []}]}]}


def test_cve_aceita_passa() -> None:
    rep = gate.evaluate_audit(_audit("Pillow", "13.0.0", "CVE-2026-137940"), gate.load_acceptances(ACEITES), HOJE)
    assert rep["passed"] is True
    assert rep["accepted_cves"] == ["pillow==13.0.0:CVE-2026-137940"]


def test_cve_por_alias_casa_com_aceite() -> None:
    rep = gate.evaluate_audit(
        _audit("pillow", "13.0.0", "GHSA-rr9w-vmjp-9cg9", ["CVE-2026-137940"]), gate.load_acceptances(ACEITES), HOJE
    )
    assert rep["passed"] is True


def test_cve_nova_reprova_fail_closed() -> None:
    rep = gate.evaluate_audit(_audit("requests", "2.0.0", "CVE-2099-1"), gate.load_acceptances(ACEITES), HOJE)
    assert rep["passed"] is False
    assert rep["unaccepted_cves"] == ["requests==2.0.0:CVE-2099-1"]


def test_versao_diferente_expira_o_aceite() -> None:
    rep = gate.evaluate_audit(_audit("pillow", "13.0.1", "CVE-2026-137940"), gate.load_acceptances(ACEITES), HOJE)
    assert rep["passed"] is False


def test_aceite_vencido_reprova() -> None:
    rep = gate.evaluate_audit(
        _audit("pillow", "13.0.0", "CVE-2026-137940"), gate.load_acceptances(ACEITES), date(2027, 2, 1)
    )
    assert rep["passed"] is False
    assert rep["expired_acceptances"] == ["pillow==13.0.0:CVE-2026-137940"]


def test_sbom_cyclonedx_15(tmp_path: Path) -> None:
    req = tmp_path / "r.txt"
    req.write_text("# c\nNumPy==2.1.0\nfoo_bar[x]==1.2 ; python_version>'3'\n-e .\n", encoding="utf-8")
    out = tmp_path / "sbom.json"
    assert gate.main(["--generate-sbom", "--requirements", str(req), "--output", str(out), "--commit", "abc"]) == 0
    doc = json.loads(out.read_text(encoding="utf-8"))
    assert doc["bomFormat"] == "CycloneDX"
    assert doc["specVersion"] == "1.5"
    assert doc["serialNumber"].startswith("urn:uuid:")
    assert [c["purl"] for c in doc["components"]] == ["pkg:pypi/foo-bar@1.2", "pkg:pypi/numpy@2.1.0"]


def test_sbom_vazio_reprova(tmp_path: Path) -> None:
    req = tmp_path / "r.txt"
    req.write_text("# nada\n", encoding="utf-8")
    assert gate.main(["--generate-sbom", "--requirements", str(req), "--output", str(tmp_path / "o.json")]) == 1


def test_auditoria_vazia_reprova_fail_closed(tmp_path: Path) -> None:
    for payload in ({}, {"dependencies": []}):
        rep = gate.evaluate_audit(payload, {}, HOJE)
        assert rep["passed"] is False
        assert rep["empty_audit"] is True
    empty = tmp_path / "empty.json"
    empty.write_text(json.dumps({"dependencies": []}), encoding="utf-8")
    assert gate.main(["--audit-json", str(empty), "--acceptances", str(ACEITES), "--today", "2026-12-31"]) == 1


def test_cli_audit_json_exit_codes(tmp_path: Path) -> None:
    ok = tmp_path / "ok.json"
    ok.write_text(
        json.dumps({"dependencies": [{"name": "requests", "version": "2.34.2", "vulns": []}]}), encoding="utf-8"
    )
    assert gate.main(["--audit-json", str(ok), "--acceptances", str(ACEITES), "--today", "2026-12-31"]) == 0
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(_audit("x", "1", "CVE-9")), encoding="utf-8")
    assert gate.main(["--audit-json", str(bad), "--acceptances", str(ACEITES), "--today", "2026-12-31"]) == 1


def test_identidades_tem_status_e_escopo_validos() -> None:
    canonicas = json.loads((RAIZ / "data" / "agent_identities.json").read_text(encoding="utf-8"))["canonicas"]
    assert canonicas
    for ident in canonicas:
        assert ident["status"] in {"active", "standby", "retired"}, ident["nome"]
        assert ident["allowed_scope"], ident["nome"]
        assert all(isinstance(s, str) and s for s in ident["allowed_scope"]), ident["nome"]


def test_enforcement_de_status_e_allowed_scope_do_autor() -> None:
    catalogo = json.loads((RAIZ / "data" / "agent_identities.json").read_text(encoding="utf-8"))
    retired = gate.evaluate_identity_status(catalogo, "google-labs-jules[bot]")
    assert retired["passed"] is False
    assert retired["reason"] == "retired_identity_cannot_author_commits"

    standby = gate.evaluate_identity_status(catalogo, "Tinsel Alpha Free")
    assert standby["passed"] is True
    assert standby["status"] == "standby"

    sem_supervisao = gate.evaluate_identity_status(
        {"canonicas": [{"nome": "X", "status": "standby", "allowed_scope": ["solo"]}]}, "X"
    )
    assert sem_supervisao["passed"] is False
    assert sem_supervisao["reason"] == "standby_requires_supervised_executor_scope"

    assert gate.evaluate_identity_status(catalogo, "")["checked"] is False
    assert (
        gate.main(["--identities", str(RAIZ / "data" / "agent_identities.json"), "--author", "Tinsel Alpha Free"]) == 0
    )
    assert (
        gate.main(["--identities", str(RAIZ / "data" / "agent_identities.json"), "--author", "google-labs-jules[bot]"])
        == 1
    )
