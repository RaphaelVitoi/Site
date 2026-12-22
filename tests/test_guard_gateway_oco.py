"""Regras do guard da instancia oca do gateway MCP: o que ele repara e o que nao."""

from __future__ import annotations

import json
import pathlib
import subprocess

from scripts.ops import guard_gateway_oco as guard


def _relatorio(**estados: str) -> dict[str, dict[str, object]]:
    return {
        nome: {"estado": estado, "tools": 5 if estado == "ok" else 0, "erro": None} for nome, estado in estados.items()
    }


def test_classificar_ignora_quarentenados_declarados() -> None:
    resumo = guard.classificar(
        _relatorio(exa="ok", oco="oco", fora="inacessivel", neon="inacessivel"),
        {"neon"},
    )
    assert resumo["servidores"] == 3
    assert resumo["ocos"] == ["oco"]
    assert resumo["inacessiveis"] == ["fora"]
    assert resumo["todas_as_tools"] == 5


def test_deve_reparar_so_com_oco_e_gateway_alcancavel() -> None:
    oco = guard.classificar(_relatorio(exa="ok", servidor="oco"), set())
    reparar, _ = guard.deve_reparar(oco, None, agora=10_000.0)
    assert reparar

    saudavel = guard.classificar(_relatorio(exa="ok"), set())
    assert guard.deve_reparar(saudavel, None, agora=10_000.0) == (False, "nenhum servidor oco")

    parcial = guard.classificar(_relatorio(exa="inacessivel", servidor="oco"), set())
    reparar_parcial, motivo = guard.deve_reparar(parcial, None, agora=10_000.0)
    assert not reparar_parcial
    assert "inacessivel" in motivo


def test_resposta_ignora_keep_alive_e_casa_o_id() -> None:
    """Stream SSE multi-evento: nao pegar notificacao nem linha `data:` vazia."""
    stream = (
        "event: message\n"
        'data: {"jsonrpc": "2.0", "method": "notifications/progress", "params": {}}\n'
        "\n"
        "data:\n"
        "\n"
        'data: {"jsonrpc": "2.0", "id": 2, "result": {"tools": [{"name": "x"}]}}\n'
    )
    resposta = guard._resposta(stream, alvo_id=2)
    assert resposta["id"] == 2
    assert resposta["result"]["tools"] == [{"name": "x"}]


def test_servidor_sem_capability_de_tools_nao_e_oco(monkeypatch) -> None:
    """Servidor de resources/prompts apenas e legitimo e nem recebe tools/list."""
    metodos: list[str] = []

    def _post_fake(url, corpo, cabecalhos, *, alvo_id=None):
        metodos.append(str(corpo.get("method")))
        if corpo.get("method") == "initialize":
            return {"id": 1, "result": {"capabilities": {"resources": {}}}}, {}
        return {"id": 2, "result": {"tools": []}}, {}

    monkeypatch.setattr(guard, "_post", _post_fake)
    assert guard.sondar_servidor("http://127.0.0.1:1/servers/x/mcp")["estado"] == "ok"
    assert "tools/list" not in metodos


def test_servidor_oco_declara_tools_e_nao_lista(monkeypatch) -> None:
    def _post_oco(url, corpo, cabecalhos, *, alvo_id=None):
        if corpo.get("method") == "initialize":
            return {"id": 1, "result": {"capabilities": {"tools": {"listChanged": False}}}}, {}
        return {"id": 2, "result": {"tools": []}}, {}

    monkeypatch.setattr(guard, "_post", _post_oco)
    assert guard.sondar_servidor("http://127.0.0.1:1/servers/x/mcp")["estado"] == "oco"


def test_ausencia_de_resposta_a_tools_list_e_inacessivel_e_nao_oco(monkeypatch) -> None:
    """Notificacao no stream nao e resposta: sem id 2, o estado e inacessivel."""

    def _post_mudo(url, corpo, cabecalhos, *, alvo_id=None):
        if corpo.get("method") == "initialize":
            return {"id": 1, "result": {"capabilities": {"tools": {}}}}, {}
        return {}, {}

    monkeypatch.setattr(guard, "_post", _post_mudo)
    assert guard.sondar_servidor("http://127.0.0.1:1/servers/x/mcp")["estado"] == "inacessivel"


def test_resposta_sem_id_alvo_nao_cai_na_ultima_notificacao() -> None:
    stream = 'data: {"jsonrpc": "2.0", "method": "notifications/progress"}\n'
    assert guard._resposta(stream, alvo_id=2) == {}


def test_reparar_recusa_quando_gateway_nao_responde(monkeypatch) -> None:
    """Sem gateway vivo nada e derrubado: /End jamais roda as cegas."""
    chamadas: list[tuple[str, ...]] = []
    monkeypatch.setattr(guard, "_escutando", lambda host, porta: False)
    monkeypatch.setattr(guard, "_schtasks", lambda *a, **k: chamadas.append(a))
    resultado = guard.reparar("127.0.0.1", 8933)
    assert resultado["ok"] is False
    assert "nao reiniciar" in resultado["erro"]
    assert chamadas == []


def test_reparar_faz_end_espera_e_run_nessa_ordem(monkeypatch) -> None:
    """Ordem segura: /End -> porta fecha -> /Run -> porta volta -> aquecimento."""
    escutas = iter([True, True, False, False, True])
    chamadas: list[tuple[str, ...]] = []

    def _schtasks_fake(*argumentos: str, **_kwargs: object) -> subprocess.CompletedProcess[str]:
        chamadas.append(argumentos)
        return subprocess.CompletedProcess(args=list(argumentos), returncode=0, stdout="", stderr="")

    monkeypatch.setattr(guard, "_escutando", lambda host, porta: next(escutas, True))
    monkeypatch.setattr(guard, "_schtasks", _schtasks_fake)
    monkeypatch.setattr(guard.time, "sleep", lambda s: None)
    resultado = guard.reparar("127.0.0.1", 8933, espera_s=10, aquecimento_s=0)
    assert resultado["ok"] is True
    assert chamadas[0] == ("/End", "/TN", guard.TAREFA)
    assert chamadas[1] == ("/Run", "/TN", guard.TAREFA)


def test_registrar_execucao_deixa_rastro_jsonl(tmp_path: pathlib.Path) -> None:
    """Toda execucao deixa rastro: uma linha JSONL valida por run, append-only."""
    log = tmp_path / "guard.jsonl"
    guard.registrar_execucao({"evento": "execucao", "ocos": [], "exit": 0}, log_path=log)
    guard.registrar_execucao({"evento": "execucao", "ocos": ["x"], "exit": 1}, log_path=log)
    linhas = [json.loads(linha) for linha in log.read_text(encoding="utf-8").splitlines()]
    assert [linha["exit"] for linha in linhas] == [0, 1]
    assert all("ts" in linha and linha["evento"] == "execucao" for linha in linhas)


def test_deve_reparar_respeita_o_intervalo_de_uma_hora() -> None:
    oco = guard.classificar(_relatorio(servidor="oco"), set())
    recente = 10_000.0 - guard.INTERVALO_REPARO_S / 2
    reparar, motivo = guard.deve_reparar(oco, recente, agora=10_000.0)
    assert not reparar
    assert "reparo recente" in motivo
    assert guard.deve_reparar(oco, 10_000.0 - guard.INTERVALO_REPARO_S - 1, agora=10_000.0)[0]
