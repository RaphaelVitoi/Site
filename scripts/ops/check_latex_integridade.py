#!/usr/bin/env python
"""Guard de integridade LaTeX em markdown de governanca.

O auto-formatador da ferramenta de edicao ja converteu `*` em `_` e escapou
`_` dentro de equacoes (medido em 2026-12-21 no tratado PMev, commit
33cee6a1). Este guard reprova padroes suspeitos, ignorando codigo:

- `^_` e `^(`: circunflexo sem grupo -- SEMPRE LaTeX invalido;
- `\\_{`: underscore escapado antes de chave onde a convencao do repo e `_{`
  (6 vs 596); `nome\\_variavel` em prosa NAO entra;
- `*{` em linha matematica: asterisco onde se espera subscrito.

Em modo stage (sem argumentos) o conteudo INTEGRAL em stage (`git show
:arquivo`) passa uma unica vez pelo rastreador de cerca; depois so as linhas
adicionadas pelo diff sao reportadas. Divida preexistente nao bloqueia commit
alheio.

Uso:
    python scripts/ops/check_latex_integridade.py              # .md em stage
    python scripts/ops/check_latex_integridade.py docs .claude/GOVERNANCA
"""

from __future__ import annotations

from pathlib import Path
import re
import subprocess
import sys

RAIZ = Path(__file__).resolve().parents[2]

CARET_UNDERSCORE = re.compile(r"\^_")
CARET_PAREN = re.compile(r"\^\(")
UNDERSCORE_ESCAPADO = re.compile(r"\\_\{")
ESTRELA_CHAVE = re.compile(r"\*\{")
MATEMATICA = re.compile(r"\$|\\\[|\\\(|\\text|\\frac|\\mathbf|\\Omega|\\Delta")
CERCA = re.compile(r"^\s*(```|~~~)")
CODIGO_INLINE = re.compile(r"`[^`]*`")


def linhas_suspeitas(linhas):
    """Recebe (numero, texto) e devolve os achados, ignorando codigo."""
    em_codigo = False
    for n, linha in linhas:
        if CERCA.match(linha):
            em_codigo = not em_codigo
            continue
        if em_codigo:
            continue
        limpa = CODIGO_INLINE.sub("", linha)
        if CARET_UNDERSCORE.search(limpa):
            yield n, "circunflexo seguido de underscore (^_)", linha.strip()[:120]
        elif CARET_PAREN.search(limpa):
            yield n, "circunflexo seguido de parentese (^()", linha.strip()[:120]
        elif UNDERSCORE_ESCAPADO.search(limpa):
            yield n, "underscore escapado antes de chave (\\_{)", linha.strip()[:120]
        elif ESTRELA_CHAVE.search(limpa) and MATEMATICA.search(limpa):
            yield n, "asterisco antes de chave em contexto matematico (*{)", linha.strip()[:120]


def achados_em_texto(texto: str, permitidas: set[int] | None = None):
    """Uma unica passada de cerca sobre o texto; filtra pelas linhas pedidas."""
    for n, motivo, trecho in linhas_suspeitas(enumerate(texto.splitlines(), 1)):
        if permitidas is None or n in permitidas:
            yield n, motivo, trecho


def linhas_adicionadas(rel: str) -> set[int]:
    r = subprocess.run(
        ["git", "-C", str(RAIZ), "diff", "--cached", "-U0", "--", rel],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    numeros: set[int] = set()
    novo = 0
    for linha in r.stdout.splitlines():
        if linha.startswith("@@"):
            m = re.search(r"\+(\d+)", linha)
            novo = int(m.group(1)) - 1 if m else 0
        elif linha.startswith("+") and not linha.startswith("+++"):
            novo += 1
            numeros.add(novo)
    return numeros


def conteudo_em_stage(rel: str) -> str:
    r = subprocess.run(
        ["git", "-C", str(RAIZ), "show", f":{rel}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return r.stdout


def arquivos_em_stage() -> list[str]:
    r = subprocess.run(
        ["git", "-C", str(RAIZ), "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return [p for p in r.stdout.splitlines() if p.endswith(".md")]


def _coletar_arquivos(argv: list[str]) -> list[Path]:
    arquivos: list[Path] = []
    for a in argv:
        p = Path(a)
        if p.is_dir():
            arquivos.extend(sorted(p.rglob("*.md")))
        elif p.is_file():
            arquivos.append(p)
    return arquivos


def _verificar_caminhos(argv: list[str]) -> list[tuple[str, int, str, str]]:
    achados: list[tuple[str, int, str, str]] = []
    for arq in _coletar_arquivos(argv):
        texto = arq.read_text(encoding="utf-8", errors="replace")
        for n, motivo, trecho in achados_em_texto(texto):
            achados.append((str(arq), n, motivo, trecho))
    return achados


def _verificar_stage() -> list[tuple[str, int, str, str]]:
    achados: list[tuple[str, int, str, str]] = []
    for rel in arquivos_em_stage():
        adicionadas = linhas_adicionadas(rel)
        for n, motivo, trecho in achados_em_texto(conteudo_em_stage(rel), adicionadas):
            achados.append((rel, n, motivo, trecho))
    return achados


def main(argv: list[str]) -> int:
    achados = _verificar_caminhos(argv) if argv else _verificar_stage()
    for arq, n, motivo, trecho in achados:
        print(f"{arq}:{n}: {motivo}: {trecho}", file=sys.stderr)
    if achados:
        print(
            f"[LATEX] {len(achados)} linha(s) suspeita(s). Restaure o original e "
            "reaplique a edicao por escrita controlada.",
            file=sys.stderr,
        )
        return 1
    print("[LATEX] integro.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
