"""Contrato da sonda canario semanal (item 57 M1+M2) e do seu consumo no detector.

O que se trava aqui e o desenho da pendencia virtus 2026-12-29, com a coleta
em duas fases nao-bloqueantes (ressalva Ars pos-gate):
- dry-run por padrao: sem flag, nada e despachado e nada e gravado;
- fase enviar nao bloqueia: bots com pin valido recebem selo `pendente`
  (fire-and-forget); pin pago/ausente ou model not found = vermelho SEM sonda;
- fase coletar resolve pendentes por append de resolucao com o MESMO
  request_id: token literal `CANARIO-OK-<request_id>` no prazo = verde;
  prazo vencido sem token = vermelho `sem_ack`; token de outro request nao conta;
- selos sao append-only no ledger existente, sem reescrever linhas;
- o detector sinaliza grave quando o ultimo verde passa de 9 dias (fail-open).
Nenhum teste despacha de verdade: resolver e transportes sao injetados.
"""

from __future__ import annotations

from datetime import UTC, date, datetime, timedelta
import json
from pathlib import Path

import pytest

from scripts.ops import canario_semanal, saude_da_malha

HOJE = date(2026, 12, 30)
T0 = datetime(2026, 12, 30, 12, 0, tzinfo=UTC)
MODELOS = {"opencode/muse-ember-1.1-free", "opencode/deepseek-v4.1-flash-free", "opencode/hy4-flash-free"}


def resolver_ok(_agente: str) -> set[str]:
    return set(MODELOS)


def selo_canario(bot: str, dia: date, status: str = "verde") -> str:
    registro = {
        "request_id": f"req_{bot.lower()}00000001",
        "t": 1_700_000_000.0,
        "ts": f"{dia.isoformat()}T09:00:00+00:00",
        "kind": "canario",
        "bot": bot,
        "agente": "opencode",
        "pin": "opencode/muse-ember-1.1-free",
        "status": status,
        "motivo": "ack_recebido" if status == "verde" else "sem_ack",
    }
    return json.dumps(registro)


@pytest.fixture(name="stamps")
def fixture_stamps(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    caminho = tmp_path / "orca_dispatch_stamps.jsonl"
    monkeypatch.setattr(saude_da_malha, "CANARY_STAMPS", caminho)
    return caminho


def titulos_canario(caminho: Path, hoje: date = HOJE) -> list[saude_da_malha.Sinal]:
    return [s for s in saude_da_malha._sinais_canario(hoje) if "anario" in s.titulo]


def enviar_um(caminho: Path, bot: str = "Virtus", *, agora: datetime = T0) -> canario_semanal.ResultadoCanario:
    return canario_semanal.executar(
        (bot,),
        despachar=True,
        resolver_modelos=resolver_ok,
        transporte_envio=lambda _bot, _token: None,
        caminho_stamps=caminho,
        agora=agora,
    )[0]


class TestDryRunPadrao:
    def test_sem_flag_nao_despacha_nao_grava_e_pronta(self, tmp_path: Path) -> None:
        chamadas: list[str] = []
        caminho = tmp_path / "orca_dispatch_stamps.jsonl"
        resultados = canario_semanal.executar(
            ("Virtus",),
            resolver_modelos=resolver_ok,
            transporte_envio=lambda bot, _token: chamadas.append(bot),
            caminho_stamps=caminho,
        )
        assert [r.status for r in resultados] == [canario_semanal.STATUS_PRONTA]
        assert chamadas == []
        assert not caminho.exists()


class TestFaseEnviarNaoBloqueia:
    def test_envio_grava_pendente_sem_esperar_resposta(self, tmp_path: Path) -> None:
        caminho = tmp_path / "orca_dispatch_stamps.jsonl"
        enviados: list[tuple[str, str]] = []
        resultados = canario_semanal.executar(
            ("Virtus", "Fio"),
            despachar=True,
            resolver_modelos=resolver_ok,
            transporte_envio=lambda bot, token: enviados.append((bot, token)),
            caminho_stamps=caminho,
            agora=T0,
        )
        assert [r.status for r in resultados] == [canario_semanal.STATUS_PENDENTE] * 2
        assert [bot for bot, _token in enviados] == ["Virtus", "Fio"]
        selos = [json.loads(linha) for linha in caminho.read_text(encoding="utf-8").splitlines()]
        assert len(selos) == 2
        for selo, (bot, token) in zip(selos, enviados, strict=True):
            assert selo["kind"] == "canario"
            assert selo["bot"] == bot
            assert selo["status"] == "pendente"
            assert selo["token"] == token == f"CANARIO-OK-{selo['request_id']}"
            assert selo["prazo_ack_ts"].startswith("2026-12-31")

    def test_erro_do_transporte_vira_vermelho_nomeado(self, tmp_path: Path) -> None:
        def explode(_bot: str, _token: str) -> None:
            raise RuntimeError("terminal_not_found")

        resultados = canario_semanal.executar(
            ("Virtus",),
            despachar=True,
            resolver_modelos=resolver_ok,
            transporte_envio=explode,
            caminho_stamps=tmp_path / "s.jsonl",
            gravar=False,
        )
        assert resultados[0].status == canario_semanal.STATUS_VERMELHO
        assert resultados[0].motivo == canario_semanal.MOTIVO_ERRO_DESPACHO
        assert "terminal_not_found" in resultados[0].detalhe


class TestPinAntesDoDespacho:
    def test_model_not_found_e_vermelho_sem_despachar(self, tmp_path: Path) -> None:
        chamadas: list[str] = []
        resultados = canario_semanal.executar(
            ("Virtus",),
            despachar=True,
            pins={"Virtus": "opencode/subq-savant-1.4-free"},
            resolver_modelos=resolver_ok,
            transporte_envio=lambda bot, _token: chamadas.append(bot),
            caminho_stamps=tmp_path / "s.jsonl",
            gravar=False,
        )
        assert resultados[0].status == canario_semanal.STATUS_VERMELHO
        assert resultados[0].motivo == canario_semanal.MOTIVO_MODEL_NOT_FOUND
        assert chamadas == []

    def test_pin_pago_e_vermelho_sem_despachar(self, tmp_path: Path) -> None:
        chamadas: list[str] = []
        resultados = canario_semanal.executar(
            ("Virtus",),
            despachar=True,
            pins={"Virtus": "opencode/gpt-5-paid"},
            resolver_modelos=lambda _a: {"opencode/gpt-5-paid"},
            transporte_envio=lambda bot, _token: chamadas.append(bot),
            caminho_stamps=tmp_path / "s.jsonl",
            gravar=False,
        )
        assert resultados[0].status == canario_semanal.STATUS_VERMELHO
        assert resultados[0].motivo == canario_semanal.MOTIVO_PIN_PAGO
        assert chamadas == []

    def test_pin_ausente_e_vermelho_sem_despachar(self, tmp_path: Path) -> None:
        resultados = canario_semanal.executar(
            ("Virtus",),
            despachar=True,
            pins={},
            resolver_modelos=resolver_ok,
            transporte_envio=lambda _bot, _token: None,
            caminho_stamps=tmp_path / "s.jsonl",
            gravar=False,
        )
        assert resultados[0].status == canario_semanal.STATUS_VERMELHO
        assert resultados[0].motivo == canario_semanal.MOTIVO_PIN_AUSENTE

    def test_provedor_indisponivel_e_vermelho_sem_crash(self, tmp_path: Path) -> None:
        def explode(_agente: str) -> set[str]:
            raise RuntimeError("orca fora do ar")

        resultados = canario_semanal.executar(
            ("Virtus",),
            despachar=True,
            resolver_modelos=explode,
            transporte_envio=lambda _bot, _token: None,
            caminho_stamps=tmp_path / "s.jsonl",
            gravar=False,
        )
        assert resultados[0].motivo == canario_semanal.MOTIVO_PROVEDOR_INDISPONIVEL

    def test_frota_padrao_tem_os_8_pins_free_do_perfil_optimized(self) -> None:
        assert set(canario_semanal.PINS_PADRAO) == set(canario_semanal.FROTA)
        assert all(canario_semanal.eh_pin_gratis(pin) for pin in canario_semanal.PINS_PADRAO.values())

    def test_sentinela_usa_agente_vivo_opencode(self) -> None:
        assert canario_semanal.AGENTE_DO_BOT["Sentinela"] == "opencode"


class TestFaseColetar:
    def test_ack_tardio_dentro_de_24h_vira_verde(self, stamps: Path) -> None:
        pendente = enviar_um(stamps)
        token = f"CANARIO-OK-{pendente.request_id}"
        resultados = canario_semanal.fase_coletar(
            caminho_stamps=stamps,
            transporte_coleta=lambda _bot, _rid: [f"chat do bot: {token}"],
            agora=T0 + timedelta(hours=23),
        )
        assert [r.status for r in resultados] == [canario_semanal.STATUS_VERDE]
        assert resultados[0].motivo == canario_semanal.MOTIVO_ACK_RECEBIDO
        selos = [json.loads(linha) for linha in stamps.read_text(encoding="utf-8").splitlines()]
        assert [s["status"] for s in selos] == ["pendente", "verde"]
        assert selos[1]["request_id"] == selos[0]["request_id"] == pendente.request_id

    def test_sem_ack_dentro_do_prazo_continua_pendente_sem_selo_novo(self, stamps: Path) -> None:
        enviar_um(stamps)
        antes = stamps.read_text(encoding="utf-8")
        resultados = canario_semanal.fase_coletar(
            caminho_stamps=stamps,
            transporte_coleta=lambda _bot, _rid: ["recebido, obrigado"],
            agora=T0 + timedelta(hours=1),
        )
        assert [r.status for r in resultados] == [canario_semanal.STATUS_PENDENTE]
        assert stamps.read_text(encoding="utf-8") == antes

    def test_sem_ack_apos_o_prazo_vira_vermelho(self, stamps: Path) -> None:
        enviar_um(stamps)
        resultados = canario_semanal.fase_coletar(
            caminho_stamps=stamps,
            transporte_coleta=lambda _bot, _rid: None,
            agora=T0 + timedelta(hours=25),
        )
        assert [r.status for r in resultados] == [canario_semanal.STATUS_VERMELHO]
        assert resultados[0].motivo == canario_semanal.MOTIVO_SEM_ACK
        selos = [json.loads(linha) for linha in stamps.read_text(encoding="utf-8").splitlines()]
        assert [s["status"] for s in selos] == ["pendente", "vermelho"]

    def test_token_de_outro_request_nao_conta(self, stamps: Path) -> None:
        enviar_um(stamps)
        dentro = canario_semanal.fase_coletar(
            caminho_stamps=stamps,
            transporte_coleta=lambda _bot, _rid: ["CANARIO-OK-req_000000000000"],
            agora=T0 + timedelta(hours=2),
        )
        assert [r.status for r in dentro] == [canario_semanal.STATUS_PENDENTE]
        depois = canario_semanal.fase_coletar(
            caminho_stamps=stamps,
            transporte_coleta=lambda _bot, _rid: ["CANARIO-OK-req_000000000000"],
            agora=T0 + timedelta(hours=30),
        )
        assert [r.status for r in depois] == [canario_semanal.STATUS_VERMELHO]
        assert depois[0].motivo == canario_semanal.MOTIVO_SEM_ACK

    def test_pendente_resolvido_nao_e_reavaliado(self, stamps: Path) -> None:
        pendente = enviar_um(stamps)
        token = f"CANARIO-OK-{pendente.request_id}"
        canario_semanal.fase_coletar(
            caminho_stamps=stamps,
            transporte_coleta=lambda _bot, _rid: token,
            agora=T0 + timedelta(hours=1),
        )
        de_novo = canario_semanal.fase_coletar(
            caminho_stamps=stamps,
            transporte_coleta=lambda _bot, _rid: token,
            agora=T0 + timedelta(hours=2),
        )
        assert de_novo == []
        assert len(stamps.read_text(encoding="utf-8").splitlines()) == 2

    def test_erro_de_coleta_mantem_pendente_no_prazo_e_vermelho_depois(self, stamps: Path) -> None:
        def explode(_bot: str, _rid: str) -> list[str]:
            raise RuntimeError("orca fora do ar")

        enviar_um(stamps)
        dentro = canario_semanal.fase_coletar(
            caminho_stamps=stamps, transporte_coleta=explode, agora=T0 + timedelta(hours=1)
        )
        assert [r.status for r in dentro] == [canario_semanal.STATUS_PENDENTE]
        assert "orca fora do ar" in dentro[0].detalhe
        depois = canario_semanal.fase_coletar(
            caminho_stamps=stamps, transporte_coleta=explode, agora=T0 + timedelta(hours=30)
        )
        assert [r.status for r in depois] == [canario_semanal.STATUS_VERMELHO]
        assert "orca fora do ar" in depois[0].detalhe

    def test_coleta_sem_arquivo_nao_inventa_nada(self, tmp_path: Path) -> None:
        assert canario_semanal.fase_coletar(caminho_stamps=tmp_path / "nada.jsonl") == []


class TestRegistroAppendOnly:
    def test_selo_nao_reescreve_linhas_existentes(self, tmp_path: Path) -> None:
        caminho = tmp_path / "orca_dispatch_stamps.jsonl"
        antiga = json.dumps({"request_id": "req_antigo000001", "t": 1797887984.2178411}) + "\n"
        caminho.write_text(antiga, encoding="utf-8")
        enviar_um(caminho, bot="Fio")
        canario_semanal.fase_coletar(
            caminho_stamps=caminho,
            transporte_coleta=lambda _bot, rid: f"CANARIO-OK-{rid}",
            agora=T0 + timedelta(hours=3),
        )
        texto = caminho.read_text(encoding="utf-8")
        assert texto.startswith(antiga)
        linhas = texto.splitlines()
        assert len(linhas) == 3
        assert json.loads(linhas[1])["status"] == "pendente"
        assert json.loads(linhas[2])["status"] == "verde"


class TestDetectorCanario:
    def test_arquivo_ausente_e_ausencia_de_escopo(self, stamps: Path) -> None:
        assert titulos_canario(stamps) == []

    def test_idade_acima_de_9_dias_e_grave(self, stamps: Path) -> None:
        linhas = [selo_canario(bot, HOJE - timedelta(days=10)) for bot in saude_da_malha.CANARY_BOTS]
        stamps.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        sinais = titulos_canario(stamps)
        assert len(sinais) == 8
        assert all(s.grave for s in sinais)
        assert "10 dia" in sinais[0].titulo

    def test_exatamente_9_dias_nao_alarma(self, stamps: Path) -> None:
        linhas = [selo_canario(bot, HOJE - timedelta(days=9)) for bot in saude_da_malha.CANARY_BOTS]
        stamps.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        assert titulos_canario(stamps) == []

    def test_nunca_verde_e_grave_fail_open(self, stamps: Path) -> None:
        stamps.write_text(selo_canario("Virtus", HOJE, status="vermelho") + "\n", encoding="utf-8")
        sinais = titulos_canario(stamps)
        assert len(sinais) == 8
        assert all(s.grave for s in sinais)
        assert "sem verde em Virtus" in sinais[0].titulo

    def test_pendente_nao_e_verde_para_o_detector(self, stamps: Path) -> None:
        enviar_um(stamps, agora=datetime(2026, 12, 30, 12, 0, tzinfo=UTC))
        sinais = titulos_canario(stamps)
        assert len(sinais) == 8
        assert all(s.grave for s in sinais)

    def test_sel_os_de_despacho_antigos_sao_ignorados(self, stamps: Path) -> None:
        antigo = json.dumps({"request_id": "req_4be7adf0b842", "t": 1797887984.2178411, "eta_s": 30.0})
        stamps.write_text(antigo + "\n", encoding="utf-8")
        sinais = titulos_canario(stamps)
        assert len(sinais) == 8  # arquivo presente sem verde: fail-open, sem crash

    def test_linha_corrompida_e_sinal_grave(self, stamps: Path) -> None:
        linhas = [selo_canario(bot, HOJE) for bot in saude_da_malha.CANARY_BOTS]
        linhas.append("{linha-rasgada")
        stamps.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        sinais = titulos_canario(stamps)
        assert len(sinais) == 1
        assert sinais[0].grave
        assert "ILEGIVEL" in sinais[0].titulo

    def test_verde_recente_apaga_o_sinal_do_bot(self, stamps: Path) -> None:
        linhas = [selo_canario(bot, HOJE - timedelta(days=20)) for bot in saude_da_malha.CANARY_BOTS[1:]]
        linhas.append(selo_canario("Virtus", HOJE - timedelta(days=1)))
        stamps.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        sinais = titulos_canario(stamps)
        assert len(sinais) == 7
        assert all("Virtus" not in s.titulo for s in sinais)


class TestTransporteRealPiloto:
    """Piloto M3 (2026-12-30): sessao Orca fenceia o terminal efemero.

    `dispatch_to_bot` respondeu `consumer_fenced` ao `--from term_...` e o
    erro mandou dropar o `--from`: o envio cai para o direto da sessao
    chamadora, e a coleta varre bot chats + inbox. Hermetico: _run_orca falso.
    """

    def test_enviar_real_cai_para_direto_quando_fenced(self, monkeypatch: pytest.MonkeyPatch) -> None:
        chamadas: list[list[str]] = []
        corpos: list[str] = []

        def dispatch_fenced(*_args: object, **_kwargs: object) -> None:
            raise RuntimeError("comando falhou: {'code': 'consumer_fenced'}")

        def run_orca_falso(args: list[str], **_kwargs: object) -> dict[str, object]:
            chamadas.append(list(args))
            corpos.append(Path(args[args.index("--body-file") + 1]).read_text(encoding="utf-8"))
            return {"ok": True, "result": {"messageId": "msg_piloto"}}

        monkeypatch.setattr(canario_semanal.orca_bridge, "dispatch_to_bot", dispatch_fenced)
        monkeypatch.setattr(canario_semanal.orca_bridge, "_run_orca", run_orca_falso)
        canario_semanal.enviar_real("Sentinela", "CANARIO-OK-req_piloto000001")
        assert len(chamadas) == 1
        args = chamadas[0]
        assert "--from" not in args
        assert args[args.index("--to") + 1] == "bot:Sentinela"
        assert "CANARIO-OK-req_piloto000001" in corpos[0]

    def test_enviar_real_propaga_erro_nao_fenced(self, monkeypatch: pytest.MonkeyPatch) -> None:
        def dispatch_quebrado(*_args: object, **_kwargs: object) -> None:
            raise RuntimeError("terminal_not_found")

        monkeypatch.setattr(canario_semanal.orca_bridge, "dispatch_to_bot", dispatch_quebrado)
        with pytest.raises(RuntimeError, match="terminal_not_found"):
            canario_semanal.enviar_real("Sentinela", "CANARIO-OK-req_piloto000001")

    def test_coletar_real_varre_bot_chats_e_inbox(self, monkeypatch: pytest.MonkeyPatch) -> None:
        def run_orca_falso(args: list[str], **_kwargs: object) -> dict[str, object]:
            if args[:2] == ["bot", "chats"]:
                return {"ok": True, "result": {"chats": [{"lastSaid": "ultima fala qualquer"}]}}
            return {
                "ok": True,
                "result": {"messages": [{"body": "reply do bot\nCANARIO-OK-req_piloto000001"}]},
            }

        monkeypatch.setattr(canario_semanal.orca_bridge, "_run_orca", run_orca_falso)
        textos = canario_semanal.coletar_real("Sentinela", "req_piloto000001")
        assert any("CANARIO-OK-req_piloto000001" in t for t in textos)
        assert any("ultima fala" in t for t in textos)

    def test_coletar_real_ignora_lastasked_e_eco_do_proprio_envio(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """O token na pergunta do chamador nao e ack: so palavras do bot contam."""

        def run_orca_falso(args: list[str], **_kwargs: object) -> dict[str, object]:
            if args[:2] == ["bot", "chats"]:
                return {
                    "ok": True,
                    "result": {
                        "chats": [
                            {
                                "lastSaid": "sem token aqui",
                                "lastAsked": "responda CANARIO-OK-req_piloto000001",
                            }
                        ]
                    },
                }
            return {
                "ok": True,
                "result": {
                    "messages": [
                        {"body": ("Sonda canario semanal (sem trabalho real): responda CANARIO-OK-req_piloto000001")}
                    ]
                },
            }

        monkeypatch.setattr(canario_semanal.orca_bridge, "_run_orca", run_orca_falso)
        textos = canario_semanal.coletar_real("Sentinela", "req_piloto000001")
        assert not any("CANARIO-OK-req_piloto000001" in t for t in textos)


def test_sonda_e_detector_conversam_pelo_mesmo_arquivo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Ponta a ponta hermetica: enviar -> coletar -> detector le verde fresco."""
    caminho = tmp_path / "orca_dispatch_stamps.jsonl"
    monkeypatch.setattr(saude_da_malha, "CANARY_STAMPS", caminho)
    enviados = canario_semanal.executar(
        canario_semanal.FROTA,
        despachar=True,
        resolver_modelos=resolver_ok,
        transporte_envio=lambda _bot, _token: None,
        caminho_stamps=caminho,
        agora=T0,
    )
    assert all(r.status == canario_semanal.STATUS_PENDENTE for r in enviados)
    coletados = canario_semanal.fase_coletar(
        caminho_stamps=caminho,
        transporte_coleta=lambda _bot, rid: f"CANARIO-OK-{rid}",
        agora=T0 + timedelta(hours=5),
    )
    assert all(r.status == canario_semanal.STATUS_VERDE for r in coletados)
    assert titulos_canario(caminho, hoje=date(2026, 12, 30)) == []
    assert len(titulos_canario(caminho, hoje=date(2027, 1, 9))) == 8


def test_saude_da_malha_compartilha_constante_frota() -> None:
    assert saude_da_malha.CANARY_BOTS is canario_semanal.FROTA


def test_fase_coletar_le_orchestration_inbox_apenas_uma_vez_por_execucao(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    caminho = tmp_path / "orca_dispatch_stamps.jsonl"
    enviados = canario_semanal.executar(
        ("Virtus", "Sentinela"),
        despachar=True,
        resolver_modelos=resolver_ok,
        transporte_envio=lambda _bot, _token: None,
        caminho_stamps=caminho,
        agora=T0,
    )
    chamadas: list[tuple[str, ...]] = []

    def run_orca_falso(args: list[str]) -> dict[str, object]:
        chamadas.append(tuple(args[:2]))
        if args[:2] == ["orchestration", "inbox"]:
            return {
                "ok": True,
                "result": {"messages": [{"body": f"CANARIO-OK-{r.request_id}"} for r in enviados]},
            }
        return {"ok": True, "result": {"chats": []}}

    monkeypatch.setattr(canario_semanal.orca_bridge, "_run_orca", run_orca_falso)
    coletados = canario_semanal.fase_coletar(caminho_stamps=caminho, agora=T0 + timedelta(hours=1))
    assert all(r.status == canario_semanal.STATUS_VERDE for r in coletados)
    assert chamadas.count(("orchestration", "inbox")) == 1
    assert chamadas.count(("bot", "chats")) == 2
