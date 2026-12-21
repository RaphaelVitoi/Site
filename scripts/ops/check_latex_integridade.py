#!/usr/bin/env python
"""Guard de integridade LaTeX em markdown de governanca.

O auto-formatador da ferramenta de edicao ja converteu `*` em `_` dentro de
equacoes (medido em 2026-12-21 no tratado PMev, commit 33cee6a1). Este guard
reprova os padroes que sao SEMPRE LaTeX invalido, ignorando blocos de codigo:

- `^_`  circunflexo seguido de underscore (ex.: ``\\mathbf{\\Omega}^_(...``);
- `^(`  circunflexo seguido de parentese (ex.: ``V^(s)``).

Escapes como ``\\text{FGS}\\\\{\\\\text{health}`` sao LaTeX valido e NAO entram:
o guard prefere nao cobrir tudo a reprovar documento correto.

Em modo stage (sem argumentos) so as linhas ADICIONADAS contam: divida
preexistente nao bloqueia commit alheio. Com caminhos explicitos, le o arquivo
inteiro (calibracao manual).

Uso:
    python scripts/ops/check_latex_integridade.py              # .md em stage
    python scripts/ops/check_latex_integridade.py docs .claude/GOVERNANCA
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

CARET_UNDERSCORE = re.compile(r"\^_")
CARET_PAREN = re.compile(r"\^\(")
CERCA = re.compile(r"^\s*(```|~~~)")


def linhas_suspeitas(linhas):
    """Recebe (numero, texto) e devolve os achados, ignorando cercas de codigo."""
    em_codigo = False
    for n, linha in linhas:
        if CERCA.match(linha):
            em_codigo = not em_codigo
            continue
        if em_codigo:
            continue
        sem_codigo = re.sub(r"`[^`]*`", "", linha)
        if CARET_UNDERSCORE.search(sem_codigo):
            yield n, "circunflexo seguido de underscore (^_)", linha.strip()[:120]
        elif CARET_PAREN.search(sem_codigo):
            yield n, "circunflexo seguido de parentese (^()", linha.strip()[:120]


def linhas_adicionadas(rel: str):
    r = subprocess.run(
        ["git", "-C", str(RAIZ), "diff", "--cached", "-U0", "--", rel],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    novo = 0
    for linha in r.stdout.splitlines():
        if linha.startswith("@@"):
            m = re.search(r"\+(\d+)", linha)
            novo = int(m.group(1)) - 1 if m else 0
        elif linha.startswith("+") and not linha.startswith("+++"):
            novo += 1
            yield novo, linha[1:]


def arquivos_em_stage() -> list[str]:
    r = subprocess.run(
        ["git", "-C", str(RAIZ), "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return [p for p in r.stdout.splitlines() if p.endswith(".md")]


def main(argv: list[str]) -> int:
    achados = []
    if argv:
        arquivos = []
        for a in argv:
            p = Path(a)
            if p.is_dir():
                arquivos.extend(sorted(p.rglob("*.md")))
            elif p.is_file():
                arquivos.append(p)
        for arq in arquivos:
            texto = arq.read_text(encoding="utf-8", errors="replace")
            for n, motivo, trecho in linhas_suspeitas(enumerate(texto.splitlines(), 1)):
                achados.append((str(arq), n, motivo, trecho))
    else:
        for rel in arquivos_em_stage():
            for n, motivo, trecho in linhas_suspeitas(linhas_adicionadas(rel)):
                achados.append((rel, n, motivo, trecho))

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
