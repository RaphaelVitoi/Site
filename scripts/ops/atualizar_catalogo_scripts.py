"""Regenera o SCRIPTS_CATALOG.json a partir da árvore viva.

Uso:
    python scripts/ops/atualizar_catalogo_scripts.py

Motivo de existir: o catálogo é curado à mão (17 entradas críticas com
descrição/SLA), mas `last_audit` apodrece em silêncio — em 2026-12-09 ele
dizia 2026-08-24 enquanto a árvore já tinha ~170 scripts rastreados.
Este gerador mantém o trabalho curado intacto, remove entradas de caminhos
mortos, registra a própria entrada e publica `coverage` honesta (rastreados
× catalogados) para a defasagem ser visível em vez de presumida. Descrições
novas não são inventadas: só entra a do próprio gerador, vinda desta
docstring.
"""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
CATALOG_PATH = ROOT / "scripts" / "SCRIPTS_CATALOG.json"
SELF_REL = "scripts/ops/atualizar_catalogo_scripts.py"
SCRIPT_EXTS = {".py", ".ps1", ".mjs", ".sh", ".js"}


def tracked_scripts() -> list[str]:
    out = subprocess.run(
        ["git", "ls-files", "--", "scripts"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return sorted(
        line.strip().replace("\\", "/")
        for line in out.splitlines()
        if line.strip() and Path(line.strip()).suffix in SCRIPT_EXTS
    )


def main() -> int:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    taxonomy = catalog.get("taxonomy", {})

    cataloged: set[str] = set()
    removed: list[str] = []
    for category in taxonomy.values():
        scripts = category.setdefault("scripts", {})
        for rel in tuple(scripts):
            if (ROOT / rel).exists():
                cataloged.add(rel)
            else:
                removed.append(rel)
                del scripts[rel]

    ops_scripts = taxonomy.setdefault(
        "ops", {"name": "Operações de Produção & Quality Gate", "description": "", "scripts": {}}
    ).setdefault("scripts", {})
    if SELF_REL not in ops_scripts:
        ops_scripts[SELF_REL] = {
            "utility": "UTIL",
            "runtime": "Python 3.14",
            "description": "Regenera o SCRIPTS_CATALOG.json a partir da árvore viva: remove entradas mortas, atualiza last_audit e publica a cobertura (rastreados × catalogados).",
            "command": "python scripts/ops/atualizar_catalogo_scripts.py",
            "sla_seconds": 5.0,
        }
        cataloged.add(SELF_REL)

    tracked = tracked_scripts()
    catalog["last_audit"] = datetime.now().astimezone().isoformat(timespec="seconds")
    catalog["coverage"] = {
        "tracked_scripts": len(tracked),
        "cataloged": len(cataloged),
        "uncovered": max(0, len(tracked) - len(cataloged)),
        "note": (
            "Catálogo curado das entradas críticas; scripts fora dele seguem "
            "descobertos por git ls-files/pela CLI nexus. Cobertura é medida, "
            "não presumida — regenerar com scripts/ops/atualizar_catalogo_scripts.py."
        ),
        "removed_dead_entries": removed,
    }
    CATALOG_PATH.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"catálogo atualizado: {len(cataloged)} entradas, "
        f"{len(tracked)} scripts rastreados, {len(removed)} entradas mortas removidas"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
