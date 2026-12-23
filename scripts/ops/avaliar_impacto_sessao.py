"""Avaliador factual de impacto de sessao (v2) -- agnostico a condutores Tiers 1-3.

Reativado em 2026-12-20 como substituto enxuto, modular e livre de imports mortos
do legado Nexus v8 (preservado em `archive/nexus_v8/scripts/ops/avaliar_impacto_sessao.py`
apenas para compatibilidade com testes historicos).

Contrato anti-alucinacao:
- Toda metrica automatica e marcada como `[Medido]` ou `[Git]`.
- Relatos manuais (`--marcos`, `--dificuldades`, `--conclusoes`) recebem `[Declarado]`.
- Ausencia de arquivo ou falha de leitura e reportada como `None`/erro explicito,
  nunca convertida silenciosamente em zero.
"""

from __future__ import annotations

import argparse
from datetime import UTC, datetime, timedelta
import json
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any

RAIZ = Path(__file__).resolve().parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from scripts.ops import record_gate, saude_da_malha  # noqa: E402

FONTE_GIT = "[Git]"
FONTE_MEDIDO = "[Medido]"
FONTE_DECLARADO = "[Declarado]"

CWV_CHAVES_VALIDAS: frozenset[str] = frozenset(
    {
        "LCP_MS",
        "CLS",
        "TBT_MS",
        "TTFB_MS",
        "MAX_HEAP_MB",
        "AXE_VIOLATIONS",
        "AXE_INCOMPLETE",
        "CRITICAL_CVE_COUNT",
        "HIGH_CVE_COUNT",
        "PY_CVE_ABERTAS",
    }
)
RE_NUMSTAT = re.compile(r"^(?P<ins>\d+|-)\t(?P<del>\d+|-)\t(?P<arq>.+)$")


def _executar_git(raiz: Path, *args: str) -> subprocess.CompletedProcess[str]:
    ultimo: subprocess.CompletedProcess[str] | None = None
    for tentativa in range(3):
        ultimo = subprocess.run(
            ["git", "--no-optional-locks", *args],
            cwd=raiz,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        if ultimo.returncode == 0:
            return ultimo
        if tentativa < 2:
            time.sleep(0.1 * (tentativa + 1))
    assert ultimo is not None
    return ultimo


def _contar_numstat(saida: str) -> tuple[int, int, int]:
    arquivos: set[str] = set()
    insercoes = 0
    delecoes = 0
    for linha in saida.splitlines():
        match = RE_NUMSTAT.match(linha.strip())
        if not match:
            continue
        arquivos.add(match.group("arq"))
        if match.group("ins").isdigit():
            insercoes += int(match.group("ins"))
        if match.group("del").isdigit():
            delecoes += int(match.group("del"))
    return len(arquivos), insercoes, delecoes


def medir_git(raiz: Path, horas: float) -> dict[str, Any]:
    """Mede commits, autores, arquivos e linhas tocadas na janela `--horas`."""
    branch_res = _executar_git(raiz, "rev-parse", "--abbrev-ref", "HEAD")
    head_res = _executar_git(raiz, "rev-parse", "--short=8", "HEAD")
    tree_res = _executar_git(raiz, "rev-parse", "HEAD^{tree}")
    status_res = _executar_git(raiz, "status", "--porcelain")

    since_dt = datetime.now(UTC) - timedelta(hours=max(horas, 0.1))
    since_expr = since_dt.isoformat(timespec="seconds")
    log_res = _executar_git(
        raiz,
        "log",
        f"--since={since_expr}",
        "--pretty=format:%h\t%an\t%s",
    )
    numstat_res = _executar_git(
        raiz,
        "log",
        f"--since={since_expr}",
        "--numstat",
        "--pretty=format:",
    )

    commits: list[dict[str, str]] = []
    autores: set[str] = set()
    for linha in log_res.stdout.splitlines():
        partes = linha.split("\t", 2)
        if len(partes) == 3:
            commits.append({"hash": partes[0], "autor": partes[1], "assunto": partes[2]})
            autores.add(partes[1])

    arquivos_unicos, insercoes, delecoes = _contar_numstat(numstat_res.stdout)
    dirty_linhas = [ln for ln in status_res.stdout.splitlines() if ln.strip()]

    return {
        "fonte": FONTE_GIT,
        "branch": branch_res.stdout.strip() or None,
        "head": head_res.stdout.strip() or None,
        "head_tree": tree_res.stdout.strip() or None,
        "janela_horas": horas,
        "commits_count": len(commits),
        "commits": commits,
        "autores_distintos": sorted(autores),
        "arquivos_unicos": arquivos_unicos,
        "insercoes": insercoes,
        "delecoes": delecoes,
        "dirty_count": len(dirty_linhas),
    }


def medir_saude_e_pendencias(pendencias_inicio: int | None = None) -> dict[str, Any]:
    """Coleta sinais da malha (`saude_da_malha.coletar`) e pendencias (`record_gate.coletar_pendencias`)."""
    sinais = saude_da_malha.coletar()
    graves = [s.titulo for s in sinais if s.grave]
    informativos = [s.titulo for s in sinais if not s.grave]

    abertas, orfas = record_gate.coletar_pendencias()
    total_abertas = len(abertas)
    total_vencidas = sum(1 for item in abertas if item.get("vencida"))
    delta: int | None = None
    delta_pct: float | None = None
    if pendencias_inicio is not None:
        delta = total_abertas - pendencias_inicio
        if pendencias_inicio > 0:
            delta_pct = round((delta / pendencias_inicio) * 100.0, 2)

    return {
        "fonte": FONTE_MEDIDO,
        "sinais_total": len(sinais),
        "sinais_graves_count": len(graves),
        "sinais_graves": graves,
        "sinais_info_count": len(informativos),
        "sinais_info": informativos,
        "pendencias_abertas": total_abertas,
        "pendencias_vencidas": total_vencidas,
        "pendencias_orfas": len(orfas),
        "pendencias_ids": [str(item.get("id", "?")) for item in abertas],
        "pendencias_inicio": pendencias_inicio,
        "delta_pendencias": delta,
        "delta_pendencias_pct": delta_pct,
    }


def _ler_json(caminho: Path) -> dict[str, Any] | None:
    if not caminho.is_file():
        return None
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
        return dados if isinstance(dados, dict) else None
    except (OSError, json.JSONDecodeError):
        return None


def _ler_ledger_calibracao(ledger_path: Path) -> tuple[int, dict[str, Any] | None, str | None]:
    if not ledger_path.is_file():
        return 0, None, f"ausente: {ledger_path}"
    try:
        linhas = [ln for ln in ledger_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
        ultimo = json.loads(linhas[-1]) if linhas else None
        return len(linhas), ultimo if isinstance(ultimo, dict) else None, None
    except (OSError, json.JSONDecodeError) as exc:
        return 0, None, str(exc)


def _encontrar_ultimo_daily(daily_dir: Path) -> tuple[Path | None, dict[str, Any] | None]:
    if not daily_dir.is_dir():
        return None, None
    for cand in sorted(daily_dir.glob("????-??-??.json"), reverse=True):
        lido = _ler_json(cand)
        if lido is not None:
            return cand, lido
    return None, None


def medir_calibracao(raiz: Path) -> dict[str, Any]:
    """Le o ledger `feedback-ledger.jsonl` e o ultimo snapshot diario em `daily/YYYY-MM-DD.json`."""
    base = raiz / "reports" / "agent-calibration"
    registros, ultimo, erro_ledger = _ler_ledger_calibracao(base / "feedback-ledger.jsonl")
    daily_path, daily = _encontrar_ultimo_daily(base / "daily")
    timesfm = (daily or {}).get("timesfm_forecast") or {}
    return {
        "fonte": FONTE_MEDIDO,
        "ledger_registros": registros,
        "ledger_ultima_seq": ultimo.get("sequence") if ultimo else None,
        "ledger_ultima_nota": ultimo.get("score") if ultimo else None,
        "ledger_erro": erro_ledger,
        "daily_referencia": daily_path.stem if daily_path else None,
        "eligible_feedback_count": daily.get("eligible_feedback_count") if daily else None,
        "sessoes_faltantes": daily.get("sessoes_faltantes") if daily else None,
        "timesfm_status": timesfm.get("status") if isinstance(timesfm, dict) else None,
    }


def _extrair_metrica_cwv_linha(linha: str) -> tuple[str, str] | None:
    if not linha.startswith("|") or linha.count("|") < 3:
        return None
    partes = linha.split("|")
    chave = partes[1].strip().strip("*").strip()
    if chave not in CWV_CHAVES_VALIDAS:
        return None
    return chave, partes[2].strip()


def _extrair_cwv_de_texto(texto: str) -> tuple[str | None, str | None, dict[str, str]]:
    status_cwv: str | None = None
    cdp_info: str | None = None
    metricas: dict[str, str] = {}
    for linha in texto.splitlines():
        if status_cwv is None and linha.startswith("**Status:**"):
            status_cwv = linha.removeprefix("**Status:**").strip()
        elif cdp_info is None and linha.startswith("**CDP:**"):
            cdp_info = linha.removeprefix("**CDP:**").strip()
        elif par := _extrair_metrica_cwv_linha(linha):
            chave, valor = par
            metricas[chave] = valor
    return status_cwv, cdp_info, metricas


def medir_cwv_e_suite(raiz: Path) -> dict[str, Any]:
    """Extrai metricas do ultimo `cwv_report_*.md` e do marcador `.git/sota-suite-verde`."""
    cwv_dir = raiz / "reports" / "cwv"
    cwv_path: Path | None = None
    metricas: dict[str, str] = {}
    status_cwv: str | None = None
    cdp_info: str | None = None

    if cwv_dir.is_dir():
        relatorios = sorted(cwv_dir.glob("cwv_report_*.md"))
        if relatorios:
            cwv_path = relatorios[-1]
            texto = cwv_path.read_text(encoding="utf-8", errors="replace")
            status_cwv, cdp_info, metricas = _extrair_cwv_de_texto(texto)

    marcador = _ler_json(raiz / ".git" / "sota-suite-verde")
    return {
        "fonte": FONTE_MEDIDO,
        "cwv_relatorio": cwv_path.name if cwv_path else None,
        "cwv_status": status_cwv,
        "cwv_cdp": cdp_info,
        "metricas": metricas,
        "suite_verde_arvore": marcador.get("arvore") if marcador else None,
        "suite_verde_em": marcador.get("em") if marcador else None,
    }


def medir_identidades_e_memoria(raiz: Path) -> dict[str, Any]:
    """Conta identidades canonicas ativas e notas Markdown em `../memoria/diario` e `.claude/agent-memory`."""
    ids_data = _ler_json(raiz / "data" / "agent_identities.json")
    canonicas = ids_data.get("canonicas") if isinstance(ids_data, dict) else None
    n_identidades = len(canonicas) if isinstance(canonicas, (list, dict)) else 0

    mem_diario = raiz.parent / "memoria" / "diario"
    notas_diario = len(list(mem_diario.glob("*.md"))) if mem_diario.is_dir() else None

    agent_mem = raiz / ".claude" / "agent-memory"
    notas_agentes = len(list(agent_mem.rglob("*.md"))) if agent_mem.is_dir() else None

    return {
        "fonte": FONTE_MEDIDO,
        "identidades_canonicas": n_identidades,
        "notas_memoria_diario": notas_diario,
        "notas_agent_memory": notas_agentes,
    }


def _classificar_postura(
    saude: dict[str, Any],
    git: dict[str, Any],
    cwv: dict[str, Any],
) -> str:
    if saude["sinais_graves_count"] > 0:
        return "CRITICO"
    if saude["pendencias_vencidas"] > 0:
        return "ATENCAO"
    status_cwv = (cwv.get("cwv_status") or "").upper()
    if cwv.get("cwv_relatorio") and "APPROVED" not in status_cwv:
        return "ATENCAO"
    if git["dirty_count"] == 0 and saude["pendencias_abertas"] == 0:
        return "OTIMO"
    return "ESTAVEL"


def avaliar_sessao(
    raiz: Path = RAIZ,
    horas: float = 12.0,
    pendencias_inicio: int | None = None,
    marcos: str | None = None,
    dificuldades: str | None = None,
    conclusoes: str | None = None,
) -> dict[str, Any]:
    """Agrega todas as medicoes factuais e observacoes declaradas da sessao."""
    git = medir_git(raiz, horas)
    saude = medir_saude_e_pendencias(pendencias_inicio)
    calibracao = medir_calibracao(raiz)
    cwv = medir_cwv_e_suite(raiz)
    identidades = medir_identidades_e_memoria(raiz)
    postura = _classificar_postura(saude, git, cwv)

    return {
        "versao": "2.0",
        "gerado_em": datetime.now(UTC).isoformat(timespec="seconds"),
        "postura": postura,
        "git": git,
        "saude_pendencias": saude,
        "calibracao": calibracao,
        "cwv_suite": cwv,
        "identidades_memoria": identidades,
        "declarado": {
            "fonte": FONTE_DECLARADO,
            "marcos": marcos.strip() if marcos else None,
            "dificuldades": dificuldades.strip() if dificuldades else None,
            "conclusoes": conclusoes.strip() if conclusoes else None,
        },
    }


def _linhas_tabela(rel: dict[str, Any]) -> list[str]:
    git = rel["git"]
    saude = rel["saude_pendencias"]
    cal = rel["calibracao"]
    cwv = rel["cwv_suite"]
    ident = rel["identidades_memoria"]
    m = cwv["metricas"]

    delta_txt = "n/d"
    if saude["delta_pendencias"] is not None:
        pct = f" ({saude['delta_pendencias_pct']:+.1f}%)" if saude["delta_pendencias_pct"] is not None else ""
        delta_txt = f"{saude['delta_pendencias']:+d}{pct}"

    suite_txt = (cwv["suite_verde_arvore"] or "ausente")[:8]
    if cwv["suite_verde_em"]:
        suite_txt = f"{suite_txt} ({cwv['suite_verde_em']})"

    cwv_resumo = (
        f"LCP {m.get('LCP_MS', 'n/d')} | CLS {m.get('CLS', 'n/d')} | "
        f"TTFB {m.get('TTFB_MS', 'n/d')} | AXE {m.get('AXE_VIOLATIONS', 'n/d')}/"
        f"{m.get('AXE_INCOMPLETE', 'n/d')}"
    )

    return [
        f"| Entregas Git ({git['janela_horas']:.0f}h) | {git['commits_count']} commits, "
        f"{git['arquivos_unicos']} arq (+{git['insercoes']}/-{git['delecoes']}), "
        f"dirty={git['dirty_count']} | `[Git]` |",
        f"| Branch / HEAD | `{git['branch'] or 'n/d'}` @ `{git['head'] or 'n/d'}` | `[Git]` |",
        f"| Saude da Malha | {saude['sinais_graves_count']} graves, {saude['sinais_info_count']} info | `[Medido]` |",
        f"| Pendencias Corpus | {saude['pendencias_abertas']} abertas, "
        f"{saude['pendencias_vencidas']} vencidas (delta: {delta_txt}) | `[Medido]` |",
        f"| Calibracao / Ledger | {cal['ledger_registros']} registros "
        f"(seq {cal['ledger_ultima_seq']}, nota {cal['ledger_ultima_nota']}); "
        f"daily={cal['daily_referencia'] or 'n/d'}, faltam={cal['sessoes_faltantes']} | `[Medido]` |",
        f"| TimesFM Forecast | {cal['timesfm_status'] or 'n/d'} | `[Medido]` |",
        f"| CWV / A11y | {cwv_resumo} | `[Medido]` |",
        f"| Suite Verde | `{suite_txt}` | `[Medido]` |",
        f"| Identidades Canonicas | {ident['identidades_canonicas']} | `[Medido]` |",
        f"| Memoria Local | diario={ident['notas_memoria_diario']} md, "
        f"agent-memory={ident['notas_agent_memory']} md | `[Medido]` |",
    ]


def renderizar_markdown(relatorio: dict[str, Any]) -> str:
    """Renderiza o relatorio em Markdown com separacao estrita `[Medido]`/`[Git]` vs `[Declarado]`."""
    linhas = [
        f"## Avaliacao de Impacto da Sessao (v{relatorio['versao']}) -- Postura: **{relatorio['postura']}**",
        "",
        f"_Gerado em {relatorio['gerado_em']} (janela Git: {relatorio['git']['janela_horas']:.0f}h)._",
        "",
        "| Eixo | Valor | Proveniencia |",
        "| :--- | :--- | :--- |",
        *_linhas_tabela(relatorio),
    ]

    commits = relatorio["git"]["commits"]
    if commits:
        linhas.extend(["", "### Commits na Janela `[Git]`"])
        for c in commits[:10]:
            linhas.append(f"- `{c['hash']}` ({c['autor']}): {c['assunto']}")

    dec = relatorio["declarado"]
    if any((dec["marcos"], dec["dificuldades"], dec["conclusoes"])):
        linhas.extend(["", "### Notas do Condutor `[Declarado]`"])
        if dec["marcos"]:
            linhas.append(f"- **Marcos:** {dec['marcos']} `[Declarado]`")
        if dec["dificuldades"]:
            linhas.append(f"- **Dificuldades:** {dec['dificuldades']} `[Declarado]`")
        if dec["conclusoes"]:
            linhas.append(f"- **Conclusoes:** {dec['conclusoes']} `[Declarado]`")

    return "\n".join(linhas)


def _construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Avaliador factual de impacto de sessao (v2).")
    parser.add_argument("--horas", type=float, default=12.0, help="Janela de historico Git em horas.")
    parser.add_argument("--pendencias-inicio", type=int, default=None, help="Contagem inicial de pendencias.")
    parser.add_argument("--markdown", action="store_true", help="Emite relatorio formatado em Markdown.")
    parser.add_argument("--json", action="store_true", help="Emite payload estruturado em JSON.")
    parser.add_argument("--marcos", type=str, default=None, help="Marcos declarados da sessao.")
    parser.add_argument("--dificuldades", type=str, default=None, help="Dificuldades declaradas da sessao.")
    parser.add_argument("--conclusoes", type=str, default=None, help="Conclusoes declaradas da sessao.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _construir_parser().parse_args(argv)
    relatorio = avaliar_sessao(
        raiz=RAIZ,
        horas=args.horas,
        pendencias_inicio=args.pendencias_inicio,
        marcos=args.marcos,
        dificuldades=args.dificuldades,
        conclusoes=args.conclusoes,
    )
    if args.json:
        print(json.dumps(relatorio, ensure_ascii=False, indent=2))
    elif args.markdown:
        print(renderizar_markdown(relatorio))
    else:
        print(renderizar_markdown(relatorio))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
