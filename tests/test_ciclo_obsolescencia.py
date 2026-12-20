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
        "| `2026-12-20T15:00:00-03:00` | `reports/ARQUIVADO.md` | OBSOLETO | `archive/obsoletos/2026-12/reports/ARQUIVADO.md` | det |\n",
        encoding="utf-8",
    )
    doc = tmp_path / "reports" / "VIVO.md"
    doc.parent.mkdir(parents=True)
    doc.write_text(
        "---\nid: vivo\ntipo: registro\nescopo: Site\nautor: g\ncriado_em: 2026-12-20\n"
        "verificado: [ok]\nnao_verificado: []\n---\n\n"
        "Ver `reports/ARQUIVADO.md` e `reports/INEXISTENTE.md`.\n",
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
