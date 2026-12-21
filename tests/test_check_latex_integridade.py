from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
SCRIPT = SITE / "scripts" / "ops" / "check_latex_integridade.py"


def _rodar(tmp_path: Path, texto: str) -> int:
    alvo = tmp_path / "doc.md"
    alvo.write_text(texto, encoding="utf-8")
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(alvo)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    ).returncode


def test_reprova_circunflexo_corrompido(tmp_path):
    assert _rodar(tmp_path, r"$\mathbf{\Omega}^_(\mathbf{S}_t, \boldsymbol{\pi}^*)$") == 1


def test_reprova_caret_parentese(tmp_path):
    assert _rodar(tmp_path, r"$V^(s)$") == 1


def test_aceita_latex_valido(tmp_path):
    assert _rodar(tmp_path, r"$EV_{\text{fold}} \neq 0$") == 0


def test_reprova_underscore_escapado(tmp_path):
    assert _rodar(tmp_path, r"$\text{FGS}\_{\text{health}}$") == 1


def test_reprova_estrela_antes_de_chave_em_matematica(tmp_path):
    assert _rodar(tmp_path, r"$\text{MDF}*{\text{GTO}}$") == 1


def test_ignora_bloco_de_codigo(tmp_path):
    assert _rodar(tmp_path, "```\n\\mathbf{\\Omega}^_(x)\n```\n") == 0
