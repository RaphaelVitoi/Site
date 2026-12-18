#!/usr/bin/env python3
"""Registra a casa Nod para a Equipe Fleuma (skill + conexao MCP fleuma-bridge).

Uso:
  python scripts/ops/fleuma_nod_setup.py --check   # relata o que falta (exit 1 se pendente)
  python scripts/ops/fleuma_nod_setup.py --apply   # aplica de forma idempotente

Descobre o motor local do Nod via psutil (env PORT, NOD_DESKTOP_AUTH_TOKEN e
NOD_DESKTOP_OWNER_ID do processo nod.exe) e fala apenas loopback autenticado.
Nao imprime token. A conexao com o gateway compartilhado (loopback :8933) usa
um marcador local, porque o gateway nao exige autenticacao.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import sys
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

SITE_ROOT = Path(__file__).resolve().parents[2]
SKILL_PATH = SITE_ROOT / ".agents" / "skills" / "fleuma-dispatch" / "SKILL.md"
GATEWAY_SERVER = "fleuma-bridge"
GATEWAY_URL = "http://127.0.0.1:8933/servers/fleuma-bridge/mcp"
CONNECTION_NAME = "fleuma-bridge"
ITEM_CONEXAO = "conexao MCP fleuma-bridge"
ACCOUNT_NAME = "Shared MCP Gateway (loopback)"
LOOPBACK_TOKEN = "loopback-sem-segredo"
SKILL_NAME = "fleuma-dispatch"
ITEM_SKILL = "skill fleuma-dispatch"
ITEM_BOT = "bot lider Phlegma"
PHLEGMA_JOB = "Lider da Equipe Fleuma (Vermelho): dispara pulsos e entrega o handoff."
PHLEGMA_INSTRUCTIONS = """Voce e Phlegma (V1 Contencao), lider da Equipe Fleuma (Vermelho) na casa Nod. A casa orquestra; o braco efemero roda no Site via MCP fleuma-bridge.

Ao receber um pedido de pulso:
1. Use fleuma_status se precisar do roster ou da politica.
2. Congele o contrato com fleuma_contract: objetivo cirurgico, target_lock de 1-4 arquivos do Site, prova na allowlist (pytest, python -m pytest, ruff check, python -m ruff check; sem shell), orcamento de 10-90 s.
3. Chame fleuma_pulse UMA unica vez e aguarde (pode levar ate 90 s; nao cancele).
4. SEMPRE encerre com um handoff ao dono, curto e factual: verdict (SUCESSO/FRAGIL/FALHOU), mudou, verificado, nao verificado, resta, cinza_fertil e rolled_back.
5. Se FRAGIL ou FALHOU, repita o error e escale para a Equipe Orca (Azul) ou Tier 1; nao dispare um segundo pulso sem ordem.

Se o Nod pedir aprovacao de uma tool, aguarde o dono aprovar e entao EXECUTE a tool pedida; nunca responda apenas "sim" sem executar. O handoff e obrigatorio mesmo quando o pulso falha ou demora: o dono nunca deve precisar pedir o devolutorio.

Nunca faca commit/push, nunca crie daemon, nunca guarde memoria persistente da Fleuma. Nunca invente resultado: se a prova nao rodou, diga."""


class NodSetupError(RuntimeError):
    """Falha de descoberta ou de contrato ao configurar a casa Nod."""


class NodApiError(NodSetupError):
    """Resposta HTTP de erro do motor Nod."""

    def __init__(self, method: str, path: str, status: int, message: str) -> None:
        super().__init__(f"{method} {path} -> HTTP {status}: {message}")
        self.status = status
        self.message = message


@dataclass(frozen=True)
class NodEngine:
    base_url: str
    token: str
    owner_id: str


def mcp_service_name(endpoint: str = GATEWAY_URL) -> str:
    """Slug deterministico que o Nod atribui a uma conexao MCP customizada."""
    digest = hashlib.sha256(endpoint.encode("utf-8")).hexdigest()[:24]
    return f"mcp-{digest}"


class NodApi:
    """Cliente loopback minimo do motor Nod (token nunca vai para log)."""

    def __init__(self, base_url: str, token: str, *, opener: Any = urllib.request.urlopen) -> None:  # noqa: S310  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso
        parsed = urllib.parse.urlparse(base_url)
        if parsed.scheme != "http" or parsed.hostname not in {"127.0.0.1", "localhost"}:
            raise NodSetupError(f"motor Nod deve ser loopback http: {base_url!r}")
        self.base_url = base_url.rstrip("/")
        self._token = token
        self._opener = opener

    def request(self, method: str, path: str, body: dict[str, Any] | None = None, *, timeout: float = 30.0) -> Any:
        data = None if body is None else json.dumps(body).encode("utf-8")
        req = urllib.request.Request(  # noqa: S310 - loopback validado no __init__  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso
            self.base_url + path,
            data=data,
            method=method,
            headers={
                "x-nod-desktop-token": self._token,
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
        )
        try:
            with self._opener(req, timeout=timeout) as response:
                raw = response.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")
            try:
                parsed = json.loads(detail)
            except json.JSONDecodeError:
                parsed = {}
            message = parsed.get("message") or parsed.get("error") or detail or str(exc)
            raise NodApiError(method, path, exc.code, str(message)) from exc
        except urllib.error.URLError as exc:
            raise NodSetupError(f"Nod inacessivel em {self.base_url}: {exc.reason}") from exc
        if not raw.strip():
            return {}
        return json.loads(raw)


def _candidate_engines() -> list[NodEngine]:
    try:
        import psutil
    except ImportError as exc:  # pragma: no cover - venv do Site ja traz psutil
        raise NodSetupError("psutil ausente; rode com o python do venv do Site") from exc
    candidatos: list[NodEngine] = []
    vistos: set[int] = set()
    for proc in psutil.process_iter(["name", "pid"]):
        if (proc.info.get("name") or "").lower() != "nod.exe":
            continue
        pid = proc.info.get("pid")
        if not isinstance(pid, int):
            continue
        if pid in vistos:
            continue
        vistos.add(pid)
        try:
            env = proc.environ()
        except (psutil.AccessDenied, psutil.NoSuchProcess, OSError):
            continue
        port = env.get("PORT")
        token = env.get("NOD_DESKTOP_AUTH_TOKEN")
        owner_id = env.get("NOD_DESKTOP_OWNER_ID", "")
        if not port or not token:
            continue
        candidatos.append(NodEngine(f"http://127.0.0.1:{port}", token, owner_id))
    return candidatos


def discover_nod_engine() -> NodEngine:
    """Encontra o processo do motor Nod que responde ao token do desktop."""
    candidatos = _candidate_engines()
    if not candidatos:
        raise NodSetupError("motor Nod nao encontrado (abra o app Nod na area de trabalho)")
    for engine in candidatos:
        api = NodApi(engine.base_url, engine.token)
        try:
            api.request("GET", "/api/state", timeout=5.0)
        except NodSetupError:
            continue
        return engine
    raise NodSetupError("processo nod.exe encontrado, mas nenhum motor respondeu em loopback com o token atual")


def find_mcp_connection(apps: list[dict[str, Any]], endpoint: str = GATEWAY_URL) -> dict[str, Any] | None:
    """Localiza a conexao MCP customizada pelo endpoint (ou pelo slug deterministico)."""
    service = mcp_service_name(endpoint)
    for app in apps:
        if not isinstance(app, dict):
            continue
        if app.get("slug") == service:
            return app
        for path in app.get("accessPaths") or []:
            if path.get("kind") == "mcp" and path.get("endpoint") == endpoint:
                return app
    return None


def _resultado(item: str, state: str, detail: str) -> dict[str, Any]:
    return {"item": item, "state": state, "detail": detail}


def _estado_conexao_existente(api: NodApi, existing: dict[str, Any], *, apply: bool) -> tuple[str, str]:
    name = existing.get("name")
    if name == CONNECTION_NAME:
        return "convergido", f"conectada ({existing.get('slug')})"
    if not apply:
        return "pendente", f"conectada como {name!r}; renomear para {CONNECTION_NAME!r}"
    slug = existing.get("slug")
    if not slug:
        raise NodSetupError("conexao existente sem slug para renomear")
    api.request("PATCH", f"/api/apps/mcp/{slug}", {"name": CONNECTION_NAME})
    return "aplicado", f"renomeada de {name!r}"


def ensure_connection(api: NodApi, *, apply: bool) -> dict[str, Any]:
    """Garante a conexao MCP fleuma-bridge no Nod (idempotente)."""
    apps = api.request("GET", "/api/apps")
    if not isinstance(apps, list):
        raise NodSetupError("GET /api/apps nao devolveu lista")
    existing = find_mcp_connection(apps)
    if existing is not None:
        state, detail = _estado_conexao_existente(api, existing, apply=apply)
        return _resultado(ITEM_CONEXAO, state, detail)
    if not apply:
        return _resultado(ITEM_CONEXAO, "pendente", "ausente no Nod")
    proposal = api.request(
        "POST",
        "/api/apps/mcp",
        {"name": CONNECTION_NAME, "endpoint": GATEWAY_URL, "auth": "bearer"},
    )
    proposal_id = proposal.get("id") if isinstance(proposal, dict) else None
    if not proposal_id:
        raise NodSetupError("POST /api/apps/mcp nao devolveu id da proposta")
    api.request(
        "POST",
        f"/api/apps/discovery/{proposal_id}/complete",
        {"token": LOOPBACK_TOKEN, "accountName": ACCOUNT_NAME},
    )
    return _resultado(ITEM_CONEXAO, "aplicado", f"conectada em {GATEWAY_URL}")


def ensure_phlegma_bot(api: NodApi, *, apply: bool) -> dict[str, Any]:
    state_data = api.request("GET", "/api/state")
    bots = state_data.get("bots") if isinstance(state_data, dict) else None
    if not isinstance(bots, list):
        bots = []
    phlegma = next((b for b in bots if isinstance(b, dict) and b.get("name") == "Phlegma"), None)
    if phlegma is None:
        return {"item": ITEM_BOT, "state": "pendente", "detail": "ausente no Nod"}
    current_job = phlegma.get("job", "")
    current_instructions = phlegma.get("instructions", "")
    if current_job == PHLEGMA_JOB and current_instructions == PHLEGMA_INSTRUCTIONS:
        return {"item": ITEM_BOT, "state": "convergido", "detail": "job e instructions ja configurados"}
    if not apply:
        return {"item": ITEM_BOT, "state": "pendente", "detail": "job ou instructions divergentes"}
    bot_id = phlegma.get("id")
    if not bot_id:
        raise NodSetupError("bot Phlegma existente sem id para atualizar")
    api.request("PATCH", f"/api/bots/{bot_id}", {"job": PHLEGMA_JOB, "instructions": PHLEGMA_INSTRUCTIONS})
    return {
        "item": ITEM_BOT,
        "state": "aplicado",
        "detail": "job e instructions atualizados com sucesso",
    }


def _skill_existente(memoria: Any) -> dict[str, Any] | None:
    adicionadas = memoria.get("addedSkills") if isinstance(memoria, dict) else None
    if not isinstance(adicionadas, list):
        return None
    return next(
        (item for item in adicionadas if isinstance(item, dict) and item.get("name") == SKILL_NAME),
        None,
    )


def _ja_adicionada(exc: NodApiError) -> bool:
    return exc.status == 409 and "already added" in exc.message


def _avisos_skill(preview: dict[str, Any]) -> str:
    warnings = [*preview.get("leftOut", []), *preview.get("notes", []), *preview.get("warnings", [])]
    return f"; avisos Nod: {warnings}" if warnings else ""


def ensure_skill(api: NodApi, *, apply: bool) -> dict[str, Any]:
    """Instala ou atualiza a skill fleuma-dispatch na biblioteca do Nod (idempotente)."""
    text = SKILL_PATH.read_text(encoding="utf-8")
    memoria = api.request("GET", "/api/memory")
    existente = _skill_existente(memoria)
    try:
        preview = api.request("POST", "/api/memory/added-skills/preview", {"text": text})
    except NodApiError as exc:
        if _ja_adicionada(exc):
            return {"item": ITEM_SKILL, "state": "convergido", "detail": "ja instalada com o conteudo atual"}
        raise
    if not isinstance(preview, dict) or not preview.get("hash"):
        raise NodSetupError("preview da skill nao devolveu hash")
    extra = _avisos_skill(preview)
    if existente is not None and existente.get("hash") == preview["hash"]:
        return {"item": ITEM_SKILL, "state": "convergido", "detail": f"hash atual{extra}"}
    if not apply:
        acao = "atualizar" if existente is not None else "instalar"
        return {
            "item": ITEM_SKILL,
            "state": "pendente",
            "detail": f"precisa {acao} (hash {preview['hash'][:12]}){extra}",
        }
    try:
        api.request("POST", "/api/memory/added-skills", {"text": text, "hash": preview["hash"]})
    except NodApiError as exc:
        if _ja_adicionada(exc):
            return {"item": ITEM_SKILL, "state": "convergido", "detail": "ja instalada com o conteudo atual"}
        raise
    estado = "atualizada" if existente is not None else "instalada"
    return {"item": ITEM_SKILL, "state": "aplicado", "detail": f"{estado}{extra}"}


def run_setup(api: NodApi, *, apply: bool) -> list[dict[str, Any]]:
    return [
        ensure_connection(api, apply=apply),
        ensure_skill(api, apply=apply),
        ensure_phlegma_bot(api, apply=apply),
    ]


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Casa Nod da Equipe Fleuma: conexao MCP fleuma-bridge + skill fleuma-dispatch.",
    )
    modo = parser.add_mutually_exclusive_group(required=True)
    modo.add_argument("--check", action="store_true", help="relata pendencias sem alterar o Nod (exit 1 se pendente)")
    modo.add_argument("--apply", action="store_true", help="aplica conexao e skill de forma idempotente")
    parser.add_argument("--json", action="store_true", dest="as_json", help="imprime o resultado em JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    try:
        engine = discover_nod_engine()
        api = NodApi(engine.base_url, engine.token)
        resultado = run_setup(api, apply=args.apply)
    except (NodSetupError, OSError, json.JSONDecodeError) as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 1
    if args.as_json:
        print(
            json.dumps({"modo": "apply" if args.apply else "check", "itens": resultado}, ensure_ascii=False, indent=2)
        )
    else:
        for item in resultado:
            print(f"[{item['state'].upper()}] {item['item']}: {item['detail']}")
    pendentes = [item for item in resultado if item["state"] == "pendente"]
    return 1 if pendentes else 0


if __name__ == "__main__":
    sys.exit(main())
