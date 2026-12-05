"""Contrato do auditor local do lastro de calibracao.

O que estes testes travam nao e o texto do relatorio -- e a regra que justificou o
script: **o instrumento que le o lastro nao pode morar no fornecedor**, e um lastro
que nao pode ser lido nunca vira relatorio vazio.

Contexto medido em 2026-12-05: o lastro `.json` foi gravado todo dia ate 2026-12-04
23:59, mas a auditoria `.md` parou em 2026-12-02 porque so existia na plataforma do
Codex. O sinal da malha estava correto; faltava o instrumento.
"""

from __future__ import annotations

from datetime import date
import json
from pathlib import Path

import pytest

from scripts.ops import auditar_calibracao


@pytest.fixture(name="ambiente")
def fixture_ambiente(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, Path]:
    """Diario e ledger isolados, sem tocar o lastro real do repositorio."""
    diario = tmp_path / "daily"
    diario.mkdir()
    ledger = tmp_path / "feedback-ledger.jsonl"
    monkeypatch.setattr(auditar_calibracao, "DIARIO", diario)
    monkeypatch.setattr(auditar_calibracao, "LEDGER", ledger)
    return diario, ledger


def gravar_lastro(diario: Path, dia: str, **campos: object) -> None:
    """Lastro diario no schema v4, com os campos que o auditor consome."""
    base: dict[str, object] = {
        "schema_version": "agent-calibration-evidence/v4",
        "date": dia,
        "sessoes_com_feedback": ["sessao-a", "sessao-b"],
        "sessoes_com_feedback_count": 2,
        "sessoes_faltantes": 1,
        "calibration_planning_permitted": False,
        "eligible_feedback_count": 2,
        "score_mean": 9.9,
        "score_min": 9.8,
        "score_max": 10.0,
        "evidence_gate": {"minimum_distinct_sessions": 3},
    }
    base.update(campos)
    (diario / f"{dia}.json").write_text(json.dumps(base), encoding="utf-8")


def gravar_ledger(
    caminho: Path,
    quebrar_em: int | None = None,
    schema: str = "agent-calibration-ledger/v1",
) -> None:
    """Ledger encadeado de tres registros, com quebra opcional numa sequencia."""
    registros = [
        {
            "schema_version": schema,
            "sequence": 107,
            "record_type": "calibration",
            "recorded_at": "2026-12-01T14:14:37-03:00",
            "calibration_id": "03c803a1-2153-4a08-a915-dd2f26b08710",
            "previous_hash": "a" * 64,
            "record_hash": "b" * 64,
        },
        {
            "schema_version": schema,
            "sequence": 108,
            "record_type": "feedback",
            "recorded_at": "2026-12-02T04:04:00-03:00",
            "score": 9.8,
            "previous_hash": "b" * 64,
            "record_hash": "c" * 64,
        },
        {
            "schema_version": schema,
            "sequence": 109,
            "record_type": "feedback",
            "recorded_at": "2026-12-02T04:04:45-03:00",
            "score": 10.0,
            "previous_hash": "c" * 64,
            "record_hash": "d" * 64,
        },
    ]
    if quebrar_em is not None:
        for registro in registros:
            if registro["sequence"] == quebrar_em:
                registro["previous_hash"] = "0" * 64
    caminho.write_text("\n".join(json.dumps(r) for r in registros) + "\n", encoding="utf-8")


def test_auditoria_declara_o_veredito_do_portao(ambiente: tuple[Path, Path]) -> None:
    """Portao fechado em 2 de 3: o relatorio diz 'dados insuficientes', nao inventa calibracao."""
    diario, ledger = ambiente
    gravar_lastro(diario, "2026-12-04")
    gravar_ledger(ledger)

    codigo = auditar_calibracao.main(["--data", "2026-12-04", "--autor", "DeepSeek V4.1 Flash", "--escrever"])

    assert codigo == 0
    texto = (diario / f"{date.today().isoformat()}.md").read_text(encoding="utf-8")
    assert "dados insuficientes -- nenhuma calibracao planejada" in texto
    assert "2 de 3 sessoes distintas elegiveis" in texto
    assert "sessao-a" in texto
    assert "sessao-b" in texto
    assert "seq 107" in texto
    # Autor e data local no frontmatter: registro sem proveniencia nao e registro.
    assert "autor: 'DeepSeek V4.1 Flash'" in texto
    assert f"data_local: {date.today().isoformat()}" in texto


def test_portao_aberto_muda_o_veredito(ambiente: tuple[Path, Path]) -> None:
    """Portao aberto nao e calibracao feita: o texto diz que ha base para planejar."""
    diario, ledger = ambiente
    gravar_lastro(
        diario,
        "2026-12-04",
        calibration_planning_permitted=True,
        sessoes_faltantes=0,
        sessoes_com_feedback=["a", "b", "c"],
        sessoes_com_feedback_count=3,
    )
    gravar_ledger(ledger)

    auditar_calibracao.main(["--data", "2026-12-04", "--autor", "x", "--escrever"])

    texto = (diario / f"{date.today().isoformat()}.md").read_text(encoding="utf-8")
    assert "portao ABERTO" in texto
    assert "dados insuficientes" not in texto


def test_sem_lastro_nao_escreve_relatorio(ambiente: tuple[Path, Path]) -> None:
    """Falha fechado: ausencia de lastro nao vira .md vazio."""
    diario, ledger = ambiente
    gravar_ledger(ledger)

    codigo = auditar_calibracao.main(["--autor", "x", "--escrever"])

    assert codigo == 1
    assert list(diario.glob("*.md")) == []


def test_schema_desconhecido_falha_fechado(ambiente: tuple[Path, Path]) -> None:
    """Schema que o auditor nao conhece nao pode ser lido como lastro valido."""
    diario, ledger = ambiente
    (diario / "2026-12-04.json").write_text(json.dumps({"schema_version": "outro-formato/v1"}), encoding="utf-8")
    gravar_ledger(ledger)

    assert auditar_calibracao.main(["--data", "2026-12-04", "--autor", "x", "--escrever"]) == 1
    assert list(diario.glob("*.md")) == []


def test_quebra_de_encadeamento_e_declarada_e_muda_o_codigo(ambiente: tuple[Path, Path]) -> None:
    """Ledger com costura quebrada: relatorio sai, mas o achado e declarado e o codigo e 2."""
    diario, ledger = ambiente
    gravar_lastro(diario, "2026-12-04")
    gravar_ledger(ledger, quebrar_em=109)

    codigo = auditar_calibracao.main(["--data", "2026-12-04", "--autor", "x", "--escrever"])

    assert codigo == 2
    texto = (diario / f"{date.today().isoformat()}.md").read_text(encoding="utf-8")
    assert "Quebra de encadeamento nas sequencias [109]" in texto


def test_ledger_ilegivel_nao_escreve_relatorio(ambiente: tuple[Path, Path]) -> None:
    """Linha corrompida no ledger e falha de leitura, nao 'zero eventos'."""
    diario, ledger = ambiente
    gravar_lastro(diario, "2026-12-04")
    ledger.write_text("{isto nao e json\n", encoding="utf-8")

    assert auditar_calibracao.main(["--data", "2026-12-04", "--autor", "x", "--escrever"]) == 1
    assert list(diario.glob("*.md")) == []


def test_schema_de_ledger_desconhecido_falha_fechado(ambiente: tuple[Path, Path]) -> None:
    """Schema de ledger que o auditor nao conhece nao e interpretado por otimismo.

    O ledger real tem 110 registros, todos `agent-calibration-ledger/v1`. Um v2
    exige leitor novo; ler assim mesmo produziria numeros plausiveis e falsos.
    """
    diario, ledger = ambiente
    gravar_lastro(diario, "2026-12-04")
    gravar_ledger(ledger, schema="agent-calibration-ledger/v2")

    assert auditar_calibracao.main(["--data", "2026-12-04", "--autor", "x", "--escrever"]) == 1
    assert list(diario.glob("*.md")) == []


def test_escrever_sem_autor_e_rejeitado(ambiente: tuple[Path, Path]) -> None:
    """Sem identidade declarada nao ha registro: o argparse recusa antes de escrever."""
    diario, ledger = ambiente
    gravar_lastro(diario, "2026-12-04")
    gravar_ledger(ledger)

    with pytest.raises(SystemExit):
        auditar_calibracao.main(["--escrever"])
    assert list(diario.glob("*.md")) == []
