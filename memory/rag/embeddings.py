"""Embeddings locais (Ollama MRL e fallback deterministico stdlib) para o RAG."""

from __future__ import annotations

from collections.abc import Sequence
import hashlib
import http.client
import json
import math
import os
import urllib.parse

OLLAMA_BASE_URL = os.environ.get("OLLAMA_API_BASE", "http://127.0.0.1:11434")
DEFAULT_OLLAMA_EMBED_MODEL = os.environ.get("CHICO_EMBEDDING_MODEL", "embeddinggemma-2:270m")
DEFAULT_OLLAMA_EMBED_NUM_GPU = int(os.environ.get("CHICO_EMBED_NUM_GPU", "0"))
DEFAULT_OLLAMA_EMBED_KEEP_ALIVE = os.environ.get("CHICO_EMBED_KEEP_ALIVE", "30m")
EMBEDDING_MODEL = DEFAULT_OLLAMA_EMBED_MODEL
VALID_MRL_DIMS: tuple[int, ...] = (768, 512, 256, 128)
DEFAULT_MRL_DIM: int = int(os.environ.get("CHICO_MRL_DIM", "512"))


def truncate_and_l2_normalize(vector: Sequence[float], dim: int = DEFAULT_MRL_DIM) -> list[float]:
    """Aplica truncamento Matryoshka (MRL) e renormalizacao L2 sobre EmbeddingGemma 2 (768d -> 512/256/128d)."""
    if dim not in VALID_MRL_DIMS:
        raise ValueError(f"Dimensao MRL invalida ({dim}); valores suportados: {VALID_MRL_DIMS}.")
    if len(vector) < dim:
        raise ValueError(f"Vetor com {len(vector)} dimensoes e menor que o alvo MRL ({dim}).")
    sliced = [float(v) for v in vector[:dim]]
    norm = math.sqrt(sum(v * v for v in sliced))
    return [v / norm for v in sliced] if norm > 0.0 else sliced


def _post_ollama_embed(base_url: str, model: str, inputs: list[str], timeout_s: float) -> list[list[float]]:
    """Executa POST /api/embed no daemon Ollama local via http.client."""
    parsed = urllib.parse.urlparse(base_url.rstrip("/"))
    conn_cls = http.client.HTTPSConnection if parsed.scheme == "https" else http.client.HTTPConnection
    port = parsed.port or (443 if parsed.scheme == "https" else 11434)
    conn = conn_cls(parsed.hostname or "127.0.0.1", port, timeout=timeout_s)
    try:
        num_gpu = int(os.environ.get("CHICO_EMBED_NUM_GPU", str(DEFAULT_OLLAMA_EMBED_NUM_GPU)))
        keep_alive = os.environ.get("CHICO_EMBED_KEEP_ALIVE", DEFAULT_OLLAMA_EMBED_KEEP_ALIVE)
        payload = json.dumps(
            {
                "model": model,
                "input": inputs,
                "keep_alive": keep_alive,
                "options": {"num_gpu": num_gpu},
            },
            ensure_ascii=False,
        ).encode("utf-8")
        conn.request("POST", "/api/embed", body=payload, headers={"Content-Type": "application/json"})
        resp = conn.getresponse()
        raw = resp.read().decode("utf-8")
        if resp.status != 200:
            raise RuntimeError(f"Ollama /api/embed HTTP {resp.status}: {raw}")
        data = json.loads(raw)
        embeddings = data.get("embeddings")
        if not isinstance(embeddings, list):
            raise RuntimeError("Ollama /api/embed retornou payload sem lista 'embeddings'.")
        return embeddings
    finally:
        conn.close()


def embed_with_ollama_mrl(
    texts: Sequence[str],
    *,
    model: str | None = None,
    mrl_dim: int = DEFAULT_MRL_DIM,
    base_url: str = OLLAMA_BASE_URL,
    fallback_model: str | None = "nomic-embed-text",
    timeout_s: float = 15.0,
) -> list[list[float]]:
    """Gera embeddings locais via EmbeddingGemma 2 (Ollama) com truncamento MRL e normalizacao L2."""
    if not texts:
        return []
    if mrl_dim not in VALID_MRL_DIMS:
        raise ValueError(f"Dimensao MRL invalida ({mrl_dim}); valores suportados: {VALID_MRL_DIMS}.")
    inputs = [str(t) for t in texts]
    target_model = model or EMBEDDING_MODEL
    try:
        raw_vectors = _post_ollama_embed(base_url, target_model, inputs, timeout_s)
    except Exception:
        if not fallback_model or fallback_model == target_model:
            raise
        raw_vectors = _post_ollama_embed(base_url, fallback_model, inputs, timeout_s)
    return [truncate_and_l2_normalize(vec, dim=mrl_dim) for vec in raw_vectors]


class DeterministicHashEmbedding:
    """Embedding deterministico 384d (stdlib hashlib) para operacao LanceDB-first sem chromadb."""

    def __init__(self, dim: int = 384) -> None:
        if dim < 1:
            raise ValueError(f"dim invalido ({dim}); deve ser >= 1.")
        self.dim = dim

    def _embed_one(self, text: str) -> list[float]:
        vec = [0.0] * self.dim
        tokens = text.lower().split() or [text.lower()]
        for tok in tokens:
            digest = hashlib.sha256(tok.encode("utf-8", errors="replace")).digest()
            idx = int.from_bytes(digest[:4], "big") % self.dim
            sign = 1.0 if (digest[4] & 1) == 0 else -1.0
            vec[idx] += sign
        norm = math.sqrt(sum(v * v for v in vec))
        if norm > 0.0:
            return [v / norm for v in vec]
        vec[0] = 1.0
        return vec

    def __call__(self, input: Sequence[str]) -> list[list[float]]:
        return [self._embed_one(str(item)) for item in input]
