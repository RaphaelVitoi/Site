"""Portao dos criterios da secao 13.F que dependem de LER o registro inteiro.

Divisao de trabalho com `record_anchor_gate.ps1`, e ela nao e arbitraria:

    record_anchor_gate.ps1  ->  linha a linha, sobre o DIFF
                                (supressor sem Record-Id, credencial, campos
                                 obrigatorios por regex)

    record_gate.py          ->  documento inteiro, sobre o CONTEUDO
                                (YAML valido, TTL, config_medida, ancora
                                 interna, ampliacao de origem)

O portao PowerShell confere presenca de campo com `^([a-z_]+):`. Regex ve campo;
nao ve documento. Medido em 2026-08-28: SEIS dos dez registros com frontmatter
desta base nao eram YAML valido -- `- texto: mais texto` vira mapa em vez de
string, e crase e caractere indicador. O portao aprovava os seis, porque o
regex achava os campos. **Campo presente num bloco que nenhum parser le e a
forma mais limpa de sinal verde desconectado que esta base ja produziu.**

Como o outro portao, opera sobre o que esta EM STAGE. Portao que reprova por
divida preexistente e portao que se desliga na primeira semana.
"""

from __future__ import annotations

import argparse
from collections.abc import Iterator, Mapping
import contextlib
from datetime import date

# pylint: disable=wrong-import-position
import json
from pathlib import Path
import re
import subprocess
import sys

import yaml

RAIZ: Path = Path(__file__).resolve().parent.parent.parent

# A RAIZ do repositorio no path, nunca este diretorio: com `scripts/ops` no
# path, `record_index` e `scripts.ops.record_index` viram DOIS objetos de modulo
# para o mesmo arquivo (medido). Ver o docstring de `scripts/ops/__init__.py`.
# Este script tambem roda direto pelo hook, quando sys.path[0] e `scripts/ops` --
# por isso a raiz precisa entrar explicitamente.
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from scripts.ops.record_index import (  # noqa: E402
    OBSOLETO,
    VIGENTE,
    YAML_LOADER,
    _AncestraisHead,
    _carregar_ancestrais_head,
    avaliar_registro,
    conferir_config_medida,
    estado_de,
    ler_frontmatter_de_texto,
    resolvedores_de_ambiente,
    ttl_vencido,
)
from scripts.ops.saude_da_malha import imprimir as imprimir_saude_da_malha  # noqa: E402

CAMPOS_OBRIGATORIOS = ("id", "tipo", "escopo", "autor", "criado_em", "verificado", "nao_verificado")
DIFF_FILTER_ACM = "--diff-filter=ACM"
REVISOES_LEDGER_REL = "reports/revisoes_ancora_ledger.jsonl"

# Caminho citado em crase, link markdown ou parenteses.
# A alternancia vai da extensao MAIS LONGA para a mais curta, e isso nao e
# estetica: regex alternation casa a PRIMEIRA que serve, nunca a maior. Medido
# em 2026-09-08 -- com `json` antes de `jsonl`, a citacao
# `[.../feedback-ledger.jsonl]` era capturada como `.../feedback-ledger.json`, e
# o portao acusava referencia morta a um arquivo que ninguem citou. O mesmo
# defeito estava latente em `ts` antes de `tsx` e `js` antes de `jsx`.
# tests/test_record_index.py guarda a ordem, inclusive contra extensao NOVA
# acrescentada no lugar errado.
RE_CAMINHO_CITADO = re.compile(
    r"[`\(\[]([\w][\w./\\-]*\.(?:psm1|jsonl|json|yaml|toml|tsx|jsx|ps1|yml|cmd|py|md|ts|js|sh))"
)
EXTENSOES_DE_CODIGO = re.compile(r"\.(py|ps1|psm1|js|jsx|ts|tsx|go|rs|rb|java|cs|sh)$")

# Ampliacao de origem. Padroes de alta precisao apenas: heuristica generica
# produz falso positivo, e portao que cria ruido e portao que sera ignorado.
PADROES_DE_AMPLIACAO = {
    "origem CDP irrestrita": re.compile(r"--remote-allow-origins\s*=\s*\*"),
    "CORS liberado para qualquer origem": re.compile(
        r"""(Access-Control-Allow-Origin["'\s:]+\*|allow_origins\s*=\s*\[?["']\*["'])"""
    ),
    "CORS liberado por flag de framework": re.compile(r"CORS_ALLOW_ALL_ORIGINS\s*=\s*True"),
}


def _git(*args: str) -> str:
    r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True, check=False)
    return r.stdout


def texto_como_vai_ao_commit(rel: str) -> str | None:
    """Conteudo do arquivo COMO ELE VAI PARA O COMMIT -- do INDICE, nao da arvore.

    Ate 2026-08-29 este portao pegava a LISTA de arquivos do indice
    (`git diff --cached`) e depois lia o CONTEUDO do disco. Sao dois estados
    diferentes: `git add` congela uma versao, e a edicao seguinte nao entra no
    commit mas entra na leitura. O portao aprovava o que estava na tela enquanto
    o commit levava outra coisa -- e ja aprovou, nesta casa, conteudo que nao foi
    commitado.

    Fora de um repositorio, ou para caminho que nao esta no indice, cai para a
    arvore: ali ela e a unica fonte que existe. Isso nao reabre o buraco, porque
    em `verificar()` os caminhos vem de `--cached --diff-filter=ACM` e portanto
    estao sempre no indice.
    """
    r = subprocess.run(["git", "show", f":{rel}"], cwd=RAIZ, capture_output=True, check=False)
    if r.returncode == 0:
        return r.stdout.decode("utf-8-sig", errors="ignore")
    caminho = RAIZ / rel
    if not caminho.is_file():
        return None
    return caminho.read_text(encoding="utf-8-sig", errors="ignore")


_ORIGINAL_TEXTO_COMO_VAI_AO_COMMIT = texto_como_vai_ao_commit


def textos_do_indice(rels: list[str]) -> dict[str, str | None]:
    """Mesma leitura de `texto_como_vai_ao_commit`, para N caminhos num unico processo git.

    Um `git show` por arquivo custava ~56 ms no Windows: 368 chamadas eram 20 s de 24 s.
    """
    if not rels:
        return {}
    entrada = "".join(f":{rel}\n" for rel in rels).encode("utf-8")
    r = subprocess.run(["git", "cat-file", "--batch"], cwd=RAIZ, input=entrada, capture_output=True, check=False)
    if r.returncode != 0:
        return {rel: texto_como_vai_ao_commit(rel) for rel in rels}
    dados, pos, textos = r.stdout, 0, {}
    for rel in rels:
        fim = dados.index(b"\n", pos)
        cabecalho = dados[pos:fim].decode("utf-8", errors="replace")
        pos = fim + 1
        if cabecalho.endswith(" missing"):
            textos[rel] = texto_como_vai_ao_commit(rel)  # fora do indice: cai para a arvore
            continue
        tamanho = int(cabecalho.rsplit(" ", 1)[1])
        textos[rel] = dados[pos : pos + tamanho].decode("utf-8-sig", errors="ignore")
        pos += tamanho + 1
    return textos


MANIFESTOS_DEPENDENCIA_TRANSVERSAIS = frozenset(
    {
        "package.json",
        "package-lock.json",
        "requirements.txt",
        "pyproject.toml",
        "Cargo.toml",
        "Cargo.lock",
    }
)


def manifestos_transversais_tocados(rels: list[str]) -> set[str]:
    """Manifestos de dependencia transversais que nao invalidam atestados historicos por si sos.

    Medido em auditoria de governanca: alterar `package.json` ou `requirements.txt`
    acionava cascata de revisoes de ancora em registros historicos nao relacionados.
    Emite aviso explicito em vez de bloqueio mecanico, mantendo o bloqueio intacto
    para codigo, contratos e esquemas.
    """
    return {rel for rel in rels if Path(rel).name in MANIFESTOS_DEPENDENCIA_TRANSVERSAIS}


def jsonl_que_so_cresceram(rels: list[str]) -> set[str]:
    """`.jsonl` cujo conteudo no HEAD e prefixo byte a byte do conteudo em stage.

    Cada linha de um `.jsonl` e um registro independente: anexar linhas no fim nao
    altera nenhuma das anteriores, e o que um registro atestou sobre elas continua
    intacto. Medido em 2026-09-13: os 32 commits que tocaram o feedback-ledger foram
    TODOS so adicao, e custaram 423 revisoes_de_ancora.

    So `.jsonl`, de proposito. Em codigo, anexar no fim pode redefinir o que veio
    antes -- um `def` repetido no fim de um `.py` substitui o primeiro.
    """
    rels = [rel for rel in rels if rel.endswith(".jsonl")]
    if not rels:
        return set()
    entrada = "".join(f"HEAD:{rel}\n:{rel}\n" for rel in rels).encode("utf-8")
    r = subprocess.run(["git", "cat-file", "--batch"], cwd=RAIZ, input=entrada, capture_output=True, check=False)
    if r.returncode != 0:
        return set()
    dados, pos, blobs = r.stdout, 0, []
    for _ in range(2 * len(rels)):
        fim = dados.index(b"\n", pos)
        cabecalho = dados[pos:fim].decode("utf-8", errors="replace")
        pos = fim + 1
        if cabecalho.endswith(" missing"):
            blobs.append(None)
            continue
        tamanho = int(cabecalho.rsplit(" ", 1)[1])
        blobs.append(dados[pos : pos + tamanho])
        pos += tamanho + 1
    crescidos: set[str] = set()
    for i, rel in enumerate(rels):
        antes, depois = blobs[2 * i], blobs[2 * i + 1]
        if antes is not None and depois is not None and len(depois) > len(antes) and depois.startswith(antes):
            crescidos.add(rel)
    return crescidos


def _corpus_do_indice() -> list[tuple[str, str]]:
    """(caminho, texto) de docs/*.md e reports/*.md, lidos do indice num unico processo."""
    rels = [rel for rel in _git("ls-files", "docs/*.md", "reports/*.md").splitlines() if rel.strip()]
    return [(rel, texto) for rel, texto in textos_do_indice(rels).items() if texto]


def arquivos_em_stage() -> list[str]:
    saida = _git("diff", "--cached", "--name-only", DIFF_FILTER_ACM)
    return [linha for linha in saida.splitlines() if linha.strip()]


def caminhos_removidos_em_stage() -> list[str]:
    """Caminhos que o commit apaga ou renomeia -- o nome antigo deixa de existir."""
    removidos = []
    for linha in _git("diff", "--cached", "--name-status", "-M", "--diff-filter=DR").splitlines():
        partes = linha.split("\t")
        if len(partes) >= 2:
            removidos.append(partes[1])  # D: o caminho; R: o nome ANTIGO
    return removidos


def _buscar_candidatos_md_em_stage(ativos: list[str], stage_set: set[str], chunk_size: int = 100) -> set[str]:
    candidatos_set: set[str] = set()
    for i in range(0, len(ativos), chunk_size):
        fatia = ativos[i : i + chunk_size]
        padroes: list[str] = []
        for r in fatia:
            padroes.extend(["-e", r])
        for rel in _git("grep", "--cached", "-l", "-F", *padroes, "--", "*.md").splitlines():
            rel_s = rel.strip()
            if rel_s and rel_s not in stage_set:
                candidatos_set.add(rel_s)
    return candidatos_set


def _formatar_erros_citacoes_removidas(mortas_por_doc: dict[str, list[str]], ativos: list[str]) -> list[str]:
    erros: list[str] = []
    for rel in sorted(mortas_por_doc):
        mortas_set = set(mortas_por_doc[rel])
        for removido in ativos:
            if removido in mortas_set:
                erros.append(
                    f"{rel} cita `{removido}`, que este commit apaga ou move. Atualize a citacao, "
                    "ou -- se o registro e historico -- declare o caminho em referencias_nao_resolviveis."
                )
    return erros


def citacoes_ao_que_o_commit_remove(em_stage: list[str]) -> list[str]:
    """G6b: documento prescritivo FORA do stage que cita caminho que este commit apaga ou move.

    A G6 so olha documento em stage. Apagar ou mover o arquivo citado deixa o documento
    fora do stage, e a morte so aparecia na suite do pre-push, minutos depois do commit
    aprovado. Medido em 2026-09-18: duas vezes num dia, as duas por mim.

    Vetorizado em 2026-12-20: descarta itens ja formalizados na lapide canonica (0 spawns)
    e agrupa os demais em chunks de ate 100 padroes `-e` num unico `git grep` (~73s -> <1s
    em arquivamentos em massa).
    """
    removidos = caminhos_removidos_em_stage()
    if not removidos:
        return []
    lapide = _itens_na_lapide()
    ativos = [r for r in removidos if r.replace("\\", "/") not in lapide]
    if not ativos:
        return []
    candidatos_set = _buscar_candidatos_md_em_stage(ativos, set(em_stage))
    if not candidatos_set:
        return []
    prescritivos = prescritivos_no_corpus(sorted(candidatos_set))
    if not prescritivos:
        return []
    mortas_por_doc = referencias_mortas_em_lote(list(prescritivos), textos=prescritivos)
    return _formatar_erros_citacoes_removidas(mortas_por_doc, ativos)


def _blob(revisao_e_caminho: str) -> str | None:
    """Hash do blob de um caminho numa revisao (`HEAD:x`) ou no indice (`:x`)."""
    r = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", revisao_e_caminho],
        cwd=RAIZ,
        capture_output=True,
        text=True,
        check=False,
    )
    saida = r.stdout.strip()
    return saida if r.returncode == 0 and saida else None


def caminhos_herdados_de_merge() -> set[str]:
    """Num merge, os caminhos cujo conteudo em stage veio inteiro de um pai.

    `arquivos_em_stage()` usa `git diff --cached`, que compara o indice com HEAD
    -- o PRIMEIRO pai. Num merge isso varre tambem tudo que veio do outro lado,
    inclusive o que ja cumpriu sua obrigacao de ancora na branch de origem.

    Medido em 2026-09-01: o merge da fusao `.cerebro` -> `.claude` recobrou 15
    ancoras ja reconciliadas do lado remoto, em 12 caminhos cujo resultado era
    byte a byte identico a ele. Reconciliar de novo nao acrescenta verificacao
    -- so custa ao operador escrever parecer para mudanca que nao e dele, o que
    empurra na direcao do parecer generico, e parecer generico e pior que
    nenhum.

    A regra: um caminho e DO MERGE quando difere de TODOS os pais -- e isso que
    a resolucao de fato decidiu, e so isso e obrigacao de quem commita o merge.
    Batendo com qualquer pai, foi herdado.

    Fora de um merge devolve conjunto vazio, e nada muda.
    """
    git_dir = _git("rev-parse", "--git-dir").strip()
    if not git_dir:
        return set()
    merge_head = (RAIZ / git_dir / "MERGE_HEAD").resolve()
    if not merge_head.is_file():
        return set()

    pais = ["HEAD", *merge_head.read_text(encoding="utf-8").split()]
    herdados: set[str] = set()
    for rel in arquivos_em_stage():
        no_indice = _blob(f":{rel}")
        if not no_indice:
            continue
        if any(no_indice == _blob(f"{pai}:{rel}") for pai in pais):
            herdados.add(rel)
    return herdados


def linhas_adicionadas(arquivo: str) -> list[str]:
    saida = _git("diff", "--cached", "--unified=0", DIFF_FILTER_ACM, "--", arquivo)
    return [line[1:] for line in saida.splitlines() if line.startswith("+") and not line.startswith("+++")]


_RE_HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)")


def linhas_adicionadas_numeradas(arquivo: str) -> list[tuple[int, str]]:
    """(numero da linha no arquivo novo, texto). O numero vem do cabecalho de hunk.

    Sem ele nao da para saber se a linha esta dentro de um bloco de comentario:
    o diff entrega linhas soltas, e estado de bloco nao se deduz de linha solta.
    """
    saida = _git("diff", "--cached", "--unified=0", DIFF_FILTER_ACM, "--", arquivo)
    numeradas: list[tuple[int, str]] = []
    atual = 0
    for line in saida.splitlines():
        cabecalho = _RE_HUNK.match(line)
        if cabecalho:
            atual = int(cabecalho.group(1))
            continue
        if line.startswith("+") and not line.startswith("+++"):
            numeradas.append((atual, line[1:]))
            atual += 1
    return numeradas


def linhas_em_bloco_de_comentario(rel: str, texto: str | None = None) -> set[int]:
    """Numeros de linha que estao DENTRO de um bloco de comentario do arquivo.

    Achado de 2026-08-28, auditando um arquivo de outra sessao: o cabecalho
    `<# ... #>` de `Launch-ChromeSOTA.ps1` explica que a versao anterior usava
    `--remote-allow-origins=*`. E documentacao correta -- e o detector de
    ampliacao de origem a reprovaria, porque so pulava linha que COMECA com
    `#` ou `//`. Nona vez que um detector desta base confunde citar com
    afirmar, e de novo a resposta e estado de BLOCO, nao prefixo de linha.
    """
    if texto is None:
        texto = texto_como_vai_ao_commit(rel)
    if texto is None:
        return set()
    if rel.endswith((".ps1", ".psm1")):
        return _linhas_comentario_powershell(texto)
    if rel.endswith(".py"):
        return _linhas_comentario_python(texto)
    return set()


def _linhas_comentario_powershell(texto: str) -> set[int]:
    dentro: set[int] = set()
    em_bloco = False
    for n, linha in enumerate(texto.splitlines(), start=1):
        if em_bloco:
            dentro.add(n)
            if "#>" in linha:
                em_bloco = False
        elif "<#" in linha:
            em_bloco = True
            dentro.add(n)
            if "#>" in linha.split("<#", 1)[1]:
                em_bloco = False
    return dentro


def _linhas_comentario_python(texto: str) -> set[int]:
    dentro: set[int] = set()
    delim_py: str | None = None
    for n, linha in enumerate(texto.splitlines(), start=1):
        if delim_py:
            dentro.add(n)
            if delim_py in linha:
                delim_py = None
            continue
        for d in ('"""', "'''"):
            if d in linha:
                dentro.add(n)
                if linha.count(d) == 1:
                    delim_py = d
                break
    return dentro


_PREFIXO_REPORTS = "reports/"


def _e_registro(rel: str) -> bool:
    return rel.endswith(".md") and rel.startswith(("docs/", _PREFIXO_REPORTS))


def _e_prescritivo(rel: str) -> bool:
    """Documento que INSTRUI, e nao que descreve um estado passado.

    O recorte saiu da medicao, nao de gosto. Varrendo os 518 `.md` rastreados,
    1511 citacoes "nao resolviam" -- e o ruido dominava: `Next.js` casa com a
    extensao .js, nome solto de componente nao e caminho, e prompt de
    continuidade arquivado cita arquivo que existia NAQUELE dia. Restringindo
    ao corpus vivo e a citacoes com barra, sobraram 46; restringindo ao que
    PRESCREVE, sobraram 3 -- todas escritas nesta semana, por mim.

    Auditoria datada de marco citando arquivo que sumiu depois nao e podridao,
    e registro. Portao que a reprovasse seria desligado na primeira semana.

    Sob `reports/`, exige frontmatter: registro sem ancora esta em adocao
    pendente (o portao de ancora ja avisa), e cobrar dele a precisao de um
    registro ancorado seria cobrar divida preexistente. Os tres unicos casos
    que isso exclui hoje sao relatorios datados de v7/v8 descrevendo estados
    passados.
    """
    if not rel.endswith(".md"):
        return False
    if "/" not in rel:
        return True  # governanca na raiz do projeto: sempre prescritiva
    if not rel.startswith(_PREFIXO_REPORTS):
        return False
    return (texto_como_vai_ao_commit(rel) or "").startswith("---")


def prescritivos_no_corpus(rels: list[str], *, textos: dict[str, str | None] | None = None) -> dict[str, str]:
    """Filtra documentos prescritivos e carrega seus textos do indice em lote."""
    candidatos = [r for r in rels if r.endswith(".md") and ("/" not in r or r.startswith(_PREFIXO_REPORTS))]
    if not candidatos:
        return {}
    if textos is None:
        if texto_como_vai_ao_commit is _ORIGINAL_TEXTO_COMO_VAI_AO_COMMIT:
            textos = textos_do_indice(candidatos)
        else:
            textos = {r: texto_como_vai_ao_commit(r) for r in candidatos}
    return {
        r: txt for r in candidatos if (txt := textos.get(r)) is not None and ("/" not in r or txt.startswith("---"))
    }


def raizes_de_escopo() -> set[str]:
    """Primeiros segmentos de caminho que enderecam FORA deste repositorio.

    Vem do indice canonico da frente 1, nao de uma lista escrita a mao: um
    registro multiprojeto enderaca `Site/CLAUDE.md` ou `antigravity/.claude/...`
    a partir da raiz de cima, e desta arvore isso pode ser inverificavel sem ser
    inexistente. Verifica-se o que da para verificar; o resto se declara.
    """
    fora = {"extensions", "antigravity-cli", "antigravity-ide", "config"}
    try:
        indice = json.loads((RAIZ / "data" / "INDICE_CANONICO_GOVERNANCA.json").read_text(encoding="utf-8"))
        regra = indice.get("regra_de_nomeacao", {})
        fora |= {r for r in regra.get("raizes_de_escopo_reconhecidas", []) if r != "."}
        for grupo in regra.get("fora_do_alcance_da_regra", {}).values():
            if isinstance(grupo, list):
                fora |= {p.split("/", 1)[0] for p in grupo}
    except (OSError, json.JSONDecodeError):
        pass
    return fora


def _e_derivado(rel: str) -> bool:
    """Caminho coberto pelo .gitignore: artefato gerado, ausencia e normal."""
    r = subprocess.run(["git", "check-ignore", "-q", rel], cwd=RAIZ, capture_output=True, text=True, check=False)
    return r.returncode == 0


_ORIGINAL_E_DERIVADO = _e_derivado


def _derivados_em_lote(grafias: set[str]) -> set[str]:
    """Resolve `.gitignore` em lote via `git check-ignore -z --stdin`."""
    if not grafias:
        return set()
    if _e_derivado is not _ORIGINAL_E_DERIVADO:
        return {g for g in grafias if _e_derivado(g)}
    entrada = ("\0".join(sorted(grafias)) + "\0").encode("utf-8", errors="replace")
    r = subprocess.run(
        ["git", "check-ignore", "-z", "--stdin"],
        cwd=RAIZ,
        input=entrada,
        capture_output=True,
        check=False,
    )
    if r.returncode not in (0, 1):
        return {g for g in grafias if _e_derivado(g)}
    if r.returncode == 1 or not r.stdout:
        return set()
    return {p.replace("\\", "/") for p in r.stdout.decode("utf-8", errors="replace").split("\0") if p}


def _grafias_a_partir_da_raiz(limpo: str, documento: Path) -> list[str]:
    """O caminho citado, reescrito a partir da raiz do repositorio.

    A citacao dentro de um documento e RELATIVA ao diretorio dele -- um registro
    em `reports/` que aponta `cwv/relatorio.md` fala de `reports/cwv/`, que o
    .gitignore cobre. Testar so a grafia literal fazia o artefato gerado ser
    lido como referencia morta por causa do ponto de partida, nao por ausencia.
    """
    grafias = [limpo]
    with contextlib.suppress(ValueError):
        grafias.append((documento.parent / limpo).resolve().relative_to(RAIZ).as_posix())
    return grafias


def submodulos_declarados() -> list[str]:
    """Prefixos de submodulo, lidos do `.gitmodules` -- nao do disco.

    `git worktree add` NAO inicializa submodulo, e clone raso tambem nao. Numa
    arvore assim, `skills/gemini-supermemory/src/...` nao existe no disco e
    ainda assim e um endereco legitimo. Achado na primeira execucao da suite
    isolada: um teste que passava aqui reprovava em arvore limpa -- ou seja,
    reprovaria em CI e em qualquer outra maquina.
    """
    saida = _git("config", "-f", ".gitmodules", "--get-regexp", r"^submodule\..*\.path$")
    return [linha.split(" ", 1)[1].strip() for linha in saida.splitlines() if " " in linha]


def referencias_mortas(rel: str) -> list[str]:
    """Caminhos citados pelo documento que nao aterrissam em lugar nenhum.

    Tres isencoes, e as tres sao ESTRUTURAIS, nunca por caminho de arquivo:

    - caminho dentro de submodulo DECLARADO que nao esta materializado: o
      endereco existe mesmo quando o conteudo nao foi baixado. Quando o
      submodulo ESTA no disco, a verificacao volta a ser normal -- verifica-se
      o que da para verificar, e declara-se o que nao da.

    - linha com `$$`: e LaTeX. O primeiro rascunho acusou o GEMINI.md por causa
      de `\\text{(implementation\\_plan.md)}`, que nao e referencia a arquivo e
      sim o nome de uma etapa num diagrama de ciclo de vida.
    - caminho listado em `referencias_nao_resolviveis:` no frontmatter: o
      registro DECLARA que cita aquele caminho de proposito, sabendo que este
      repositorio nao o resolve. Duas causas legitimas ja apareceram -- caminho
      que SUMIU e esta sendo citado para dizer isso, e caminho que existe no
      disco mas NUNCA foi rastreado (arquivo de outra sessao). O nome do campo
      cobre as duas: o que importa nao e por que nao resolve, e que o autor
      sabe que nao resolve. E a
      oitava vez que um detector desta base reprova a prosa que o documenta, e a
      resposta continua sendo a mesma -- so que aqui nao da para distinguir pela
      forma: `X` citado para apontar e `X` citado para dizer "sumiu" sao a mesma
      sequencia de caracteres. Quando a forma nao separa, quem separa e a
      DECLARACAO do autor, visivel na revisao, item a item.
    """
    return referencias_mortas_em_lote([rel]).get(rel, [])


def _resolver_textos_lote(rels: list[str], textos: Mapping[str, str | None] | None) -> dict[str, str | None]:
    resolvidos: dict[str, str | None] = {} if textos is None else dict(textos)
    faltantes = [r for r in rels if r not in resolvidos]
    if not faltantes:
        return resolvidos
    if texto_como_vai_ao_commit is _ORIGINAL_TEXTO_COMO_VAI_AO_COMMIT:
        resolvidos.update(textos_do_indice(faltantes))
    else:
        resolvidos.update({r: texto_como_vai_ao_commit(r) for r in faltantes})
    return resolvidos


def _historicas_do_texto(texto: str) -> set[str]:
    fm, _ = ler_frontmatter_de_texto(texto)
    historicas = (fm or {}).get("referencias_nao_resolviveis") or []
    if isinstance(historicas, str):
        return {historicas}
    out: set[str] = set()
    for item in historicas:
        if isinstance(item, str):
            out.add(item)
        elif isinstance(item, dict):
            out.update(str(k) for k in item)
    return out


_LAPIDE_REL = "docs/governanca/LAPIDE_OBSOLESCENCIA.md"
_RE_LINHA_LAPIDE = re.compile(r"^\|\s*`[^`]+`\s*\|\s*`([^`]+)`\s*\|")


def _itens_na_lapide() -> set[str]:
    """Caminhos formalmente registrados como arquivados/purgados na lapide canonica."""
    texto = texto_como_vai_ao_commit(_LAPIDE_REL)
    if not texto:
        return set()
    itens: set[str] = set()
    for linha in texto.splitlines():
        m = _RE_LINHA_LAPIDE.match(linha.strip())
        if m:
            raw = m.group(1).strip().replace("\\", "/")
            itens.add(raw)
            itens.add(raw.removeprefix("./"))
    return itens


def _na_lapide(alvo: str, lapide: set[str]) -> bool:
    norm = alvo.replace("\\", "/").removeprefix("./").rstrip("/")
    if norm in lapide:
        return True
    partes = norm.split("/")
    return any("/".join(partes[:i]) in lapide for i in range(1, len(partes)))


def _citar_nao_resolvido(
    citado: str,
    historicas: set[str],
    prefixos_vazio: tuple[str, ...],
    escopos: set[str],
    caminho: Path,
    existe_cache: dict[tuple[str, Path], bool],
    lapide: set[str] | None = None,
) -> tuple[str, list[str]] | None:
    if "/" not in citado and "\\" not in citado:
        return None  # nome solto e nome, nao endereco
    if citado in historicas:
        return None
    limpo = citado.replace("\\_", "_").replace("\\", "/")
    if lapide and (
        _na_lapide(limpo, lapide) or any(_na_lapide(g, lapide) for g in _grafias_a_partir_da_raiz(limpo, caminho))
    ):
        return None
    if prefixos_vazio and limpo.startswith(prefixos_vazio):
        return None
    chave_existe = (limpo, caminho.parent)
    existe = existe_cache.get(chave_existe)
    if existe is None:
        existe = _referencia_existe(limpo, caminho)
        existe_cache[chave_existe] = existe
    if existe or limpo.split("/", 1)[0] in escopos:
        return None
    return citado, _grafias_a_partir_da_raiz(limpo, caminho)


def _coletar_pendentes_documento(
    texto: str,
    caminho: Path,
    prefixos_vazio: tuple[str, ...],
    escopos: set[str],
    existe_cache: dict[tuple[str, Path], bool],
    lapide: set[str] | None = None,
) -> list[tuple[str, list[str]]]:
    historicas = _historicas_do_texto(texto)
    itens: list[tuple[str, list[str]]] = []
    for linha in texto.splitlines():
        if "$$" in linha:
            continue
        for m in RE_CAMINHO_CITADO.finditer(linha):
            pendente = _citar_nao_resolvido(
                m.group(1), historicas, prefixos_vazio, escopos, caminho, existe_cache, lapide=lapide
            )
            if pendente is not None:
                itens.append(pendente)
    return itens


def referencias_mortas_em_lote(
    rels: list[str], *, textos: Mapping[str, str | None] | None = None
) -> dict[str, list[str]]:
    """Versao em lote de `referencias_mortas`: elimina N+1 spawns git e deduplica stat por caminho."""
    if not rels:
        return {}
    textos_resolvidos = _resolver_textos_lote(rels, textos)
    prefixos_vazio = _prefixos_submodulos_vazios()
    escopos = raizes_de_escopo()
    lapide = _itens_na_lapide()
    existe_cache: dict[tuple[str, Path], bool] = {}
    pendentes: dict[str, list[tuple[str, list[str]]]] = {}
    todas_grafias: set[str] = set()

    for rel in rels:
        texto = textos_resolvidos.get(rel)
        if texto is None:
            continue
        itens = _coletar_pendentes_documento(texto, RAIZ / rel, prefixos_vazio, escopos, existe_cache, lapide=lapide)
        if not itens:
            continue
        pendentes[rel] = itens
        for _, grafias in itens:
            todas_grafias.update(g.replace("\\", "/") for g in grafias)

    if not pendentes:
        return {}
    derivados = _derivados_em_lote(todas_grafias)
    resultado: dict[str, list[str]] = {}
    for rel, itens in pendentes.items():
        mortas = [citado for citado, grafias in itens if not any(g.replace("\\", "/") in derivados for g in grafias)]
        if mortas:
            resultado[rel] = mortas
    return resultado


RE_ID_PENDENCIA = re.compile(r"^[a-z0-9][a-z0-9-]{4,79}$")


def _pendencias_de(fm: dict) -> list[dict]:
    itens = fm.get("pendencias") or []
    return [i for i in itens if isinstance(i, dict)] if isinstance(itens, list) else []


def _resolvidas_de(fm: dict) -> list[str]:
    itens = fm.get("pendencias_resolvidas") or []
    if isinstance(itens, str):
        itens = [itens]
    return [str(i) for i in itens] if isinstance(itens, list) else []


def _reprazadas_de(fm: dict) -> list[dict]:
    itens = fm.get("pendencias_reprazadas") or []
    return [i for i in itens if isinstance(i, dict)] if isinstance(itens, list) else []


def _acumular_pendencias(
    fm: dict,
    rel: str,
    declaradas: dict[str, dict],
    resolvidas: set[str],
    reprazadas: dict[str, dict] | None = None,
) -> None:
    """Guarda a primeira declaracao de cada id, toda resolucao e o ultimo re-prazo vistos no corpus."""
    for item in _pendencias_de(fm):
        pid = str(item.get("id") or "")
        if pid and pid not in declaradas:
            declaradas[pid] = {**item, "origem": rel}
    resolvidas.update(_resolvidas_de(fm))
    if reprazadas is not None:
        for item in _reprazadas_de(fm):
            pid = str(item.get("id") or "")
            if pid:
                reprazadas[pid] = {**item, "origem": rel}


def _varrer_pendencias_do_corpus(
    registros_lidos: list[tuple[str, dict]] | None = None,
) -> tuple[dict[str, dict], set[str], dict[str, dict]]:
    declaradas: dict[str, dict] = {}
    resolvidas: set[str] = set()
    reprazadas: dict[str, dict] = {}
    if registros_lidos is not None:
        for rel, fm in registros_lidos:
            _acumular_pendencias(fm, rel, declaradas, resolvidas, reprazadas)
        return declaradas, resolvidas, reprazadas
    for rel, texto in _corpus_do_indice():
        if "pendencias" not in texto:
            continue
        fm, _ = ler_frontmatter_de_texto(texto)
        if not fm:
            continue
        _acumular_pendencias(fm, rel, declaradas, resolvidas, reprazadas)
    return declaradas, resolvidas, reprazadas


def _pendencias_abertas(
    declaradas: dict[str, dict],
    resolvidas: set[str],
    hoje: date,
    reprazadas: dict[str, dict] | None = None,
) -> list[dict]:
    """Descarta as resolvidas, aplica re-prazo, marca vencimento e ordena por urgencia."""
    abertas = []
    for pid, item in declaradas.items():
        if pid in resolvidas:
            continue
        rep = (reprazadas or {}).get(pid)
        if rep:
            item = {
                **item,
                "prazo": str(rep.get("prazo") or item.get("prazo") or ""),
                "dono": str(rep.get("dono") or item.get("dono") or ""),
                "reprazada": {
                    "prazo": rep.get("prazo"),
                    "motivo": rep.get("motivo"),
                    "origem": rep.get("origem"),
                },
            }
        abertas.append({**item, "vencida": _pendencia_vencida(item, hoje)})
    abertas.sort(key=lambda i: (not i["vencida"], str(i.get("prazo") or "9999-12-31"), i["id"]))
    return abertas


def coletar_pendencias(
    hoje: date | None = None,
    registros_lidos: list[tuple[str, dict]] | None = None,
) -> tuple[list[dict], list[str]]:
    """Tarefas declaradas e ainda nao encerradas, varrendo o corpus inteiro.

    MEDIDO EM 2026-09-12, e esta e a origem da funcao. Uma recomendacao escrita
    em 2026-08-28 dentro de `patches/skills/README.md` -- criar fork proprio por
    submodulo e apontar o gitlink para ele -- ficou CATORZE DIAS parada. Nao por
    discordancia: por invisibilidade. Prosa em README de diretorio nao e lida por
    portao nenhum, e quinze sessoes passaram sem que ela aparecesse em lista,
    relatorio ou verificacao alguma. Ela so andou quando o Tier 0 empurrou.

    A licao nao foi "escrever noutro lugar", foi escrever ONDE UM PORTAO JA OLHA.
    Dai a pendencia morar no frontmatter, que o portao ja le em todo commit.

    ENCERRAMENTO E POR APPEND, nunca por remocao. Quem resolve declara o id em
    `pendencias_resolvidas:` num registro NOVO; a pendencia continua no registro
    que a criou, porque registro publicado nao se reescreve -- a mesma regra do
    ledger. Assim a trilha guarda quando nasceu, quem devia e quando fechou.

    NAO BLOQUEIA. Pendencia que impede commit vira pendencia que alguem apaga; o
    valor esta em ela APARECER na tela que todo condutor ve. O que bloqueia e
    declaracao malformada, porque ai o portao nao consegue nem exibi-la.

    RE-PRAZO E POR APPEND, como o encerramento: um registro NOVO declara
    `pendencias_reprazadas:` (id, prazo, dono opcional, motivo). A declaracao
    original permanece intacta -- o que muda e o prazo/dono vigentes na exibicao.
    Sem esse caminho, divida vencida so tinha duas saidas: encerrar sem ter
    resolvido (falso verde) ou ficar vermelha para sempre (ruido).
    """
    hoje = hoje or date.today()
    declaradas, resolvidas, reprazadas = _varrer_pendencias_do_corpus(registros_lidos=registros_lidos)
    abertas = _pendencias_abertas(declaradas, resolvidas, hoje, reprazadas)
    return abertas, sorted(resolvidas - set(declaradas))


def reprazadas_orfas(registros_lidos: list[tuple[str, dict]] | None = None) -> list[str]:
    """Ids re-prazados que nunca foram declarados ou que ja estao encerrados."""
    declaradas, resolvidas, reprazadas = _varrer_pendencias_do_corpus(registros_lidos=registros_lidos)
    return sorted(pid for pid in reprazadas if pid not in declaradas or pid in resolvidas)


def _prefixos_submodulos_vazios() -> tuple[str, ...]:
    # Submodulo declarado e nao materializado: endereco valido, conteudo ausente.
    # As duas grafias entram -- `skills/x/` e `<repo>/skills/x/` -- porque um
    # registro multiprojeto cita a partir da raiz de cima.
    prefixos: list[str] = []
    for sub in submodulos_declarados():
        pasta = RAIZ / sub
        materializado = pasta.is_dir() and any(pasta.iterdir())
        if not materializado:
            prefixos.append(f"{sub}/")
            prefixos.append(f"{RAIZ.name}/{sub}/")
    return tuple(prefixos)


def _referencia_existe(limpo: str, caminho: Path) -> bool:
    variantes = [limpo]
    if limpo.endswith(".ts"):
        variantes.append(limpo + "x")
    elif limpo.endswith(".js"):
        variantes.append(limpo[:-3] + ".jsx")
    return any((raiz / var).exists() for var in variantes for raiz in (RAIZ, caminho.parent))


def _referencia_morta(
    citado: str, historicas: set[str], prefixos_de_submodulo_vazio: tuple[str, ...], escopos: set[str], caminho: Path
) -> bool:
    if "/" not in citado and "\\" not in citado:
        return False  # nome solto e nome, nao endereco
    if citado in historicas:
        return False
    limpo = citado.replace("\\_", "_").replace("\\", "/")
    if prefixos_de_submodulo_vazio and limpo.startswith(prefixos_de_submodulo_vazio):
        return False
    if _referencia_existe(limpo, caminho):
        return False
    # Nao resolveu. Antes de chamar de MORTA, separar o que este
    # repositorio simplesmente nao tem como verificar.
    primeiro = limpo.split("/", 1)[0]
    if primeiro in escopos:
        return False  # endereco de projeto irmao ou espelho
    # artefato gerado, ausente por desenho
    return not any(_e_derivado(v) for v in _grafias_a_partir_da_raiz(limpo, caminho))


def _pendencia_vencida(item: dict, hoje: date) -> bool:
    prazo = str(item.get("prazo") or "")
    vencida = False
    if prazo:
        try:
            vencida = date.fromisoformat(prazo) < hoje
        except ValueError:
            vencida = False
    return vencida


def _verificar_frontmatters(registros_em_stage: list[str], hoje: date, ambiente: dict, erros: list[str]) -> None:
    for rel in registros_em_stage:
        _verificar_frontmatter(rel, hoje, ambiente, erros)


def _revisoes_em_stage(
    registros_em_stage: list[str], erros: list[str]
) -> tuple[set[str], list[tuple[str, list[str], set[str], str, bool]]]:
    supersedidos_em_stage: set[str] = set()
    revisoes_candidatas: list[tuple[str, list[str], set[str], str, bool]] = []
    for rel in registros_em_stage:
        texto = texto_como_vai_ao_commit(rel)
        if texto:
            _revisoes_do_registro(rel, texto, supersedidos_em_stage, revisoes_candidatas, erros)

    return supersedidos_em_stage, revisoes_candidatas


def _ler_registros_ancorados() -> tuple[dict[str, tuple[str, dict]], list[tuple[str, dict]]]:
    registros_por_id: dict[str, tuple[str, dict]] = {}
    registros_lidos: list[tuple[str, dict]] = []
    for rel, texto in _corpus_do_indice():
        fm, _ = ler_frontmatter_de_texto(texto)
        if not fm:
            continue
        registros_lidos.append((rel, fm))
        doc_id = str(fm.get("id") or "")
        if doc_id:
            registros_por_id[doc_id] = (rel, fm)
    return registros_por_id, registros_lidos


def _aceitar_revisao_unica(
    origem: str,
    registro_id: str,
    caminhos_revisados: set[str],
    registros_por_id: dict[str, tuple[str, dict]],
    revisoes_aceitas: dict[str, set[str]],
    erros: list[str],
) -> None:
    alvo = registros_por_id.get(registro_id)
    if alvo is None:
        erros.append(f"{origem}: revisoes_de_ancora declara registro inexistente: {registro_id}.")
        return
    alvo_rel, alvo_fm = alvo
    caminhos_declarados = alvo_fm.get("caminhos") or []
    if isinstance(caminhos_declarados, str):
        caminhos_declarados = [caminhos_declarados]
    nao_declarados = sorted(caminhos_revisados - set(caminhos_declarados))
    if nao_declarados:
        erros.append(
            f"{origem}: revisoes_de_ancora para {registro_id} cita caminho nao declarado em "
            f"{alvo_rel}: {nao_declarados}."
        )
        return
    revisoes_aceitas.setdefault(registro_id, set()).update(caminhos_revisados)


def _aceitar_revisao_lote(
    origem: str,
    registro_ids: list[str],
    caminhos_revisados: set[str],
    registros_por_id: dict[str, tuple[str, dict]],
    revisoes_aceitas: dict[str, set[str]],
    erros: list[str],
) -> None:
    uniao_declarados: set[str] = set()
    validos: list[tuple[str, set[str]]] = []
    falhou = False
    for registro_id in registro_ids:
        alvo = registros_por_id.get(registro_id)
        if alvo is None:
            erros.append(f"{origem}: revisoes_de_ancora declara registro inexistente: {registro_id}.")
            falhou = True
            continue
        alvo_rel, alvo_fm = alvo
        caminhos_declarados = alvo_fm.get("caminhos") or []
        if isinstance(caminhos_declarados, str):
            caminhos_declarados = [caminhos_declarados]
        declarados_set = set(caminhos_declarados)
        intersecao = caminhos_revisados & declarados_set
        if not intersecao:
            erros.append(
                f"{origem}: revisoes_de_ancora em lote lista {registro_id} ({alvo_rel}), "
                "mas nenhum caminho revisado foi declarado por esse registro."
            )
            falhou = True
            continue
        uniao_declarados.update(declarados_set)
        validos.append((registro_id, intersecao))
    nao_cobertos = sorted(caminhos_revisados - uniao_declarados)
    if nao_cobertos:
        erros.append(
            f"{origem}: revisoes_de_ancora em lote cita caminho nao declarado por nenhum registro "
            f"listado: {nao_cobertos}."
        )
        falhou = True
    if falhou:
        return
    for registro_id, intersecao in validos:
        revisoes_aceitas.setdefault(registro_id, set()).update(intersecao)


def _aceitar_revisoes(
    revisoes_candidatas: list[tuple[str, list[str], set[str], str, bool]],
    registros_por_id: dict[str, tuple[str, dict]],
    erros: list[str],
) -> dict[str, set[str]]:
    revisoes_aceitas: dict[str, set[str]] = {}
    for origem, registro_ids, caminhos_revisados, _parecer, em_lote in revisoes_candidatas:
        if em_lote:
            _aceitar_revisao_lote(origem, registro_ids, caminhos_revisados, registros_por_id, revisoes_aceitas, erros)
        else:
            _aceitar_revisao_unica(
                origem, registro_ids[0], caminhos_revisados, registros_por_id, revisoes_aceitas, erros
            )
    return revisoes_aceitas


def _registros_aposentados(registros_lidos: list[tuple[str, dict]]) -> set[str]:
    aposentados: set[str] = set()
    for _rel, fm_ap in registros_lidos:
        sup = fm_ap.get("supersede")
        for item in sup if isinstance(sup, list) else [sup]:
            if item and str(item).lower() not in {"null", "none"}:
                aposentados.add(str(item).strip())
    return aposentados


def _ancoras_atingidas(
    registros_lidos: list[tuple[str, dict]], supersedidos_em_stage: set[str], tocados: set[str]
) -> Iterator[tuple[str, dict, str, list[str]]]:
    for rel, fm in registros_lidos:
        if fm.get("supersede") and str(fm.get("supersede")).lower() not in {"null", "none"}:
            continue
        doc_id = str(fm.get("id") or "")
        if doc_id in supersedidos_em_stage or rel in supersedidos_em_stage:
            continue
        declarados = fm.get("caminhos") or []
        if isinstance(declarados, str):
            declarados = [declarados]
        atingidos = sorted(set(declarados) & tocados)
        if atingidos and rel not in tocados:
            yield rel, fm, doc_id, atingidos


def _verificar_referencias(em_stage: list[str], erros: list[str]) -> None:
    prescritivos = prescritivos_no_corpus(em_stage)
    if not prescritivos:
        return
    mortas_por_doc = referencias_mortas_em_lote(list(prescritivos), textos=prescritivos)
    for rel in em_stage:
        for morta in mortas_por_doc.get(rel, ()):
            erros.append(
                f"{rel} cita `{morta}`, que nao existe em nenhuma raiz plausivel. "
                "Corrija o caminho ou remova a referencia -- documento que instrui "
                "nao pode apontar para o vazio."
            )


def _verificar_ampliacoes(em_stage: list[str], erros: list[str]) -> None:
    for rel in em_stage:
        if not EXTENSOES_DE_CODIGO.search(rel):
            continue
        em_comentario = linhas_em_bloco_de_comentario(rel)
        _verificar_ampliacao_arquivo(rel, em_comentario, erros)


def _verificar_pendencias(registros_em_stage: list[str], erros: list[str]) -> None:
    for rel in registros_em_stage:
        texto = texto_como_vai_ao_commit(rel)
        if not texto or not texto.startswith("---"):
            continue
        fm, _ = ler_frontmatter_de_texto(texto)
        if not fm:
            continue
        bruto = fm.get("pendencias")
        if bruto is not None and not isinstance(bruto, list):
            erros.append(f"{rel}: `pendencias` tem de ser uma lista de itens, nao {type(bruto).__name__}.")
            continue
        _verificar_itens_pendencias(rel, bruto, erros)
        cru_resolvidas = fm.get("pendencias_resolvidas")
        if cru_resolvidas is not None and not isinstance(cru_resolvidas, (list, str)):
            erros.append(f"{rel}: `pendencias_resolvidas` tem de ser uma lista de ids.")
        bruto_rep = fm.get("pendencias_reprazadas")
        if bruto_rep is not None:
            if not isinstance(bruto_rep, list):
                erros.append(f"{rel}: `pendencias_reprazadas` tem de ser uma lista de itens.")
            else:
                _verificar_itens_reprazadas(rel, bruto_rep, erros)


def _verificar_itens_reprazadas(rel: str, bruto: list, erros: list[str]) -> None:
    """Re-prazo e declaracao: id declarado, prazo ISO e motivo escrito."""
    for indice, item in enumerate(bruto):
        onde = f"{rel}: pendencias_reprazadas[{indice}]"
        if not isinstance(item, dict):
            erros.append(f"{onde} deve ser um mapa com id, prazo e motivo.")
            continue
        pid = str(item.get("id") or "").strip()
        if not RE_ID_PENDENCIA.match(pid):
            erros.append(f"{onde}.id invalido: {pid!r}.")
        prazo = str(item.get("prazo") or "").strip()
        try:
            date.fromisoformat(prazo)
        except ValueError:
            erros.append(f"{onde}.prazo tem de ser uma data ISO YYYY-MM-DD, e veio {prazo!r}.")
        if not str(item.get("motivo") or "").strip():
            erros.append(f"{onde}.motivo e obrigatorio: re-prazo sem motivo e sumico de divida.")
        dono = item.get("dono")
        if dono is not None and not str(dono).strip():
            erros.append(f"{onde}.dono, quando presente, nao pode ser vazio.")


def _verificar_itens_frontmatter(fm: dict, rel: str, erros: list[str]) -> None:
    for campo in ("verificado", "nao_verificado"):
        itens = fm.get(campo) or []
        if isinstance(itens, list) and any(not isinstance(x, str) for x in itens):
            erros.append(
                f"'{campo}' tem item que nao e texto em {rel}. Item de lista com ': ' vira mapa: troque por ' -- '."
            )


def _verificar_frontmatter(rel: str, hoje: date, ambiente: dict, erros: list[str]) -> None:
    texto = texto_como_vai_ao_commit(rel)
    if texto is None:
        return
    if not texto.startswith("---"):
        return  # ausencia de frontmatter e AVISO do outro portao; nao duplicar

    # --- G1. o bloco tem de ser YAML de verdade ---------------------------
    bruto = texto.split("\n---", 2)[0][3:]
    try:
        fm = yaml.load(bruto, Loader=YAML_LOADER)  # noqa: S506 -- Record-Id: registro-2026-12-20-otimizacao-record-gate-e-reconciliacao-lote (CSafeLoader/SafeLoader estrito)
    except (yaml.YAMLError, ValueError) as e:
        # ValueError: data invalida no frontmatter (ex.: 2099-13-40) estoura dentro do
        # construtor de timestamp do PyYAML -- tem de virar erro de frontmatter, nao crash.
        marca = getattr(e, "problem_mark", None)
        onde = f" (linha {marca.line + 1} do frontmatter)" if marca else ""
        erros.append(f"Frontmatter nao e YAML valido{onde}: {rel} -- {getattr(e, 'problem', e)}")
        return
    if not isinstance(fm, dict):
        erros.append(f"Frontmatter nao produz um mapa: {rel}")
        return

    _verificar_itens_frontmatter(fm, rel, erros)

    # --- G1c. chave duplicada no frontmatter ------------------------------
    # `yaml.safe_load` aceita chave repetida em SILENCIO: a ultima vence e a
    # primeira some sem erro. E a mesma colisao que ja fez uma auditoria
    # desta casa descartar o manual canonico de 40 KB e exibir os dados do
    # arquivo de 12 KB como se fossem dele. Achado real: duas sessoes
    # editando este repositorio acrescentaram `referencias_nao_resolviveis` ao
    # mesmo frontmatter, e nada acusou.
    chaves = [line.split(":", 1)[0] for line in bruto.splitlines() if re.match(r"^[A-Za-z_]\w*:", line)]
    repetidas = sorted({c for c in chaves if chaves.count(c) > 1})
    if repetidas:
        erros.append(
            f"Chave duplicada no frontmatter de {rel}: {repetidas}. "
            "O parser aceita em silencio e a ultima vence -- a primeira some sem erro."
        )

    # --- G3. TTL externo vencido -----------------------------------------
    motivo = ttl_vencido(fm, hoje)
    if motivo:
        erros.append(f"{rel}: {motivo}. Reconsulte a fonte ou rebaixe a classe explicitamente.")

    # --- G4. config_medida divergente do ambiente ------------------------
    divergencias, _ = conferir_config_medida(fm.get("config_medida"), ambiente)
    for d in divergencias:
        erros.append(f"{rel}: config_medida divergente -- {d}. Remeca ou marque o registro.")


def _validar_lista_nao_vazia_str(valor: object) -> list[str] | None:
    if not isinstance(valor, list) or not valor:
        return None
    if any(not isinstance(item, str) or not item.strip() for item in valor):
        return None
    return [item.strip() for item in valor]


def _extrair_ids_alvo_revisao(
    rel: str,
    indice: int,
    registro: object,
    registros: object,
    erros: list[str],
) -> tuple[list[str], bool] | None:
    if registro is not None and registros is not None:
        erros.append(f"{rel}: revisoes_de_ancora[{indice}] deve declarar 'registro' OU 'registros', nao ambos.")
        return None
    if registros is not None:
        ids_lote = _validar_lista_nao_vazia_str(registros)
        if ids_lote is None:
            erros.append(f"{rel}: revisoes_de_ancora[{indice}].registros deve ser uma lista nao vazia de ids.")
            return None
        return ids_lote, True
    if not isinstance(registro, str) or not registro.strip():
        erros.append(f"{rel}: revisoes_de_ancora[{indice}].registro deve ser um id nao vazio.")
        return None
    return [registro.strip()], False


def _coletar_revisao(
    rel: str,
    indice: int,
    revisao: object,
    revisoes_candidatas: list[tuple[str, list[str], set[str], str, bool]],
    erros: list[str],
) -> None:
    if not isinstance(revisao, dict):
        erros.append(f"{rel}: revisoes_de_ancora[{indice}] deve ser um mapa.")
        return
    alvo = _extrair_ids_alvo_revisao(rel, indice, revisao.get("registro"), revisao.get("registros"), erros)
    if alvo is None:
        return
    ids_alvo, em_lote = alvo
    caminhos = revisao.get("caminhos")
    if _validar_lista_nao_vazia_str(caminhos) is None or not isinstance(caminhos, list):
        erros.append(f"{rel}: revisoes_de_ancora[{indice}].caminhos deve ser uma lista nao vazia de caminhos.")
        return
    parecer = revisao.get("parecer")
    if not isinstance(parecer, str) or not parecer.strip():
        erros.append(f"{rel}: revisoes_de_ancora[{indice}].parecer deve explicar a revisao.")
        return
    revisoes_candidatas.append((rel, ids_alvo, set(caminhos), parecer.strip(), em_lote))


def _coletar_revisoes(
    rel: str,
    revisoes: list,
    revisoes_candidatas: list[tuple[str, list[str], set[str], str, bool]],
    erros: list[str],
) -> None:
    for indice, revisao in enumerate(revisoes, start=1):
        _coletar_revisao(rel, indice, revisao, revisoes_candidatas, erros)


def _revisoes_do_registro(
    rel: str,
    texto: str,
    supersedidos_em_stage: set[str],
    revisoes_candidatas: list[tuple[str, list[str], set[str], str, bool]],
    erros: list[str],
) -> None:
    fm_stg, _ = ler_frontmatter_de_texto(texto)
    if fm_stg and fm_stg.get("supersede"):
        sup = fm_stg.get("supersede")
        if isinstance(sup, list):
            supersedidos_em_stage.update(str(s) for s in sup)
        elif isinstance(sup, str) and sup.lower() not in {"null", "none"}:
            supersedidos_em_stage.add(sup)
    if not fm_stg or not fm_stg.get("revisoes_de_ancora"):
        return
    revisoes = fm_stg["revisoes_de_ancora"]
    if not isinstance(revisoes, list):
        erros.append(f"{rel}: revisoes_de_ancora deve ser uma lista de mapas.")
        return
    _coletar_revisoes(rel, revisoes, revisoes_candidatas, erros)


def _revisoes_no_ledger_em_stage(
    em_stage: list[str],
    revisoes_candidatas: list[tuple[str, list[str], set[str], str, bool]],
    erros: list[str],
) -> None:
    """Le entradas JSONL recem-adicionadas em `reports/revisoes_ancora_ledger.jsonl`."""
    if REVISOES_LEDGER_REL not in em_stage:
        return
    adicionadas = linhas_adicionadas_numeradas(REVISOES_LEDGER_REL)
    if not adicionadas:
        texto = texto_como_vai_ao_commit(REVISOES_LEDGER_REL) or ""
        adicionadas = list(enumerate(texto.splitlines(), start=1))
    entries: list[dict] = []
    for num, raw in adicionadas:
        line = raw.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            erros.append(f"{REVISOES_LEDGER_REL}:{num}: linha JSONL invalida no ledger de revisoes: {exc.msg}")
            continue
        if not isinstance(obj, dict):
            erros.append(f"{REVISOES_LEDGER_REL}:{num}: entrada do ledger deve ser um objeto JSON.")
            continue
        entries.append(obj)
    if entries:
        _coletar_revisoes(REVISOES_LEDGER_REL, entries, revisoes_candidatas, erros)


def _ancoras_pendentes(
    rel: str,
    doc_id: str,
    atingidos: list[str],
    revisoes_aceitas: dict[str, set[str]],
    so_cresceram: set[str],
    avisos: list[str],
    transversais: set[str] | None = None,
    crescidos_acumulados: dict[tuple[str, ...], list[str]] | None = None,
    transversais_acumulados: dict[tuple[str, ...], list[str]] | None = None,
) -> list[str]:
    pendentes = sorted(set(atingidos) - revisoes_aceitas.get(doc_id, set()))
    if not pendentes:
        return pendentes
    crescidos = [p for p in pendentes if p in so_cresceram]
    if crescidos:
        if crescidos_acumulados is not None:
            crescidos_acumulados.setdefault(tuple(crescidos), []).append(rel)
        else:
            avisos.append(
                f"{rel} ancora {crescidos}: so ganharam linhas no fim. Nao bloqueia: o atestado segue intacto."
            )
        pendentes = [p for p in pendentes if p not in so_cresceram]
    if transversais:
        manif = [p for p in pendentes if p in transversais]
        if manif:
            if transversais_acumulados is not None:
                transversais_acumulados.setdefault(tuple(manif), []).append(rel)
            else:
                avisos.append(f"{rel} ancora manifesto transversal {manif}: aviso sem bloqueio em cascata.")
            pendentes = [p for p in pendentes if p not in transversais]
    return pendentes


def _emitir_avisos_crescidos(crescidos_acumulados: dict[tuple[str, ...], list[str]], avisos: list[str]) -> None:
    for caminhos_chave, rels in sorted(crescidos_acumulados.items()):
        lista = list(caminhos_chave)
        if len(rels) == 1:
            avisos.append(
                f"{rels[0]} ancora {lista}: so ganharam linhas no fim. Nao bloqueia: o atestado segue intacto."
            )
        else:
            avisos.append(
                f"{len(rels)} registros ancoram {lista}: so ganharam linhas no fim. Nao bloqueia: o atestado segue intacto."
            )


def _emitir_avisos_transversais(transversais_acumulados: dict[tuple[str, ...], list[str]], avisos: list[str]) -> None:
    for caminhos_chave, rels in sorted(transversais_acumulados.items()):
        lista = list(caminhos_chave)
        if len(rels) == 1:
            avisos.append(f"{rels[0]} ancora manifesto transversal {lista}: aviso sem bloqueio em cascata.")
        else:
            avisos.append(
                f"{len(rels)} registros ancoram manifesto transversal {lista}: aviso sem bloqueio em cascata."
            )


def _verificar_estado_ancora(
    rel: str,
    fm: dict,
    pendentes: list[str],
    aposentado: bool,
    hoje: date,
    ambiente: dict,
    avisos: list[str],
    ancestrais: _AncestraisHead | None = None,
) -> str | None:
    motivos, ancestral, _ = avaliar_registro(fm, RAIZ, hoje, ambiente, caminho=rel, ancestrais=ancestrais)
    estado = estado_de(motivos, ancestral, aposentado)
    if estado == OBSOLETO:
        # Aposentado e decisao ja tomada: o registro saiu de vigor por `supersede`
        # ou por estar fora da historia. Avisar a cada commit que toca seus
        # caminhos era ruido permanente -- medido em 2026-11-13, quando os avisos
        # de nao vigentes chegaram a 41 por commit sem nenhum acrescimo de
        # informacao. O indice continua listando o estado; o portao cala.
        return None
    if estado != VIGENTE:
        motivo = motivos[0] if motivos else "superseded por registro mais novo"
        avisos.append(f"{rel} ({estado}, {motivo}) ancora {pendentes}. Nao bloqueia: registro nao vigente.")
        return None
    return (
        f"{rel} declara ancora em {pendentes} e esses caminhos mudaram neste commit, "
        "mas o registro nao foi revisado. Atualize-o, declare `supersede` ou registre "
        "revisoes_de_ancora valida no mesmo commit."
    )


def _verificar_ampliacao_arquivo(rel: str, em_comentario: set[int], erros: list[str]) -> None:
    for numero, linha in linhas_adicionadas_numeradas(rel):
        if re.match(r"^\s*(#|//)", linha):
            continue  # linha que e so comentario nao amplia nada
        if numero in em_comentario:
            continue  # e prosa dentro de <# #> ou docstring, nao diretiva
        for nome, padrao in PADROES_DE_AMPLIACAO.items():
            if padrao.search(linha):
                erros.append(
                    f"Ampliacao de origem detectada em {rel} ({nome}): {linha.strip()[:90]}. "
                    "A governanca proibe ampliar ACL/CORS/firewall -- nao ha excecao por registro."
                )


def _verificar_item_pendencia(rel: str, indice: int, item: object, erros: list[str]) -> None:
    onde = f"{rel}: pendencias[{indice}]"
    if not isinstance(item, dict):
        erros.append(f"{onde} tem de ser um mapa com id, o_que e dono.")
        return
    pid = str(item.get("id") or "").strip()
    if not RE_ID_PENDENCIA.match(pid):
        erros.append(f"{onde}.id invalido: '{pid}'. Use minusculas, digitos e hifen, de 5 a 80 caracteres.")
    for campo in ("o_que", "dono"):
        if not str(item.get(campo) or "").strip():
            erros.append(f"{onde}.{campo} e obrigatorio: pendencia sem {campo} e observacao, nao tarefa.")
    prazo = str(item.get("prazo") or "").strip()
    if prazo:
        try:
            date.fromisoformat(prazo)
        except ValueError:
            erros.append(f"{onde}.prazo tem de ser uma data ISO YYYY-MM-DD, e veio '{prazo}'.")


def _verificar_itens_pendencias(rel: str, bruto: list | None, erros: list[str]) -> None:
    for indice, item in enumerate(bruto or []):
        _verificar_item_pendencia(rel, indice, item, erros)


def _verificar_detalhado(hoje: date | None = None) -> tuple[list[str], list[str], list[tuple[str, dict]]]:
    """Devolve (erros, avisos, registros_lidos) reaproveitando um unico parse do corpus."""
    hoje = hoje or date.today()
    erros: list[str] = []
    avisos: list[str] = []
    em_stage = arquivos_em_stage()
    ambiente = resolvedores_de_ambiente(RAIZ)

    registros_em_stage = [r for r in em_stage if _e_registro(r)]

    _verificar_frontmatters(registros_em_stage, hoje, ambiente, erros)

    tocados = set(em_stage) - caminhos_herdados_de_merge()
    supersedidos_em_stage, revisoes_candidatas = _revisoes_em_stage(registros_em_stage, erros)
    _revisoes_no_ledger_em_stage(em_stage, revisoes_candidatas, erros)

    registros_por_id, registros_lidos = _ler_registros_ancorados()
    revisoes_aceitas = _aceitar_revisoes(revisoes_candidatas, registros_por_id, erros)
    aposentados = _registros_aposentados(registros_lidos)

    ancorados: set[str] = set()
    for _rel, fm_anc in registros_lidos:
        dec = fm_anc.get("caminhos") or []
        ancorados.update(str(c) for c in ([dec] if isinstance(dec, str) else dec))
    comuns = sorted(ancorados & tocados)
    so_cresceram = jsonl_que_so_cresceram(comuns)
    transversais = manifestos_transversais_tocados(comuns)

    ancestrais: _AncestraisHead | None = None
    ancestrais_carregado = False
    crescidos_acumulados: dict[tuple[str, ...], list[str]] = {}
    transversais_acumulados: dict[tuple[str, ...], list[str]] = {}
    for rel, fm, doc_id, atingidos in _ancoras_atingidas(registros_lidos, supersedidos_em_stage, tocados):
        pendentes = _ancoras_pendentes(
            rel,
            doc_id,
            atingidos,
            revisoes_aceitas,
            so_cresceram,
            avisos,
            transversais=transversais,
            crescidos_acumulados=crescidos_acumulados,
            transversais_acumulados=transversais_acumulados,
        )
        if not pendentes:
            continue
        if not ancestrais_carregado:
            ancestrais = _carregar_ancestrais_head(RAIZ)
            ancestrais_carregado = True
        erro = _verificar_estado_ancora(
            rel, fm, pendentes, doc_id in aposentados, hoje, ambiente, avisos, ancestrais=ancestrais
        )
        if erro:
            erros.append(erro)
    _emitir_avisos_crescidos(crescidos_acumulados, avisos)
    _emitir_avisos_transversais(transversais_acumulados, avisos)

    _verificar_referencias(em_stage, erros)
    erros.extend(citacoes_ao_que_o_commit_remove(em_stage))
    _verificar_ampliacoes(em_stage, erros)
    _verificar_pendencias(registros_em_stage, erros)

    _, orfas = coletar_pendencias(hoje, registros_lidos=registros_lidos)
    if orfas:
        erros.append(
            "pendencias_resolvidas aponta id que nunca foi declarado: "
            + ", ".join(orfas)
            + ". Encerrar o que nao existe esconde o que existe."
        )
    declaradas, resolvidas, reprazadas = _varrer_pendencias_do_corpus(registros_lidos=registros_lidos)
    for pid in sorted(reprazadas):
        if pid in resolvidas:
            erros.append(
                f"pendencias_reprazadas aponta id ja encerrado: {pid}. Re-prazo nao reabre o que foi resolvido."
            )
        elif pid not in declaradas:
            erros.append(f"pendencias_reprazadas aponta id que nunca foi declarado: {pid}.")

    return erros, avisos, registros_lidos


def verificar(hoje: date | None = None) -> tuple[list[str], list[str]]:
    """Devolve (erros, avisos)."""
    erros, avisos, _ = _verificar_detalhado(hoje)
    return erros, avisos


def _coletar_grupos_reconciliacao(
    registros_lidos: list[tuple[str, dict]],
    supersedidos_em_stage: set[str],
    tocados: set[str],
    revisoes_aceitas: dict[str, set[str]],
    ignorados: set[str],
    aposentados: set[str],
    hoje: date,
    ambiente: dict,
    ancestrais: _AncestraisHead | None,
) -> tuple[dict[tuple[str, ...], list[str]], list[tuple[str, str]]]:
    grupos_vigentes: dict[tuple[str, ...], list[str]] = {}
    suspeitos: list[tuple[str, str]] = []
    for rel, fm, doc_id, atingidos in _ancoras_atingidas(registros_lidos, supersedidos_em_stage, tocados):
        pendentes = sorted(set(atingidos) - revisoes_aceitas.get(doc_id, set()) - ignorados)
        if not pendentes:
            continue
        motivos, ancestral, _ = avaliar_registro(fm, RAIZ, hoje, ambiente, caminho=rel, ancestrais=ancestrais)
        estado = estado_de(motivos, ancestral, doc_id in aposentados)
        if estado == VIGENTE:
            grupos_vigentes.setdefault(tuple(pendentes), []).append(doc_id or rel)
        elif estado != OBSOLETO:
            suspeitos.append((doc_id or rel, motivos[0] if motivos else "nao vigente"))
    return grupos_vigentes, suspeitos


def _renderizar_yaml_reconciliacao(
    grupos_vigentes: dict[tuple[str, ...], list[str]],
    suspeitos: list[tuple[str, str]],
) -> str:
    linhas: list[str] = []
    if grupos_vigentes:
        linhas.append("revisoes_de_ancora:")
        for caminhos_chave, ids in sorted(grupos_vigentes.items()):
            ids_ord = sorted(ids)
            if len(ids_ord) == 1:
                linhas.append(f"- registro: {ids_ord[0]}")
            else:
                linhas.append("- registros:")
                linhas.extend(f"  - {rid}" for rid in ids_ord)
            linhas.append("  caminhos:")
            linhas.extend(f"  - {cam}" for cam in caminhos_chave)
            linhas.append('  parecer: "<descreva por que a mudanca preserva ou ajusta as ancoras>"')
    if suspeitos:
        if linhas:
            linhas.append("")
        linhas.append("supersede:")
        linhas.extend(f"- {rid}  # {motivo}" for rid, motivo in sorted(suspeitos))
    if not linhas:
        return "# Nenhuma ancora VIGENTE ou SUSPEITO pendente para os arquivos em stage.\n"
    return "\n".join(linhas) + "\n"


def gerar_plano_reconciliacao(hoje: date | None = None) -> str:
    """Gera YAML compacto pronto para colar com revisoes em lote e supersedes sugeridos."""
    hoje = hoje or date.today()
    em_stage = arquivos_em_stage()
    if not em_stage:
        return "# Nada em stage.\n"
    ambiente = resolvedores_de_ambiente(RAIZ)
    registros_em_stage = [r for r in em_stage if _e_registro(r)]
    tocados = set(em_stage) - caminhos_herdados_de_merge()
    erros_tmp: list[str] = []
    supersedidos_em_stage, revisoes_candidatas = _revisoes_em_stage(registros_em_stage, erros_tmp)
    _revisoes_no_ledger_em_stage(em_stage, revisoes_candidatas, erros_tmp)
    registros_por_id, registros_lidos = _ler_registros_ancorados()
    revisoes_aceitas = _aceitar_revisoes(revisoes_candidatas, registros_por_id, erros_tmp)
    aposentados = _registros_aposentados(registros_lidos)

    ancorados: set[str] = set()
    for _rel, fm_anc in registros_lidos:
        dec = fm_anc.get("caminhos") or []
        ancorados.update(str(c) for c in ([dec] if isinstance(dec, str) else dec))
    comuns = sorted(ancorados & tocados)
    ignorados = jsonl_que_so_cresceram(comuns) | manifestos_transversais_tocados(comuns)
    ancestrais = _carregar_ancestrais_head(RAIZ)

    grupos_vigentes, suspeitos = _coletar_grupos_reconciliacao(
        registros_lidos,
        supersedidos_em_stage,
        tocados,
        revisoes_aceitas,
        ignorados,
        aposentados,
        hoje,
        ambiente,
        ancestrais,
    )
    return _renderizar_yaml_reconciliacao(grupos_vigentes, suspeitos)


# O aviso tem a forma `{rel} ({estado}, {motivo}) ancora {pendentes}. ...` e o
# motivo PODE conter parenteses -- `commit declarado (pending) nao existe...` ja
# produziu o agrupamento truncado `[1] OBSOLETO, commit declarado (pending`.
# O motivo vai ate o ULTIMO `)` antes de ` ancora `, que e costura unica da linha.
_RE_AVISO_NAO_VIGENTE = re.compile(r"^(?P<rel>\S+) \((?P<estado>[^,)]+), (?P<motivo>.+)\) ancora ")


def _resumir_nao_vigentes(nao_vigentes: list[str]) -> None:
    print(
        f"\n   AVISOS ({len(nao_vigentes)}) em registros historicos nao vigentes "
        "(ancoras passadas atingidas; nao bloqueiam o commit):"
    )
    grupos: dict[tuple[str, str], list[str]] = {}
    outros: list[str] = []
    for a in nao_vigentes:
        m = _RE_AVISO_NAO_VIGENTE.match(a)
        if m is None:
            outros.append(a)
            continue
        chave = (m["estado"], m["motivo"])
        grupos.setdefault(chave, []).append(m["rel"])
    for (estado, motivo), registros in sorted(grupos.items(), key=lambda x: -len(x[1])):
        print(f"      - [{len(registros)}] {estado} -- {motivo}")
        for rel in sorted(registros):
            print(f"          {rel}")
    for a in outros:
        print(f"      - {a}")
    if grupos:
        print(
            "      Plano YAML em lote: `python scripts/ops/record_gate.py --plano-reconciliacao`. "
            "Aviso nao respondido reincide em todo commit; reconcilie por `supersede` ou auditoria."
        )


def _imprimir_avisos(avisos: list[str]) -> None:
    if not avisos:
        return
    nao_vigentes = [a for a in avisos if "Nao bloqueia: registro nao vigente" in a]
    for a in avisos:
        if a not in nao_vigentes:
            print(f"   AVISO: {a}")

    if not nao_vigentes:
        return
    if len(nao_vigentes) >= 2:
        _resumir_nao_vigentes(nao_vigentes)
        return
    for a in nao_vigentes:
        print(f"   AVISO: {a}")


def _imprimir_erros(erros: list[str]) -> None:
    print(f"\nERROS ({len(erros)}) - commit BLOQUEADO:")
    for e in erros:
        print(f"   {e}")
    print("\nNao contorne. A governanca proibe bypass: investigue o achado.\n")


def registrar_revisoes_no_ledger(parecer: str, hoje: date | None = None) -> int:
    """Anexa ao ledger dedicado 1 linha JSONL por grupo de ancoras VIGENTE pendente no stage."""
    parecer_limpo = parecer.strip()
    if not parecer_limpo:
        raise ValueError("parecer nao pode ser vazio")
    hoje = hoje or date.today()
    em_stage = arquivos_em_stage()
    if not em_stage:
        return 0
    ambiente = resolvedores_de_ambiente(RAIZ)
    registros_em_stage = [r for r in em_stage if _e_registro(r)]
    tocados = set(em_stage) - caminhos_herdados_de_merge()
    erros_tmp: list[str] = []
    supersedidos_em_stage, revisoes_candidatas = _revisoes_em_stage(registros_em_stage, erros_tmp)
    _revisoes_no_ledger_em_stage(em_stage, revisoes_candidatas, erros_tmp)
    registros_por_id, registros_lidos = _ler_registros_ancorados()
    revisoes_aceitas = _aceitar_revisoes(revisoes_candidatas, registros_por_id, erros_tmp)
    aposentados = _registros_aposentados(registros_lidos)
    ancorados: set[str] = set()
    for _rel, fm_anc in registros_lidos:
        dec = fm_anc.get("caminhos") or []
        ancorados.update(str(c) for c in ([dec] if isinstance(dec, str) else dec))
    comuns = sorted(ancorados & tocados)
    ignorados = jsonl_que_so_cresceram(comuns) | manifestos_transversais_tocados(comuns)
    ancestrais = _carregar_ancestrais_head(RAIZ)
    grupos_vigentes, _ = _coletar_grupos_reconciliacao(
        registros_lidos,
        supersedidos_em_stage,
        tocados,
        revisoes_aceitas,
        ignorados,
        aposentados,
        hoje,
        ambiente,
        ancestrais,
    )
    if not grupos_vigentes:
        return 0
    from scripts.ops.orca_rl import locked_append

    ledger_path = RAIZ / REVISOES_LEDGER_REL
    ts = date.isoformat(hoje)
    payload_lines: list[str] = []
    for caminhos_chave, ids in sorted(grupos_vigentes.items()):
        row = {
            "ts": ts,
            "registros": sorted(ids),
            "caminhos": list(caminhos_chave),
            "parecer": parecer_limpo,
        }
        payload_lines.append(json.dumps(row, ensure_ascii=False) + "\n")
    locked_append(ledger_path, "".join(payload_lines))
    return len(grupos_vigentes)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Portao de registro e ancoras (M.O. 13.F)")
    parser.add_argument("--saude", action="store_true", help="exibe saude da malha e pendencias abertas")
    parser.add_argument(
        "--plano-reconciliacao",
        action="store_true",
        help="gera YAML compacto de revisoes_de_ancora em lote e supersedes sugeridos para o stage atual",
    )
    parser.add_argument(
        "--registrar-ledger",
        metavar="PARECER",
        help=f"anexa grupos VIGENTE pendentes do stage em {REVISOES_LEDGER_REL}",
    )
    args = parser.parse_args([] if argv is None else argv)

    if args.registrar_ledger is not None:
        n = registrar_revisoes_no_ledger(args.registrar_ledger)
        print(f"[LEDGER] {n} grupo(s) anexado(s) em {REVISOES_LEDGER_REL}.")
        return 0
    if args.plano_reconciliacao:
        print(gerar_plano_reconciliacao(), end="")
        return 0
    if args.saude:
        _imprimir_pendencias()
        return 0

    em_stage = arquivos_em_stage()
    if not em_stage:
        print("[REGISTRO] Nada em stage. Nada a verificar.")
        _imprimir_pendencias()
        return 0

    erros, avisos, registros_lidos = _verificar_detalhado()

    print()
    print("=" * 70)
    print("[PORTAO DE REGISTRO] M.O. 13.F -- documento inteiro, e referencia viva (2-B frente 5)")
    print("=" * 70)

    _imprimir_avisos(avisos)

    if erros:
        _imprimir_erros(erros)
        return 1

    print(f"\nAPROVADO. Registros e origens integros em {len(em_stage)} arquivo(s) em stage.")
    _imprimir_pendencias(registros_lidos=registros_lidos)
    return 0


def _imprimir_pendencias(registros_lidos: list[tuple[str, dict]] | None = None) -> None:
    """Exibe as tarefas abertas e o que parou de rodar. Nao decide nada -- so impede que sumam.

    A saude da malha entra AQUI, e nao num canal proprio, por medicao de 2026-09-17: a auditoria de calibracao
    ficou tres dias parada e o portao de suficiencia cinco dias aberto sem ninguem saber, porque o unico lugar
    que reportaria isso era a plataforma do veiculo que havia caido. Este e o canal que todo condutor ja roda ao
    comecar -- a SS9.2 diz que a tarefa aberta mora onde um portao ja olha, e o mesmo vale para o instrumento
    parado. Criar um segundo lugar nasceria com o defeito que ele corrigiria.
    """
    _imprimir_saude()
    _listar_pendencias(registros_lidos=registros_lidos)


def _imprimir_saude() -> None:
    """Sinais de instrumento parado. Falha do proprio sinal nunca cala o portao de registro."""
    try:
        imprimir_saude_da_malha()
    except Exception as erro:  # noqa: BLE001 -- ver docstring
        # Deliberadamente amplo: este bloco e um ACESSORIO do portao de registro. Se a leitura da saude
        # quebrar por qualquer motivo, o portao segue imprimindo pendencias e validando registros. Engolir a
        # excecao em silencio, porem, seria o mesmo defeito que o modulo combate -- por isso ela aparece.
        print(f"\n[SAUDE DA MALHA] NAO VERIFICADA -- a leitura falhou: {erro}")
        print("   Nao verificado nunca e aprovado. Rode `python scripts/ops/saude_da_malha.py` para o erro completo.\n")


def _listar_pendencias(registros_lidos: list[tuple[str, dict]] | None = None) -> None:
    abertas, _ = coletar_pendencias(registros_lidos=registros_lidos)
    if not abertas:
        print("\n[PENDENCIAS] Nenhuma tarefa aberta declarada no corpus.\n")
        return
    vencidas = sum(1 for i in abertas if i["vencida"])
    print(f"\n[PENDENCIAS] {len(abertas)} aberta(s), {vencidas} vencida(s). Nao bloqueiam o commit.")
    for i in abertas:
        marca = "VENCIDA" if i["vencida"] else "aberta "
        prazo = str(i.get("prazo") or "sem prazo")
        print(f"   {marca} | {prazo} | {i['dono']} | {i['id']}")
        print(f"             {i['o_que']}")
        print(f"             declarada em {i['origem']}")
        if i.get("reprazada"):
            rep = i["reprazada"]
            print(f"             re-prazada para {rep.get('prazo')} em {rep.get('origem')}: {rep.get('motivo')}")
    print("   Encerrar: declare o id em `pendencias_resolvidas:` num registro NOVO.")
    print("   Re-prazar: declare `pendencias_reprazadas:` (id, prazo, motivo) num registro NOVO.\n")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
