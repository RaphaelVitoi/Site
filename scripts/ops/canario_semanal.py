"""Sonda canario semanal da frota Orca (pendencia virtus 2026-12-29, item 57 M1+M2).

POR QUE EXISTE
Em 2026-12-27 o dead-man real falhou dias com `model not found`
(`opencode/subq-savant-1.4-free`) e ninguem soube: o pin invalido so aparece
quando um job real falha. Esta sonda resolve o pin de cada bot no provedor
ANTES de qualquer despacho de trabalho: pin resolvido + ack literal no
proprio chat dentro da janela = verde; qualquer ausencia = vermelho nomeado.

CONTRATO (M2, dry-run por padrao, coleta em duas fases nao-bloqueantes)
- Sem flags, NADA e enviado a bot algum e NADA e gravado: a execucao apenas
  resolve pins e imprime o plano (ou o vermelho que ja pode ser provado sem
  despachar: pin ausente/pago, model not found).
- Fase ENVIAR (`--despachar`, gate M3, NAO usado nesta etapa): despacha a
  sonda aos bots com pin valido (fire-and-forget, sem polling) e anexa um
  selo `pendente` por bot ao ledger ja existente
  `data/hm2/orca_dispatch_stamps.jsonl` (append-only, sem backfill, sem
  reescrever linhas), estendendo o formato com
  `kind/bot/status/motivo/pin/agente/ts/prazo_ack_ts`. Vermelho pre-despacho
  (pin ausente/pago, model not found, provedor fora) e selo final imediato.
- Fase COLETAR (`--coletar`): avalia os pendentes sem segurar terminal --
  token literal `CANARIO-OK-<request_id>` achado no chat do bot dentro do
  prazo (padrao 24h) anexa o selo de resolucao `verde` com o MESMO
  request_id; prazo vencido sem token anexa `vermelho/sem_ack`. Dentro do
  prazo e sem ack, nada e anexado: o pendente continua aberto. Token de
  outro request nao conta. Nenhuma fase bloqueia esperando resposta.
- Bot sem pin free valido NUNCA recebe sonda: pin pago ou ausente e
  vermelho por si so, sem despacho (sonda paga proibida).

CONSUMO
`saude_da_malha.py` le este mesmo arquivo: idade do ultimo selo verde por
bot acima de 9 dias (tolerancia da cadencia semanal) vira sinal grave
fail-open. Selos de despacho comuns (`request_id/t/eta_s`) sao ignorados.
"""

from __future__ import annotations

import argparse
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
import json
from pathlib import Path
import sys
import uuid

try:
    from scripts.ops import orca_bridge, orca_rl
except ImportError:  # pragma: no cover - invocacao direta `python scripts/ops/canario_semanal.py`
    import orca_bridge  # type: ignore[import-not-found,no-redef]
    import orca_rl  # type: ignore[import-not-found,no-redef]

FROTA: tuple[str, ...] = (
    "Virtus",
    "Sentinela",
    "Argus",
    "Artifex",
    "Ars",
    "Aeris",
    "Kunstwollen",
    "Fio",
)

# Agente de cada bot medido em ~/.orca/bots/*/bot.json (2026-12-30, M1);
# Sentinela corrigida pos-gate: o bot.json dizia opencode2, mas
# `orca bot list --json` ao vivo reporta opencode (os dois agentes expoem
# os mesmos 370 ids; o campo `agente` do selo deve ser o vivo).
# O bot.json nao carrega modelo; o pin corrente e o perfil `optimized`
# versionado em orca_bridge.FLEET_MODEL_PROFILES (aplicado via `orca bot set`).
AGENTE_DO_BOT: dict[str, str] = {
    "Virtus": "opencode",
    "Sentinela": "opencode",
    "Argus": "opencode2",
    "Artifex": "opencode2",
    "Ars": "opencode",
    "Aeris": "opencode",
    "Kunstwollen": "opencode2",
    "Fio": "opencode",
}

PINS_PADRAO: dict[str, str] = {
    bot: modelo for bot, (modelo, _effort) in orca_bridge.FLEET_MODEL_PROFILES["optimized"].items()
}

JANELA_ACK_H_PADRAO = 24
TOKEN_PREFIXO = "CANARIO-OK-"

STATUS_VERDE = "verde"
STATUS_VERMELHO = "vermelho"
STATUS_PRONTA = "pronta_dry_run"
STATUS_PENDENTE = "pendente"

MOTIVO_ACK_RECEBIDO = "ack_recebido"
MOTIVO_SEM_ACK = "sem_ack"
MOTIVO_AGUARDANDO_ACK = "aguardando_ack"
MOTIVO_PIN_AUSENTE = "pin_ausente"
MOTIVO_PIN_PAGO = "pin_pago"
MOTIVO_MODEL_NOT_FOUND = "model_not_found"
MOTIVO_PROVEDOR_INDISPONIVEL = "provedor_indisponivel"
MOTIVO_ERRO_DESPACHO = "erro_despacho"
MOTIVO_DRY_RUN = "dry_run_sem_despacho"

# Resolver de modelos do provedor: agente -> ids validos. Injetavel em teste;
# o padrao roda `orca agent models --agent <agente> --json` (leitura, sem despacho).
ResolverModelos = Callable[[str], Iterable[str]]
# Transporte de envio (fase enviar): fire-and-forget, (bot, token) -> None.
TransporteEnvio = Callable[[str, str], None]
# Transporte de coleta (fase coletar): (bot, request_id) -> textos recentes do
# chat do bot (ex.: `lastSaid` de `orca bot chats`), ou None quando nada consta.
TransporteColeta = Callable[[str, str], Iterable[str] | str | None]


@dataclass(frozen=True)
class ResultadoCanario:
    """Desfecho de UM bot nesta execucao. `detalhe` carrega o erro literal quando ha."""

    bot: str
    agente: str
    pin: str | None
    status: str
    motivo: str
    request_id: str | None = None
    detalhe: str = ""


def eh_pin_gratis(pin: str) -> bool:
    """Pin free/flat-fee declarado: sufixo `-free` ou `:free` no id do modelo."""
    return pin.strip().lower().endswith(("-free", ":free"))


def resolver_modelos_real(agente: str) -> set[str]:
    """Ids de modelo validos do agente no provedor, via `orca agent models` (sem despachar)."""
    payload = orca_bridge._run_orca(["agent", "models", "--agent", agente, "--json"])
    modelos = (payload.get("result") or {}).get("models") or []
    return {str(m["id"]) for m in modelos if isinstance(m, dict) and m.get("id")}


def _enviar_direto(bot: str, token: str) -> None:
    """Envio direto da sessao chamadora (sem `--from`, sem terminal efemero).

    Fallback do piloto M3 (2026-12-30): a partir de sessao Orca, o
    `dispatch_to_bot` e barrado com `consumer_fenced` -- o `--from` do
    terminal efemero conflitaria com a sessao chamadora, e o proprio erro
    manda dropar o `--from`. O envio direto usa a identidade da sessao que
    roda o script; o ack volta como reply a esta sessao (inbox), coletado
    na fase coletar. Nenhum canal paralelo: e o mesmo `orchestration send`.
    """
    import tempfile

    corpo = (
        f"Sonda canario semanal (sem trabalho real): responda a ESTA mensagem "
        f"via `orca orchestration reply` incluindo a linha exata `{token}`."
    )
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as handle:
        handle.write(corpo)
        caminho_tmp = Path(handle.name)
    try:
        orca_bridge._run_orca(
            [
                "orchestration",
                "send",
                "--to",
                f"bot:{bot}",
                "--type",
                "question",
                "--subject",
                "Canario semanal da frota",
                "--body-file",
                str(caminho_tmp),
                "--json",
            ]
        )
    finally:
        caminho_tmp.unlink(missing_ok=True)


def enviar_real(bot: str, token: str) -> None:
    """Envio real da fase enviar: fire-and-forget, sem esperar resposta.

    So e chamado com `--despachar` explicito (gate M3). Caminho primario:
    `orca_bridge.dispatch_to_bot` com `wait_seconds=0` (terminal efemero,
    fecha na hora) -- nenhum polling: o ack e avaliado na fase coletar.
    Se a sessao chamadora for uma sessao Orca, o despacho via terminal e
    fenceado (`consumer_fenced`, medido no piloto) e o envio cai para
    `_enviar_direto` (mesma sessao, sem terminal).
    """
    tarefa = (
        f"Sonda canario semanal (sem trabalho real): responda neste chat com a "
        f"linha exata `{token}` e nenhuma outra tarefa."
    )
    try:
        orca_bridge.dispatch_to_bot(
            f"bot:{bot}",
            "L1",
            "Canario semanal da frota",
            tarefa,
            orca_bridge.DispatchRequest(origin_conductor="opencode", sender="canario-semanal"),
        )
    except RuntimeError as erro:
        if "consumer_fenced" not in str(erro):
            raise
        _enviar_direto(bot, token)


def _ler_textos_inbox() -> list[str]:
    """Replies recentes da inbox da sessao chamadora (exclui eco da propria sonda)."""
    textos: list[str] = []
    try:
        inbox = orca_bridge._run_orca(["orchestration", "inbox", "--full", "--limit", "50", "--json"])
    except RuntimeError:
        return textos
    mensagens = (inbox.get("result") or {}).get("messages") or []
    for mensagem in mensagens:
        if not isinstance(mensagem, dict):
            continue
        for campo in ("body", "text"):
            valor = mensagem.get(campo)
            if isinstance(valor, str) and valor and "Sonda canario semanal (sem trabalho real)" not in valor:
                textos.append(valor)
    return textos


def coletar_real(bot: str, _request_id: str, *, inbox_textos: Iterable[str] | None = None) -> list[str]:
    """Textos recentes onde o ack pode pousar (leitura, sem despacho).

    Duas fontes, so com palavras do BOT: (1) `orca bot chats --bot <bot>` --
    `result.chats[].lastSaid` (medido em 2026-12-30; `lastAsked` e a pergunta
    do chamador e contem o token por construcao -- falso positivo, fora);
    (2) a inbox de orchestration da sessao chamadora (`inbox --full
    --limit 50`), onde cai o reply quando o envio foi direto (fallback do
    piloto M3), excluindo o eco do nosso proprio envio (a instrucao da
    sonda). Se a inbox falhar (fence de leitura), os textos de chat valem
    sozinhos.
    """
    textos: list[str] = []
    payload = orca_bridge._run_orca(["bot", "chats", "--bot", bot, "--json"])
    chats = (payload.get("result") or {}).get("chats") or []
    for chat in chats:
        if isinstance(chat, dict):
            valor = chat.get("lastSaid")
            if isinstance(valor, str) and valor:
                textos.append(valor)
    textos.extend(_ler_textos_inbox() if inbox_textos is None else inbox_textos)
    return textos


def _novo_request_id() -> str:
    return f"req_{uuid.uuid4().hex[:12]}"


def _motivo_pre_despacho(
    pin: str | None,
    agente: str,
    resolver: ResolverModelos,
    cache: dict[str, set[str] | None],
) -> tuple[str, str] | None:
    """Vermelho provavel sem despachar, ou None quando a sonda pode ser enviada."""
    if not pin or not pin.strip():
        return MOTIVO_PIN_AUSENTE, "bot sem pin declarado no perfil corrente"
    if not eh_pin_gratis(pin):
        return MOTIVO_PIN_PAGO, f"pin {pin!r} nao e free/flat-fee; sonda paga proibida"
    if agente not in cache:
        # provedor fora do ar e vermelho, nao crash
        try:
            cache[agente] = set(resolver(agente))
        except Exception as exc:  # noqa: BLE001
            cache[agente] = None
            return MOTIVO_PROVEDOR_INDISPONIVEL, f"{type(exc).__name__}: {exc}"
    modelos = cache[agente]
    if modelos is None:
        return MOTIVO_PROVEDOR_INDISPONIVEL, "lista de modelos do provedor indisponivel"
    if pin not in modelos:
        return MOTIVO_MODEL_NOT_FOUND, f"pin {pin!r} nao consta em `orca agent models --agent {agente}`"
    return None


def registrar_selo(
    resultado: ResultadoCanario,
    caminho: Path,
    *,
    agora: datetime | None = None,
    campos_extras: Mapping[str, object] | None = None,
) -> dict[str, object]:
    """Anexa o selo canario ao ledger existente (append-only, sem rotacao nem reescrita).

    Estende o formato corrente (`request_id`, `t` epoch, `eta_s` opcional)
    com `kind/bot/status/motivo/pin/agente/ts` -- linhas antigas ficam intactas
    e os leitores antigos (`eta_at_dispatch`, `elapsed_since_dispatch`) ignoram
    os campos novos. Usa `orca_rl.locked_append` (lock exclusivo + fecha linha
    rasgada), NAO `register_dispatch_stamp`, cuja rotacao reescreveria o arquivo.
    """
    instante = agora or datetime.now(UTC)
    selo: dict[str, object] = {
        "request_id": resultado.request_id,
        "t": instante.timestamp(),
        "ts": instante.isoformat(timespec="seconds"),
        "kind": "canario",
        "bot": resultado.bot,
        "agente": resultado.agente,
        "pin": resultado.pin,
        "status": resultado.status,
        "motivo": resultado.motivo,
    }
    if resultado.detalhe:
        selo["detalhe"] = resultado.detalhe
    if campos_extras:
        selo.update(campos_extras)
    orca_rl.locked_append(caminho, json.dumps(selo, ensure_ascii=False) + "\n")
    return selo


def _despachar_bot(
    bot: str,
    agente: str,
    pin: str | None,
    enviar: TransporteEnvio,
    janela_ack_h: float,
    instante: datetime,
) -> tuple[ResultadoCanario, Mapping[str, object] | None]:
    """Envia a sonda fire-and-forget; erro de envio vira vermelho nomeado."""
    request_id = _novo_request_id()
    token = f"{TOKEN_PREFIXO}{request_id}"
    # erro de envio vira vermelho nomeado
    try:
        enviar(bot, token)
    except Exception as exc:  # noqa: BLE001
        return (
            ResultadoCanario(
                bot, agente, pin, STATUS_VERMELHO, MOTIVO_ERRO_DESPACHO, request_id, f"{type(exc).__name__}: {exc}"
            ),
            None,
        )
    prazo = instante.timestamp() + float(janela_ack_h) * 3600.0
    resultado = ResultadoCanario(bot, agente, pin, STATUS_PENDENTE, MOTIVO_AGUARDANDO_ACK, request_id)
    extras: Mapping[str, object] = {
        "token": token,
        "janela_ack_h": float(janela_ack_h),
        "prazo_ack_ts": datetime.fromtimestamp(prazo, UTC).isoformat(timespec="seconds"),
    }
    return resultado, extras


def executar(
    bots: Iterable[str] = FROTA,
    *,
    despachar: bool = False,
    pins: Mapping[str, str | None] | None = None,
    resolver_modelos: ResolverModelos | None = None,
    transporte_envio: TransporteEnvio | None = None,
    caminho_stamps: Path = orca_rl.DEFAULT_DISPATCH_STAMPS,
    janela_ack_h: float = JANELA_ACK_H_PADRAO,
    agora: datetime | None = None,
    gravar: bool = True,
) -> list[ResultadoCanario]:
    """Fase enviar (ou dry-run). Padrao: dry-run (resolve pins, nao despacha, nao grava).

    Com `despachar=True`: bots com pin valido recebem a sonda via transporte
    fire-and-forget e ganham selo `pendente` (nunca bloqueia esperando ack --
    a resolucao verde/vermelho e da fase coletar). Vermelho pre-despacho e
    selo final imediato. Erro do transporte vira vermelho `erro_despacho`.
    """
    pins_efetivos: Mapping[str, str | None] = pins if pins is not None else PINS_PADRAO
    resolver = resolver_modelos or resolver_modelos_real
    enviar = transporte_envio or enviar_real
    instante = agora or datetime.now(UTC)
    cache: dict[str, set[str] | None] = {}
    resultados: list[ResultadoCanario] = []
    for bot in bots:
        agente = AGENTE_DO_BOT.get(bot, "opencode")
        pin = pins_efetivos.get(bot)
        bloqueio = _motivo_pre_despacho(pin, agente, resolver, cache)
        extras: Mapping[str, object] | None = None
        if bloqueio is not None:
            motivo, detalhe = bloqueio
            resultado = ResultadoCanario(bot, agente, pin, STATUS_VERMELHO, motivo, _novo_request_id(), detalhe)
        elif not despachar:
            resultado = ResultadoCanario(bot, agente, pin, STATUS_PRONTA, MOTIVO_DRY_RUN)
        else:
            resultado, extras = _despachar_bot(bot, agente, pin, enviar, janela_ack_h, instante)
        resultados.append(resultado)
        if despachar and gravar and resultado.request_id:
            registrar_selo(resultado, caminho_stamps, agora=instante, campos_extras=extras)
    return resultados


def _ler_selos(caminho: Path) -> list[dict[str, object]]:
    """Registros canario validos do ledger, na ordem do arquivo. Ausente = nenhum."""
    if not caminho.is_file():
        return []
    registros, _corrupt = orca_rl.parse_jsonl_text(caminho.read_text(encoding="utf-8", errors="replace"))
    return [r for r in registros if r.get("kind") == "canario"]


def _prazo_do_pendente(selo: dict[str, object], janela_ack_h: float) -> float | None:
    """Epoch do prazo de ack: `prazo_ack_ts` gravado ou `t` do envio + janela."""
    bruto = selo.get("prazo_ack_ts")
    if isinstance(bruto, str):
        try:
            return datetime.fromisoformat(bruto).timestamp()
        except ValueError:
            pass
    epoch = selo.get("t")
    if isinstance(epoch, (int, float)) and not isinstance(epoch, bool):
        return float(epoch) + float(janela_ack_h) * 3600.0
    return None


def _coletor_com_cache_inbox() -> TransporteColeta:
    """Envolve coletar_real lendo `orchestration inbox` no maximo 1x por execucao."""
    cache: list[str] | None = None

    def _coletar(bot: str, request_id: str) -> list[str]:
        nonlocal cache
        if cache is None:
            cache = _ler_textos_inbox()
        return coletar_real(bot, request_id, inbox_textos=cache)

    return _coletar


def _normalizar_textos(textos_brutos: str | Iterable[str] | None) -> str:
    if isinstance(textos_brutos, Iterable) and not isinstance(textos_brutos, str):
        return "\n".join(textos_brutos)
    return textos_brutos or ""


def _resolver_pendente(
    selo: dict[str, object],
    coletar: TransporteColeta,
    janela_ack_h: float,
    instante: datetime,
) -> tuple[ResultadoCanario, bool]:
    """Resolve um selo pendente -> (resultado, resolvido).

    Token literal nos textos coletados -> verde. Sem token e prazo vencido ->
    vermelho/sem_ack. Sem token dentro do prazo -> pendente (resolvido=False,
    detalhe no resultado, nada e anexado ao ledger).
    """
    request_id = str(selo.get("request_id") or "")
    bot = str(selo.get("bot") or "")
    agente = str(selo.get("agente") or AGENTE_DO_BOT.get(bot, "opencode"))
    pin = selo.get("pin")
    pin_str = pin if isinstance(pin, str) else None
    token = f"{TOKEN_PREFIXO}{request_id}"
    prazo = _prazo_do_pendente(selo, janela_ack_h)
    dentro_do_prazo = prazo is None or instante.timestamp() <= prazo
    detalhe_erro = ""
    # falha de leitura nao derruba a coleta
    try:
        textos_brutos = coletar(bot, request_id)
    except Exception as exc:  # noqa: BLE001
        textos = ""
        detalhe_erro = f"{type(exc).__name__}: {exc}"
    else:
        textos = _normalizar_textos(textos_brutos)
    if token in textos:
        return ResultadoCanario(bot, agente, pin_str, STATUS_VERDE, MOTIVO_ACK_RECEBIDO, request_id), True
    if dentro_do_prazo:
        return (
            ResultadoCanario(bot, agente, pin_str, STATUS_PENDENTE, MOTIVO_AGUARDANDO_ACK, request_id, detalhe_erro),
            False,
        )
    return (
        ResultadoCanario(bot, agente, pin_str, STATUS_VERMELHO, MOTIVO_SEM_ACK, request_id, detalhe_erro),
        True,
    )


def fase_coletar(
    *,
    caminho_stamps: Path = orca_rl.DEFAULT_DISPATCH_STAMPS,
    transporte_coleta: TransporteColeta | None = None,
    janela_ack_h: float = JANELA_ACK_H_PADRAO,
    agora: datetime | None = None,
    gravar: bool = True,
) -> list[ResultadoCanario]:
    """Fase coletar: resolve pendentes sem segurar terminal, append-only.

    Pendente sem selo de resolucao (mesmo request_id, status verde/vermelho):
    token literal nos textos coletados -> anexa resolucao `verde` (mesmo
    request_id); sem token e prazo vencido -> anexa `vermelho/sem_ack`;
    sem token dentro do prazo -> continua pendente, nada e anexado. Erro do
    transporte de coleta nao derruba a fase: dentro do prazo mantem pendente
    (detalhe no retorno, sem selo); apos o prazo resolve `sem_ack` com o erro
    literal em `detalhe`.
    """
    coletar = transporte_coleta or _coletor_com_cache_inbox()
    instante = agora or datetime.now(UTC)
    selos = _ler_selos(caminho_stamps)
    resolvidos = {
        str(s["request_id"])
        for s in selos
        if s.get("status") in {STATUS_VERDE, STATUS_VERMELHO} and s.get("request_id")
    }
    resultados: list[ResultadoCanario] = []
    for selo in selos:
        if selo.get("status") != STATUS_PENDENTE:
            continue
        request_id = str(selo.get("request_id") or "")
        if not request_id or request_id in resolvidos:
            continue
        resultado, resolvido = _resolver_pendente(selo, coletar, janela_ack_h, instante)
        resultados.append(resultado)
        if resolvido and gravar:
            registrar_selo(resultado, caminho_stamps, agora=instante)
    return resultados


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sonda canario semanal da frota (dry-run por padrao).")
    parser.add_argument("--bot", action="append", dest="bots", help="limitar a um bot (repetivel); padrao: frota toda")
    parser.add_argument(
        "--despachar",
        action="store_true",
        help="EXPLICITO (fase enviar, nao-bloqueante): envia a sonda e grava pendentes. So apos gate M3.",
    )
    parser.add_argument(
        "--coletar",
        action="store_true",
        help="Fase coletar: resolve pendentes (verde apos ack no prazo, vermelho sem_ack apos o prazo).",
    )
    parser.add_argument("--janela-ack-h", type=float, default=JANELA_ACK_H_PADRAO)
    parser.add_argument("--stamps", type=Path, default=orca_rl.DEFAULT_DISPATCH_STAMPS)
    args = parser.parse_args(argv)
    if args.coletar:
        resultados = fase_coletar(caminho_stamps=args.stamps, janela_ack_h=args.janela_ack_h)
        fase = "coletar"
    else:
        bots = tuple(args.bots) if args.bots else FROTA
        resultados = executar(
            bots, despachar=args.despachar, caminho_stamps=args.stamps, janela_ack_h=args.janela_ack_h
        )
        fase = "enviar" if args.despachar else "dry_run"
    for r in resultados:
        linha = f"[{r.status}] {r.bot} agente={r.agente} pin={r.pin} motivo={r.motivo}"
        print(linha + (f" detalhe={r.detalhe}" if r.detalhe else ""))
    ruins = [r for r in resultados if r.status == STATUS_VERMELHO]
    print(f"canario[{fase}]: {len(resultados)} bot(s), {len(ruins)} vermelho(s)")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
