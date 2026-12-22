"""Laco recon -> digest: so o ciclo mais recente, so quando falta, sempre com rastro."""

from __future__ import annotations

import json
from pathlib import Path

from scripts.ops import digest_automatico as da


def _linha(cycle: str, request_id: str = "req_a") -> str:
    return json.dumps(
        {"v": "recon/1", "cycle": cycle, "request_id": request_id, "hop": 1, "node": "Argus", "verdict": "pass"}
    )


def test_decidir_so_o_ciclo_mais_recente_e_so_se_faltar(tmp_path: Path) -> None:
    recon = tmp_path / "recon.jsonl"
    digest = tmp_path / "digest.jsonl"
    recon.write_text(_linha("2026-12-17") + "\n" + _linha("2026-12-18") + "\n", encoding="utf-8")
    digest.write_text('{"cycle": "2026-12-17"}\n', encoding="utf-8")
    assert da.decidir(recon, digest) == "2026-12-18"  # historico faltante nao e reemitido
    digest.write_text('{"cycle": "2026-12-17"}\n{"cycle": "2026-12-18"}\n', encoding="utf-8")
    assert da.decidir(recon, digest) is None


def test_main_emite_e_registra_rastro(tmp_path: Path) -> None:
    recon = tmp_path / "recon.jsonl"
    digest = tmp_path / "digest.jsonl"
    rastro = tmp_path / "rastro.jsonl"
    recon.write_text(_linha("2026-12-18") + "\n", encoding="utf-8")
    assert da.main(["--recon", str(recon), "--digest", str(digest), "--rastro", str(rastro)]) == 0
    emitido = json.loads(digest.read_text(encoding="utf-8").strip())
    assert emitido["schema"] == "digest/1"
    assert emitido["cycle"] == "2026-12-18"
    rastro_lido = json.loads(rastro.read_text(encoding="utf-8").strip())
    assert rastro_lido["evento"] == "emitido"
    # Segunda execucao: idempotente, sem reemissao, mas com rastro.
    assert da.main(["--recon", str(recon), "--digest", str(digest), "--rastro", str(rastro)]) == 0
    linhas = rastro.read_text(encoding="utf-8").splitlines()
    assert json.loads(linhas[-1])["evento"] == "sem_ciclo_novo"
    assert len(digest.read_text(encoding="utf-8").splitlines()) == 1
