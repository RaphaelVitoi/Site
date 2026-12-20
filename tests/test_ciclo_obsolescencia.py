"""Testes do ciclo automatizado de obsolescencia, lapide canonica e retencao 7d."""

from __future__ import annotations

from datetime import date
from pathlib import Path
import sys

import pytest

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from scripts.ops import ciclo_obsolescencia as co  # noqa: E402
from scripts.ops import record_gate  # noqa: E402


def test_registrar_na_lapide_e_idempotente_e_uma_linha(tmp_path):
    lapide = tmp_path / "LAPIDE.md"
    lapide.write_text(
        "| Data/Hora | Item | Motivo | Destino | Motor |\n| :--- | :--- | :--- | :--- | :--- |\n", "utf-8"
    )

    ok1 = co.registrar_na_lapide(
        "reports/OLD.md",
        "OBSOLETO | legado\nquebra",
        "archive/obsoletos/2026-12/reports/OLD.md",
        motor="deterministico-n0",
        lapide_path=lapide,
        ts_iso="2026-12-20T15:00:00-03:00",
    )
    ok2 = co.registrar_na_lapide(
        "reports/OLD.md",
        "duplicata",
        "PURGADO",
        lapide_path=lapide,
        ts_iso="2026-12-20T15:01:00-03:00",
    )
    assert ok1 is True
    assert ok2 is False
    linhas = lapide.read_text(encoding="utf-8").splitlines()
    assert len(linhas) == 3
    assert linhas[2].startswith("| `2026-12-20T15:00:00-03:00` | `reports/OLD.md` |")
    assert "\n" not in linhas[2]


def test_retencao_7_dias_separa_arquivar_e_reter(tmp_path, monkeypatch):
    hoje = date(2026, 12, 20)
    lapide = tmp_path / "docs" / "governanca" / "LAPIDE_OBSOLESCENCIA.md"
    lapide.parent.mkdir(parents=True)
    lapide.write_text(
        "| Data/Hora | Item | Motivo | Destino | Motor |\n| :--- | :--- | :--- | :--- | :--- |\n", "utf-8"
    )
    (tmp_path / "reports").mkdir()
    for nome in ("OLD.md", "NEW.md", "SUP_OLD.md", "SUP_NEW.md"):
        (tmp_path / "reports" / nome).write_text("corpo\n", encoding="utf-8")

    indice_fake = {
        "registros": [
            {"id": "old", "arquivo": "reports/OLD.md", "estado": "OBSOLETO", "supersede": None},
            {"id": "new", "arquivo": "reports/NEW.md", "estado": "OBSOLETO", "supersede": None},
            {
                "id": "sup-old",
                "arquivo": "reports/SUP_OLD-2026-12-13.md",
                "estado": "VIGENTE",
                "supersede": ["old"],
            },
            {
                "id": "sup-new",
                "arquivo": "reports/SUP_NEW-2026-12-14.md",
                "estado": "VIGENTE",
                "supersede": ["new"],
            },
        ],
        "sem_frontmatter": [],
    }
    monkeypatch.setattr(co.record_index, "construir", lambda *a, **k: indice_fake)

    res = co.executar_ciclo(raiz=tmp_path, hoje=hoje, aplicar=True, lapide_path=lapide)
    assert [x["item"] for x in res["obsoletos_arquivar"]] == ["reports/OLD.md"]
    assert [x["item"] for x in res["obsoletos_retidos_7d"]] == ["reports/NEW.md"]
    assert not (tmp_path / "reports" / "OLD.md").exists()
    assert (tmp_path / "archive" / "obsoletos" / "2026-12" / "reports" / "OLD.md").is_file()
    assert (tmp_path / "reports" / "NEW.md").is_file()
    assert "`reports/OLD.md`" in lapide.read_text(encoding="utf-8")


def test_classificacao_sem_frontmatter_respeita_regras_e_s1(monkeypatch):
    acao, _, _ = co._classificar_sem_frontmatter("docs/GUIA.md")
    assert acao == "RECLASSIFICAR_VIGENTE"

    acao, _, _ = co._classificar_sem_frontmatter("reports/agent-calibration/daily/2026-12-19.md")
    assert acao == "RECLASSIFICAR_VIGENTE"

    acao, _, _ = co._classificar_sem_frontmatter("reports/orca-team-test-2026-12-08/x.md")
    assert acao == "ARQUIVAR"

    monkeypatch.setattr(co, "_avaliar_s1", lambda *a, **k: ("KEEP", "gemini-decision-2"))
    acao, motivo, motor = co._classificar_sem_frontmatter("reports/LEGADO-2026-09-01.md", triar_s1=True)
    assert acao == "RECLASSIFICAR_VIGENTE"
    assert motor == "gemini-decision-2"
    assert "gemini-decision-2" in motivo


def test_record_gate_isenta_caminho_registrado_na_lapide(tmp_path, monkeypatch):
    lapide = tmp_path / "docs" / "governanca" / "LAPIDE_OBSOLESCENCIA.md"
    lapide.parent.mkdir(parents=True)
    lapide.write_text(
        "| `2026-12-20T15:00:00-03:00` | `reports/ARQUIVADO.md` | OBSOLETO | `archive/obsoletos/2026-12/reports/ARQUIVADO.md` | det |\n"
        "| `2026-12-20T17:48:00-03:00` | `skills/sub-arquivado` | submodulo arquivado | ARQUIVADO_GITHUB | curadoria-i8 |\n",
        encoding="utf-8",
    )
    doc = tmp_path / "reports" / "VIVO.md"
    doc.parent.mkdir(parents=True)
    doc.write_text(
        "---\nid: vivo\ntipo: registro\nescopo: Site\nautor: g\ncriado_em: 2026-12-20\n"
        "verificado: [ok]\nnao_verificado: []\n---\n\n"
        "Ver `reports/ARQUIVADO.md`, `skills/sub-arquivado/src/a.ts` e `reports/INEXISTENTE.md`.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(
        record_gate,
        "texto_como_vai_ao_commit",
        lambda rel: (tmp_path / rel).read_text(encoding="utf-8") if (tmp_path / rel).is_file() else None,
    )
    mortas = record_gate.referencias_mortas_em_lote(["reports/VIVO.md"])
    assert mortas == {"reports/VIVO.md": ["reports/INEXISTENTE.md"]}


def test_cli_registrar_obsoleto(tmp_path, monkeypatch, capsys):
    lapide = tmp_path / "docs" / "governanca" / "LAPIDE_OBSOLESCENCIA.md"
    lapide.parent.mkdir(parents=True)
    lapide.write_text(
        "| Data/Hora | Item | Motivo | Destino | Motor |\n| :--- | :--- | :--- | :--- | :--- |\n", "utf-8"
    )
    monkeypatch.setattr(co, "RAIZ", tmp_path)
    rc = co.main(
        [
            "--registrar-obsoleto",
            "scripts/legacy.py",
            "--motivo",
            "substituido por v2",
            "--destino",
            "PURGADO",
            "--motor",
            "gemini-decision-2",
        ]
    )
    assert rc == 0
    assert "registrado" in capsys.readouterr().out
    assert "`scripts/legacy.py`" in lapide.read_text(encoding="utf-8")
    assert pytest.approx(7) == co.RETENCAO_OBSOLETO_DIAS


def test_rotacionar_memorias_abaixo_do_limiar_fica_intacto(tmp_path):
    mem = tmp_path / ".claude" / "agent-memory" / "alpha" / "MEMORY.md"
    mem.parent.mkdir(parents=True)
    conteudo = (
        "# Memoria\n\n## Cronologia destilada\n\n### 2026-12-01 - antiga\n- detalhe\n\n### 2026-12-19 - recente\n- ok\n"
    )
    mem.write_text(conteudo, encoding="utf-8")
    lapide = tmp_path / "docs" / "governanca" / "LAPIDE_OBSOLESCENCIA.md"
    lapide.parent.mkdir(parents=True)
    lapide.write_text(
        "| Data/Hora | Item | Motivo | Destino | Motor |\n| :--- | :--- | :--- | :--- | :--- |\n", "utf-8"
    )

    res = co.rotacionar_memorias_agentes(
        raiz=tmp_path,
        hoje=date(2026, 12, 20),
        aplicar=True,
        teto_chars=20000,
        lapide_path=lapide,
    )
    assert res == []
    assert mem.read_text(encoding="utf-8") == conteudo


def test_rotacionar_memorias_acima_do_limiar_e_idempotente(tmp_path):
    mem = tmp_path / ".claude" / "agent-memory" / "alpha" / "MEMORY.md"
    mem.parent.mkdir(parents=True)
    bloco_antigo = "- " + ("x" * 180) + "\n"
    conteudo = (
        "---\ntitle: alpha\n---\n\n# Memoria\n\n## Licoes permanentes\n\n- regra fixa\n\n"
        "## Cronologia destilada\n\n"
        f"### 2026-12-10 - antiga\n{bloco_antigo}\n"
        "### 2026-12-13 - limite 7d\n- detalhe 7d\n\n"
        "### 2026-12-14 - recente 6d\n- fica\n\n"
        "### 2026-12-20 - hoje\n- fica hoje\n"
    )
    mem.write_text(conteudo, encoding="utf-8")
    lapide = tmp_path / "docs" / "governanca" / "LAPIDE_OBSOLESCENCIA.md"
    lapide.parent.mkdir(parents=True)
    lapide.write_text(
        "| Data/Hora | Item | Motivo | Destino | Motor |\n| :--- | :--- | :--- | :--- | :--- |\n", "utf-8"
    )

    res1 = co.rotacionar_memorias_agentes(
        raiz=tmp_path,
        hoje=date(2026, 12, 20),
        aplicar=True,
        teto_chars=300,
        limiar_pct=0.75,
        retencao_dias=7,
        lapide_path=lapide,
    )
    assert len(res1) == 1
    assert res1[0]["secoes_rotacionadas"] == 2
    assert res1[0]["chars_depois"] < res1[0]["chars_antes"]

    novo = mem.read_text(encoding="utf-8")
    assert "## Licoes permanentes" in novo
    assert "### 2026-12-14 - recente 6d" in novo
    assert "### 2026-12-20 - hoje" in novo
    assert "### 2026-12-10 - antiga" not in novo
    assert "### 2026-12-13 - limite 7d" not in novo
    assert "> Cronologia rotacionada (>7d): `archive/obsoletos/agent-memory/alpha/`" in novo

    cofre = tmp_path / "archive" / "obsoletos" / "agent-memory" / "alpha" / "MEMORY-2026-12.md"
    assert cofre.is_file()
    arq_txt = cofre.read_text(encoding="utf-8")
    assert "### 2026-12-10 - antiga" in arq_txt
    assert bloco_antigo.strip() in arq_txt
    assert "### 2026-12-13 - limite 7d" in arq_txt

    lapide_linhas = lapide.read_text(encoding="utf-8").splitlines()
    assert len(lapide_linhas) == 3
    assert "auto-rotacao-hac" in lapide_linhas[2]

    # Idempotencia: segunda execucao nao altera arquivo nem duplica cofre/lapide
    res2 = co.rotacionar_memorias_agentes(
        raiz=tmp_path,
        hoje=date(2026, 12, 20),
        aplicar=True,
        teto_chars=300,
        limiar_pct=0.75,
        retencao_dias=7,
        lapide_path=lapide,
    )
    assert res2 == []
    assert cofre.read_text(encoding="utf-8") == arq_txt
    assert len(lapide.read_text(encoding="utf-8").splitlines()) == 3
    assert co._anexar_secoes_rotacionadas(cofre, "alpha", "2026-12", ["### 2026-12-10 - antiga\n- dup\n"]) == 0
