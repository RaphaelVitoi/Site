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
    texto = (diario / "2026-12-04.md").read_text(encoding="utf-8")
    assert "dados insuficientes -- nenhuma calibracao planejada" in texto
    assert "2 de 3 sessoes distintas elegiveis" in texto
    assert "sessao-a" in texto
    assert "sessao-b" in texto
    assert "seq 107" in texto
    # Autor e data local no frontmatter: registro sem proveniencia nao e registro.
    assert "autor: 'DeepSeek V4.1 Flash'" in texto
    assert "data_local: 2026-12-04" in texto
    assert "id: agent-calibration-daily-2026-12-04" in texto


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

    texto = (diario / "2026-12-04.md").read_text(encoding="utf-8")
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
    texto = (diario / "2026-12-04.md").read_text(encoding="utf-8")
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


def test_auditoria_retroativa_grava_o_md_do_dia_auditado(ambiente: tuple[Path, Path]) -> None:
    """--data AAAA-MM-DD reaudita o lastro daquele dia e grava <dia>.md, sem tocar o .md de hoje.

    Regressao de 2026-12-17: o backfill da tarefa gerou 2026-12-16.json reconstruido
    sem .md proprio; auditar sob demanda precisa escrever o arquivo da data pedida,
    e nao sobrescrever o relatorio do dia corrente.
    """
    diario, ledger = ambiente
    gravar_lastro(diario, "2026-12-04")
    gravar_lastro(diario, "2026-12-05")
    gravar_ledger(ledger)
    hoje_md = diario / f"{date.today().isoformat()}.md"
    hoje_md.write_text("relatorio do dia corrente\n", encoding="utf-8")

    codigo = auditar_calibracao.main(["--data", "2026-12-04", "--autor", "x", "--escrever"])

    assert codigo == 0
    assert (diario / "2026-12-04.md").is_file()
    assert "lastro de 2026-12-04" in (diario / "2026-12-04.md").read_text(encoding="utf-8")
    if date.today().isoformat() != "2026-12-04":
        assert hoje_md.read_text(encoding="utf-8") == "relatorio do dia corrente\n"


def test_auditoria_retroativa_ignora_relatorios_posteriores_ao_dia_auditado(ambiente: tuple[Path, Path]) -> None:
    """A corte de eventos de um dia passado usa o relatorio anterior a ele, nao um futuro."""
    diario, ledger = ambiente
    gravar_lastro(diario, "2026-12-04")
    gravar_ledger(ledger)
    (diario / "2026-12-03.md").write_text("auditoria anterior\n", encoding="utf-8")
    (diario / "2026-12-17.md").write_text("auditoria posterior\n", encoding="utf-8")

    auditar_calibracao.main(["--data", "2026-12-04", "--autor", "x", "--escrever"])

    texto = (diario / "2026-12-04.md").read_text(encoding="utf-8")
    assert "ultima auditoria escrita (2026-12-03)" in texto
    assert "2026-12-17" not in texto


def test_sem_data_audita_o_lastro_mais_recente_na_data_corrente(ambiente: tuple[Path, Path]) -> None:
    """Disparo diario sem --data continua escrevendo o .md de hoje sobre o lastro mais recente."""
    diario, ledger = ambiente
    hoje = date.today().isoformat()
    gravar_lastro(diario, hoje)
    gravar_ledger(ledger)

    codigo = auditar_calibracao.main(["--autor", "x", "--escrever"])

    assert codigo == 0
    texto = (diario / f"{hoje}.md").read_text(encoding="utf-8")
    assert f"id: agent-calibration-daily-{hoje}" in texto
    assert f"lastro de {hoje}" in texto


def test_escrever_sem_autor_e_rejeitado(ambiente: tuple[Path, Path]) -> None:
    """Sem identidade declarada nao ha registro: o argparse recusa antes de escrever."""
    diario, ledger = ambiente
    gravar_lastro(diario, "2026-12-04")
    gravar_ledger(ledger)

    with pytest.raises(SystemExit):
        auditar_calibracao.main(["--escrever"])
    assert list(diario.glob("*.md")) == []


def test_resolver_diario_env_irmao_e_fallback_local(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Precedencia: NEXUS_PRIVATE_REPORTS_DIR -> irmao relatorios/ -> fallback local."""
    raiz_fake = tmp_path / "Site"
    local = raiz_fake / "reports" / "agent-calibration" / "daily"
    local.mkdir(parents=True)
    (local / "2026-12-29.json").write_text("{}", encoding="utf-8")

    # Sem env nem irmao: fallback local
    monkeypatch.delenv("NEXUS_PRIVATE_REPORTS_DIR", raising=False)
    assert auditar_calibracao.resolver_diario(raiz_fake, para_leitura=False) == local

    # Com irmao relatorios/: escrita vai para privado; leitura sem .json cai para local
    priv_dir = tmp_path / "relatorios" / "site-ops" / "agent-calibration" / "daily"
    (tmp_path / "relatorios").mkdir()
    assert auditar_calibracao.resolver_diario(raiz_fake, para_leitura=False) == priv_dir
    assert auditar_calibracao.resolver_diario(raiz_fake, para_leitura=True) == local

    # Quando privado tem .json, leitura prefere o privado
    priv_dir.mkdir(parents=True)
    (priv_dir / "2026-12-29.json").write_text("{}", encoding="utf-8")
    assert auditar_calibracao.resolver_diario(raiz_fake, para_leitura=True) == priv_dir

    # NEXUS_PRIVATE_REPORTS_DIR tem precedencia maxima
    env_root = tmp_path / "custom-priv"
    monkeypatch.setenv("NEXUS_PRIVATE_REPORTS_DIR", str(env_root))
    assert (
        auditar_calibracao.resolver_diario(raiz_fake, para_leitura=False)
        == env_root / "site-ops" / "agent-calibration" / "daily"
    )


def test_cli_diario_escreve_no_destino_explicito(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Flag --diario alinha escritor e auditor no mesmo diretorio."""
    priv_daily = tmp_path / "relatorios" / "site-ops" / "agent-calibration" / "daily"
    priv_daily.mkdir(parents=True)
    ledger = tmp_path / "feedback-ledger.jsonl"
    monkeypatch.setattr(auditar_calibracao, "LEDGER", ledger)
    gravar_lastro(priv_daily, "2026-12-29")
    gravar_ledger(ledger)

    codigo = auditar_calibracao.main(
        ["--data", "2026-12-29", "--diario", str(priv_daily), "--autor", "Gemini 4 Helium", "--escrever"]
    )
    assert codigo == 0
    md = priv_daily / "2026-12-29.md"
    assert md.is_file()
    texto = md.read_text(encoding="utf-8")
    assert "relatorios/site-ops/agent-calibration/daily/2026-12-29.md" in texto
