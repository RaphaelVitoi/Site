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


def test_identidade_fail_closed_para_autor_ausente_ou_fora_do_catalogo() -> None:
    """Ausencia de autor nao e aprovacao: vazio e nao-canonico reprovam."""
    catalogo = json.loads((RAIZ / "data" / "agent_identities.json").read_text(encoding="utf-8"))
    vazio = gate.evaluate_identity_status(catalogo, "")
    assert vazio["passed"] is False
    assert vazio["checked"] is False
    assert vazio["reason"] == "author_unavailable"

    estranho = gate.evaluate_identity_status(catalogo, "Fulano de Tal")
    assert estranho["passed"] is False
    assert estranho["checked"] is False
    assert estranho["reason"] == "author_not_canonical"


def test_identidade_compara_email_canonico() -> None:
    catalogo = json.loads((RAIZ / "data" / "agent_identities.json").read_text(encoding="utf-8"))
    errado = gate.evaluate_identity_status(catalogo, "Tinsel Alpha Free", author_email="raphavitoi@gmail.com")
    assert errado["passed"] is False
    assert errado["reason"] == "author_email_mismatch"

    certo = gate.evaluate_identity_status(catalogo, "Tinsel Alpha Free", author_email="noreply@opencode.ai")
    assert certo["passed"] is True


def test_standby_exige_supervisao_assistida_no_trailer() -> None:
    catalogo = json.loads((RAIZ / "data" / "agent_identities.json").read_text(encoding="utf-8"))
    base = "Assinatura: Tinsel Alpha Free [Tier 1] -- modelo=tinsel-alpha-free condutor=opencode"
    automatizada = gate.evaluate_identity_status(
        catalogo, "Tinsel Alpha Free", commit_message=f"{base} supervisao=automatizada"
    )
    assert automatizada["passed"] is False
    assert automatizada["reason"] == "standby_requires_supervisao_assistida_trailer"

    assistida = gate.evaluate_identity_status(
        catalogo, "Tinsel Alpha Free", commit_message=f"{base} supervisao=assistida"
    )
    assert assistida["passed"] is True


def test_serie_de_commits_reprova_se_qualquer_um_for_irregular() -> None:
    catalogo = json.loads((RAIZ / "data" / "agent_identities.json").read_text(encoding="utf-8"))
    commits = [
        {"sha": "a" * 40, "author": "Gemini 4 Helium", "email": "noreply@google.com", "message": "ok"},
        {"sha": "b" * 40, "author": "Fulano de Tal", "email": "x@y.z", "message": "irregular"},
        {
            "sha": "c" * 40,
            "author": "Tinsel Alpha Free",
            "email": "noreply@opencode.ai",
            "message": "Assinatura: Tinsel Alpha Free [Tier 1] -- supervisao=assistida",
        },
    ]
    serie = gate.evaluate_commit_series(catalogo, commits)
    assert serie["passed"] is False
    assert serie["checked"] == 3
    assert serie["failed"] == 1

    only_good = gate.evaluate_commit_series(catalogo, [commits[0], commits[2]])
    assert only_good["passed"] is True


def test_cli_range_le_commits_do_repositorio_temporario(tmp_path: Path) -> None:
    import os
    import subprocess

    # Repo temporario isolado de QUALQUER GIT_* herdado do hook/suite (GIT_DIR,
    # GIT_INDEX_FILE, GIT_CONFIG_PARAMETERS, ...): sem isso o teste e sensivel a
    # variaveis exportadas pelo pre-commit e reprova so na corrida do gate.
    ambiente = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}

    def git(*args: str) -> None:
        subprocess.run(
            ["git", "-c", "user.name=Test", "-c", "user.email=test@local", *args],
            cwd=tmp_path,
            env=ambiente,
            check=True,
            capture_output=True,
        )

    git("init", "-q")
    (tmp_path / "a.txt").write_text("1\n", encoding="utf-8")
    git("add", "a.txt")
    git("commit", "-q", "-m", "Assinatura: Gemini 4 Helium [Tier 1] -- supervisao=assistida")
    (tmp_path / "a.txt").write_text("2\n", encoding="utf-8")
    git("add", "a.txt")
    git("commit", "-q", "-m", "Assinatura: Fulano de Tal [Tier 1] -- supervisao=assistida")

    commits = gate._commits_from_range("HEAD~1..HEAD", cwd=str(tmp_path), env=ambiente)
    assert len(commits) == 1
    serie = gate.evaluate_commit_series(
        json.loads((RAIZ / "data" / "agent_identities.json").read_text(encoding="utf-8")), commits
    )
    assert serie["passed"] is False


def test_autores_de_sistema_tier0_e_dependabot_sao_permitidos() -> None:
    """`canonicas` lista so agentes; Tier 0 humano e Dependabot moram em `autores_sistema`."""
    catalogo = json.loads((RAIZ / "data" / "agent_identities.json").read_text(encoding="utf-8"))
    tier0 = gate.evaluate_identity_status(catalogo, "Raphael Vitoi", author_email="raphavitoi@gmail.com")
    assert tier0["passed"] is True
    assert tier0["reason"] == "allowed_system_author"
    assert tier0["status"] == "sistema"
    # Edits pela web UI do GitHub usam @users.noreply.github.com; historico antigo, raphael@vitoi.com.
    for email in ("raphael@vitoi.com", "123456+RaphaelVitoi@users.noreply.github.com"):
        assert gate.evaluate_identity_status(catalogo, "Raphael Vitoi", author_email=email)["passed"] is True
    tier0_errado = gate.evaluate_identity_status(catalogo, "Raphael Vitoi", author_email="outro@exemplo.com")
    assert tier0_errado["passed"] is False
    assert tier0_errado["reason"] == "system_author_email_mismatch"

    dep = gate.evaluate_identity_status(
        catalogo, "dependabot[bot]", author_email="49699333+dependabot[bot]@users.noreply.github.com"
    )
    assert dep["passed"] is True
    assert dep["reason"] == "allowed_system_author"

    dep_errado = gate.evaluate_identity_status(catalogo, "dependabot[bot]", author_email="raphavitoi@gmail.com")
    assert dep_errado["passed"] is False
    assert dep_errado["reason"] == "system_author_email_mismatch"

    # Nome de agente nao pode usar o e-mail do Tier 0 para burlar a checagem.
    agente = gate.evaluate_identity_status(catalogo, "Tinsel Alpha Free", author_email="raphavitoi@gmail.com")
    assert agente["passed"] is False
    assert agente["reason"] == "author_email_mismatch"


def test_fallback_de_range_avalia_apenas_o_head_e_nao_o_historico(tmp_path: Path, monkeypatch) -> None:
    """Quando a base nao resolve, o fallback e `--max-count=1 HEAD`, nunca `git log HEAD`."""
    import os
    import subprocess

    ambiente = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}

    def git(*args: str) -> None:
        subprocess.run(
            ["git", "-c", "user.name=Test", "-c", "user.email=test@local", *args],
            cwd=tmp_path,
            env=ambiente,
            check=True,
            capture_output=True,
        )

    git("init", "-q")
    autores = (
        ("google-labs-jules[bot]", "noreply@test.local"),
        ("Fulano de Tal", "noreply@test.local"),
        ("Gemini 4 Helium", "noreply@google.com"),
    )
    for idx, (autor, email) in enumerate(autores):
        (tmp_path / "a.txt").write_text(f"{idx}\n", encoding="utf-8")
        git("add", "a.txt")
        git("commit", "-q", "-m", f"commit {idx}", "--author", f"{autor} <{email}>")

    head = gate._commits_from_range("HEAD", cwd=str(tmp_path), env=ambiente, max_count=1)
    assert len(head) == 1
    assert head[0]["author"] == "Gemini 4 Helium"

    monkeypatch.chdir(tmp_path)
    identidades = str(RAIZ / "data" / "agent_identities.json")
    zeros = "0" * 40
    assert gate.main(["--identities", identidades, "--range", f"{zeros}..{zeros}"]) == 0
    assert gate.main(["--identities", identidades, "--range", "base-inexistente..HEAD"]) == 0
