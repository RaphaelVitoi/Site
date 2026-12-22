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
import urllib.error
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


def _gateway() -> tuple[str, int]:
    nucleo = json.loads(NUCLEO.read_text(encoding="utf-8-sig"))
    gw = nucleo["mcp"]["gateway"]
    return str(gw["host"]), int(gw["port"])


def servidores_do_gateway(host: str, porta: int) -> list[str]:
    """Nomes que o proprio gateway declara configurados; vazio se ele nao responde."""
    with urllib.request.urlopen(f"http://{host}:{porta}/status", timeout=TIMEOUT_S) as r:  # noqa: S310  # Record-Id: registro-2026-12-22-guard-gateway-oco
        status = json.loads(r.read().decode("utf-8"))
    return sorted(status.get("server_instances") or {})


def _post(url: str, corpo: dict[str, Any], cabecalhos: dict[str, str]) -> tuple[dict[str, Any], dict[str, str]]:
    pedido = urllib.request.Request(  # noqa: S310 - url montada a partir do nucleo (loopback)  # Record-Id: registro-2026-12-22-guard-gateway-oco
        url, data=json.dumps(corpo).encode(), method="POST", headers=cabecalhos
    )
    with urllib.request.urlopen(pedido, timeout=TIMEOUT_S) as r:  # noqa: S310  # Record-Id: registro-2026-12-22-guard-gateway-oco
        texto = r.read().decode("utf-8", "replace")
        dados: dict[str, Any] = {}
        for linha in texto.splitlines():
            if linha.startswith("data:"):
                dados = json.loads(linha[5:].strip())
        if not dados and texto.strip():
            dados = json.loads(texto)
        return dados, dict(r.headers)


def sondar_servidor(url: str) -> dict[str, Any]:
    """`tools/list` de um servidor do gateway: {estado: ok|oco|inacessivel, tools, erro}."""
    base = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    try:
        _, cab = _post(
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
        )
        sessao = next((v for k, v in cab.items() if k.lower() == "mcp-session-id"), None)
        if sessao:
            base["Mcp-Session-Id"] = sessao
        _post(url, {"jsonrpc": "2.0", "method": "notifications/initialized"}, base)
        resposta, _ = _post(url, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, base)
    except (urllib.error.URLError, OSError, ValueError, json.JSONDecodeError) as erro:
        return {"estado": "inacessivel", "tools": 0, "erro": f"{type(erro).__name__}: {erro}"[:160]}
    finally:
        if "Mcp-Session-Id" in base:
            pedido_fim = urllib.request.Request(  # noqa: S310 - loopback do nucleo  # Record-Id: registro-2026-12-22-guard-gateway-oco
                url, method="DELETE", headers=base
            )
            with contextlib.suppress(urllib.error.URLError, OSError):
                urllib.request.urlopen(pedido_fim, timeout=5).close()  # noqa: S310  # Record-Id: registro-2026-12-22-guard-gateway-oco
    if "error" in resposta:
        return {"estado": "inacessivel", "tools": 0, "erro": f"rpc: {str(resposta['error'])[:150]}"}
    tools = resposta.get("result", {}).get("tools") or []
    if not tools:
        return {"estado": "oco", "tools": 0, "erro": "tools/list vazio"}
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


def _pid_da_porta(porta: int) -> int | None:
    import psutil  # noqa: PLC0415 - so o caminho de reparo precisa

    for conexao in psutil.net_connections(kind="tcp"):
        if tuple(conexao.laddr)[1] == porta and conexao.status == psutil.CONN_LISTEN:
            return conexao.pid
    return None


def reparar(host: str, porta: int) -> dict[str, Any]:
    """Reinicia a tarefa agendada do gateway e espera a porta voltar a escutar."""
    pid = _pid_da_porta(porta)
    if pid is None:
        return {"ok": False, "erro": f"nenhum processo escutando em {porta}"}
    import psutil  # noqa: PLC0415

    processo = psutil.Process(pid)
    processo.kill()
    try:
        processo.wait(timeout=15)
    except psutil.TimeoutExpired:
        return {"ok": False, "erro": f"processo {pid} nao terminou em 15s"}
    subprocess.run(["schtasks", "/Run", "/TN", TAREFA], check=True, capture_output=True)  # noqa: S603,S607  # Record-Id: registro-2026-12-22-guard-gateway-oco
    inicio = time.monotonic()
    while time.monotonic() - inicio < ESPERA_REINICIO_S:
        try:
            servidores_do_gateway(host, porta)
            return {"ok": True, "pid_antigo": pid, "espera_s": round(time.monotonic() - inicio, 1)}
        except (urllib.error.URLError, OSError):
            time.sleep(2)
    return {"ok": False, "erro": f"porta {porta} nao voltou em {ESPERA_REINICIO_S}s", "pid_antigo": pid}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Guard da instancia oca do gateway MCP compartilhado")
    parser.add_argument("--reparar", action="store_true", help="Reinicia a tarefa do gateway se houver servidor oco")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    host, porta = _gateway()
    nucleo = json.loads(NUCLEO.read_text(encoding="utf-8-sig"))
    overlays = json.loads((NUCLEO.parent / "overlays.json").read_text(encoding="utf-8-sig"))
    quarentenados = set(overlays.get("quarentena") or {}) | set(nucleo["mcp"].get("quarentenados") or {})

    try:
        servidores = servidores_do_gateway(host, porta)
    except (urllib.error.URLError, OSError) as erro:
        saida = {"gateway": f"{host}:{porta}", "resumo": None, "erro": f"gateway inacessivel: {erro}"}
        registrar_execucao({"evento": "execucao", "gateway": saida["gateway"], "erro": saida["erro"], "exit": 1})
        print(json.dumps(saida, ensure_ascii=False, indent=2) if args.json else saida["erro"])
        return 1

    relatorio = {nome: sondar_servidor(f"http://{host}:{porta}/servers/{nome}/mcp") for nome in servidores}
    resumo = classificar(relatorio, quarentenados)
    estado = _ler_estado()
    ultimo = estado.get("ultimo_reparo_epoch")
    agora = time.time()
    reparar_agora, motivo = deve_reparar(resumo, ultimo, agora)
    resultado: dict[str, Any] | None = None
    if args.reparar and reparar_agora:
        resultado = reparar(host, porta)
        if resultado["ok"]:
            estado["ultimo_reparo_epoch"] = agora
            estado["ultimo_reparo_em"] = datetime.now(UTC).isoformat(timespec="seconds")
            estado["ultimo_motivo"] = motivo
            relatorio = {nome: sondar_servidor(f"http://{host}:{porta}/servers/{nome}/mcp") for nome in servidores}
            resumo = classificar(relatorio, quarentenados)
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
    registrar_execucao(
        {
            "evento": "execucao",
            "gateway": saida["gateway"],
            "servidores": resumo["servidores"],
            "tools": resumo["todas_as_tools"],
            "ocos": resumo["ocos"],
            "inacessiveis": resumo["inacessiveis"],
            "reparo_decidido": reparar_agora,
            "reparo_motivo": motivo,
            "reparo_ok": None if resultado is None else resultado["ok"],
            "exit": fim,
        }
    )
    if args.json:
        print(json.dumps(saida, ensure_ascii=False, indent=2))
    else:
        print(f"gateway {host}:{porta} | servidores={resumo['servidores']} tools={resumo['todas_as_tools']}")
        print(f"  ocos: {resumo['ocos'] or 'nenhum'} | inacessiveis: {resumo['inacessiveis'] or 'nenhum'}")
        print(f"  reparo: {'sim' if reparar_agora else 'nao'} ({motivo})" + (f" -> {resultado}" if resultado else ""))
        print(f"  rastro: {LOG}")
    return fim


if __name__ == "__main__":
    sys.exit(main())
