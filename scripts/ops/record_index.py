"""Indice ancorado dos registros -- M.O. SOTA v8.0 GOLD, secao 13.C.

O manual declara `data/RECORD_INDEX.json` como manifesto canonico desde a v8.0.
Ele nunca existiu. Consequencia MEDIDA em 2026-08-28, encenando uma violacao de
cada criterio da secao 13.F em stage e observando o portao:

    C1 frontmatter invalido ............ BLOQUEIA
    C2 ancora interna incoerente ....... passa      <- inativo
    C3 TTL externo vencido ............. passa      <- inativo
    C4 config_medida divergente ........ passa      <- inativo
    C5a credencial em texto claro ...... BLOQUEIA
    C5b ampliacao de ACL/CORS .......... passa      <- inativo
    C6 supressor sem Record-Id ......... BLOQUEIA

Tres de sete. O portao passava, e sempre passou, porque quatro criterios nao
tinham o que ler -- nao porque o repositorio estivesse limpo.

TRES DECISOES DE DESENHO, e o motivo de cada uma
------------------------------------------------

1. O indice NAO e versionado (`.gitignore`). A secao 13.C avisa que "indice
   mantido em paralelo diverge". Um cache commitado diverge do disco no primeiro
   registro editado sem rebuild. Nao versionando, a divergencia deixa de ser
   politica a policiar e passa a ser impossivel por construcao.

2. O portao NAO le o arquivo: importa este modulo e recalcula. Portao que confia
   em cache herda a idade do cache.

3. O caminho da ancora interna e DECLARADO, nunca inferido da prosa. A secao
   13.F pede marcar SUSPEITO todo registro VIGENTE cujo caminho o commit toque.
   Inferindo caminho de prosa, o plano 2-B e os handoffs citam `nexus.py`, e
   qualquer commit em `nexus.py` exigiria superseder o plano: o portao travaria
   o repositorio na primeira semana e seria desligado -- o modo de falha que a
   propria docstring do portao de ancora descreve. Por isso a ancora vive no
   campo `caminhos:` do frontmatter, que o autor preenche quando quer a
   protecao. Zero registros o declaram hoje, entao C2 entra com raio de
   explosao zero e cresce por adocao, igual ao frontmatter.

   A prosa continua sendo varrida -- mas so como `caminhos_citados_na_prosa`,
   informativo, para ajudar o autor a preencher o campo. Sugestao nao e ancora.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import date, datetime
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
from typing import Any

import yaml  # type: ignore[import-untyped]

YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

RAIZ = Path(__file__).resolve().parents[2]  # .../Site
DESTINO = RAIZ / "data" / "RECORD_INDEX.json"
DIRETORIOS_DE_REGISTRO = ("docs", "reports")

VIGENTE, SUSPEITO, OBSOLETO = "VIGENTE", "SUSPEITO", "OBSOLETO"

# Extensoes que um caminho citado na prosa pode ter para valer como pista. O
# filtro real e a existencia do arquivo: nome inventado nao entra.
_RE_CAMINHO = re.compile(r"[`\(\[]([A-Za-z0-9_./-]+\.(?:py|ps1|psm1|json|md|ts|tsx|js|toml|yml|yaml))")


# ---------------------------------------------------------------------------
# leitura
# ---------------------------------------------------------------------------


def _git(*args: str, cwd: Path = RAIZ) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-c", "core.quotePath=false", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )


def arquivos_de_registro(raiz: Path = RAIZ) -> list[Path]:
    """Os `.md` rastreados sob docs/ e reports/ -- o mesmo recorte do portao."""
    saida = _git("ls-files", "docs/*.md", "reports/*.md", cwd=raiz)
    if saida.returncode != 0:
        return []
    return [raiz / linha for linha in saida.stdout.splitlines() if linha.strip()]


def ler_frontmatter_de_texto(texto: str) -> tuple[dict[str, Any] | None, str]:
    """Igual a `ler_frontmatter`, mas a partir do TEXTO ja em maos.

    Existe porque o portao precisa analisar o conteudo que esta no INDICE, e nao
    o que esta na arvore -- `git show :caminho` devolve texto, nao um Path. Sem
    esta separacao o portao teria de reimplementar o parser, e duas
    implementacoes do mesmo formato divergem em silencio.
    """
    if not texto.startswith("---"):
        return None, texto
    partes = texto.split("\n---", 2)
    if len(partes) < 2:
        return None, texto
    bruto = partes[0][3:]
    corpo = partes[1] if len(partes) == 2 else partes[1] + partes[2]
    try:
        dados = yaml.load(bruto, Loader=YAML_LOADER)  # noqa: S506 -- Record-Id: registro-2026-12-20-otimizacao-record-gate-e-reconciliacao-lote (CSafeLoader/SafeLoader estrito)
    except yaml.YAMLError:
        return None, corpo
    return (dados if isinstance(dados, dict) else None), corpo


def ler_frontmatter(caminho: Path) -> tuple[dict[str, Any] | None, str]:
    """Devolve (frontmatter, corpo). frontmatter None quando nao ha bloco YAML."""
    try:
        texto = caminho.read_text(encoding="utf-8-sig")
    except OSError:
        return None, ""
    return ler_frontmatter_de_texto(texto)


# ---------------------------------------------------------------------------
# ambiente -- o que da para conferir de verdade
# ---------------------------------------------------------------------------


def resolvedores_de_ambiente(raiz: Path = RAIZ) -> dict[str, Any]:
    """Chaves de `config_medida` que esta maquina sabe responder.

    O que nao esta aqui NAO e dado por conferido: vai para `nao_conferiveis`.
    Tratar chave desconhecida como "bate" seria inventar um sinal verde.
    """
    branch = _git("rev-parse", "--abbrev-ref", "HEAD", cwd=raiz).stdout.strip()
    return {
        # `raiz` aceita DUAS respostas, e isso e correcao de um falso positivo
        # medido: a primeira versao resolvia so a raiz multiprojeto e acusou o
        # INTERLUDIO, que mediu o projeto. As duas leituras sao legitimas -- o
        # registro declara qual arvore mediu. Chave cujo significado varia entre
        # registros nao pode ter resolvedor de valor unico.
        "raiz": {str(raiz.parent).replace("\\", "/"), str(raiz).replace("\\", "/")},
        "branch": branch,
        "python": platform.python_version(),
        "so": platform.system(),
    }


def conferir_config_medida(config: Any, ambiente: dict[str, Any]) -> tuple[list[str], list[str]]:
    """Devolve (divergencias, nao_conferiveis).

    `congelada_em` e a metade que faltava do "remeca OU marque" que o portao
    manda fazer: com ela, a config descreve uma medicao PASSADA e para de ser
    conferida contra a maquina de hoje. Sem isso, so a primeira metade existia,
    e revisar um registro antigo -- corrigir uma referencia, declarar um caminho
    que nunca resolveu -- exigia reescrever numeros medidos noutra maquina para
    que eles casassem com esta. Marcar como congelada e o oposto de afrouxar:
    nao ha o que conferir numa medicao que o registro ja declara encerrada, e a
    data fica no documento em vez de virar reescrita silenciosa.
    """
    if not isinstance(config, dict):
        return [], []
    if config.get("congelada_em"):
        return [], sorted(config)
    divergencias, nao_conferiveis = [], []
    for chave, declarado in config.items():
        if chave not in ambiente:
            nao_conferiveis.append(chave)
            continue
        atual = ambiente[chave]
        aceitos = atual if isinstance(atual, set) else {atual}
        normal = {str(a).strip().rstrip("/") for a in aceitos}
        if str(declarado).strip().rstrip("/") not in normal:
            divergencias.append(f"{chave}: registro diz {declarado!r}, ambiente diz {sorted(normal)}")
    return divergencias, nao_conferiveis


# ---------------------------------------------------------------------------
# estado derivado
# ---------------------------------------------------------------------------


def _como_data(valor: Any) -> date | None:
    if isinstance(valor, datetime):
        return valor.date()
    if isinstance(valor, date):
        return valor
    if isinstance(valor, str):
        try:
            return date.fromisoformat(valor.strip()[:10])
        except ValueError:
            return None
    return None


def ttl_vencido(fm: dict[str, Any], hoje: date) -> str | None:
    """Motivo do vencimento, ou None. Sem `ttl_dias` nao ha o que vencer."""
    ttl = fm.get("ttl_dias")
    if not isinstance(ttl, int):
        return None
    consultas = [_como_data(f.get("consultado_em")) for f in (fm.get("fontes") or []) if isinstance(f, dict)]
    consultas = [c for c in consultas if c]
    if not consultas:
        return "classe externa com ttl_dias e sem consultado_em: o TTL nao tem de onde contar"
    idade = (hoje - max(consultas)).days
    if idade > ttl:
        return f"TTL externo vencido: consultado ha {idade} dias, ttl_dias={ttl}"
    return None


@dataclass
class _MapaAncestrais:
    ancestrais_completos: set[str]
    ancestrais_prefixo: dict[str, list[str]]
    outros_completos: set[str]
    outros_prefixo: dict[str, list[str]]
    memo: dict[str, bool | None] = field(default_factory=dict)


_AncestraisHead = _MapaAncestrais


def _indexar_shas_por_prefixo(
    linhas: list[str], excluir: set[str] | None = None
) -> tuple[set[str], dict[str, list[str]]]:
    completos: set[str] = set()
    por_prefixo: dict[str, list[str]] = {}
    for linha in linhas:
        sha = linha.strip().lower()
        if not sha or (excluir is not None and sha in excluir):
            continue
        completos.add(sha)
        por_prefixo.setdefault(sha[:4], []).append(sha)
    return completos, por_prefixo


def _carregar_ancestrais_head(raiz: Path) -> _MapaAncestrais | None:
    """Carrega ancestrais do HEAD + demais commits alcançaveis em dois `git rev-list` (~90ms total)."""
    r_head = _git("rev-list", "HEAD", cwd=raiz)
    if r_head.returncode != 0:
        return None
    anc_completos, anc_prefixo = _indexar_shas_por_prefixo(r_head.stdout.splitlines())
    r_all = _git("rev-list", "--all", cwd=raiz)
    if r_all.returncode == 0:
        outros_completos, outros_prefixo = _indexar_shas_por_prefixo(r_all.stdout.splitlines(), excluir=anc_completos)
    else:
        outros_completos, outros_prefixo = set(), {}
    return _MapaAncestrais(anc_completos, anc_prefixo, outros_completos, outros_prefixo)


def _ancestral_em_cache(s: str, mapa: _MapaAncestrais) -> tuple[bool, bool | None]:
    if len(s) == 40:
        if s in mapa.ancestrais_completos:
            return True, True
        if s in mapa.outros_completos:
            return True, False
        return False, None
    if 4 <= len(s) < 40:
        anc_matches = [c for c in mapa.ancestrais_prefixo.get(s[:4], ()) if c.startswith(s)]
        out_matches = [c for c in mapa.outros_prefixo.get(s[:4], ()) if c.startswith(s)]
        if len(anc_matches) == 1 and not out_matches:
            return True, True
        if len(out_matches) == 1 and not anc_matches:
            return True, False
    return False, None


def _ancestral(sha: str, raiz: Path, ancestrais: _MapaAncestrais | None = None) -> bool | None:
    """True/False, ou None quando o SHA nao existe neste repositorio."""
    if ancestrais is not None:
        s = sha.strip().lower()
        if s in ancestrais.memo:
            return ancestrais.memo[s]
        resolvido, valor = _ancestral_em_cache(s, ancestrais)
        if resolvido:
            ancestrais.memo[s] = valor
            return valor
    resultado: bool | None
    if _git("cat-file", "-e", f"{sha}^{{commit}}", cwd=raiz).returncode != 0:
        resultado = None
    else:
        resultado = _git("merge-base", "--is-ancestor", sha, "HEAD", cwd=raiz).returncode == 0
    if ancestrais is not None:
        ancestrais.memo[sha.strip().lower()] = resultado
    return resultado


# `commit:` vazio ou placeholder ("pending", "pendente") NAO e mais divida: o sha
# de nascimento so existe depois do commit que cria o arquivo, entao nenhum autor
# conseguia preenche-lo na hora certa. Medido em 2026-11-13: 279 registros
# acumularam "classe interna sem ancora de commit" -- divida que so cresce em
# silencio e ninguem paga. O nascimento e derivavel do proprio historico, e o
# git e a fonte de verdade: resolve-se dele. O campo declarado continua valendo
# (e sendo conferido); so o AUSENTE deixa de ser suspeita por si so.
_PLACEHOLDERS_COMMIT = {"", "null", "none", "pending", "pendente"}

_cache_nascimento: dict[tuple[str, bool], dict[str, str]] = {}


def _nascimento_por_caminho(raiz: Path, com_merges: bool = False) -> dict[str, str]:
    """caminho -> sha do commit que introduziu o arquivo (o ADD mais recente).

    Uma chamada de `git log` por raiz por processo, cacheada: o portao avalia
    centenas de registros por commit e nao pode pagar um subprocesso por registro.

    `com_merges` liga `-m`: sem ele, um arquivo que so materializou dentro de um
    merge (ou da resolucao de conflito dele) e invisivel ao `--diff-filter=A`,
    porque o git nao difa merges por padrao. Medido em 2026-11-13: dois registros
    de 2026-09 entraram por `c78da3c5` e ficaram "sem ancora" para sempre. O mapa
    com merges atribui o nascimento ao proprio merge -- ancestral do HEAD, logo
    ancora valida, ainda que menos antiga que o primeiro commit do ramo.
    """
    chave = (str(raiz), com_merges)
    if chave in _cache_nascimento:
        return _cache_nascimento[chave]
    args = ["log"]
    if com_merges:
        args.append("-m")
    args += [
        "--diff-filter=A",
        "--no-renames",
        "--format=COMMIT %H",
        "--name-only",
        "--",
        "docs/*.md",
        "reports/*.md",
    ]
    saida = _git(*args, cwd=raiz)
    mapa: dict[str, str] = {}
    atual = ""
    for linha in saida.stdout.splitlines():
        if linha.startswith("COMMIT "):
            atual = linha.split(" ", 1)[1].strip()
        elif linha.strip() and atual:
            # O log sai do mais novo para o mais antigo: o primeiro ADD e o nascimento.
            mapa.setdefault(linha.strip(), atual)
    _cache_nascimento[chave] = mapa
    return mapa


def _avaliar_placeholder_commit(
    classes: list[str], raiz: Path, caminho: str | None, ancestrais: _AncestraisHead | None = None
) -> tuple[list[str], bool | None]:
    nascimento = _nascimento_por_caminho(raiz).get(caminho or "", "")
    if not nascimento:
        nascimento = _nascimento_por_caminho(raiz, com_merges=True).get(caminho or "", "")
    if nascimento:
        ancestral = _ancestral(nascimento, raiz, ancestrais=ancestrais)
        if ancestral is False:
            return [f"nascimento resolvido ({nascimento}) nao e ancestral do HEAD"], ancestral
        return [], ancestral
    if "interno" in classes:
        return ["classe interna sem ancora de commit"], None
    return [], None


def _avaliar_ancora_commit(
    fm: dict[str, Any],
    classes: list[str],
    raiz: Path,
    caminho: str | None,
    ancestrais: _AncestraisHead | None = None,
) -> tuple[list[str], bool | None]:
    motivos: list[str] = []
    commit_bruto = fm.get("commit")
    if isinstance(commit_bruto, int) and not isinstance(commit_bruto, bool):
        # Medido em 2026-11-13: `commit: 05167555` sem aspas foi lido pelo YAML
        # como octal e virou o inteiro 1372013 -- um sha que nao existe, e o
        # registro ficou SUSPEITO para sempre sem que nada dissesse por que.
        # O defeito e de digitacao do campo, nao do historico: declarar entre
        # aspas e a unica forma estavel, e este motivo ensina isso.
        motivos.append(
            "commit declarado como numero: YAML corrompe sha com zero a esquerda; declare o valor entre aspas"
        )
        commit_bruto = ""
    bruto = str(commit_bruto or "").strip()
    if bruto.lower() in _PLACEHOLDERS_COMMIT:
        motivos_ph, ancestral = _avaliar_placeholder_commit(classes, raiz, caminho, ancestrais=ancestrais)
        motivos.extend(motivos_ph)
        return motivos, ancestral

    ancestral = _ancestral(bruto, raiz, ancestrais=ancestrais)
    if ancestral is None:
        motivos.append(f"commit declarado ({bruto}) nao existe neste repositorio")
    elif ancestral is False:
        motivos.append(f"commit declarado ({bruto}) nao e ancestral do HEAD")
    return motivos, ancestral


def avaliar_registro(
    fm: dict[str, Any],
    raiz: Path,
    hoje: date,
    ambiente: dict[str, Any],
    caminho: str | None = None,
    ancestrais: _AncestraisHead | None = None,
) -> tuple[list[str], bool | None, list[str]]:
    """(motivos, commit_e_ancestral_do_head, config_nao_conferivel) de UM registro.

    Regra unica: o indice e o G2 do record_gate usam esta funcao. Duas copias da
    regra divergiriam em silencio.

    `caminho` e o caminho do registro relativo a raiz: sem ele a ancora de
    nascimento nao pode ser resolvida e o motivo de "sem ancora" continua valendo.
    """
    classes = fm.get("classes") or []
    if isinstance(classes, str):
        classes = [classes]

    motivos, ancestral = _avaliar_ancora_commit(fm, classes, raiz, caminho, ancestrais=ancestrais)

    motivo_ttl = ttl_vencido(fm, hoje)
    if motivo_ttl:
        motivos.append(motivo_ttl)

    divergencias, nao_conferiveis = conferir_config_medida(fm.get("config_medida"), ambiente)
    motivos.extend(f"config_medida divergente -- {d}" for d in divergencias)
    return motivos, ancestral, nao_conferiveis


def estado_de(motivos: list[str], ancestral: bool | None, aposentado: bool) -> str:
    """OBSOLETO se aposentado ou fora da historia do HEAD; SUSPEITO se ha motivo; senao VIGENTE."""
    if ancestral is False or aposentado:
        return OBSOLETO
    return SUSPEITO if motivos else VIGENTE


def caminhos_citados(corpo: str, raiz: Path, file_exists_cache: dict[str, bool] | None = None) -> list[str]:
    """Pistas para o autor, nunca ancora. So entra caminho que EXISTE."""
    achados = {m.group(1) for m in _RE_CAMINHO.finditer(corpo)}
    if file_exists_cache is None:
        return sorted(c for c in achados if (raiz / c).is_file())
    presentes: list[str] = []
    for c in achados:
        existe = file_exists_cache.get(c)
        if existe is None:
            existe = (raiz / c).is_file()
            file_exists_cache[c] = existe
        if existe:
            presentes.append(c)
    return sorted(presentes)


# ---------------------------------------------------------------------------
# construcao
# ---------------------------------------------------------------------------


def _extrair_supersedes(sup: Any) -> list[str]:
    itens = sup if isinstance(sup, list) else [sup]
    return [str(item).strip() for item in itens if item and str(item).lower() not in {"null", "none"}]


def _construir_registro_bruto(
    caminho: Path,
    raiz: Path,
    hoje: date,
    ambiente: dict[str, Any],
    ancestrais: _AncestraisHead | None = None,
    file_exists_cache: dict[str, bool] | None = None,
) -> tuple[dict[str, Any] | None, str | None]:
    rel = caminho.relative_to(raiz).as_posix()
    fm, corpo = ler_frontmatter(caminho)
    if fm is None:
        return None, rel

    classes = fm.get("classes") or []
    if isinstance(classes, str):
        classes = [classes]
    sha = str(fm.get("commit") or "").strip()
    motivos, ancestral, nao_conferiveis = avaliar_registro(fm, raiz, hoje, ambiente, caminho=rel, ancestrais=ancestrais)

    declarados = fm.get("caminhos") or []
    if isinstance(declarados, str):
        declarados = [declarados]

    registro = {
        "id": fm.get("id") or rel,
        "arquivo": rel,
        "tipo": fm.get("tipo"),
        "escopo": fm.get("escopo"),
        "autor": fm.get("autor"),
        "classes": classes,
        "commit": sha or None,
        "commit_e_ancestral_do_head": ancestral,
        "supersede": fm.get("supersede"),
        "caminhos_declarados": sorted(declarados),
        "caminhos_citados_na_prosa": caminhos_citados(corpo, raiz, file_exists_cache=file_exists_cache),
        "config_nao_conferivel": sorted(nao_conferiveis),
        "motivos": motivos,
    }
    return registro, None


def construir(raiz: Path = RAIZ, hoje: date | None = None) -> dict[str, Any]:
    hoje = hoje or date.today()
    ambiente = resolvedores_de_ambiente(raiz)
    head = _git("rev-parse", "--short", "HEAD", cwd=raiz).stdout.strip()
    ancestrais = _carregar_ancestrais_head(raiz)
    file_exists_cache: dict[str, bool] = {}

    brutos: list[dict[str, Any]] = []
    sem_frontmatter: list[str] = []

    for caminho in arquivos_de_registro(raiz):
        reg, sem_fm = _construir_registro_bruto(
            caminho,
            raiz,
            hoje,
            ambiente,
            ancestrais=ancestrais,
            file_exists_cache=file_exists_cache,
        )
        if sem_fm:
            sem_frontmatter.append(sem_fm)
        elif reg:
            brutos.append(reg)

    aposentados: set[str] = set()
    for r in brutos:
        if r.get("supersede"):
            aposentados.update(_extrair_supersedes(r["supersede"]))

    for r in brutos:
        if r["id"] in aposentados:
            r["motivos"].append("superseded por registro mais novo")
        r["estado"] = estado_de(r["motivos"], r["commit_e_ancestral_do_head"], r["id"] in aposentados)

    registros = sorted(brutos, key=lambda r: (r["estado"], r["arquivo"]))
    totais = {
        "vigente": sum(1 for r in registros if r["estado"] == VIGENTE),
        "suspeito": sum(1 for r in registros if r["estado"] == SUSPEITO),
        "obsoleto": sum(1 for r in registros if r["estado"] == OBSOLETO),
        "sem_frontmatter": len(sem_frontmatter),
    }
    # Cardinalidade derivada: se a soma nao fechar com a varredura, houve
    # colisao de id ou perda silenciosa. Colisao nao aparece como ausencia.
    varridos = len(registros) + len(sem_frontmatter)

    return {
        "_aviso": "DERIVADO. Gerado por scripts/ops/record_index.py; nunca editar a mao. Nao e versionado, e o portao nao le este arquivo -- recalcula.",
        "gerado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
        "gerado_por": "scripts/ops/record_index.py",
        "commit_do_head": head,
        "recorte": [f"{d}/**/*.md rastreados pelo git" for d in DIRETORIOS_DE_REGISTRO],
        "ambiente_conferivel": {k: (sorted(v) if isinstance(v, set) else v) for k, v in ambiente.items()},
        "totais": totais,
        "arquivos_varridos": varridos,
        "sem_frontmatter": sorted(sem_frontmatter),
        "registros": registros,
    }


def escrever(indice: dict[str, Any], destino: Path = DESTINO) -> Path:
    """Escrita ATOMICA: arquivo temporario no mesmo diretorio, depois `replace`.

    Duas sessoes rodando `nexus index --rebuild` ao mesmo tempo -- coisa que
    aconteceu neste repositorio em 2026-08-28 -- podiam intercalar escritas e
    deixar JSON pela metade no disco. Quem lesse no meio veria um arquivo
    sintaticamente invalido e nao teria como saber que a causa foi concorrencia.
    `os.replace` e atomico no mesmo volume: ou o arquivo antigo, ou o novo
    inteiro, nunca a mistura.
    """
    destino.parent.mkdir(parents=True, exist_ok=True)
    temporario = destino.with_name(f".{destino.name}.{os.getpid()}.tmp")
    temporario.write_text(json.dumps(indice, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporario, destino)
    return destino


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Indice ancorado dos registros (M.O. 13.C)")
    ap.add_argument("--rebuild", action="store_true", help="regenera data/RECORD_INDEX.json")
    ap.add_argument("--suspeitos", action="store_true", help="lista SUSPEITO e OBSOLETO")
    ap.add_argument("--json", action="store_true", help="emite o indice em stdout")
    args = ap.parse_args(argv)

    indice = construir()

    if args.json:
        print(json.dumps(indice, ensure_ascii=False, indent=2))
        return 0

    if args.rebuild:
        destino = escrever(indice)
        rel = destino.relative_to(RAIZ).as_posix()
        print(f"[INDICE] {rel} regenerado.")

    t = indice["totais"]
    print(
        f"[INDICE] {indice['arquivos_varridos']} registros varridos: "
        f"{t['vigente']} VIGENTE, {t['suspeito']} SUSPEITO, {t['obsoleto']} OBSOLETO, "
        f"{t['sem_frontmatter']} sem frontmatter."
    )

    if args.suspeitos:
        problematicos = [r for r in indice["registros"] if r["estado"] != VIGENTE]
        if not problematicos:
            print("[INDICE] Nenhum registro suspeito ou obsoleto.")
            return 0
        for r in problematicos:
            print(f"\n  [{r['estado']}] {r['arquivo']}")
            for motivo in r["motivos"]:
                print(f"      - {motivo}")
        # Listar suspeito nao e reprovar: quem reprova e o portao, no commit.
        return 0

    if not args.rebuild:
        ap.print_help()
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
