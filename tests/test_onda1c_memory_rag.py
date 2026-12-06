"""Testes da Onda 1C: DeterministicHashEmbedding, compactacao LanceDB e modo LanceDB-first sem chromadb."""

from __future__ import annotations

import math
from pathlib import Path
import sys

import pytest

from memory.rag import DeterministicHashEmbedding, LanceDBBackend
import memory_rag


def test_deterministic_hash_embedding_is_l2_normalized() -> None:
    emb = DeterministicHashEmbedding(dim=384)
    vectors = emb(["", "protocolo chico sota v8 gold"])
    assert len(vectors) == 2
    for vec in vectors:
        assert len(vec) == 384
        norm = math.sqrt(sum(v * v for v in vec))
        assert norm == pytest.approx(1.0, rel=1e-5)

    with pytest.raises(ValueError, match="dim invalido"):
        DeterministicHashEmbedding(dim=0)


def test_lancedb_backend_compact_and_cleanup_reduces_versions(tmp_path: Path) -> None:
    emb = DeterministicHashEmbedding(dim=384)
    backend = LanceDBBackend(db_path=tmp_path / "lancedb", emb_fn=emb, table_name="test_compact")
    for idx in range(5):
        vecs = emb([f"documento {idx}"])
        backend.upsert_records(
            ids=[f"doc-{idx}"],
            texts=[f"documento {idx}"],
            vectors=vecs,
            metadatas=[{"agent": "@chico", "source": "test.md"}],
        )

    assert len(backend.table.list_versions()) >= 5
    with pytest.warns(UserWarning, match="optimize"):
        report = backend.compact_and_cleanup(older_than_hours=0)
    assert report["table"] == "test_compact"
    assert report["rows"] == 5
    assert report["versions"] <= 2


@pytest.mark.asyncio
async def test_memory_rag_operates_without_chromadb(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(sys.modules, "chromadb", None)
    monkeypatch.setitem(sys.modules, "chromadb.utils", None)
    monkeypatch.setattr(memory_rag, "LANCEDB_PATH", tmp_path / "lancedb_no_chroma")
    monkeypatch.setattr(memory_rag, "RAG_HEALTH_DB_PATH", tmp_path / "rag_health.sqlite3")
    # Garante que LanceDBBackend usa o db_path isolado em tmp_path
    import memory.rag.lancedb_backend as lb_mod

    monkeypatch.setattr(lb_mod, "LANCEDB_PATH", tmp_path / "lancedb_no_chroma")

    rag = memory_rag.MemoryRAG(memory_dir=str(tmp_path / "agent-memory"))
    assert rag.client is None
    assert rag.collection is None
    assert isinstance(rag.emb_fn, DeterministicHashEmbedding)
    assert rag.lance_backend is not None

    vecs = rag.emb_fn(["icm risk premium endgame"])
    rag.lance_backend.upsert_records(
        ids=["k1"],
        texts=["icm risk premium endgame"],
        vectors=vecs,
        metadatas=[{"agent": "@chico", "source": "icm.md"}],
    )
    results = await rag.hybrid_federated_search("icm risk premium", n_results=2)
    assert len(results) == 1
    assert results[0]["engine"] == "lancedb"

    health = await rag.storage_health()
    assert health["chroma_count"] == 0
    assert health["lance_count"] == 1
