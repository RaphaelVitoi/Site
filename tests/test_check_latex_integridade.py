from __future__ import annotations

import importlib.util
from pathlib import Path
import subprocess
import sys

SITE = Path(__file__).resolve().parents[1]
SCRIPT = SITE / "scripts" / "ops" / "check_latex_integridade.py"

_spec = importlib.util.spec_from_file_location("check_latex_integridade", SCRIPT)
guard = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(guard)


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


def test_ignora_bloco_de_codigo(tmp_path):
    assert _rodar(tmp_path, "```\n\\mathbf{\\Omega}^_(x)\n```\n") == 0


def test_prosa_com_underscore_escapado_nao_bloqueia():
    assert not list(guard.achados_em_texto(r"nome\_variavel em prosa"))


def test_underscore_antes_de_chave_bloqueia():
    assert list(guard.achados_em_texto(r"$\text{FGS}\_{\text{health}}$"))


def test_cerca_parcial_nao_engole_erro_posterior():
    # hunk adiciona a cerca de fechamento (3) e o LaTeX corrompido (4)
    texto = "```\ncode\n```\n$V^(s)$\n"
    assert [n for n, _, _ in guard.achados_em_texto(texto, {3, 4})] == [4]


def test_cerca_parcial_ignora_interior():
    texto = "```\n$V^(s)$\n```\n"
    assert not list(guard.achados_em_texto(texto, {2}))


def test_reprova_estrela_antes_de_chave_em_matematica(tmp_path):
    assert _rodar(tmp_path, r"$\text{MDF}*{\text{GTO}}$") == 1
