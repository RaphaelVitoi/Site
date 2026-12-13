"""Registro H1-H12 (P0.2): uma fonte, e o documento gerado dela."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from engine.pmev_hypotheses import (
    DOC_PATH,
    EXPECTED_IDS,
    REGISTRY_PATH,
    EvidenceState,
    extract_doc_table,
    load_registry,
    render_markdown_table,
)


def test_o_registro_versionado_e_valido_e_tem_as_doze():
    hipoteses = load_registry()
    assert tuple(h.id for h in hipoteses) == EXPECTED_IDS


def test_a_tabela_do_documento_e_a_gerada_do_registro():
    """Editar a tabela a mao, ou o JSON sem regenerar, reprova aqui."""
    atual = extract_doc_table(DOC_PATH.read_text(encoding="utf-8"))
    assert atual is not None, "marcadores da tabela ausentes no documento"
    assert atual == render_markdown_table(load_registry()), (
        "tabela divergente: regenere com render_markdown_table(load_registry())"
    )


def test_hipoteses_reproduziveis_exigem_bundle_verificado_e_h2_h11_sem_evidencia():
    """H2/H11 seguem sem evidencia e todo estado reproduzivel exige bundle SHA-256 verificado."""
    hipoteses = load_registry()
    by_id = {h.id: h for h in hipoteses}
    assert by_id["H2"].estado_evidencia is EvidenceState.NONE
    assert by_id["H11"].estado_evidencia is EvidenceState.NONE

    repro_ids = [h.id for h in hipoteses if h.estado_evidencia is EvidenceState.REPRODUCIBLE]
    if not repro_ids:
        return

    bundle_path = REGISTRY_PATH.parent / "pmev_evidence_bundle.v1.json"
    assert bundle_path.is_file(), f"Bundle ausente para hipoteses reproduziveis: {repro_ids}"
    raw_bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    core = {k: v for k, v in raw_bundle.items() if k not in {"bundle_sha256", "generated_at", "runtime_seconds"}}
    expected_sha = hashlib.sha256(json.dumps(core, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    assert raw_bundle.get("bundle_sha256") == expected_sha

    bundle_by_id = {entry["id"]: entry for entry in raw_bundle.get("hypotheses", [])}
    for hid in repro_ids:
        assert hid in bundle_by_id
        assert bundle_by_id[hid]["estado_evidencia"] == "evidencia_reproduzivel"


def _escrever(tmp_path: Path, mutar) -> Path:
    dados = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    mutar(dados["hipoteses"])
    destino = tmp_path / "h.json"
    destino.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
    return destino


@pytest.mark.parametrize(
    ("mutar", "trecho"),
    [
        (lambda hs: hs.pop(), "exatamente"),
        (lambda hs: hs[1].update(id="H1"), "exatamente"),
        (lambda hs: hs[0].update(estado_evidencia="testada"), "estado_evidencia"),
        (lambda hs: hs[0].update(implementacoes=["engine/nao_existe.py"]), "inexistente"),
        (lambda hs: hs[0].update(enunciado="  "), "enunciado"),
    ],
)
def test_registro_invalido_falha_fechado(tmp_path, mutar, trecho):
    caminho = _escrever(tmp_path, mutar)
    with pytest.raises(ValueError, match=trecho):
        load_registry(caminho)
