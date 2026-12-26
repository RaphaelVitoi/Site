"""Compactacao historica unica de `revisoes_de_ancora` em `Site/reports/*.md`.

Extrai blocos `revisoes_de_ancora` de relatorios cujo frontmatter e referencias
vivas passam integralmente em `record_gate` (sem tocar documentos com divida
preexistente) para o ledger sharded append-only
`reports/revisoes_ancora_historico_NN.jsonl` (< 3,5 MB por shard).
"""

from __future__ import annotations

import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys

import yaml

RAIZ = Path(__file__).resolve().parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from scripts.ops import record_gate as rg  # noqa: E402
from scripts.ops.orca_rl import _locked_append  # noqa: E402
from scripts.ops.record_index import resolvedores_de_ambiente  # noqa: E402

MAX_SHARD_BYTES = 3_500_000
_RE_SHARD_IDX = re.compile(r"revisoes_ancora_historico_(\d+)\.jsonl$")
_RE_REVISOES_BLOCK = re.compile(r"(?m)^revisoes_de_ancora:\s*\n(?:[ \t-].*\n)*")


def _resolve_target_shard(raiz: Path, extra_bytes: int, max_bytes: int = MAX_SHARD_BYTES) -> Path:
    """Retorna shard atual se couber sob `max_bytes`, senao o proximo shard numerado."""
    reports_dir = raiz / "reports"
    shards = sorted(reports_dir.glob("revisoes_ancora_historico_*.jsonl"))
    if shards:
        last = shards[-1]
        if last.stat().st_size + extra_bytes <= max_bytes:
            return last
        m = _RE_SHARD_IDX.search(last.name)
        next_idx = (int(m.group(1)) if m else len(shards)) + 1
    else:
        next_idx = 1
    return reports_dir / f"revisoes_ancora_historico_{next_idx:02d}.jsonl"


def _strip_revisoes_block(texto: str) -> tuple[str | None, list[dict] | None]:
    """Remove somente a chave `revisoes_de_ancora` do frontmatter preservando o resto."""
    if not texto.startswith("---"):
        return None, None
    sep_idx = texto.find("\n---", 3)
    if sep_idx == -1:
        return None, None
    fm_raw = texto[3:sep_idx]
    rest = texto[sep_idx:]
    try:
        fm_obj = yaml.safe_load(fm_raw)
    except yaml.YAMLError:
        return None, None
    if not isinstance(fm_obj, dict) or not isinstance(fm_obj.get("revisoes_de_ancora"), list):
        return None, None
    itens = fm_obj["revisoes_de_ancora"]
    fm_sem = _RE_REVISOES_BLOCK.sub("", fm_raw + "\n")
    if fm_sem == fm_raw + "\n":
        return None, None
    # Remove trailing newline adicionado antes da regex se o original nao terminava com \n duplo
    if not fm_raw.endswith("\n") and fm_sem.endswith("\n"):
        fm_sem = fm_sem[:-1]
    try:
        fm_check = yaml.safe_load(fm_sem)
    except yaml.YAMLError:
        return None, None
    if not isinstance(fm_check, dict) or set(fm_check.keys()) != set(fm_obj.keys()) - {"revisoes_de_ancora"}:
        return None, None
    return "---" + fm_sem + rest, [i for i in itens if isinstance(i, dict)]


def _eligible_revision_data(
    rel: str,
    texto: str,
    hoje: date,
    ambiente: dict,
    has_dead_references: bool,
) -> tuple[str | None, list[dict] | None, dict | None, bool]:
    errs: list[str] = []
    rg._verificar_frontmatter(rel, hoje, ambiente, errs)
    if has_dead_references:
        errs.append("ref_morta")
    if errs:
        return None, None, None, False

    novo_txt, itens = _strip_revisoes_block(texto)
    if novo_txt is None or not itens:
        return None, None, None, True

    fm_orig, _ = rg.ler_frontmatter_de_texto(texto)
    if (
        not fm_orig
        or "verificado" not in fm_orig
        or "nao_verificado" not in fm_orig
        or (str(fm_orig.get("classe") or "").strip().lower() == "medido" and "config_medida" not in fm_orig)
    ):
        return None, None, None, False
    return novo_txt, itens, fm_orig, False


def _load_revision_documents() -> tuple[list[str], dict[str, str]]:
    files = sorted(p.relative_to(RAIZ).as_posix() for p in (RAIZ / "reports").glob("*.md"))
    textos: dict[str, str] = {}
    for rel in files:
        texto = (RAIZ / rel).read_text(encoding="utf-8", errors="replace")
        frontmatter = texto.split("\n---", 2)[0] if texto.startswith("---") else ""
        if "\nrevisoes_de_ancora:" in frontmatter:
            textos[rel] = texto
    return list(textos), textos


def compactar(*, aplicar: bool = False) -> dict[str, int]:
    """Audita elegibilidade e compacta `revisoes_de_ancora` para o ledger historico."""
    hoje = date.today()
    ambiente = resolvedores_de_ambiente(RAIZ)
    with_rev, textos = _load_revision_documents()

    orig_reader = rg.texto_como_vai_ao_commit
    rg.texto_como_vai_ao_commit = textos.get  # type: ignore[assignment]
    try:
        mortas = rg.referencias_mortas_em_lote(with_rev, textos=textos)
        linhas_ledger: list[str] = []
        alteracoes: list[tuple[Path, str]] = []
        bytes_antes = 0
        bytes_depois = 0
        pulados_divida = 0
        pulados_parse = 0

        for rel in with_rev:
            novo_txt, itens, fm_orig, parse_failed = _eligible_revision_data(
                rel, textos[rel], hoje, ambiente, bool(mortas.get(rel))
            )
            if parse_failed:
                pulados_parse += 1
                continue
            if novo_txt is None or not itens or fm_orig is None:
                pulados_divida += 1
                continue
            ts = str(fm_orig.get("criado_em") or "")
            for item in itens:
                row = {"origem": rel, "ts": ts, **item}
                linhas_ledger.append(json.dumps(row, ensure_ascii=False, default=str) + "\n")

            bytes_antes += len(textos[rel].encode("utf-8"))
            bytes_depois += len(novo_txt.encode("utf-8"))
            alteracoes.append((RAIZ / rel, novo_txt))
    finally:
        rg.texto_como_vai_ao_commit = orig_reader

    if aplicar and alteracoes:
        payload = "".join(linhas_ledger)
        ledger_path = _resolve_target_shard(RAIZ, len(payload.encode("utf-8")))
        _locked_append(ledger_path, payload)
        for path, novo_txt in alteracoes:
            path.write_text(novo_txt, encoding="utf-8", newline="")

    return {
        "total_com_revisoes": len(with_rev),
        "compactados": len(alteracoes),
        "entradas_extraidas": len(linhas_ledger),
        "pulados_divida": pulados_divida,
        "pulados_parse": pulados_parse,
        "bytes_removidos_md": bytes_antes - bytes_depois,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compacta revisoes_de_ancora historicas em Site/reports/*.md")
    parser.add_argument("--aplicar", action="store_true", help="Grava ledger historico e atualiza arquivos .md")
    args = parser.parse_args()
    resumo = compactar(aplicar=args.aplicar)
    modo = "APLICADO" if args.aplicar else "DRY-RUN"
    print(f"[{modo}] {json.dumps(resumo, ensure_ascii=False)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
