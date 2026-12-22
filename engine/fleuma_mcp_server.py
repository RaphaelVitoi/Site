#!/usr/bin/env python3
"""Servidor MCP (stdio) ``fleuma-bridge`` -- ponte da casa Nod para o braco Fleuma.

Exposto pelo gateway MCP compartilhado em
``http://127.0.0.1:8933/servers/fleuma-bridge/mcp`` (declarado em
``nucleo/overlays.json``, condutor ``todos``). Tools:

  - ``fleuma_status``: roster canonico, perfis de cascata e politica da ponte;
  - ``fleuma_contract``: valida Target Lock + prova e devolve o contrato
    congelado sem chamar LLM (pre-visualizacao segura);
  - ``fleuma_pulse``: executa um pulso efemero completo (10-90 s, in-place) e
    devolve veredito Tri-State, devolutorio comprimido e cinza fertil.

Stdout e reservado ao JSON-RPC do MCP; logs vao para stderr.
"""

from __future__ import annotations

from datetime import UTC, datetime
import json
import logging
from pathlib import Path
import sys
import time

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stderr,
    format="[FLEUMA MCP] %(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger("fleuma_mcp_server")

SITE_ROOT = Path(__file__).resolve().parents[1]
if str(SITE_ROOT) not in sys.path:
    sys.path.insert(0, str(SITE_ROOT))

try:
    from mcp.server.mcpserver import MCPServer
except ImportError:  # pragma: no cover - compatibilidade com SDK antigo
    from mcp.server.fastmcp import FastMCP as MCPServer  # type: ignore[no-redef]  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

from engine.fleuma_bridge import FleumaBridge  # noqa: E402  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

server = MCPServer("fleuma-bridge")
_bridge = FleumaBridge()


RASTRO = SITE_ROOT / "data" / "hm2" / "fleuma_pulses.jsonl"


def _json(data: object) -> str:
    return json.dumps(data, ensure_ascii=False)


def _registrar_rastro(
    tool: str, entrada: dict[str, object], saida: str, duracao_ms: float, *, caminho: Path | None = None
) -> None:
    """Uma linha JSONL por chamada da ponte.

    O corpo (Nod) e efemero e nao guarda memoria: sem este rastro, um pulso que
    nao devolve nada no chat deixa o diagnostico impossivel (medido 2026-12-22).
    Nunca derruba a ferramenta: falha de disco vira aviso.
    """
    try:
        destino = caminho or RASTRO
        destino.parent.mkdir(parents=True, exist_ok=True)
        linha = {
            "ts": datetime.now(UTC).isoformat(timespec="seconds"),
            "tool": tool,
            "entrada": entrada,
            "saida": saida[:600],
            "ms": round(duracao_ms, 1),
        }
        with destino.open("a", encoding="utf-8", newline="\n") as arquivo:
            arquivo.write(json.dumps(linha, ensure_ascii=False) + "\n")
    except OSError:
        logger.warning("nao foi possivel gravar o rastro da chamada %s", tool)


@server.tool(
    name="fleuma_status",
    description=(
        "Estado da ponte Fleuma (casa Nod -> braco Vermelho): roster canonico "
        "(phlegma, scintilla, acies, cauter, crux, cinis), perfis de cascata e politica."
    ),
)
def fleuma_status() -> str:
    """Devolve roster, perfis e politica da ponte em JSON."""
    inicio = time.monotonic()
    try:
        saida = _json(_bridge.status())
    except Exception as exc:  # noqa: BLE001  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso -- tool nunca derruba o servidor
        logger.exception("falha em fleuma_status")
        saida = _json({"schema": "fleuma-bridge/v1", "error": str(exc)})
    _registrar_rastro("fleuma_status", {}, saida, (time.monotonic() - inicio) * 1000)
    return saida


@server.tool(
    name="fleuma_contract",
    description=(
        "Valida Target Lock (1-4 arquivos do Site) e prova allowlist, devolvendo o "
        "contrato congelado do pulso sem chamar LLM e sem editar arquivos."
    ),
)
def fleuma_contract(
    objective: str,
    target_lock: list[str],
    proof_argv: list[str],
    budget_s: float = 90.0,
    anticipation_min: float = 0.75,
) -> str:
    """Pre-visualiza o contrato minimo de um pulso Fleuma."""
    inicio = time.monotonic()
    entrada: dict[str, object] = {
        "objective": objective[:200],
        "target_lock": target_lock,
        "proof_argv": proof_argv,
        "budget_s": budget_s,
    }
    try:
        saida = _json(
            _bridge.contract(
                objective,
                target_lock,
                proof_argv,
                budget_s=budget_s,
                anticipation_min=anticipation_min,
            )
        )
    except Exception as exc:  # noqa: BLE001  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso
        saida = _json({"schema": "fleuma-contract/v1", "ok": False, "error": str(exc)})
    _registrar_rastro("fleuma_contract", entrada, saida, (time.monotonic() - inicio) * 1000)
    return saida


@server.tool(
    name="fleuma_pulse",
    description=(
        "Executa um pulso efemero da Equipe Fleuma (Vermelho): 10-90 s, in-place, "
        "Target Lock de 1-4 arquivos, prova independente Tri-State, rollback em falha, "
        "cinza fertil e devolutorio (mudou/verificado/nao verificado/resta). "
        "Nunca cria bots, nunca guarda memoria e nunca faz commit/push."
    ),
)
async def fleuma_pulse(
    objective: str,
    target_lock: list[str],
    proof_argv: list[str],
    budget_s: float = 90.0,
    anticipation_min: float = 0.75,
) -> str:
    """Executa o pulso e devolve o resultado JSON (schema fleuma-pulse/v1)."""
    inicio = time.monotonic()
    entrada: dict[str, object] = {
        "objective": objective[:200],
        "target_lock": target_lock,
        "proof_argv": proof_argv,
        "budget_s": budget_s,
    }
    try:
        result = await _bridge.pulse_async(
            objective,
            target_lock,
            proof_argv,
            budget_s=budget_s,
            anticipation_min=anticipation_min,
        )
        saida = _json(result)
    except Exception as exc:  # noqa: BLE001  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso
        logger.info("pulso recusado/erro: %s", exc)
        saida = _json(
            {
                "schema": "fleuma-pulse/v1",
                "verdict": "FALHOU",
                "error": str(exc),
                "changed_files": [],
                "rolled_back": False,
            }
        )
    _registrar_rastro("fleuma_pulse", entrada, saida, (time.monotonic() - inicio) * 1000)
    return saida


if __name__ == "__main__":
    logger.info("Iniciando Fleuma Bridge MCP Server (stdio)...")
    server.run(transport="stdio")
