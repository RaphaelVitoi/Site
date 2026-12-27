"""Subpacote modular de RAG do Nexus (Onda 1C)."""

from __future__ import annotations

from memory.rag.embeddings import (
    DEFAULT_MRL_DIM,
    DEFAULT_OLLAMA_EMBED_MODEL,
    EMBEDDING_MODEL,
    OLLAMA_BASE_URL,
    VALID_MRL_DIMS,
    DeterministicHashEmbedding,
    _post_ollama_embed,
    embed_with_ollama_mrl,
    truncate_and_l2_normalize,
)
from memory.rag.lancedb_backend import (
    LANCEDB_DIR,
    LANCEDB_MRL_TABLE_NAME,
    LANCEDB_PATH,
    LANCEDB_TABLE_NAME,
    LanceDBBackend,
)
from memory.rag.provenance_gate import (
    ProvenanceShadowGate,
    SiteOllamaMrlEmbedder,
    TrustRank,
    build_provenance_gate_for_db,
    check_hard_literal_provenance,
    infer_repo_channel,
    parse_src_fail_closed,
    resolve_record_trust,
)

__all__ = [
    "DEFAULT_MRL_DIM",
    "DEFAULT_OLLAMA_EMBED_MODEL",
    "EMBEDDING_MODEL",
    "LANCEDB_DIR",
    "LANCEDB_MRL_TABLE_NAME",
    "LANCEDB_PATH",
    "LANCEDB_TABLE_NAME",
    "OLLAMA_BASE_URL",
    "VALID_MRL_DIMS",
    "DeterministicHashEmbedding",
    "LanceDBBackend",
    "ProvenanceShadowGate",
    "SiteOllamaMrlEmbedder",
    "TrustRank",
    "_post_ollama_embed",
    "build_provenance_gate_for_db",
    "check_hard_literal_provenance",
    "embed_with_ollama_mrl",
    "infer_repo_channel",
    "parse_src_fail_closed",
    "resolve_record_trust",
    "truncate_and_l2_normalize",
]
