"""Integração LanceDB — quarto operador da base da governança.

Os quatro operadores (`data/governance_operators.json`):
    FastAPI  — servidor (edge)
    HTTPX    — cliente primário (pool + retry)
    aiohttp  — alta concorrência e failover
    LanceDB  — base vetorial/lexical (persistência e recuperação)

REUTILIZA `memory/rag/lancedb_backend.py` — não cria segundo cliente, não
duplica tabela. `DeterministicHashEmbedding` é o mesmo do `MemoryRAG`; a tabela
padrão `nexus_knowledge` é a existente em `data/lancedb`.

Contrato público (congelado):
    GovernanceStore.query(question, n_results=5) -> list[dict]
    GovernanceStore.ingest(ids, texts, metadatas) -> int
    GovernanceStore.health() -> dict
    GovernanceStore.warmup() -> None
    GovernanceStore.close() -> None

LanceDB é síncrono: toda chamada passa por asyncio.to_thread, espelhando
`MemoryRAG.query_lancedb` (memory_rag.py:884). Nenhuma dependência nova.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from .config import Config

# Raiz do projeto = pai do pacote httpmesh.
_SITE_ROOT = Path(__file__).resolve().parent.parent
_DEFAULT_DB_PATH = _SITE_ROOT / "data" / "lancedb"


class GovernanceStore:
    """Fachada da base de governança sobre o LanceDB existente.

    A instância é preguiçosa: construir o backend só no primeiro uso evita
    abrir a tabela no import (o `MemoryRAG` já abre; duplicar a abertura no
    import custaria I/O em todo teste que importa o pacote).
    """

    def __init__(
        self,
        db_path: Path | None = None,
        *,
        config: Config | None = None,
        backend: Any = None,
    ) -> None:
        self.config = config or Config()
        self.db_path = db_path or _DEFAULT_DB_PATH
        self._backend = backend
        self._emb_fn: Any = None

    def _garantir_backend(self) -> Any:
        if self._backend is None:
            from memory.rag import build_provenance_gate_for_db  # noqa: PLC0415 - lazy medido: nao abre tabela no import
            from memory_rag import DeterministicHashEmbedding, LanceDBBackend  # noqa: PLC0415 - lazy medido: nao abre tabela no import  # type: ignore[import-not-found]

            self._emb_fn = DeterministicHashEmbedding()
            self._backend = LanceDBBackend(
                db_path=self.db_path,
                emb_fn=self._emb_fn,
                provenance_gate=build_provenance_gate_for_db(self.db_path),
            )
        return self._backend

    async def query(self, question: str, n_results: int = 5) -> list[dict]:
        """Busca híbrida (vetorial + lexical) na base de governança."""
        if not question or not question.strip():
            raise ValueError("question não pode ser vazio")
        if n_results < 1:
            raise ValueError("n_results deve ser >= 1")

        def _buscar() -> list[dict]:
            backend = self._garantir_backend()
            emb_fn = self._emb_fn
            if emb_fn is None:
                return []
            vector = emb_fn([question])[0]
            return backend.search_hybrid(
                query_vector=vector,
                query_text=question,
                limit=n_results,
            )

        try:
            return await asyncio.to_thread(_buscar)
        except Exception:
            # Falha de leitura não derruba o edge: governança degradada é
            # observável, não fatal. Espelha MemoryRAG.query_lancedb.
            return []

    async def ingest(self, ids: list[str], texts: list[str], metadatas: list[dict]) -> int:
        """Escrita na base existente. Valida comprimentos antes de tocar no disco."""
        if not (len(ids) == len(texts) == len(metadatas)):
            raise ValueError("ids, texts e metadatas devem ter o mesmo comprimento")
        if not ids:
            return 0

        def _gravar() -> int:
            backend = self._garantir_backend()
            emb_fn = self._emb_fn
            if emb_fn is None:
                return 0
            vectors = emb_fn(texts)
            written = backend.upsert_records(
                ids=ids,
                texts=texts,
                vectors=vectors,
                metadatas=metadatas,
            )
            return len(ids) if written is None else int(written)

        return await asyncio.to_thread(_gravar)

    def health(self) -> dict[str, Any]:
        """Saude do operador vetorial — sem abrir tabela se ainda nao abriu."""
        return {
            "operador": "lancedb",
            "db_path": str(self.db_path),
            "inicializado": self._backend is not None,
            "tabela": getattr(self._backend, "table_name", "nexus_knowledge"),
        }

    async def warmup(self) -> None:
        """Abre o backend no startup do barramento, fora do caminho da subida.

        Medido: sem isto a primeira subida pagava ~1,4 s de inicialização do
        LanceDB (abertura da tabela), enquanto as seguintes custavam ~3 ms.
        O custo é one-time e agora acontece junto com o pre-heating dos pools
        HTTPX/aiohttp, não na primeira requisição do Tier superior.
        """
        await asyncio.to_thread(self._garantir_backend)

    def close(self) -> None:
        """LanceDB não mantém pool de conexões; hook simétrico aos demais."""
        self._backend = None
        self._emb_fn = None
