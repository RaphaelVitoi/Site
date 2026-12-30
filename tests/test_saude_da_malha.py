"""Contrato do detector de instrumento parado.

O que ele trava nao e a formatacao da saida -- e a regra que deu origem ao modulo:
**silencio nunca vale como saude**. Em 2026-09-17 a auditoria de calibracao ficou dias
parada e o portao de suficiencia aberto sem que nada acusasse, porque o unico lugar que
reportaria isso era a plataforma do veiculo que havia caido.

Em 2026-09-18 o proprio detector produziu um silencio falso: media a auditoria pela data
da ultima CALIBRACAO, e uma calibracao registrada a mao limpou o alarme com a auditoria
parada havia cinco dias. `TestProxyNaoSubstituiAGrandeza` trava essa regressao.
"""

from __future__ import annotations

from datetime import date
import json
from pathlib import Path

import pytest

from scripts.ops import saude_da_malha


@pytest.fixture(name="diario")
def fixture_diario(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Diretorio de lastro isolado, sem consulta real a tarefas do Windows."""
    pasta = tmp_path / "daily"
    pasta.mkdir()
    monkeypatch.setattr(saude_da_malha, "DIARIO", pasta)
    monkeypatch.setattr(saude_da_malha, "TAREFAS_CRITICAS", ())
    # Sinais extras isolados por padrao: cada classe nova os liga explicitamente.
    monkeypatch.setattr(saude_da_malha, "LIMITE_CONTEXTO", tmp_path / "limites-ausente.json")
    monkeypatch.setattr(saude_da_malha, "PORTAS_CRITICAS", ())
    monkeypatch.setattr(saude_da_malha, "GATEWAY_REPAIR_SCRIPT", tmp_path / "Repair-SharedMcpGateway.ps1")
    monkeypatch.setattr(saude_da_malha, "PENDENCIAS", tmp_path / "pendencias")
    monkeypatch.setattr(saude_da_malha, "CANARY_STAMPS", tmp_path / "stamps-ausente.jsonl")
    return pasta


def gravar(pasta: Path, dia: str, **campos: object) -> None:
    """Lastro diario (`.json`), o que a tarefa do Windows escreve."""
    (pasta / f"{dia}.json").write_text(json.dumps(campos), encoding="utf-8")


def auditar(pasta: Path, dia: str) -> None:
    """Auditoria interpretada (`.md`), o que so a auditoria do Codex escreve."""
    (pasta / f"{dia}.md").write_text("---\ntipo: auditoria-diaria-de-calibracao\n---\n", encoding="utf-8")


def titulos(sinais: list[saude_da_malha.Sinal]) -> str:
    """Titulos concatenados, para asserir presenca ou ausencia de um sinal."""
    return " | ".join(s.titulo for s in sinais)


class TestSilencioNuncaEhSaude:
    """Ausencia de dado vira sinal; nunca passa por malha saudavel."""

    @pytest.mark.usefixtures("diario")
    def test_sem_lastro_algum_e_alerta_e_nao_silencio(self) -> None:
        """Diretorio vazio e alerta grave, nao 'nada a reportar'."""
        sinais = saude_da_malha.coletar(date(2026, 9, 17))
        assert any(s.grave for s in sinais)
        assert "ILEGIVEL ou ausente" in titulos(sinais)

    def test_lastro_corrompido_nao_passa_por_saudavel(self, diario: Path) -> None:
        """JSON quebrado nao pode ser lido como malha em ordem."""
        (diario / "2026-09-16.json").write_text("{isto nao e json", encoding="utf-8")
        sinais = saude_da_malha.coletar(date(2026, 9, 17))
        assert any(s.grave for s in sinais)

    def test_lastro_sem_auditoria_alguma_e_grave(self, diario: Path) -> None:
        """Lastro gravado e nenhuma auditoria: a evidencia existe e ninguem a le."""
        gravar(diario, "2026-09-17")
        sinais = saude_da_malha.coletar(date(2026, 9, 17))
        alerta = next(s for s in sinais if "Nenhuma auditoria" in s.titulo)
        assert alerta.grave


class TestAuditoriaParada:
    """A grandeza e a data do `.md` mais recente."""

    def test_parada_alem_da_tolerancia_e_grave(self, diario: Path) -> None:
        """Cinco dias sem auditoria: grave, e o sinal diz quem pode assumir."""
        gravar(diario, "2026-09-17")
        auditar(diario, "2026-09-13")
        sinais = saude_da_malha.coletar(date(2026, 9, 18))
        alerta = next(s for s in sinais if "Auditoria de calibracao parada" in s.titulo)
        assert alerta.grave
        assert "5 dia" in alerta.titulo
        # O sinal so serve se disser a quem o le que ELE pode assumir -- e o failover.
        assert "qualquer condutor" in alerta.acao.lower()

    def test_auditoria_recente_nao_gera_alarme(self, diario: Path) -> None:
        """Auditoria do dia: sem alarme."""
        gravar(diario, "2026-09-17")
        auditar(diario, "2026-09-17")
        assert "parada" not in titulos(saude_da_malha.coletar(date(2026, 9, 17)))

    def test_o_limite_da_tolerancia_nao_alarma_e_o_dia_seguinte_alarma(self, diario: Path) -> None:
        """Dois dias e tolerado; o terceiro dispara."""
        gravar(diario, "2026-09-17")
        auditar(diario, "2026-09-15")
        assert "parada" not in titulos(saude_da_malha.coletar(date(2026, 9, 17)))
        assert "parada" in titulos(saude_da_malha.coletar(date(2026, 9, 18)))


class TestProxyNaoSubstituiAGrandeza:
    """Regressao de 2026-09-18: calibracao recente nao prova auditoria rodando."""

    def test_calibracao_recente_nao_cala_auditoria_parada(self, diario: Path) -> None:
        """O caso real: calibracao de 09-17 e auditoria parada desde 09-13."""
        gravar(diario, "2026-09-17", ultima_calibracao="2026-09-17T21:11:10-03:00")
        auditar(diario, "2026-09-13")
        assert "Auditoria de calibracao parada" in titulos(saude_da_malha.coletar(date(2026, 9, 18)))

    def test_calibracao_antiga_nao_alarma_auditoria_em_dia(self, diario: Path) -> None:
        """O inverso: auditoria diaria que conclui 'dados insuficientes' nao e auditoria parada."""
        gravar(diario, "2026-09-17", ultima_calibracao="2026-08-01T06:00:00-03:00")
        auditar(diario, "2026-09-17")
        assert "parada" not in titulos(saude_da_malha.coletar(date(2026, 9, 17)))


class TestPortaoAberto:
    """Portao aberto e informacao; aberto ha muito tempo e problema."""

    def test_portao_aberto_aparece_com_a_contagem_de_sessoes(self, diario: Path) -> None:
        """Aberto no dia: sinal informativo com a contagem."""
        gravar(diario, "2026-09-17", calibration_planning_permitted=True, sessoes_com_feedback_count=9)
        auditar(diario, "2026-09-17")
        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "Portao" in s.titulo)
        assert "9 sessoes" in sinal.detalhe
        assert not sinal.grave

    def test_portao_aberto_ha_muitos_dias_vira_grave(self, diario: Path) -> None:
        """Aberto ha uma semana: grave."""
        gravar(diario, "2026-09-10", calibration_planning_permitted=True, sessoes_com_feedback_count=9)
        auditar(diario, "2026-09-17")
        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "Portao" in s.titulo)
        assert sinal.grave

    def test_portao_fechado_nao_produz_sinal_de_portao(self, diario: Path) -> None:
        """Portao fechado nao gera ruido."""
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        assert "Portao" not in titulos(saude_da_malha.coletar(date(2026, 9, 17)))


class TestTarefaAgendada:
    """A tarefa que sustenta o lastro."""

    def test_tarefa_que_nao_pode_ser_consultada_e_declarada_nao_verificada(
        self, diario: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Nao conseguir consultar tambem e sinal."""
        gravar(diario, "2026-09-17")
        auditar(diario, "2026-09-17")
        monkeypatch.setattr(saude_da_malha, "TAREFAS_CRITICAS", ("TarefaQueNaoExiste",))
        monkeypatch.setattr(saude_da_malha, "_estado_da_tarefa", lambda _nome: None)
        monkeypatch.setattr(saude_da_malha, "_xml_da_tarefa", lambda _nome: None)
        assert "NAO VERIFICADA" in titulos(saude_da_malha.coletar(date(2026, 9, 17)))

    def test_tarefa_registrada_com_schtasks_bloqueado_nao_vira_nao_verificada(
        self, diario: Path, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """Regressao de 2026-12-05: consulta proibida nao e o mesmo que tarefa ausente.

        `schtasks.exe` cai inteiro sob blacklist de sandbox, e o sinal dizia
        'NAO VERIFICADA' em toda sessao mesmo com a tarefa registrada e o lastro
        sendo gravado todo dia. O XML do agendador prova o registro sem o binario;
        o sinal passa a declarar o que provou e o que NAO provou.
        """
        gravar(diario, "2026-09-17")
        auditar(diario, "2026-09-17")
        definicao = tmp_path / "NexusSOTA-AgentCalibrationDailyEvaluation"
        definicao.write_text("<Task/>", encoding="utf-8")
        monkeypatch.setattr(saude_da_malha, "TAREFAS_CRITICAS", ("Qualquer",))
        monkeypatch.setattr(saude_da_malha, "_estado_da_tarefa", lambda _nome: None)
        monkeypatch.setattr(saude_da_malha, "_xml_da_tarefa", lambda _nome: definicao)

        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "Qualquer" in s.titulo)

        assert not sinal.grave
        assert "registrada" in sinal.titulo
        assert "NAO VERIFICADA" not in sinal.titulo
        # O que o XML nao prova continua declarado como nao verificado.
        assert "ultima execucao e resultado NAO verificados" in sinal.detalhe

    def test_tarefa_desabilitada_e_grave(self, diario: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Tarefa desabilitada para o lastro: grave, com o comando de reparo."""
        gravar(diario, "2026-09-17")
        auditar(diario, "2026-09-17")
        monkeypatch.setattr(saude_da_malha, "TAREFAS_CRITICAS", ("Qualquer",))
        monkeypatch.setattr(saude_da_malha, "_estado_da_tarefa", lambda _nome: ("Disabled", "2026-09-10"))
        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "Qualquer" in s.titulo)
        assert sinal.grave
        assert "Register-AgentCalibrationDailyTask" in sinal.acao

    def test_estado_da_tarefa_usa_com_quando_schtasks_esta_desabilitado(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Medido em 2026-12-17: COM responde estado sem o binario barrado."""
        monkeypatch.setattr(saude_da_malha, "SCHTASKS_HABILITADO", False)
        monkeypatch.setattr(
            saude_da_malha,
            "_estado_via_com",
            lambda _nome: ("Ready", "2026-12-17 04:56:25+00:00"),
        )
        assert saude_da_malha._estado_da_tarefa("Qualquer") == (
            "Ready",
            "2026-12-17 04:56:25+00:00",
        )

    def test_tarefa_pronta_nao_gera_ruido(self, diario: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Tarefa pronta: silencio legitimo."""
        gravar(diario, "2026-09-17")
        auditar(diario, "2026-09-17")
        monkeypatch.setattr(saude_da_malha, "TAREFAS_CRITICAS", ("Qualquer",))
        monkeypatch.setattr(saude_da_malha, "_estado_da_tarefa", lambda _nome: ("Ready", "2026-09-17"))
        assert "Qualquer" not in titulos(saude_da_malha.coletar(date(2026, 9, 17)))


class TestLastroAtrasado:
    """A tarefa grava as 23:59: um dia de atraso e o calendario, nao a falha.

    Ate 2026-11-13 o bloco emitia um `info` para QUALQUER lastro anterior ao dia,
    e ele aparecia em todo commit feito antes das 23:59 -- ruido diario sem
    informacao nova. O contrato agora: atraso de 1 dia e silencio legitimo;
    2 dias ou mais e anomalia grave.
    """

    def test_ultimo_dia_de_atraso_nao_gera_sinal(self, diario: Path) -> None:
        """Lastro de ontem, auditoria de ontem: malha em ordem, lista vazia."""
        gravar(diario, "2026-09-16", calibration_planning_permitted=False)
        auditar(diario, "2026-09-16")
        assert saude_da_malha.coletar(date(2026, 9, 17)) == []

    def test_dois_dias_de_atraso_e_grave(self, diario: Path) -> None:
        """Dois dias sem lastro novo: anomalia, e o titulo diz quantos dias."""
        gravar(diario, "2026-09-15", calibration_planning_permitted=False)
        auditar(diario, "2026-09-15")
        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "Lastro mais recente" in s.titulo)
        assert sinal.grave
        assert "2 dias de atraso" in sinal.titulo


class TestLimitesDeContexto:
    """Teto e cap duro: perto dele, o silencio vira falha de portao sem aviso."""

    def _gravar_limites(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, conteudo: str) -> None:
        caminho = tmp_path / "limites.json"
        caminho.write_text(conteudo, encoding="utf-8")
        monkeypatch.setattr(saude_da_malha, "LIMITE_CONTEXTO", caminho)

    def test_alvo_acima_de_90pct_e_grave(self, diario: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """19600/20000 chars medidos: grave com o percentual no titulo."""
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        self._gravar_limites(
            tmp_path,
            monkeypatch,
            json.dumps(
                {
                    "medido_em": "2026-09-17",
                    "alvos": {"CLAUDE.md": {"teto": 20000, "unidade": "chars", "medido_em_2026_09_17": 19600}},
                }
            ),
        )
        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "CLAUDE.md" in s.titulo)
        assert sinal.grave
        assert "98" in sinal.titulo

    def test_alvo_confortavel_nao_gera_sinal(
        self, diario: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Metade do teto: silencio legitimo, lista vazia."""
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        self._gravar_limites(
            tmp_path,
            monkeypatch,
            json.dumps(
                {
                    "medido_em": "2026-09-17",
                    "alvos": {"CLAUDE.md": {"teto": 20000, "unidade": "chars", "medido_em_2026_09_17": 10000}},
                }
            ),
        )
        assert saude_da_malha.coletar(date(2026, 9, 17)) == []

    def test_limites_ilegivel_e_grave_nao_silencio(
        self, diario: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Arquivo presente e quebrado nao pode ser lido como tetos em ordem."""
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        self._gravar_limites(tmp_path, monkeypatch, "{isto nao e json")
        assert any(s.grave and "ILEGIVEL" in s.titulo for s in saude_da_malha.coletar(date(2026, 9, 17)))


class TestPortasCriticas:
    """Porta declarada sempre ativa e fechada e instrumento parado sem sinal."""

    def test_porta_critica_fechada_e_grave(self, diario: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        (tmp_path / "Repair-SharedMcpGateway.ps1").write_text("# stub", encoding="utf-8")
        monkeypatch.setattr(saude_da_malha, "PORTAS_CRITICAS", ((8933, "Gateway MCP compartilhado"),))
        monkeypatch.setattr(saude_da_malha, "_porta_aberta", lambda _porta: False)
        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "8933" in s.titulo)
        assert sinal.grave

    def test_portas_abertas_nao_geram_sinal(
        self, diario: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        (tmp_path / "Repair-SharedMcpGateway.ps1").write_text("# stub", encoding="utf-8")
        monkeypatch.setattr(saude_da_malha, "PORTAS_CRITICAS", ((8933, "Gateway MCP compartilhado"),))
        monkeypatch.setattr(saude_da_malha, "_porta_aberta", lambda _porta: True)
        assert saude_da_malha.coletar(date(2026, 9, 17)) == []

    def test_checkout_isolado_sem_marcador_nao_sonda_portas(
        self, diario: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        monkeypatch.setattr(saude_da_malha, "PORTAS_CRITICAS", ((8933, "Gateway MCP compartilhado"),))

        def _nao_chamar(_porta: int) -> bool:
            raise AssertionError("_porta_aberta nao deveria ser chamada sem marcador da raiz")

        monkeypatch.setattr(saude_da_malha, "_porta_aberta", _nao_chamar)
        assert saude_da_malha.coletar(date(2026, 9, 17)) == []


class TestPendenciasRecorrentes:
    """Mesma pendencia reabrindo no espelho, tres vezes, e defeito estrutural."""

    def test_terceira_recorrencia_do_mesmo_nucleo_e_grave(self, diario: Path) -> None:
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        pasta = saude_da_malha.PENDENCIAS / "vscode"
        pasta.mkdir(parents=True)
        for nome in (
            "2026-09-01-recorrencia-debugmcp-type.md",
            "2026-09-02-debugmcp-type-divergente.md",
            "2026-09-03-recorrencia-debugmcp-streamablehttp.md",
        ):
            (pasta / nome).write_text("pendencia", encoding="utf-8")
        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "debugmcp" in s.titulo)
        assert sinal.grave
        assert "3 arquivos" in sinal.detalhe

    def test_sem_recorrencia_nao_gera_sinal(self, diario: Path) -> None:
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        pasta = saude_da_malha.PENDENCIAS / "vscode"
        pasta.mkdir(parents=True)
        for nome in ("2026-09-01-recorrencia-debugmcp-type.md", "2026-09-02-outro-problema.md"):
            (pasta / nome).write_text("pendencia", encoding="utf-8")
        assert saude_da_malha.coletar(date(2026, 9, 17)) == []

    def test_recorrencia_antiga_fora_da_janela_nao_gera_alarme_eterno(self, diario: Path) -> None:
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        pasta = saude_da_malha.PENDENCIAS / "vscode"
        pasta.mkdir(parents=True)
        for nome in (
            "2026-08-01-recorrencia-debugmcp-type.md",
            "2026-08-02-debugmcp-type-divergente.md",
            "2026-08-03-recorrencia-debugmcp-streamablehttp.md",
        ):
            (pasta / nome).write_text("pendencia", encoding="utf-8")
        assert saude_da_malha.coletar(date(2026, 9, 17)) == []

    def test_recorrencia_encerrada_com_reparada_na_fonte_nao_gera_alarme(self, diario: Path) -> None:
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        pasta = saude_da_malha.PENDENCIAS / "vscode"
        pasta.mkdir(parents=True)
        for nome, estado in (
            ("2026-09-01-recorrencia-debugmcp-type.md", "resolvida — espelho."),
            ("2026-09-02-debugmcp-type-divergente.md", "resolvida — espelho."),
            ("2026-09-03-recorrencia-debugmcp-streamablehttp.md", "reparada — corrigido na fonte unica."),
        ):
            (pasta / nome).write_text(f"- **Estado:** {estado}\n", encoding="utf-8")
        assert saude_da_malha.coletar(date(2026, 9, 17)) == []

    def test_recorrencia_apenas_resolvida_no_espelho_continua_grave(self, diario: Path) -> None:
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        pasta = saude_da_malha.PENDENCIAS / "vscode"
        pasta.mkdir(parents=True)
        for nome in (
            "2026-09-01-recorrencia-debugmcp-type.md",
            "2026-09-02-debugmcp-type-divergente.md",
            "2026-09-03-recorrencia-debugmcp-streamablehttp.md",
        ):
            (pasta / nome).write_text("- **Estado:** resolvida — reaplicado no espelho.\n", encoding="utf-8")
        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "debugmcp" in s.titulo)
        assert sinal.grave

    def test_regressao_apos_reparada_rearma_alarme(self, diario: Path) -> None:
        gravar(diario, "2026-09-17", calibration_planning_permitted=False)
        auditar(diario, "2026-09-17")
        pasta = saude_da_malha.PENDENCIAS / "vscode"
        pasta.mkdir(parents=True)
        for nome, estado in (
            ("2026-09-01-recorrencia-debugmcp-type.md", "resolvida — espelho."),
            ("2026-09-02-debugmcp-type-divergente.md", "reparada — corrigido na fonte unica."),
            ("2026-09-05-recorrencia-debugmcp-streamablehttp.md", "aberta — voltou a divergir."),
        ):
            (pasta / nome).write_text(f"- **Estado:** {estado}\n", encoding="utf-8")
        sinal = next(s for s in saude_da_malha.coletar(date(2026, 9, 17)) if "debugmcp" in s.titulo)
        assert sinal.grave


def test_malha_saudavel_nao_inventa_sinal(diario: Path) -> None:
    """Lastro e auditoria do dia, portao fechado: lista vazia."""
    gravar(diario, "2026-09-17", calibration_planning_permitted=False)
    auditar(diario, "2026-09-17")
    assert saude_da_malha.coletar(date(2026, 9, 17)) == []


def test_sem_marcador_todo_no_codigo() -> None:
    """S1135: comentario com token TODO vira achado; o texto usa 'cada'."""
    fonte = Path(saude_da_malha.__file__).read_text(encoding="utf-8")
    assert "TODO" not in fonte


class TestResolucaoDiarioPrivado:
    """Precedencia: NEXUS_PRIVATE_REPORTS_DIR -> irmao relatorios/ -> fallback local."""

    def test_env_override_populado_tem_precedencia(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        raiz_fake = tmp_path / "Site"
        (raiz_fake / "reports" / "agent-calibration" / "daily").mkdir(parents=True)
        env_root = tmp_path / "privado"
        env_daily = env_root / "site-ops" / "agent-calibration" / "daily"
        env_daily.mkdir(parents=True)
        (env_daily / "2026-12-29.json").write_text("{}", encoding="utf-8")
        monkeypatch.setenv("NEXUS_PRIVATE_REPORTS_DIR", str(env_root))
        assert saude_da_malha.resolver_diario(raiz_fake) == env_daily

    def test_irmao_relatorios_populado_e_preferido_ao_local(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.delenv("NEXUS_PRIVATE_REPORTS_DIR", raising=False)
        raiz_fake = tmp_path / "Site"
        (raiz_fake / "reports" / "agent-calibration" / "daily").mkdir(parents=True)
        priv_daily = tmp_path / "relatorios" / "site-ops" / "agent-calibration" / "daily"
        priv_daily.mkdir(parents=True)
        (priv_daily / "2026-12-29.json").write_text("{}", encoding="utf-8")
        assert saude_da_malha.resolver_diario(raiz_fake) == priv_daily

    def test_checkout_isolado_cai_para_local(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.delenv("NEXUS_PRIVATE_REPORTS_DIR", raising=False)
        raiz_fake = tmp_path / "Site"
        local = raiz_fake / "reports" / "agent-calibration" / "daily"
        local.mkdir(parents=True)
        assert saude_da_malha.resolver_diario(raiz_fake) == local
