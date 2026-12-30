"""Auditor local do lastro de calibracao -- le o `.json` e escreve o `.md` do dia.

POR QUE ISTO EXISTE
O lastro diario (`NexusSOTA-AgentCalibrationDailyEvaluation`, 23:59) e local e
agnostico de fornecedor: grava `.json` todo dia mesmo com todos os condutores fora
do ar. A AUDITORIA que le esse lastro, porem, nao tinha implementacao nenhuma no
repositorio -- vivia so na plataforma do Codex. Em 2026-12-02 ela parou por cota
do veiculo e o sinal "Auditoria de calibracao parada" passou a apontar para um
instrumento que nao existe aqui. O sinal estava certo; o instrumento, ausente.

O QUE ESTE SCRIPT E
A parte da auditoria que nao exige arbitragem: le o lastro mais recente, confere
o encadeamento estrutural do ledger, conta sessoes distintas elegiveis, diz se o
portao abriu e o que mudou desde a ultima auditoria escrita. Ele NAO calibra, NAO
pontua e NAO fecha portao -- calibracao formal exige Tier 0 presente
(`Record-AgentCalibration.ps1 -Tier0Present`) e continua proibida sem ele.

FALHA FECHADO
Lastro ausente, ilegivel ou de schema desconhecido nao produz `.md`. Um relatorio
vazio seria exatamente o silencio falso que `saude_da_malha.py` existe para
impedir -- e o sinal que abriu esta correcao.

SAIDA
  0  auditoria escrita, cadeia integra
  2  auditoria escrita, cadeia com quebra (achado grave, declarado no relatorio)
  1  nao auditavel (sem lastro legivel) -- nada escrito
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import date
import json
import os
from pathlib import Path
import sys

RAIZ = Path(__file__).resolve().parents[2]
DIARIO = RAIZ / "reports" / "agent-calibration" / "daily"
_DIARIO_PADRAO = DIARIO
LEDGER = RAIZ / "reports" / "agent-calibration" / "feedback-ledger.jsonl"
_SUBPATH_PRIVADO = Path("site-ops") / "agent-calibration" / "daily"


def resolver_diario(raiz: Path = RAIZ, *, para_leitura: bool = False) -> Path:
    """Resolve destino do diario com precedencia: env -> raiz-multiprojeto -> fallback local."""
    local = raiz / "reports" / "agent-calibration" / "daily"
    env_dir = os.environ.get("NEXUS_PRIVATE_REPORTS_DIR", "").strip()
    if env_dir:
        candidato = Path(env_dir) / _SUBPATH_PRIVADO
    elif (raiz.parent / "relatorios").is_dir():
        candidato = raiz.parent / "relatorios" / _SUBPATH_PRIVADO
    else:
        return local
    if para_leitura and not any(candidato.glob("????-??-??.json")) and local.is_dir():
        return local
    return candidato


def _diario_ativo(destino: Path | None = None, *, para_leitura: bool = False) -> Path:
    if destino is not None:
        return destino
    if DIARIO != _DIARIO_PADRAO:
        return DIARIO
    return resolver_diario(RAIZ, para_leitura=para_leitura)


SCHEMA_LASTRO = "agent-calibration-evidence/"
# Versao EXATA, nao prefixo: o lastro tolera variacao de versao porque o auditor le
# campos que existem em todas, mas o ledger e estrutura de encadeamento -- um v2 pode
# mudar a regra do hash, e interpretar por prefixo produziria numero plausivel e falso.
SCHEMA_LEDGER = "agent-calibration-ledger/v1"
LIMIAR_PADRAO = 3


class ErroDeAuditoria(RuntimeError):
    """Lastro que nao pode ser lido nao vira relatorio."""


@dataclass(frozen=True)
class Cadeia:
    """Estado estrutural do ledger encadeado."""

    registros: int
    ultima_sequencia: int
    tail_hash: str
    quebras: list[int]
    calibracoes: list[dict]


def ler_ledger(caminho: Path | None = None) -> list[dict]:
    """Registros do ledger, na ordem em que estao no arquivo."""
    caminho = caminho or LEDGER
    if not caminho.is_file():
        raise ErroDeAuditoria(f"ledger ausente: {caminho}")
    registros: list[dict] = []
    for numero, linha in enumerate(caminho.read_text(encoding="utf-8").splitlines(), start=1):
        if not linha.strip():
            continue
        try:
            registro = json.loads(linha)
        except json.JSONDecodeError as erro:
            raise ErroDeAuditoria(f"ledger ilegivel na linha {numero}: {erro}") from erro
        # Mesma regra do lastro: schema que o auditor nao conhece nao e lido como
        # conhecido. Os 110 registros de 2026-12-05 sao todos agent-calibration-ledger/v1;
        # um v2 que apareca aqui precisa de leitor novo, nao de interpretacao otimista.
        schema = str(registro.get("schema_version", ""))
        if schema != SCHEMA_LEDGER:
            raise ErroDeAuditoria(f"schema de ledger desconhecido na linha {numero}: {schema or 'ausente'}")
        registros.append(registro)
    if not registros:
        raise ErroDeAuditoria("ledger vazio")
    return registros


def ler_cadeia(registros: list[dict]) -> Cadeia:
    """Encadeamento ESTRUTURAL: cada `previous_hash` igual ao `record_hash` anterior.

    Nao reimplementa a verificacao criptografica -- essa fica em
    `Test-AgentCalibrationLedger.ps1`, que recalcula o SHA-256 de cada registro. O
    que se confere aqui e a costura entre registros, que e o que quebra quando
    alguem reordena, apaga ou insere linha a mao.
    """
    quebras: list[int] = []
    anterior: str | None = None
    for registro in registros:
        if anterior is not None and registro.get("previous_hash") != anterior:
            quebras.append(int(registro.get("sequence", 0)))
        anterior = registro.get("record_hash")
    calibracoes = [r for r in registros if r.get("record_type") == "calibration"]
    return Cadeia(
        registros=len(registros),
        ultima_sequencia=int(registros[-1].get("sequence", 0)),
        tail_hash=str(registros[-1].get("record_hash", "")),
        quebras=quebras,
        calibracoes=calibracoes,
    )


def ler_lastro(dia: date | None = None, diario: Path | None = None) -> tuple[date, dict]:
    """Lastro do dia pedido, ou o mais recente legivel. Falha fechado."""
    base = _diario_ativo(diario, para_leitura=True)
    if not base.is_dir():
        raise ErroDeAuditoria(f"diretorio de lastro ausente: {base}")
    if dia is not None:
        candidatos = [base / f"{dia.isoformat()}.json"]
    else:
        candidatos = sorted(base.glob("????-??-??.json"), reverse=True)
    for arquivo in candidatos:
        if not arquivo.is_file():
            continue
        try:
            lastro = json.loads(arquivo.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        schema = str(lastro.get("schema_version", ""))
        if not schema.startswith(SCHEMA_LASTRO):
            raise ErroDeAuditoria(f"schema de lastro desconhecido em {arquivo.name}: {schema or 'ausente'}")
        return date.fromisoformat(arquivo.stem), lastro
    raise ErroDeAuditoria(f"nenhum lastro legivel em {base} para {dia.isoformat() if dia else 'nenhum dia'}")


def _citar(texto: str) -> str:
    """Escalar YAML entre aspas simples, com aspas internas duplicadas."""
    return "'" + texto.replace("'", "''") + "'"


def _curto(caminho: Path) -> str:
    """Caminho relativo a raiz quando ele esta dentro dela; absoluto quando nao esta.

    `Path.relative_to` levanta `ValueError` fora da raiz, e um instrumento que quebra
    ao *descrever* o que acabou de gravar e pior que nenhum -- o mesmo defeito que
    `saude_da_malha._curto` documenta e que o teste deste modulo reproduz com o
    diretorio temporario.
    """
    try:
        return str(caminho.relative_to(RAIZ))
    except ValueError:
        return str(caminho)


def _plural(quantidade: int, singular: str, plural: str) -> str:
    """Concordancia sem parentese: '1 sessao' e '2 sessoes', nunca 'sessao(oes)'."""
    return f"{quantidade} {singular if quantidade == 1 else plural}"


def _sessoes(lastro: dict) -> list[str]:
    return [str(s) for s in (lastro.get("sessoes_com_feedback") or [])]


def _eventos(registros: list[dict], apos: int) -> list[dict]:
    return [r for r in registros if int(r.get("sequence", 0)) > apos]


def _prefixo_diario(diario: Path | None) -> str:
    base = _diario_ativo(diario)
    if base.as_posix().endswith("site-ops/agent-calibration/daily"):
        return "relatorios/site-ops/agent-calibration/daily"
    return "reports/agent-calibration/daily"


def _resolver_corte(
    dia_local: date, registros: list[dict], seq_ultima: int, diario: Path | None = None
) -> tuple[date | None, int]:
    """Determina a data da ultima auditoria escrita e a sequencia de corte no ledger."""
    base = _diario_ativo(diario, para_leitura=True)
    anteriores = sorted(p for p in base.glob("????-??-??.md") if p.stem < dia_local.isoformat())
    if not anteriores:
        return None, seq_ultima
    ultima_auditoria = date.fromisoformat(anteriores[-1].stem)
    # Corte por sequencia: o maior `seq` gravado no dia da ultima auditoria escrita. Sem
    # auditoria anterior, o corte e a ultima calibracao formal -- e o relatorio diz qual dos dois.
    corte = max(
        (
            int(r.get("sequence", 0))
            for r in registros
            if str(r.get("recorded_at", "")).startswith(ultima_auditoria.isoformat())
        ),
        default=seq_ultima,
    )
    return ultima_auditoria, corte


def _montar_frontmatter(
    dia_local: date,
    autor: str,
    lastro_dia: date,
    estado: str,
    verificado: list[str],
    nao_verificado: list[str],
    prefixo_diario: str = "reports/agent-calibration/daily",
) -> list[str]:
    return [
        "---",
        f"id: agent-calibration-daily-{dia_local.isoformat()}",
        "tipo: auditoria-diaria-de-calibracao",
        "escopo: Site",
        f"autor: {_citar(autor)}",
        f"criado_em: '{dia_local.isoformat()}'",
        f"atualizado_em: '{dia_local.isoformat()}'",
        f"data_local: {dia_local.isoformat()}",
        f"estado: {estado}",
        "caminhos:",
        f"- {prefixo_diario}/{dia_local.isoformat()}.md",
        f"- {prefixo_diario}/{lastro_dia.isoformat()}.json",
        "- reports/agent-calibration/feedback-ledger.jsonl",
        "- scripts/ops/auditar_calibracao.py",
        "verificado:",
        *[f"- {_citar(v)}" for v in verificado],
        "nao_verificado:",
        *[f"- {_citar(v)}" for v in nao_verificado],
        "---",
        "",
    ]


def _montar_secao_universo(
    dia_local: date,
    lastro_dia: date,
    cadeia: Cadeia,
    sessoes: list[str],
    limiar: int,
    media: object,
    permitido: bool,
    faltantes: int,
    ultima: dict | None,
    seq_ultima: int,
) -> list[str]:
    vezes = f"{len(sessoes)} de {limiar}"
    linhas = [
        f"# Auditoria diaria de calibracao -- {dia_local.isoformat()}",
        "",
        "## (a) Universo amostral e validade dos ledgers",
        "",
        f"- Corte local: `{dia_local.isoformat()}`, com base no lastro de "
        f"[{lastro_dia.isoformat()}.json]({lastro_dia.isoformat()}.json) e em "
        "[feedback-ledger.jsonl](../feedback-ledger.jsonl).",
        f"- Cadeia estrutural: **{cadeia.registros} registros**, ultima sequencia "
        f"**{cadeia.ultima_sequencia}**, tail "
        f"`{cadeia.tail_hash}`, **{len(cadeia.quebras)} quebra(s)**.",
    ]
    if cadeia.quebras:
        linhas.append(
            f"- **Quebra de encadeamento nas sequencias {cadeia.quebras}.** Ledger reordenado, "
            "apagado ou editado a mao. Nao calibrar ate `Test-AgentCalibrationLedger.ps1` passar."
        )
    linhas.append(
        f"- Amostra acumulada: **{vezes} sessoes distintas elegiveis** "
        f"(`media = {media}`, `calibration_planning_permitted: {str(permitido).lower()}`, "
        f"`sessoes_faltantes: {faltantes}`)."
    )
    if ultima:
        linhas.append(
            f"- Ultima calibracao formal: `seq {seq_ultima}` "
            f"(`{ultima.get('recorded_at')}`, `calibration_id: {ultima.get('calibration_id')}`)."
        )
    linhas.extend(f"  - `{sessao}`" for sessao in sessoes)
    veredito = (
        "portao ABERTO -- ha base para planejar calibracao"
        if permitido
        else "dados insuficientes -- nenhuma calibracao planejada"
    )
    linhas.extend([f"- **Veredito do portao de suficiencia (`CLAUDE.md` 8.3):** {veredito}.", ""])
    return linhas


def _formatar_evento(registro: dict) -> str:
    nota = f" -- nota **{registro.get('score')}**" if registro.get("score") is not None else ""
    feedback = f" -- *{registro.get('feedback')}*" if registro.get("feedback") else ""
    return (
        f"- `seq {registro.get('sequence')}` `{registro.get('record_type')}` "
        f"em `{registro.get('recorded_at')}`{nota}{feedback}"
    )


def _montar_secao_sinais(novos: list[dict]) -> list[str]:
    linhas = ["## (b) Sinais novos desde a ultima auditoria", ""]
    if novos:
        linhas.extend(_formatar_evento(registro) for registro in novos)
    else:
        linhas.append(
            "- Nenhum evento novo no ledger desde a ultima auditoria escrita. "
            "Ausencia de evento e ausencia de dado, nao nota zero."
        )
    return linhas


def _montar_plano(faltantes: int, total_sessoes: int, limiar: int) -> list[str]:
    primeiro_passo = (
        f"1. Acumular {_plural(faltantes, 'sessao distinta elegivel', 'sessoes distintas elegiveis')} "
        f"com feedback para reabrir o portao ({total_sessoes}/{limiar})."
        if faltantes > 0
        else "1. Portao aberto: propor a calibracao ao Tier 0, que e quem autoriza o registro."
    )
    return [
        "",
        "## (c) Plano imediato",
        "",
        primeiro_passo,
        "2. Manter o lastro diario das 23:59 como fonte; este instrumento apenas o le.",
        "",
    ]


def montar(
    dia_local: date,
    autor: str,
    lastro_dia: date,
    lastro: dict,
    cadeia: Cadeia,
    registros: list[dict],
    diario: Path | None = None,
) -> str:
    """Markdown da auditoria. Todo numero vem do lastro ou do ledger; nada e estimado."""
    sessoes = _sessoes(lastro)
    limiar = int((lastro.get("evidence_gate") or {}).get("minimum_distinct_sessions", LIMIAR_PADRAO))
    faltantes = int(lastro.get("sessoes_faltantes", max(limiar - len(sessoes), 0)))
    permitido = bool(lastro.get("calibration_planning_permitted"))
    media = lastro.get("score_mean")
    minimo = lastro.get("score_min")
    maximo = lastro.get("score_max")
    ultima = cadeia.calibracoes[-1] if cadeia.calibracoes else None
    seq_ultima = int(ultima.get("sequence", 0)) if ultima else 0
    estado = f"ciclo-pos-seq-{seq_ultima}-{len(sessoes)}-de-{limiar}" if ultima else "sem-calibracao-previa"

    ultima_auditoria, corte = _resolver_corte(dia_local, registros, seq_ultima, diario=diario)
    novos = _eventos(registros, corte)

    verificado = [
        f"cadeia estrutural com {cadeia.registros} registros, ultima sequencia {cadeia.ultima_sequencia}, "
        f"tail {cadeia.tail_hash} e {len(cadeia.quebras)} quebra(s) de encadeamento",
        f"lastro de {lastro_dia.isoformat()} lido com schema {lastro.get('schema_version')}: "
        f"{_plural(len(sessoes), 'sessao distinta elegivel', 'sessoes distintas elegiveis')} "
        f"de {limiar}, sessoes_faltantes {faltantes}, calibration_planning_permitted {permitido}",
        f"media das notas elegiveis {media} (minimo {minimo}, maximo {maximo}) sobre "
        f"{_plural(int(lastro.get('eligible_feedback_count') or 0), 'evento elegivel', 'eventos elegiveis')}",
        f"{_plural(len(novos), 'evento novo', 'eventos novos')} no ledger desde a ultima auditoria "
        f"escrita ({ultima_auditoria.isoformat() if ultima_auditoria else 'nenhuma anterior'})",
    ]
    nao_verificado = [
        "verificacao criptografica da cadeia SHA-256, que exige Test-AgentCalibrationLedger.ps1",
        "calibracao formal: proibida sem Tier 0 presente e fora do escopo deste instrumento",
        "conteudo qualitativo dos feedbacks: este instrumento conta e situa, nao interpreta texto",
    ]

    linhas = [
        *_montar_frontmatter(
            dia_local,
            autor,
            lastro_dia,
            estado,
            verificado,
            nao_verificado,
            prefixo_diario=_prefixo_diario(diario),
        ),
        *_montar_secao_universo(
            dia_local, lastro_dia, cadeia, sessoes, limiar, media, permitido, faltantes, ultima, seq_ultima
        ),
        *_montar_secao_sinais(novos),
        *_montar_plano(faltantes, len(sessoes), limiar),
    ]
    return "\n".join(linhas)


def escrever(texto: str, dia: date, destino: Path | None = None) -> Path:
    """Grava o `.md` do dia. Sobrescreve o mesmo dia: auditoria reexecutada e a mesma auditoria."""
    alvo = _diario_ativo(destino)
    alvo.mkdir(parents=True, exist_ok=True)
    arquivo = alvo / f"{dia.isoformat()}.md"
    arquivo.write_text(texto, encoding="utf-8")
    return arquivo


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audita o lastro diario de calibracao.")
    parser.add_argument("--data", help="dia do lastro (AAAA-MM-DD); padrao: o mais recente")
    parser.add_argument("--autor", help="identidade canonica de quem executa (obrigatoria com --escrever)")
    parser.add_argument("--diario", help="diretorio do diario (padrao: NEXUS_PRIVATE_REPORTS_DIR -> irmao -> local)")
    parser.add_argument(
        "--escrever",
        action="store_true",
        help="grava <diario>/<dia>.md (privado em raiz-multiprojeto quando presente)",
    )
    parser.add_argument("--stdout", action="store_true", help="imprime o markdown em vez de gravar")
    args = parser.parse_args(argv)

    if args.escrever and not args.autor:
        parser.error("--escrever exige --autor com a identidade canonica de data/agent_identities.json")

    diario_cli = Path(args.diario) if args.diario else None
    dia_lastro = date.fromisoformat(args.data) if args.data else None
    try:
        lastro_dia, lastro = ler_lastro(dia_lastro, diario=diario_cli)
        registros = ler_ledger()
    except ErroDeAuditoria as erro:
        print(f"[AUDITORIA NAO EXECUTADA] {erro}", file=sys.stderr)
        return 1

    # --data identifica o dia auditado: o .md sai com aquela data, para a auditoria
    # retroativa de um lastro reconstruido nao sobrescrever o relatorio corrente.
    dia_local = dia_lastro or date.today()
    cadeia = ler_cadeia(registros)
    texto = montar(dia_local, args.autor or "(nao declarado)", lastro_dia, lastro, cadeia, registros, diario=diario_cli)
    if args.stdout or not args.escrever:
        print(texto)
    else:
        arquivo = escrever(texto, dia_local, destino=diario_cli)
        print(f"[AUDITORIA] {_curto(arquivo)} -- {cadeia.registros} registros, {len(cadeia.quebras)} quebra(s)")
    return 2 if cadeia.quebras else 0


if __name__ == "__main__":
    raise SystemExit(main())
