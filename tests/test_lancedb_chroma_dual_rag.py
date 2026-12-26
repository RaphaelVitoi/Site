"""
Testes de integracao e conformidade para a Arquitetura Dual-Engine RAG (LanceDB + ChromaDB).
Valida LanceDBBackend, roteamento automatico por complexidade, fusao federada RRF e fallback.
"""

from __future__ import annotations

# pylint: disable=redefined-outer-name,protected-access
from pathlib import Path
from typing import Any

import pytest

from memory_rag import LanceDBBackend, MemoryRAG

# ChromaDB mantem um System cacheado por caminho de persistencia. Dois workers do
# xdist abrindo o mesmo .chroma_db disputam a migracao do SQLite, o start() falha
# e o stop() de limpeza levanta AttributeError em vez do erro original. O grupo
# concentra num unico worker os tres arquivos que instanciam MemoryRAG().
pytestmark = pytest.mark.xdist_group("rag-chroma")


@pytest.fixture
def temp_lance_dir(tmp_path: Path) -> Path:
    lance_dir = tmp_path / "test_lancedb"
    lance_dir.mkdir(parents=True, exist_ok=True)
    return lance_dir


def test_lancedb_backend_initialization_and_table_creation(temp_lance_dir: Path):
    backend = LanceDBBackend(db_path=temp_lance_dir)
    assert backend.table_name == "nexus_knowledge"
    assert backend.table is not None


def test_lancedb_backend_upsert_and_hybrid_search(temp_lance_dir: Path):
    backend = LanceDBBackend(db_path=temp_lance_dir)
    ids = ["doc1#chunk0", "doc2#chunk0"]
    texts = [
        "Perspectiva Matematica PMev Teorema de Vitoi sobre equidade de risco e simplex.",
        "Rotina operacional simples para limpeza de logs e organizacao de tarefas.",
    ]
    v1 = [0.1] * 384
    v2 = [-0.1] * 384
    vectors = [v1, v2]
    metadatas = [
        {"agent": "maverick", "source": "engine/vitoi_perspective_engine.py"},
        {"agent": "organizador", "source": "scripts/maintenance/clean.py"},
    ]

    backend.upsert_records(ids=ids, texts=texts, vectors=vectors, metadatas=metadatas)

    results = backend.search_hybrid(query_vector=v1, query_text="PMev Vitoi", limit=2)
    assert len(results) > 0
    assert "PMev" in results[0]["doc"]
    assert results[0]["instance_engine"] if "instance_engine" in results[0] else results[0]["engine"] == "lancedb"


def test_memory_rag_complexity_detection():
    rag: Any = MemoryRAG.__new__(MemoryRAG)

    assert rag._is_high_complexity_query("Como calcular o Teorema de Vitoi na PMev?") is True
    assert rag._is_high_complexity_query("Explique a autopoiese do simplex e invariantes de risco.") is True
    assert rag._is_high_complexity_query("A" * 151) is True

    assert rag._is_high_complexity_query("Ola") is False
    assert rag._is_high_complexity_query("limpar logs de hoje") is False
    assert rag._is_high_complexity_query("listar tarefas pendentes") is False


def test_non_latin_query_uses_federated_retrieval_when_laya_detects_script(monkeypatch):
    from llm import laya_bridge

    rag: Any = MemoryRAG.__new__(MemoryRAG)
    rag.lance_backend = object()
    monkeypatch.setattr(
        laya_bridge,
        "classificar_intencao",
        lambda _question: type("Intent", (), {"script": "non-latin"})(),
    )

    assert rag._select_target_engine("\u8cea\u554f\u306e\u691c\u7d22", "auto") == "hybrid_federated"


@pytest.mark.asyncio
async def test_memory_rag_dual_engine_routing(temp_lance_dir: Path):
    rag = MemoryRAG()
    rag.lance_backend = LanceDBBackend(db_path=temp_lance_dir, emb_fn=rag.emb_fn)

    rag.lance_backend.upsert_records(
        ids=["pmev_axiom#0"],
        texts=["Axioma de Vitoi: O PMev supera o ICM sob dinamicas convexas de torneio."],
        vectors=[[0.05] * 384],
        metadatas=[{"agent": "maverick", "source": "engine/vitoi_perspective_engine.py"}],
    )

    out_lance = await rag.query_memory("Qual o axioma PMev de Vitoi?", engine="auto", local_only=True)
    assert "LANCEDB" in out_lance or "MENTE COLETIVA" in out_lance

    out_federated = await rag.query_memory("Qual o axioma PMev de Vitoi?", engine="hybrid_federated", local_only=True)
    assert "FUSAO FEDERADA" in out_federated or "MENTE COLETIVA" in out_federated


@pytest.mark.asyncio
async def test_chroma_empty_fails_over_to_lance():
    class EmptyCollection:
        def query(self, **_kwargs):
            return {"documents": [[]], "metadatas": [[]], "distances": [[]]}

    class LanceFallback:
        async def search(self, _question, n_results):
            return [{"doc": "resultado Lance", "agent": "test", "source": "fixture", "score": 1.0}]

    rag: Any = MemoryRAG.__new__(MemoryRAG)
    rag.collection = EmptyCollection()
    rag.lance_backend = LanceFallback()
    rag.emb_fn = lambda _texts: [[0.1] * 384]
    rag.query_lancedb = LanceFallback.search.__get__(rag.lance_backend, LanceFallback)

    result = await rag.query_memory("consulta simples", local_only=True, engine="chroma")

    assert "LANCEDB" in result
    assert "resultado Lance" in result


@pytest.mark.asyncio
async def test_lance_failure_fails_over_to_chroma():
    class ChromaCollection:
        def query(self, **_kwargs):
            return {
                "documents": [["resultado Chroma"]],
                "metadatas": [[{"agent": "test", "source": "fixture"}]],
                "distances": [[0.1]],
            }

    rag: Any = MemoryRAG.__new__(MemoryRAG)
    rag.collection = ChromaCollection()
    rag.lance_backend = object()
    rag.query_lancedb = lambda *_args, **_kwargs: None

    async def no_lance(*_args, **_kwargs):
        return []

    rag.query_lancedb = no_lance

    result = await rag.query_memory("consulta complexa PMev", local_only=True, engine="lance")

    assert "CHROMADB" in result
    assert "resultado Chroma" in result


@pytest.mark.asyncio
async def test_sync_lance_to_chroma_upserts_vectors_in_batches():
    class ArrowRows:
        def to_pylist(self):
            return [{"id": "doc-1", "text": "conteudo", "vector": [0.25] * 384, "agent": "test", "source": "a.md"}]

    class LanceTable:
        def to_arrow(self):
            return ArrowRows()

    class ChromaCollection:
        def __init__(self):
            self.rows = []

        def upsert(self, **kwargs):
            self.rows.extend(kwargs["ids"])

        def count(self):
            return len(self.rows)

    rag: Any = MemoryRAG.__new__(MemoryRAG)
    rag.lance_backend = type("Lance", (), {"table": LanceTable()})()
    rag.collection = ChromaCollection()

    result = await rag.sync_lance_to_chroma(batch_size=1)

    assert result == {"source_rows": 1, "unique_ids": 1, "chroma_count": 1}
    assert rag.collection.rows == ["doc-1"]


@pytest.mark.asyncio
async def test_storage_health_records_local_snapshot_without_forecasting_early(monkeypatch, tmp_path):
    import memory_rag

    class ChromaCollection:
        def get(self, **_kwargs):
            return {"ids": ["doc-1"]}

    class LanceRows:
        def select(self, _columns):
            return self

        def to_pylist(self):
            return [{"id": "doc-1"}]

    class LanceTable:
        def to_arrow(self):
            return LanceRows()

    monkeypatch.setattr(memory_rag, "RAG_HEALTH_DB_PATH", tmp_path / "health.sqlite3")
    rag: Any = MemoryRAG.__new__(MemoryRAG)
    rag.collection = ChromaCollection()
    rag.lance_backend = type("Lance", (), {"table": LanceTable()})()

    result = await rag.storage_health()

    assert result["ids_match"] is True
    assert result["chroma_count"] == result["lance_count"] == 1
    assert result["history_days"] == 1
    assert result["forecast_status"] == "insufficient_history"


def test_lancedb_upsert_handles_single_quotes(temp_lance_dir: Path):
    """SOTA v8.0: Valida que caminhos com aspas simples/apostrofos nao corrompem o predicado SQL."""
    backend = LanceDBBackend(db_path=temp_lance_dir)
    ids = ["docs/Raphael's Strategy.md#chunk0", "notes/O'Reilly's Guide.md#chunk1"]
    texts = ["Texto com apostrofo no caminho.", "Outro texto seguro."]
    vectors = [[0.05] * 384, [-0.05] * 384]
    metadatas = [{"agent": "chico", "source": "test"}, {"agent": "chico", "source": "test"}]

    # Insercao inicial
    backend.upsert_records(ids=ids, texts=texts, vectors=vectors, metadatas=metadatas)
    # Re-insercao (deve deletar os anteriores sem levantar erro de SQL)
    backend.upsert_records(ids=ids, texts=texts, vectors=vectors, metadatas=metadatas)

    results = backend.search_hybrid(query_vector=vectors[0], query_text="apostrofo", limit=2)
    assert len(results) > 0


def test_embeddinggemma2_mrl_truncamento_e_norma_l2():
    """Valida MRL EmbeddingGemma 2 (768d -> 512d/256d/128d) com renormalizacao L2."""
    import math

    from memory_rag import embed_with_ollama_mrl, truncate_and_l2_normalize

    vec_768 = [float((i % 7) + 1) for i in range(768)]
    for target_dim in (768, 512, 256, 128):
        out = truncate_and_l2_normalize(vec_768, dim=target_dim)
        assert len(out) == target_dim
        assert math.isclose(math.sqrt(sum(x * x for x in out)), 1.0, rel_tol=1e-6)

    with pytest.raises(ValueError, match="1024"):
        truncate_and_l2_normalize(vec_768, dim=1024)

    with pytest.MonkeyPatch.context() as mp:
        calls: list[str] = []

        def fake_post(_base: str, model: str, inputs: list[str], _timeout: float) -> list[list[float]]:
            calls.append(model)
            if len(calls) == 1:
                raise RuntimeError("offline primary")
            return [vec_768 for _ in inputs]

        mp.setattr("memory_rag._post_ollama_embed", fake_post)
        res = embed_with_ollama_mrl(["axioma PMev"], model="embeddinggemma-2:440m", mrl_dim=256)
        assert calls == ["embeddinggemma-2:440m", "nomic-embed-text"]
        assert len(res) == 1
        assert len(res[0]) == 256


def test_lancedb_mrl_tabela_dedicada_e_guarda_dimensional(temp_lance_dir: Path):
    """Garante isolamento de dimensao (384d legado vs 512d MRL) sem colisao silenciosa."""
    from memory_rag import LANCEDB_MRL_TABLE_NAME, truncate_and_l2_normalize

    mrl_backend = LanceDBBackend(
        db_path=temp_lance_dir,
        vector_dim=512,
        table_name=LANCEDB_MRL_TABLE_NAME,
    )
    vec_512 = truncate_and_l2_normalize([float((i % 5) + 1) for i in range(768)], dim=512)
    mrl_backend.upsert_records(
        ids=["pmev/mrl#0"],
        texts=["Teorema PMev em 512 dimensoes MRL."],
        vectors=[vec_512],
        metadatas=[{"agent": "chico", "source": "test"}],
    )
    hits = mrl_backend.search_hybrid(query_vector=vec_512, query_text="Teorema PMev", limit=1)
    assert len(hits) == 1

    # Vetor 384d (ONNX legado) nao deve entrar nem consultar tabela 512d MRL
    with pytest.raises(ValueError, match="Incompatibilidade dimensional"):
        mrl_backend.upsert_records(
            ids=["pmev/legacy#0"],
            texts=["Vetor 384d legado"],
            vectors=[[0.1] * 384],
            metadatas=[{"agent": "chico", "source": "test"}],
        )
    with pytest.raises(ValueError, match="Incompatibilidade dimensional"):
        mrl_backend.search_hybrid(query_vector=[0.1] * 384, query_text="legado", limit=1)


def test_post_ollama_embed_envia_num_gpu_zero_e_keep_alive(monkeypatch: pytest.MonkeyPatch) -> None:
    """Garante envio de options.num_gpu=0 e keep_alive=30m para evitar eviction de VRAM na GTX 1060."""
    import json

    from memory.rag import embeddings

    captured: dict[str, object] = {}

    class _FakeResp:
        status = 200

        def read(self) -> bytes:
            return json.dumps({"embeddings": [[1.0, 0.0]]}).encode("utf-8")

    class _FakeConn:
        def __init__(self, _host: str, _port: int, timeout: float = 15.0) -> None:
            captured["timeout"] = timeout

        def request(self, _method: str, _path: str, body: bytes | None = None, headers: dict | None = None) -> None:
            captured["body"] = json.loads((body or b"{}").decode("utf-8"))
            captured["headers"] = headers

        def getresponse(self) -> _FakeResp:
            return _FakeResp()

        def close(self) -> None:
            captured["closed"] = True

    monkeypatch.delenv("CHICO_EMBED_NUM_GPU", raising=False)
    monkeypatch.delenv("CHICO_EMBED_KEEP_ALIVE", raising=False)
    monkeypatch.setattr(embeddings.http.client, "HTTPConnection", _FakeConn)
    out = embeddings._post_ollama_embed("http://127.0.0.1:11434", "embeddinggemma-2:270m", ["oi"], 5.0)
    assert out == [[1.0, 0.0]]
    body = captured["body"]
    assert isinstance(body, dict)
    assert body["options"] == {"num_gpu": 0}
    assert body["keep_alive"] == "30m"
    assert captured["closed"] is True


@pytest.mark.asyncio
async def test_ingest_all_memories_sem_manifest_e_noop(monkeypatch: pytest.MonkeyPatch):
    """Caracterizacao F5.3d: manifesto vazio/ausente interrompe a ingestao
    antes de qualquer coleta -- o pipeline nao varre a arvore a toa."""
    rag = MemoryRAG()

    async def fake_read(_path):
        return {}

    coleta_chamada = False

    async def spy_collect(*_a, **_k):
        nonlocal coleta_chamada
        coleta_chamada = True
        return iter(())

    monkeypatch.setattr(rag, "_read_manifest", fake_read)
    monkeypatch.setattr(rag, "_collect_target_files_async", spy_collect)

    await rag.ingest_all_memories()
    assert coleta_chamada is False


@pytest.mark.asyncio
async def test_ingest_all_memories_agrega_ids_e_purga_obsoletos(monkeypatch: pytest.MonkeyPatch):
    """Caracterizacao F5.3d: o orquestrador processa cada arquivo alvo e
    entrega a UNIAO dos ids gerados ao purge -- contrato do ciclo de vida
    das memorias (o que sumiu do manifesto precisa ser expurgado)."""
    rag = MemoryRAG()
    alvos = [Path("docs/a.md"), Path("docs/b.md")]

    async def fake_read(_path):
        return {"files": ["docs/a.md", "docs/b.md"]}

    async def fake_collect(_manifest, _base):
        return iter(alvos)

    processados: list[str] = []

    async def fake_process(file_path, _info):
        processados.append(file_path.name)
        return {f"id-{file_path.name}"}

    purgados: list[set[str]] = []

    async def fake_purge(ids):
        purgados.append(set(ids))

    monkeypatch.setattr(rag, "_read_manifest", fake_read)
    monkeypatch.setattr(rag, "_collect_target_files_async", fake_collect)
    monkeypatch.setattr(rag, "_process_single_file", fake_process)
    monkeypatch.setattr(rag, "_purge_obsolete_memories", fake_purge)

    await rag.ingest_all_memories()

    assert processados == ["a.md", "b.md"]
    assert purgados == [{"id-a.md", "id-b.md"}]
