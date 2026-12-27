#!/usr/bin/env python
"""Guard da instancia oca do gateway MCP compartilhado (:8933).

Medido em 2026-12-22: o gateway servia `icm-skills-router` como "configured" no
`/status`, mas a instancia filha respondia `tools/list` vazio e todo
`tools/call` voltava `isError` sem texto. O canario MCP viu a falha e colocou o
servidor em `quarentena_auto`, degradando a capacidade `roteamento_skills_icm`
-- o portao de reparo (`Repair-SharedMcpGateway.ps1`) sozinho nao via nada,
porque ele conta servidores presentes, nao servidores que respondem.

Este guard sonda cada servidor do gateway (`initialize` -> `tools/list`) e,
com `--reparar`, reinicia a tarefa agendada quando ha servidor oco. Regras de
seguranca do reparo:

- so repara quando o gateway responde ao `/status` e NENHUM servidor esta
  inacessivel (inacessivel = gateway fora, onde reiniciar e outra decisao);
- no maximo 1 reparo por hora (estado em `data/hm2`, ignorado pelo git);
- nunca repara servidor em quarentena declarada pelo nucleo.

Uso:
    .venv/Scripts/python.exe scripts/ops/guard_gateway_oco.py            # so relata
    .venv/Scripts/python.exe scripts/ops/guard_gateway_oco.py --reparar  # repara se oco
"""

from __future__ import annotations

import argparse
import contextlib
from datetime import UTC, datetime
import json
import pathlib
import subprocess
import sys
import time
from typing import Any
import urllib.request

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
RAIZ = REPO_ROOT.parent
NUCLEO = RAIZ / "nucleo" / "nucleo_compartilhado.json"
ESTADO = REPO_ROOT / "data" / "hm2" / "orca_gateway_guard.json"
LOG = REPO_ROOT / "data" / "hm2" / "orca_gateway_guard.jsonl"
TAREFA = "SOTA_Shared_MCP_Gateway"
INTERVALO_REPARO_S = 3600
ESPERA_REINICIO_S = 90
TIMEOUT_S = 10
AQUECIMENTO_S = 8


def _gateway() -> tuple[str, int]:
    nucleo = json.loads(NUCLEO.read_text(encoding="utf-8-sig"))
    gw = nucleo["mcp"]["gateway"]
    return str(gw["host"]), int(gw["port"])


def _loopback_gateway_url(host: str, porta: int, path: str) -> str:
    """Valida loopback antes de montar URL HTTP do gateway MCP local (anti-SSRF)."""
    if host not in {"127.0.0.1", "localhost", "::1"}:
        raise ValueError(f"gateway MCP deve ser loopback, recebido host={host!r}")
    return f"http://{host}:{porta}{path}"  # NOSONAR - loopback gateway MCP local


def servidores_do_gateway(host: str, porta: int) -> list[str]:
    """Nomes que o proprio gateway declara configurados; vazio se ele nao responde."""
    url = _loopback_gateway_url(host, porta, "/status")
    with urllib.request.urlopen(url, timeout=TIMEOUT_S) as r:  # noqa: S310  # Record-Id: registro-2026-12-22-guard-gateway-oco
        status = json.loads(r.read().decode("utf-8"))
    return sorted(status.get("server_instances") or {})


def _mensagens(texto: str) -> list[dict[str, Any]]:
    """Objetos JSON-RPC de um corpo JSON ou stream SSE: ignora keep-alive e linha ilegivel."""
    mensagens: list[dict[str, Any]] = []
    for linha in texto.splitlines():
        if not linha.startswith("data:"):
            continue
        bruto = linha[5:].strip()
        if not bruto:
            continue
        try:
            item = json.loads(bruto)
        except json.JSONDecodeError:
            continue
        if isinstance(item, dict):
            mensagens.append(item)
    if not mensagens and texto.strip():
        unico = json.loads(texto)
        if isinstance(unico, dict):
            mensagens.append(unico)
    return mensagens


def _resposta(texto: str, alvo_id: int | None = None) -> dict[str, Any]:
    """Mensagem do `alvo_id` (ou a ultima recebida) -- nunca um evento intermediario."""
    mensagens = _mensagens(texto)
    if alvo_id is not None:
        # Sem fallback para notificacao: ausencia de resposta e ausencia de
        # prova, e o chamador a trata como inacessivel.
        for item in reversed(mensagens):
            if item.get("id") == alvo_id:
                return item
        return {}
    return mensagens[-1] if mensagens else {}


def _post(
    url: str, corpo: dict[str, Any], cabecalhos: dict[str, str], *, alvo_id: int | None = None
) -> tuple[dict[str, Any], dict[str, str]]:
    pedido = urllib.request.Request(  # noqa: S310 - url montada a partir do nucleo (loopback)  # Record-Id: registro-2026-12-22-guard-gateway-oco
        url, data=json.dumps(corpo).encode(), method="POST", headers=cabecalhos
    )
    with urllib.request.urlopen(pedido, timeout=TIMEOUT_S) as r:  # noqa: S310  # Record-Id: registro-2026-12-22-guard-gateway-oco
        return _resposta(r.read().decode("utf-8", "replace"), alvo_id), dict(r.headers)


def sondar_servidor(url: str) -> dict[str, Any]:
    """`tools/list` de um servidor do gateway: {estado: ok|oco|inacessivel, tools, erro}."""
    base = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    try:
        init, cab = _post(
            url,
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2025-03-26",
                    "capabilities": {},
                    "clientInfo": {"name": "guard-gateway", "version": "1"},
                },
            },
            base,
            alvo_id=1,
        )
        declaradas = (init.get("result") or {}).get("capabilities") or {}
        sessao = next((v for k, v in cab.items() if k.lower() == "mcp-session-id"), None)
        if sessao:
            base["Mcp-Session-Id"] = sessao
        _post(url, {"jsonrpc": "2.0", "method": "notifications/initialized"}, base)
        if "tools" not in declaradas:
            # Servidor estrito so de resources/prompts responderia -32601 a tools/list.
            return {"estado": "ok", "tools": 0, "erro": None}
        resposta, _ = _post(url, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, base, alvo_id=2)
    except (OSError, ValueError) as erro:
        return {"estado": "inacessivel", "tools": 0, "erro": f"{type(erro).__name__}: {erro}"[:160]}
    finally:
        if "Mcp-Session-Id" in base:
            pedido_fim = urllib.request.Request(  # noqa: S310 - loopback do nucleo  # Record-Id: registro-2026-12-22-guard-gateway-oco
                url, method="DELETE", headers=base
            )
            with contextlib.suppress(OSError):
                urllib.request.urlopen(pedido_fim, timeout=5).close()  # noqa: S310  # Record-Id: registro-2026-12-22-guard-gateway-oco
    if "error" in resposta:
        return {"estado": "inacessivel", "tools": 0, "erro": f"rpc: {str(resposta['error'])[:150]}"}
    if "result" not in resposta:
        return {"estado": "inacessivel", "tools": 0, "erro": "sem resposta a tools/list"}
    tools = resposta["result"].get("tools") or []
    if not tools:
        return {"estado": "oco", "tools": 0, "erro": "tools/list vazio com capability declarada"}
    return {"estado": "ok", "tools": len(tools), "erro": None}


def classificar(relatorio: dict[str, dict[str, Any]], quarentenados: set[str]) -> dict[str, Any]:
    """Resumo puro do relatorio por servidor, ignorando os quarentenados declarados."""
    medidos = {nome: d for nome, d in relatorio.items() if nome not in quarentenados}
    ocos = sorted(n for n, d in medidos.items() if d["estado"] == "oco")
    inacessiveis = sorted(n for n, d in medidos.items() if d["estado"] == "inacessivel")
    return {
        "servidores": len(medidos),
        "ok": sorted(n for n, d in medidos.items() if d["estado"] == "ok"),
        "ocos": ocos,
        "inacessiveis": inacessiveis,
        "todas_as_tools": sum(int(d.get("tools") or 0) for d in medidos.values()),
    }


def deve_reparar(resumo: dict[str, Any], ultimo_reparo_epoch: float | None, agora: float) -> tuple[bool, str]:
    """Regra pura do reparo: oco sim, inacessivel nao, e no maximo 1 por hora."""
    if not resumo["ocos"]:
        return False, "nenhum servidor oco"
    if resumo["inacessiveis"]:
        return False, f"gateway parcialmente inacessivel ({len(resumo['inacessiveis'])}); nao reiniciar as cegas"
    if ultimo_reparo_epoch is not None and agora - ultimo_reparo_epoch < INTERVALO_REPARO_S:
        restante = int(INTERVALO_REPARO_S - (agora - ultimo_reparo_epoch))
        return False, f"reparo recente; aguardar {restante}s"
    return True, f"{len(resumo['ocos'])} servidor(es) oco(s): {', '.join(resumo['ocos'])}"


def _ler_estado() -> dict[str, Any]:
    if not ESTADO.is_file():
        return {}
    return json.loads(ESTADO.read_text(encoding="utf-8"))


def _gravar_estado(estado: dict[str, Any]) -> None:
    ESTADO.parent.mkdir(parents=True, exist_ok=True)
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def registrar_execucao(entrada: dict[str, Any], *, log_path: pathlib.Path | None = None) -> pathlib.Path:
    """Anexa uma linha JSONL por execucao: rastro explicito de inicio, fim e resultado.

    O silencio do chat nunca pode ser o unico sinal de que a automacao rodou --
    foi exatamente essa ambiguidade que deixou o run das 06:00 sem leitura.
    """
    destino = log_path or LOG
    destino.parent.mkdir(parents=True, exist_ok=True)
    registro = {"ts": datetime.now(UTC).isoformat(timespec="seconds"), **entrada}
    with destino.open("a", encoding="utf-8", newline="\n") as arquivo:
        arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
    return destino


def _escutando(host: str, porta: int) -> bool:
    try:
        servidores_do_gateway(host, porta)
    except OSError:
        return False
    return True


def _schtasks(*argumentos: str, timeout: float = 30) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603,S607  # Record-Id: registro-2026-12-22-guard-gateway-oco
        ["schtasks", *argumentos], capture_output=True, text=True, timeout=timeout
    )


def reparar(
    host: str,
    porta: int,
    *,
    espera_s: float = ESPERA_REINICIO_S,
    aquecimento_s: float = AQUECIMENTO_S,
) -> dict[str, Any]:
    """Reinicia a tarefa agendada do gateway pelo proprio agendador e espera a porta voltar.

    A ordem e /End -> esperar a porta fechar -> /Run: se o /End falhar, nada foi
    derrubado; nunca existe a janela "gateway morto sem restauracao".
    """
    if not _escutando(host, porta):
        return {"ok": False, "erro": f"gateway nao responde em {porta}; nao reiniciar as cegas"}
    _schtasks("/End", "/TN", TAREFA)
    limite = time.monotonic() + 20
    while _escutando(host, porta) and time.monotonic() < limite:
        time.sleep(1)
    if _escutando(host, porta):
        return {"ok": False, "erro": "porta continua escutando apos schtasks /End"}
    inicio = time.monotonic()
    run = _schtasks("/Run", "/TN", TAREFA)
    if run.returncode != 0:
        return {"ok": False, "erro": f"schtasks /Run falhou: {(run.stderr or run.stdout).strip()[:150]}"}
    while time.monotonic() - inicio < espera_s:
        if _escutando(host, porta):
            # /status responde antes dos servidores filhos ficarem prontos.
            time.sleep(aquecimento_s)
            return {"ok": True, "espera_s": round(time.monotonic() - inicio, 1)}
        time.sleep(2)
    return {"ok": False, "erro": f"porta {porta} nao voltou em {espera_s}s"}


def _sondar_todos(host: str, porta: int, servidores: list[str]) -> dict[str, dict[str, Any]]:
    return {nome: sondar_servidor(_loopback_gateway_url(host, porta, f"/servers/{nome}/mcp")) for nome in servidores}


def _tentar_reparo(
    host: str,
    porta: int,
    servidores: list[str],
    quarentenados: set[str],
    estado: dict[str, Any],
    motivo: str,
    agora: float,
) -> tuple[dict[str, Any], dict[str, dict[str, Any]], dict[str, Any]]:
    # Cooldown por TENTATIVA: reparo que falha nao pode virar loop de reinicio.
    estado["ultimo_reparo_epoch"] = agora
    estado["ultimo_reparo_em"] = datetime.now(UTC).isoformat(timespec="seconds")
    estado["ultimo_motivo"] = motivo
    try:
        resultado = reparar(host, porta)
    except Exception as erro:  # noqa: BLE001 - nunca morrer com o gateway ja reiniciado
        resultado = {"ok": False, "erro": f"{type(erro).__name__}: {erro}"}
    estado["ultimo_resultado_reparo"] = resultado
    relatorio: dict[str, dict[str, Any]] = {}
    resumo: dict[str, Any] = {}
    if resultado["ok"]:
        relatorio = _sondar_todos(host, porta, servidores)
        resumo = classificar(relatorio, quarentenados)
    return resultado, relatorio, resumo


def _carregar_quarentenados() -> set[str]:
    nucleo = json.loads(NUCLEO.read_text(encoding="utf-8-sig"))
    overlays = json.loads((NUCLEO.parent / "overlays.json").read_text(encoding="utf-8-sig"))
    return set(overlays.get("quarentena") or {}) | set(nucleo["mcp"].get("quarentenados") or {})


def _registrar_e_exibir_erro_gateway(host: str, porta: int, erro: OSError, as_json: bool) -> int:
    saida = {"gateway": f"{host}:{porta}", "resumo": None, "erro": f"gateway inacessivel: {erro}"}
    registrar_execucao({"evento": "execucao", "gateway": saida["gateway"], "erro": saida["erro"], "exit": 1})
    print(json.dumps(saida, ensure_ascii=False, indent=2) if as_json else saida["erro"])
    return 1


def _registrar_execucao_ok(saida: dict[str, Any]) -> None:
    resumo = saida["resumo"]
    reparo = saida["reparo"]
    resultado = reparo["executado"]
    registrar_execucao(
        {
            "evento": "execucao",
            "gateway": saida["gateway"],
            "servidores": resumo["servidores"],
            "tools": resumo["todas_as_tools"],
            "ocos": resumo["ocos"],
            "inacessiveis": resumo["inacessiveis"],
            "reparo_decidido": reparo["decidido"],
            "reparo_motivo": reparo["motivo"],
            "reparo_ok": None if resultado is None else resultado["ok"],
            "exit": saida["exit"],
        }
    )


def _emitir_relatorio_saida(saida: dict[str, Any], host: str, porta: int, as_json: bool) -> None:
    if as_json:
        print(json.dumps(saida, ensure_ascii=False, indent=2))
        return
    resumo = saida["resumo"]
    reparo = saida["reparo"]
    resultado = reparo["executado"]
    sufixo_reparo = f" -> {resultado}" if resultado else ""
    print(f"gateway {host}:{porta} | servidores={resumo['servidores']} tools={resumo['todas_as_tools']}")
    print(f"  ocos: {resumo['ocos'] or 'nenhum'} | inacessiveis: {resumo['inacessiveis'] or 'nenhum'}")
    print(f"  reparo: {'sim' if reparo['decidido'] else 'nao'} ({reparo['motivo']}){sufixo_reparo}")
    print(f"  rastro: {LOG}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Guard da instancia oca do gateway MCP compartilhado")
    parser.add_argument("--reparar", action="store_true", help="Reinicia a tarefa do gateway se houver servidor oco")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    host, porta = _gateway()
    quarentenados = _carregar_quarentenados()

    try:
        servidores = servidores_do_gateway(host, porta)
    except OSError as erro:
        return _registrar_e_exibir_erro_gateway(host, porta, erro, args.json)

    relatorio = _sondar_todos(host, porta, servidores)
    resumo = classificar(relatorio, quarentenados)
    estado = _ler_estado()
    agora = time.time()
    reparar_agora, motivo = deve_reparar(resumo, estado.get("ultimo_reparo_epoch"), agora)
    resultado: dict[str, Any] | None = None
    if args.reparar and reparar_agora:
        resultado, novo_rel, novo_res = _tentar_reparo(host, porta, servidores, quarentenados, estado, motivo, agora)
        if novo_rel:
            relatorio, resumo = novo_rel, novo_res
    estado["ultima_sondagem_em"] = datetime.now(UTC).isoformat(timespec="seconds")
    estado["ultimo_resumo"] = resumo
    _gravar_estado(estado)

    fim = 0 if not resumo["ocos"] and not resumo["inacessiveis"] else 1
    saida = {
        "gateway": f"{host}:{porta}",
        "resumo": resumo,
        "reparo": {"decidido": reparar_agora, "motivo": motivo, "executado": resultado},
        "por_servidor": relatorio,
        "exit": fim,
    }
    _registrar_execucao_ok(saida)
    _emitir_relatorio_saida(saida, host, porta, args.json)
    return fim


if __name__ == "__main__":
    sys.exit(main())
