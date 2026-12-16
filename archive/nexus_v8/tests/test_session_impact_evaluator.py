"""Testes unitarios e de contrato para `scripts/ops/avaliar_impacto_sessao.py`."""

from __future__ import annotations

import copy
import json
import os
from pathlib import Path
from unittest.mock import patch

import scripts.ops.avaliar_impacto_sessao as mod


def _payload_base_sintetico(tmp_path: Path) -> dict[str, object]:
    return {
        "timestamp": "2026-11-14T06:00:00+00:00",
        "pendencias": {
            "abertas": 1,
            "vencidas": 0,
            "inicio_declarado": 1,
            "reducao_pct": 0.0,
            "itens_abertos": [
                {
                    "id": "pend-teste-01",
                    "prazo": "2026-12-01",
                    "dono": "gemini-4-hydrogen",
                    "o_que": "Coletar mais feedback",
                    "vencida": False,
                }
            ],
        },
        "ledger": {
            "total_registros": 91,
            "tail_hash": "bfb330709122",
            "ultimo_tipo": "feedback",
            "data_referencia": "2026-11-13",
            "sessoes_acumuladas": 1,
            "sessoes_faltantes": 2,
            "eligible_feedback_count": 1,
            "excluded_feedback_count": 0,
            "gate_passed": False,
            "calibracao_pendente": False,
            "timesfm_status": "INSUFFICIENT_HISTORY",
            "timesfm_available_points": 1,
            "timesfm_required_points": 4,
            "score_mean": 9.5,
        },
        "fila_tarefas": {
            "pending": 0,
            "running": 0,
            "completed": 3,
            "failed": 0,
            "total_tarefas": 3,
            "taxa_resolucao_pct": 100.0,
        },
        "interceptador_mcp": {
            "fonte": "telemetria_real",
            "total_eventos": 12,
            "economia_media_tokens_pct": 62.5,
            "overhead_latencia_us": 280.0,
            "status": "Telemetria viva da sessao (12 chamadas reais)",
        },
        "ingress_fast_path": {
            "latencia_s1_ms": 0.42,
            "latencia_s1_us": 420.0,
        },
        "pools_openrouter": {
            "total_chaves": 21,
            "tier1_count": 4,
            "tier2_count": 7,
            "tier3_count": 5,
            "tier4_count": 5,
            "ativas": 21,
            "bloqueadas": 0,
            "revogadas": 0,
            "score_medio": 80.0,
        },
        "eficiencia_economica_infra": {
            "modelos_cloud_zero_ram_count": 0,
            "modelos_locais_quantizados_count": 16,
            "identidades_canonicas": {"total": 17, "tier_1": 16, "tier_2": 1},
        },
        "memoria_agentica_devin": {
            "total_notas_md": 50,
            "superficies": {"site_memory": {"notas_md": 47}},
            "memoria_repo_git": {"e_repo_git": True, "dirty_files": 0, "ultimo_commit": "2026-11-13"},
            "devin_insights": None,
        },
        "atividade_git": {
            "janela_horas": 12.0,
            "branch_atual": "master",
            "head_sha": "545fdbdf",
            "working_tree_dirty": 0,
            "commits_count": 2,
            "autores": ["Gemini 4 Hydrogen <noreply@google.com>"],
            "arquivos_unicos_tocados": 4,
            "insercoes": 120,
            "delecoes": 18,
            "areas_impactadas": {"scripts": 2, "tests": 2},
            "marcos_commits": [
                "[aaaaaaaa] docs(governance): registra identidade canonica",
                "[545fdbdf] feat(ops): evolui avaliador de sessao",
            ],
        },
        "qualidade_cwv": {
            "cwv_report": {
                "disponivel": True,
                "timestamp_relatorio": "2026-11-14 05:44:00",
                "aprovado": True,
                "lcp_ms": 274.015,
                "cls": 0.000215,
                "tbt_ms": 32.496,
                "ttfb_ms": 56.06,
                "max_heap_mb": 19.8,
                "axe_violations": 0,
                "axe_incomplete": 1,
                "critical_cve": 0,
                "high_cve": 0,
                "total_cve": 0,
                "py_cve_abertas": 0,
            },
            "suite_verde": {
                "disponivel": True,
                "atualizado_no_head": True,
                "em": "2026-11-14T05:50:00-03:00",
                "head_na_medicao": "545fdbdf",
            },
        },
        "saude_malha": {
            "status": "alerta",
            "total_sinais": 1,
            "graves": 1,
            "infos": 0,
            "sinais": [
                {
                    "grave": True,
                    "titulo": "Auditoria de calibracao parada",
                    "detalhe": "2 dias sem auditoria.",
                    "acao": "Rodar auditoria",
                }
            ],
        },
    }


def test_ledger_calibration_fallback_to_latest_daily(tmp_path: Path) -> None:
    """Quando o snapshot de hoje nao existe, faz fallback para o daily mais recente."""
    reports_dir = tmp_path / "reports" / "agent-calibration"
    daily_dir = reports_dir / "daily"
    daily_dir.mkdir(parents=True)
    ledger_path = reports_dir / "feedback-ledger.jsonl"
    ledger_path.write_text(
        json.dumps({"record_hash": "abc123456789", "record_type": "feedback"}) + "\n",
        encoding="utf-8",
    )
    (daily_dir / "2020-01-02.json").write_text(
        json.dumps(
            {
                "sessoes_com_feedback_count": 2,
                "sessoes_faltantes": 1,
                "eligible_feedback_count": 2,
                "excluded_feedback_count": 0,
                "calibration_planning_permitted": False,
                "calibration_pending": True,
                "score_mean": 9.25,
                "timesfm_forecast": {
                    "status": "INSUFFICIENT_HISTORY",
                    "available_points": 2,
                    "required_points": 4,
                },
            }
        ),
        encoding="utf-8",
    )

    with patch.object(mod, "SITE_ROOT", tmp_path):
        ledger = mod.medir_ledger_calibracao()

    assert ledger["total_registros"] == 1
    assert ledger["data_referencia"] == "2020-01-02"
    assert ledger["sessoes_acumuladas"] == 2
    assert ledger["sessoes_faltantes"] == 1
    assert ledger["timesfm_status"] == "INSUFFICIENT_HISTORY"
    assert ledger["timesfm_available_points"] == 2
    assert ledger["calibracao_pendente"] is True


def test_parse_git_log_numstat_and_cwv_parser() -> None:
    """Extrai metricas git numstat e relatorio CWV Markdown com precisao."""
    git_raw = "\n".join(
        [
            "__COMMIT__11111111abcdef|Gemini 4 Hydrogen|noreply@google.com|2026-11-14T05:00:00-03:00|feat: etapa 1",
            "10\t2\tscripts/ops/avaliar_impacto_sessao.py",
            "5\t0\ttests/test_session_impact_evaluator.py",
            "__COMMIT__22222222abcdef|Gemini 4 Hydrogen|noreply@google.com|2026-11-14T05:30:00-03:00|docs: etapa 2",
            "3\t1\t.agents/skills/session-impact-evaluator/SKILL.md",
        ]
    )
    git_res = mod._parse_git_log_numstat(git_raw)
    assert git_res["commits_count"] == 2
    assert git_res["arquivos_unicos_tocados"] == 3
    assert git_res["insercoes"] == 18
    assert git_res["delecoes"] == 3
    assert git_res["marcos_commits"] == [
        "[22222222] docs: etapa 2",
        "[11111111] feat: etapa 1",
    ]

    cwv_md = "\n".join(
        [
            "**Timestamp:** 2026-11-14 05:44:00",
            "**Status:** \u2705 **APPROVED (SOTA GOLD)**",
            "| **LCP_MS** | 274.015 ms | <= 2500 ms | \u2705 PASS | - |",
            "| **CLS** | 0.000215 | <= 0.1 | \u2705 PASS | - |",
            "| **AXE_VIOLATIONS** | 0 | <= 0 | OK | - |",
            "| **CRITICAL_CVE_COUNT** | 0 | <= 0 | OK | - |",
        ]
    )
    cwv_res = mod._extrair_metricas_cwv(cwv_md)
    assert cwv_res["aprovado"] is True
    assert cwv_res["lcp_ms"] == 274.015
    assert cwv_res["axe_violations"] == 0
    assert cwv_res["critical_cve"] == 0


def test_qualitativo_narrativa_e_markdown_completo(tmp_path: Path) -> None:
    """Valida geracao de diagnostico qualitativo, prosa narrativa e tabela Markdown limpa."""
    r = _payload_base_sintetico(tmp_path)
    r["qualitativo"] = mod.analisar_sinais_qualitativos(r)
    r["narrativa"] = mod.gerar_resumo_escrito_sessao(
        r,
        marcos_manuais=["Entrega de evoluicao da skill"],
        dificuldades_manuais=["Janela curta sem novo snapshot diario"],
        conclusoes_manuais=["Pronto para commit"],
    )

    qual = mod._como_dict(r["qualitativo"])
    assert qual["saude_geral"] == "ATENCAO"
    atritos = mod._como_lista_strs(qual["dificuldades_detectadas"])
    assert any("pendencia `pend-teste-01`" in a for a in atritos)
    assert any("Auditoria de calibracao parada" in a for a in atritos)

    narr = mod._como_dict(r["narrativa"])
    assert "2 commit(s)" in str(narr["sintese_executiva"])
    assert "[Declarado] Entrega de evoluicao da skill" in mod._como_lista_strs(narr["marcos"])
    assert "[Declarado] Janela curta sem novo snapshot diario" in mod._como_lista_strs(narr["dificuldades"])
    assert "[Declarado] Pronto para commit" in mod._como_lista_strs(narr["conclusoes"])

    md_completo = mod.gerar_tabela_markdown(r, incluir_narrativa=True)
    assert "### Painel de Avaliacao de Impacto da Sessao" in md_completo
    assert "### Diagnostico Qualitativo por Eixo" in md_completo
    assert "### Resumo Escrito da Sessao" in md_completo
    assert "#### Marcos e Entregas" in md_completo
    assert "#### Dificuldades e Atritos" in md_completo
    assert "#### Conclusoes e Proximos Passos" in md_completo

    md_so_tabela = mod.gerar_tabela_markdown(r, incluir_narrativa=False)
    assert "### Painel de Avaliacao de Impacto da Sessao" in md_so_tabela
    assert "### Resumo Escrito da Sessao" not in md_so_tabela


def test_marcador_suite_verde_valida_por_arvore(tmp_path: Path) -> None:
    """Marcador .git/sota-suite-verde valida pelo SHA da arvore mesmo apos commit novo."""
    git_dir = tmp_path / ".git"
    git_dir.mkdir(parents=True)
    (git_dir / "sota-suite-verde").write_text(
        json.dumps(
            {
                "contrato": 1,
                "arvore": "tree12345678",
                "head_na_medicao": "oldhead0000",
                "em": "2026-11-14T06:07:02-03:00",
            }
        ),
        encoding="utf-8",
    )

    with (
        patch.object(mod, "SITE_ROOT", tmp_path),
        patch.object(mod, "_arvore_atual_site", return_value="tree12345678"),
        patch.object(mod, "_git_cmd", return_value="newhead1111"),
    ):
        res = mod._ler_marcador_suite_verde()

    assert res["disponivel"] is True
    assert res["atualizado_no_head"] is True
    assert res["arvore"] == "tree1234"


def test_medir_atividade_git_usa_cutoff_iso_utc() -> None:
    """Passa timestamp ISO-8601 ao git log --since em vez de float em 'hours ago'."""
    chamadas: list[tuple[str, ...]] = []

    def fake_git(*args: str, timeout: float = 10.0) -> str:
        del timeout
        chamadas.append(args)
        if args and args[0] == "branch":
            return "master\n"
        if args and args[0] == "rev-parse":
            return "57402261\n"
        return ""

    with patch.object(mod, "_git_cmd", side_effect=fake_git):
        res = mod.medir_atividade_git_sessao(horas=14.0, max_commits=10)

    assert res["janela_horas"] == 14.0
    log_calls = [c for c in chamadas if c and c[0] == "log"]
    assert len(log_calls) == 1
    since_arg = next(a for a in log_calls[0] if a.startswith("--since="))
    assert "hours ago" not in since_arg
    assert "+00:00" in since_arg or "Z" in since_arg


def test_camada_avancada_conferes_sha_handoff_e_amostragem(tmp_path: Path) -> None:
    """A camada avancada so valida o fechamento quando SHA, handoff e amostragem conferem."""
    cwv_dir = tmp_path / "reports" / "cwv"
    cwv_dir.mkdir(parents=True)
    (cwv_dir / "cwv_report_20261207.md").write_text(
        "**CDP:** porta 9226; veredito pela mediana de 5 navegacoes\n",
        encoding="utf-8",
    )
    (tmp_path / "reports" / "AUDITORIA-2026-12-07.md").write_text(
        "revisoes_de_ancora:\n- registro: reg-a\n- registro: reg-b\nverificado: ok\n",
        encoding="utf-8",
    )
    corpo_head = "\n".join(
        [
            "Handoff:",
            "- Condutor: WorkBuddy / Hy4 Flash",
            "- Verificado: suite verde",
            "- Nao verificado: pyright ausente",
            "- Proximo condutor: monitorar",
            "",
            "Assinatura: modelo=hy4-flash condutor=workbuddy sha=abcdef123456 sessao=sessao-01",
        ]
    )

    def fake_git(*args: str, timeout: float = 10.0) -> str:
        del timeout
        if args and args[0] == "log":
            return corpo_head
        if args and args[0] == "rev-parse":
            return "abcdef123456\n"
        return ""

    with (
        patch.object(mod, "SITE_ROOT", tmp_path),
        patch.object(mod, "_git_cmd", side_effect=fake_git),
    ):
        avancado = mod.medir_camada_avancada()

    fidelidade = mod._como_dict(avancado["fidelidade_commit"])
    handoff = mod._como_dict(avancado["handoff"])
    amostragem = mod._como_dict(avancado["amostragem_cwv"])
    ancoras = mod._como_dict(avancado["governanca_ancoras"])

    assert fidelidade["sha_conferido"] is True
    assert fidelidade["modelo"] == "hy4-flash"
    assert handoff["campos_ausentes"] == []
    assert handoff["itens"] == 4
    assert amostragem["amostras_declaradas"] == 5
    assert amostragem["veredito_por_mediana"] is True
    assert ancoras["revisoes_contadas"] == 2


def test_camada_avancada_escolhe_auditoria_por_mtime(tmp_path: Path) -> None:
    """O artefato de ancora deve ser o mais recente por mtime, nao o maior por nome."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    antiga = reports_dir / "AUDITORIA-2020-01-01.md"
    recente = reports_dir / "AUDITORIA-ZZZ-2026-12-07.md"
    antiga.write_text("revisoes_de_ancora:\n- registro: antiga\n", encoding="utf-8")
    recente.write_text("revisoes_de_ancora:\n- registro: recente\n", encoding="utf-8")
    os.utime(antiga, (1, 1))
    os.utime(recente, (2, 2))

    with (
        patch.object(mod, "SITE_ROOT", tmp_path),
        patch.object(mod, "_git_cmd", return_value=""),
    ):
        ancoras = mod._como_dict(mod.medir_camada_avancada()["governanca_ancoras"])

    assert ancoras["artefato"] == recente.name
    assert ancoras["revisoes_contadas"] == 1


def test_avancado_adiciona_eixo_e_linhas_sem_mudar_modo_padrao(tmp_path: Path) -> None:
    """O modo avancado acrescenta eixo e linhas, enquanto o payload base segue limpo."""
    base = _payload_base_sintetico(tmp_path)
    qual_padrao = mod.analisar_sinais_qualitativos(base)
    assert "fidelidade_handoff" not in mod._como_dict(qual_padrao["eixos"])
    assert "Camada Avancada" not in mod.gerar_tabela_markdown(base)

    avancado = {
        "fidelidade_commit": {
            "assinatura_presente": True,
            "sha_declarado": "abcdef12",
            "sha_real": "abcdef12",
            "sha_conferido": True,
            "modelo": "hy4-flash",
        },
        "handoff": {"presente": True, "itens": 4, "campos_ausentes": []},
        "amostragem_cwv": {
            "disponivel": True,
            "amostras_declaradas": 5,
            "cdp_porta": "9226",
            "fallback_declarado": False,
            "veredito_por_mediana": True,
            "artefato": "cwv_report.md",
        },
        "governanca_ancoras": {"revisoes_contadas": 94, "artefato": "AUDITORIA.md"},
    }
    r = dict(base)
    r["avancado"] = avancado
    qual = mod.analisar_sinais_qualitativos(r)
    eixos = mod._como_dict(qual["eixos"])
    assert "fidelidade_handoff" in eixos
    assert mod._como_dict(eixos["fidelidade_handoff"])["nivel"] == "OTIMO"

    md = mod.gerar_tabela_markdown(r)
    assert "Camada Avancada - Fidelidade HEAD" in md
    assert "Camada Avancada - CWV Amostrado" in md
    assert "Camada Avancada - Ancoras" in md


def test_baseline_explicito_e_automatico_por_mtime(tmp_path: Path) -> None:
    """O baseline padrao e o artefato mais recente; o explicito prevalece."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    antigo = reports_dir / "impacto-sessao-antigo.json"
    recente = reports_dir / "impacto-sessao-recente.json"
    antigo.write_text(
        json.dumps({"timestamp": "old", "pendencias": {"abertas": 9}}),
        encoding="utf-8",
    )
    recente.write_text(
        json.dumps({"timestamp": "new", "pendencias": {"abertas": 4}}),
        encoding="utf-8",
    )
    os.utime(antigo, (1, 1))
    os.utime(recente, (2, 2))

    with patch.object(mod, "SITE_ROOT", tmp_path):
        automatico, artefato = mod._carregar_baseline(None)
        explicito, nome = mod._carregar_baseline(str(antigo))

    assert artefato == recente.name
    assert automatico["timestamp"] == "new"
    assert nome == antigo.name
    assert mod._valor_aninhado(automatico, "pendencias", "abertas") == 4.0
    assert mod._valor_aninhado(automatico, "pendencias", "ausente") is None
    assert mod._valor_aninhado({"ativo": True}, "ativo") == 1.0
    assert mod._carregar_baseline(str(tmp_path / "inexistente.json")) == ({}, "")


def test_impacto_roi_compara_antes_depois_e_classifica_eixos(tmp_path: Path) -> None:
    """Dimensoes melhoradas geram ROI positivo e custo normalizado declarado."""
    atual = _payload_base_sintetico(tmp_path)
    baseline = copy.deepcopy(atual)
    baseline["pendencias"]["abertas"] = 4
    baseline["interceptador_mcp"]["economia_media_tokens_pct"] = 40.0
    baseline["qualidade_cwv"]["cwv_report"]["ttfb_ms"] = 500.0
    baseline["avancado"] = {"governanca_ancoras": {"revisoes_contadas": 10}}
    atual["avancado"] = {"governanca_ancoras": {"revisoes_contadas": 94}}

    roi = mod.medir_impacto_e_roi(atual, baseline, "antes.json")

    direcoes = {str(item["nome"]): item["direcao"] for item in roi["dimensoes"]}
    assert direcoes["pendencias_abertas"] == "melhorou"
    assert direcoes["economia_tokens_pct"] == "melhorou"
    assert direcoes["ttfb_ms"] == "melhorou"
    assert direcoes["revisoes_ancora"] == "melhorou"
    assert roi["classificacao"] == "POSITIVO"
    assert mod._float_ou_zero(roi["roi_indice"]) > 0
    assert roi["custo_normalizado"] == round(1 + 138 / 200 + 4 / 10, 2)
    assert set(mod._como_dict(roi["impacto_qualitativo"])) == {
        "entrega",
        "governanca",
        "eficiencia",
        "qualidade",
    }


def test_conclusao_e_recomendacoes_ranqueadas_por_roi_e_status(tmp_path: Path) -> None:
    """CRITICO vem primeiro; o restante segue ROI, e o escopo declarado gera acoes."""
    r = _payload_base_sintetico(tmp_path)
    marcos = ["Correcao WAL e estabilizacao TTFB com 5 amostras"]
    r["narrativa"] = mod.gerar_resumo_escrito_sessao(
        r,
        marcos_manuais=marcos,
        dificuldades_manuais=[
            "SonarLint apontou complexidade",
            "CDP nao corre sob xdist",
        ],
        conclusoes_manuais=[],
    )
    r["impacto_roi"] = mod.medir_impacto_e_roi(r, {}, "")
    r["pendencias"]["itens_abertos"][0]["vencida"] = True

    conclusao = mod.gerar_conclusao_condensada(r, marcos)
    assert conclusao.startswith("Em sintese")
    assert "Correcao WAL" in conclusao
    assert conclusao.endswith(".")

    recomendacoes = mod.gerar_recomendacoes(r)
    status_validos = {"CRITICO", "Alta", "Media", "Aditiva", "Baixa", "Informacional"}
    assert recomendacoes
    assert all(item["status"] in status_validos for item in recomendacoes)
    assert recomendacoes[0]["status"] == "CRITICO"
    assert all(mod._int_ou_zero(item["balance"]) > 0 for item in recomendacoes[1:])
    rois = [mod._float_ou_zero(item["roi_esperado"]) for item in recomendacoes[1:]]
    assert rois == sorted(rois, reverse=True)

    escopos = {str(item["escopo"]) for item in recomendacoes}
    assert "database/queue_manager.py" in escopos
    assert "agents/ llm/ scripts/" in escopos
    assert "scripts/ops/runtime_quality_probe.mjs" in escopos

    r["recomendacoes"] = recomendacoes
    md = mod.gerar_tabela_markdown(r, incluir_narrativa=True)
    assert "### Impacto Qualitativo e ROI (antes versus depois)" in md
    assert "#### Conclusao Condensada" in md
    assert "### Recomendacoes Ranqueadas" in md
    assert "| # | Status | ROI esperado | Balance | Escopo | Acao | Evidencia |" in md


def test_cli_encaminha_baseline_e_flag_avancado() -> None:
    """A CLI repassa --baseline e --avancado; sem flag o modo avancado permanece desligado."""
    with (
        patch.object(
            mod.sys,
            "argv",
            ["avaliar_impacto_sessao.py", "--avancado", "--baseline", "antes.json", "--markdown"],
        ),
        patch.object(mod, "avaliar_impacto_sessao", return_value={}) as fake,
    ):
        assert mod.main() == 0
    kwargs = fake.call_args.kwargs
    assert kwargs["avancado"] is True
    assert kwargs["baseline"] == "antes.json"
    assert kwargs["saida_markdown"] is True

    with (
        patch.object(mod.sys, "argv", ["avaliar_impacto_sessao.py"]),
        patch.object(mod, "avaliar_impacto_sessao", return_value={}) as fake_padrao,
    ):
        assert mod.main() == 0
    assert fake_padrao.call_args.kwargs["avancado"] is False
    assert fake_padrao.call_args.kwargs["baseline"] is None


def test_selecao_cwv_centralizada_usa_mesmo_artefato(tmp_path: Path) -> None:
    """Metricas e amostragem leem o mesmo relatorio (mtime mais recente)."""
    cwv_dir = tmp_path / "reports" / "cwv"
    cwv_dir.mkdir(parents=True)
    nome_antigo = cwv_dir / "cwv_report_20260101_000000.md"
    nome_novo = cwv_dir / "cwv_report_20260102_000000.md"
    nome_antigo.write_text(
        "**Status:** FRAGILE\n**CDP:** porta 9226; veredito pela mediana de 5 navegacoes\n",
        encoding="utf-8",
    )
    nome_novo.write_text("**Status:** APPROVED\n", encoding="utf-8")
    os.utime(nome_antigo, (1_800_000_000, 1_800_000_000))
    os.utime(nome_novo, (1_700_000_000, 1_700_000_000))

    def fake_git(*args: str, timeout: float = 10.0) -> str:
        del timeout
        if args and args[0] == "rev-parse":
            return "abc12345\n"
        return "Assinatura: modelo=x condutor=y sha=abc12345 sessao=s1\n"

    with (
        patch.object(mod, "SITE_ROOT", tmp_path),
        patch.object(mod, "_git_cmd", side_effect=fake_git),
    ):
        qualidade = mod.medir_qualidade_ultima_auditoria()
        avancado = mod.medir_camada_avancada()

    arquivo_metricas = str(mod._como_dict(qualidade["cwv_report"]).get("arquivo", ""))
    arquivo_amostra = str(mod._como_dict(avancado["amostragem_cwv"]).get("artefato", ""))
    assert arquivo_amostra == "cwv_report_20260101_000000.md"
    assert arquivo_metricas.endswith(arquivo_amostra)


def test_conclusao_condensada_so_afirma_sha_quando_conferido(tmp_path: Path) -> None:
    """Divergencia de SHA e reportada; so o sucesso afirma o lastro conferido."""
    r = _payload_base_sintetico(tmp_path)
    r.pop("avancado", None)
    r["avancado"] = {
        "fidelidade_commit": {
            "sha_declarado": "abc12345",
            "sha_real": "def67890",
            "sha_conferido": False,
        },
        "governanca_ancoras": {"revisoes_contadas": 7},
    }
    conclusao = mod.gerar_conclusao_condensada(r, [])
    assert "lastro conferiu HEAD" not in conclusao
    assert "nao conferiu HEAD" in conclusao
    assert "def67890" in conclusao
    assert "7 revisoes de ancora" in conclusao


def test_conclusao_condensada_omite_sha_sem_camada_avancada(tmp_path: Path) -> None:
    """Sem --avancado, a conclusao nao inventa SHA conferido nem revisoes."""
    r = _payload_base_sintetico(tmp_path)
    r.pop("avancado", None)
    conclusao = mod.gerar_conclusao_condensada(r, [])
    assert "conferiu HEAD" not in conclusao
    assert "revisoes de ancora" not in conclusao


def test_rec_calibracao_separa_gate_fechado_de_arbitragem() -> None:
    """Gate fechado coleta lastro; gate aberto ou pendencia pede arbitragem."""
    fechado = mod._rec_calibracao(
        {
            "gate_passed": False,
            "calibracao_pendente": False,
            "sessoes_acumuladas": 1,
            "sessoes_faltantes": 2,
        }
    )
    assert fechado
    assert "Coletar" in fechado[0]["acao"]

    aberto = mod._rec_calibracao(
        {
            "gate_passed": True,
            "calibracao_pendente": False,
            "sessoes_acumuladas": 3,
            "sessoes_faltantes": 0,
        }
    )
    assert aberto
    assert "decisao" in aberto[0]["acao"]

    pendente = mod._rec_calibracao(
        {
            "gate_passed": False,
            "calibracao_pendente": True,
            "sessoes_acumuladas": 1,
            "sessoes_faltantes": 2,
        }
    )
    assert pendente
    assert "pendente" in pendente[0]["acao"]


def test_rec_cdp_condiciona_amostras_a_evidencia_do_artefato() -> None:
    """Atestacao de amostras so aparece com artefato de amostragem disponivel."""
    narr = {"dificuldades": ["CDP nao corre sob xdist"]}
    sem = mod._rec_dificuldades(narr)
    item_sem = next(i for i in sem if i["escopo"] == "scripts/ops/runtime_quality_probe.mjs")
    assert "5 amostras" not in item_sem["acao"]

    com = mod._rec_dificuldades(
        narr,
        {
            "disponivel": True,
            "amostras_declaradas": 5,
            "artefato": "cwv_report_20260101_000000.md",
            "fallback_declarado": False,
            "cdp_porta": "9226",
        },
    )
    item_com = next(i for i in com if i["escopo"] == "scripts/ops/runtime_quality_probe.mjs")
    assert "5 amostras" in item_com["acao"]
    assert "cwv_report_20260101_000000.md" in item_com["evidencia"]
