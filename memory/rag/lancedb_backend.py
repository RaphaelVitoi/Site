"""Backend vetorial + lexical LanceDB com compactacao e limpeza de versoes."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import timedelta
import logging
from pathlib import Path
import re
import time
from typing import Any

logger = logging.getLogger(__name__)

RAIZ_DO_PROJETO = Path(__file__).resolve().parent.parent.parent
LANCEDB_DIR = "data/lancedb"
LANCEDB_PATH = RAIZ_DO_PROJETO / LANCEDB_DIR
LANCEDB_TABLE_NAME = "nexus_knowledge"
LANCEDB_MRL_TABLE_NAME = "nexus_knowledge_mrl"
HYBRID_SEARCH_LEXICAL_WEIGHT = 0.4
WORD_PATTERN = r"\b\w{3,}\b"


class LanceDBBackend:
    """Backend de alta capacidade e busca hibrida (Vetorial + FTS/BM25) via LanceDB."""

    def __init__(
        self,
        db_path: Path | None = None,
        emb_fn: Any = None,
        *,
        vector_dim: int = 384,
        table_name: str = LANCEDB_TABLE_NAME,
        provenance_gate: Any = None,
    ):
        import lancedb  # noqa: PLC0415

        if vector_dim < 1:
            raise ValueError(f"vector_dim invalido ({vector_dim}); deve ser >= 1.")
        self.db_path = db_path or LANCEDB_PATH
        self.db_path.mkdir(parents=True, exist_ok=True)
        self.db = lancedb.connect(str(self.db_path))
        self.emb_fn = emb_fn
        self.vector_dim = vector_dim
        self.table_name = table_name
        self.provenance_gate = provenance_gate
        self.table = self._get_or_create_table()

    def _get_or_create_table(self):
        import pyarrow as pa  # noqa: PLC0415

        schema = pa.schema(
            [
                pa.field("id", pa.string()),
                pa.field("vector", pa.list_(pa.float32(), self.vector_dim)),
                pa.field("text", pa.string()),
                pa.field("agent", pa.string()),
                pa.field("source", pa.string()),
                pa.field("updated_at", pa.float64()),
            ]
        )
        try:
            table = self.db.open_table(self.table_name)
            try:
                vec_type = table.schema.field("vector").type
                list_size = getattr(vec_type, "list_size", None)
                if isinstance(list_size, int) and list_size > 0:
                    self.vector_dim = list_size
            except Exception as e:
                logger.debug("[LANCEDB] Nao foi possivel inspecionar dimensao de %s: %s", self.table_name, e)
            return table
        except Exception:
            return self.db.create_table(self.table_name, schema=schema)

    def _validate_vector_dim(self, vec: Sequence[float] | Any, context: str) -> None:
        if len(vec) != self.vector_dim:
            raise ValueError(
                f"Incompatibilidade dimensional em {context} ({self.table_name}): "
                f"recebido {len(vec)}d, esperado {self.vector_dim}d."
            )

    def upsert_records(
        self,
        ids: list[str],
        texts: list[str],
        vectors: Sequence[Sequence[float]] | Sequence[Any],
        metadatas: list[dict],
    ) -> int:
        if self.provenance_gate is not None:
            ids, texts, vectors, metadatas, _ = self.provenance_gate.filter_upsert_batch(ids, texts, vectors, metadatas)
        now = time.time()
        records = []
        for i, doc_id in enumerate(ids):
            vec = vectors[i]
            self._validate_vector_dim(vec, "upsert_records")
            records.append(
                {
                    "id": doc_id,
                    "vector": vec,
                    "text": texts[i],
                    "agent": metadatas[i].get("agent", "Unknown"),
                    "source": metadatas[i].get("source", "N/A"),
                    "updated_at": now,
                }
            )
        if records:
            id_list = [r["id"] for r in records]
            try:
                for j in range(0, len(id_list), 50):
                    chunk_ids = id_list[j : j + 50]
                    escaped_ids = [x.replace("'", "''") for x in chunk_ids]
                    pred = " OR ".join([f"id = '{eid}'" for eid in escaped_ids])
                    self.table.delete(pred)
            except Exception as e:
                logger.debug("[LANCEDB] Falha ao expurgar lote de ids: %s", e)
            self.table.add(records)
        return len(records)

    def search_hybrid(
        self,
        query_vector: Sequence[float] | Any,
        query_text: str,
        limit: int = 5,
    ) -> list[dict]:
        """Busca hibrida vetorial + lexical BM25 no LanceDB com reranking ponderado."""
        self._validate_vector_dim(query_vector, "search_hybrid")
        candidate_limit = max(limit * 3, 20)
        vec_results = self.table.search(query_vector).limit(candidate_limit).to_list()
        scored_docs = []
        query_terms = set(re.findall(WORD_PATTERN, query_text.lower()))
        for r in vec_results:
            doc_terms = set(re.findall(WORD_PATTERN, r["text"].lower()))
            intersection = len(query_terms.intersection(doc_terms))
            lexical_score = intersection / len(query_terms) if query_terms else 0
            dist = r.get("_distance", 0.0)
            semantic_score = 1.0 / (1.0 + dist)
            hybrid_score = (semantic_score * (1 - HYBRID_SEARCH_LEXICAL_WEIGHT)) + (
                lexical_score * HYBRID_SEARCH_LEXICAL_WEIGHT
            )
            scored_docs.append(
                {
                    "doc": r["text"],
                    "agent": r.get("agent", "Unknown"),
                    "source": r.get("source", "N/A"),
                    "score": hybrid_score,
                    "engine": "lancedb",
                }
            )
        scored_docs.sort(key=lambda x: x["score"], reverse=True)
        top_hits = scored_docs[:limit]
        if self.provenance_gate is not None:
            top_hits, _ = self.provenance_gate.evaluate_search_results(query_text, top_hits)
        return top_hits

    def compact_and_cleanup(self, older_than_hours: int = 24) -> dict[str, Any]:
        """Compacta fragmentos e remove versoes antigas do LanceDB."""
        self.table.optimize(
            cleanup_older_than=timedelta(hours=older_than_hours),
            delete_unverified=True,
        )
        return {
            "table": self.table_name,
            "rows": int(self.table.count_rows()),
            "versions": len(self.table.list_versions()),
        }
