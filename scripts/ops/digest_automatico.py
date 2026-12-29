#!/usr/bin/env python
"""Emite o digest do ciclo mais recente do recon ledger quando ele ainda nao existe.

O `emit_digest.py` e o escritor canonico da camada digest (R2), mas so roda quando
alguem o chama a mao: o recon ledger avancou em 2026-12-18 e o digest parou no mesmo
ciclo, sem ninguem para lembrar. Este jeito automatico fecha o laco sem trocar o
escritor -- ele decide SE ha ciclo novo e delega a emissao ao gerador canonico.

Regras:
- so o ciclo MAIS RECENTE do recon entra (historico nao se reemite);
- ciclo ja presente no digest nao e reemitido (idempotente);
- toda execucao deixa uma linha de rastro em `data/hm2/orca_digest_auto.jsonl`
  (arbitragem Tier 0 de 2026-12-22: nenhuma automacao opera em silencio).

Uso:
    .venv/Scripts/python.exe scripts/ops/digest_automatico.py
"""

from __future__ import annotations

import argparse
from datetime import UTC, datetime
import json
import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
RECON = REPO_ROOT / "data" / "orca_recon_ledger.jsonl"
DIGEST = REPO_ROOT / "data" / "orca_digest_ciclo.jsonl"
RASTRO = REPO_ROOT / "data" / "hm2" / "orca_digest_auto.jsonl"

if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.ops import emit_digest  # noqa: E402


def _ciclos(caminho: pathlib.Path) -> list[str]:
    """Ciclos declarados, na ordem do arquivo (append-only)."""
    if not caminho.is_file():
        return []
    ciclos: list[str] = []
    for bruto in caminho.read_text(encoding="utf-8").splitlines():
        if not bruto.strip():
            continue
        ciclo = str(json.loads(bruto).get("cycle") or "").strip()
        if ciclo and ciclo not in ciclos:
            ciclos.append(ciclo)
    return ciclos


def registrar_rastro(entrada: dict[str, object], *, caminho: pathlib.Path | None = None) -> None:
    destino = caminho or RASTRO
    destino.parent.mkdir(parents=True, exist_ok=True)
    linha = {"ts": datetime.now(UTC).isoformat(timespec="seconds"), **entrada}
    with destino.open("a", encoding="utf-8", newline="\n") as arquivo:
        arquivo.write(json.dumps(linha, ensure_ascii=False) + "\n")


def decidir(recon: pathlib.Path = RECON, digest: pathlib.Path = DIGEST) -> str | None:
    """Ciclo mais recente do recon que ainda nao tem digest; None quando em dia."""
    ciclos_recon = _ciclos(recon)
    if not ciclos_recon:
        return None
    recente = ciclos_recon[-1]
    return None if recente in set(_ciclos(digest)) else recente


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Emite o digest do ciclo mais recente do recon quando faltar")
    parser.add_argument("--recon", type=pathlib.Path, default=RECON)
    parser.add_argument("--digest", type=pathlib.Path, default=DIGEST)
    parser.add_argument("--rastro", type=pathlib.Path, default=RASTRO)
    args = parser.parse_args(argv)

    ciclo = decidir(args.recon, args.digest)
    if ciclo is None:
        registrar_rastro({"evento": "sem_ciclo_novo", "recon": str(args.recon)}, caminho=args.rastro)
        print(f"digest em dia; recon sem ciclo novo ({args.recon})")
        return 0

    codigo = emit_digest.main(["--ledger", str(args.recon), "--out", str(args.digest), "--cycle", ciclo])
    registrar_rastro(
        {"evento": "emitido" if codigo == 0 else "falhou", "ciclo": ciclo, "exit_emit": codigo},
        caminho=args.rastro,
    )
    print(f"digest do ciclo {ciclo}: {'emitido' if codigo == 0 else f'falhou (exit {codigo})'}")
    return 0 if codigo == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
