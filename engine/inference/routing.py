"""Roteamento deterministico de aliases, parametros de inferencia e rota multimodal transversal."""

from __future__ import annotations

from dataclasses import dataclass
import json
import os
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
OLLAMA_MODELS_MANIFEST = PROJECT_ROOT / "data" / "ollama_models.json"

GEMMA4_E4B = "gemma4:e4b"
MULTIMODAL_TRANSVERSAL_ALIAS = "e4b"
LOCAL_FAILOVER_ALIAS = "e4b"

# Gate explicito: default local permanece em "e4b" ate qwen3.5:4b concluir
# analise -> configuracao -> destilacao -> quantizacao. Override via env.
DEFAULT_LOCAL_ALIAS = os.environ.get("SOTA_DEFAULT_LOCAL_ALIAS", "e4b").strip() or "e4b"

MULTIMODAL_CAPABLE_ALIASES: frozenset[str] = frozenset({"e4b", "e2b", "12b", "12b_qat", "4b", "31b_cloud"})

# Stop tokens limpos (removido o token toxico "(-" que truncava matematica/codigo).
DEFAULT_STOP_TOKENS: tuple[str, ...] = (
    "<eos>",
    "</s>",
    "<unused50>",
    "<unused24>",
    "<|thought|>",
    "</thought>",
    "<think>",
    "</think>",
)

CLOUD_MODEL_MAP: dict[str, str] = {
    "12b": "gemma-4-12b-it",
    "e4b": "gemma-4-e4b-it",
    "e2b": "gemma-4-e2b-it",
    "4b": "gemma-4-e4b-it",
    "31b_cloud": "gemma-4-31b-it",
    "31b": "gemma-4-31b-it",
    "llama3_70b": "meta-llama/llama-3.3-70b-instruct",
    "laguna": "poolside/laguna-s-2.1:free",
    "laguna_xs": "poolside/laguna-xs-2.1:free",
    "qwen": "qwen/qwen-2.5-coder-32b-instruct",
    "qwen_coder_7b_q5": "qwen/qwen-2.5-coder-32b-instruct",
    "qwen3_5_4b": "gemma-4-e4b-it",
}

_FALLBACK_OLLAMA_MODEL_MAP: dict[str, str] = {
    "12b": GEMMA4_E4B,
    "e4b": GEMMA4_E4B,
    "e2b": "gemma4:e2b",
    "4b": "gemma4:latest",
    "llama3_8b": "llama3.1:8b",
    "qwen": "qwen2.5-coder:7b-instruct-q5_K_M",
    "qwen_1_5b": "qwen2.5-coder:1.5b",
    "qwen_surgical": "qwen-code-surgical:latest",
    "qwen_pmev": "qwen-pmev-math:latest",
    "qwen3_5_4b": "qwen3.5:4b",
}

MODEL_INFERENCE_PARAMS: dict[str, dict[str, Any]] = {
    "qwen3_5_4b": {
        # Calibrado na GTX 1060 6GB: 16384 garante coexistencia com embeddinggemma-2:270m;
        # escalavel ate 32768 sob SOTA_STATIC_CONTEXT=0.
        "num_ctx": 16384,
        "max_ctx_dynamic": 32768,
        "temperature": 0.3,
        "top_p": 0.9,
        "top_k": 40,
        "repeat_penalty": 1.05,
        "num_predict": 2048,
        "num_thread": 6,
    },
    "12b": {
        "num_ctx": 32768,
        "max_ctx_dynamic": 32768,
        "temperature": 0.4,
        "top_p": 0.9,
        "top_k": 40,
        "repeat_penalty": 1.1,
        "num_predict": 2048,
        "num_thread": 8,
    },
    "e4b": {
        "num_ctx": 16384,
        "max_ctx_dynamic": 32768,
        "temperature": 0.5,
        "top_p": 0.95,
        "top_k": 64,
        "repeat_penalty": 1.1,
        "num_predict": 2048,
        "num_thread": 4,
    },
    "e2b": {
        "num_ctx": 8192,
        "max_ctx_dynamic": 16384,
        "temperature": 0.5,
        "top_p": 0.95,
        "top_k": 64,
        "repeat_penalty": 1.1,
        "num_predict": 2048,
        "num_thread": 4,
    },
    "4b": {
        "num_ctx": 16384,
        "max_ctx_dynamic": 32768,
        "temperature": 0.5,
        "top_p": 0.95,
        "top_k": 64,
        "repeat_penalty": 1.1,
        "num_predict": 2048,
        "num_thread": 4,
    },
    "31b_cloud": {
        "num_ctx": 262144,
        "max_ctx_dynamic": 262144,
        "temperature": 0.3,
        "top_p": 0.95,
        "top_k": 64,
        "repeat_penalty": 1.05,
        "num_predict": 4096,
        "num_thread": 12,
    },
    "llama3_8b": {
        "num_ctx": 16384,
        "max_ctx_dynamic": 16384,
        "temperature": 0.5,
        "top_p": 0.9,
        "top_k": 40,
        "repeat_penalty": 1.1,
        "num_predict": 2048,
        "num_thread": 8,
    },
    "qwen": {
        "num_ctx": 16384,
        "max_ctx_dynamic": 32768,
        "temperature": 0.2,
        "top_p": 0.9,
        "top_k": 40,
        "repeat_penalty": 1.1,
        "num_predict": 4096,
        "num_thread": 8,
    },
    "laguna": {
        "num_ctx": 32768,
        "max_ctx_dynamic": 32768,
        "temperature": 0.3,
        "top_p": 0.9,
        "top_k": 40,
        "repeat_penalty": 1.05,
        "num_predict": 4096,
        "num_thread": 8,
    },
    "default": {
        "num_ctx": 16384,
        "max_ctx_dynamic": 32768,
        "temperature": 0.4,
        "top_p": 0.9,
        "top_k": 40,
        "repeat_penalty": 1.05,
        "num_predict": 2048,
        "num_thread": 6,
    },
}


def load_ollama_manifest(manifest_path: Path = OLLAMA_MODELS_MANIFEST) -> dict[str, str]:
    """Carrega aliases locais da fonte unica de verdade (data/ollama_models.json)."""
    try:
        with manifest_path.open(encoding="utf-8") as fh:
            dados = json.load(fh)
        return {
            m["alias"]: m["tag"]
            for m in dados.get("models", [])
            if isinstance(m, dict) and m.get("alias") and m.get("tag")
        }
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        return {}


OLLAMA_MODEL_MAP: dict[str, str] = load_ollama_manifest() or dict(_FALLBACK_OLLAMA_MODEL_MAP)


def _resolve_heuristic(model_name_lower: str) -> str | None:
    """Resolve pedidos vagos por heuristica controlada (somente apos match exato falhar)."""
    if "triagem" in model_name_lower or "triage" in model_name_lower or "fast" in model_name_lower:
        return "e2b"
    if "31b" in model_name_lower or "cloud" in model_name_lower:
        return "31b_cloud"
    if "qwen3.5" in model_name_lower or "qwen3_5" in model_name_lower:
        return "qwen3_5_4b"
    if "26b" in model_name_lower or "12b" in model_name_lower:
        return "12b"
    if "e2b" in model_name_lower or "2b" in model_name_lower:
        return "e2b"
    if "4b" in model_name_lower or "latest" in model_name_lower or "e4b" in model_name_lower:
        return "e4b"
    if "llama" in model_name_lower:
        return "llama3_8b"
    if "qwen" in model_name_lower:
        return "qwen"
    if "laguna" in model_name_lower:
        return "laguna"
    if "oss" in model_name_lower:
        return "gpt_oss"
    return None


def normalize_model(model_name: str | None, model_map: dict[str, str] | None = None) -> str:
    """Resolve nome de modelo com precedencia estrita: alias exato -> tag exata -> heuristica."""
    active_map = OLLAMA_MODEL_MAP if model_map is None else model_map
    if not model_name or not model_name.strip():
        return DEFAULT_LOCAL_ALIAS

    bruto = model_name.strip()
    model_name_lower = bruto.lower()

    if bruto in active_map:
        return bruto

    for alias, tag in active_map.items():
        if tag.lower() == model_name_lower:
            return alias

    resolved = _resolve_heuristic(model_name_lower)
    if resolved is not None:
        return resolved
    return DEFAULT_LOCAL_ALIAS


def names_local_engine(requested_model: str | None, model_map: dict[str, str] | None = None) -> bool:
    """Identifica se o chamador pinou um motor Ollama explicito (sem substituicao silenciosa)."""
    if not requested_model:
        return False
    active_map = OLLAMA_MODEL_MAP if model_map is None else model_map
    candidate = requested_model.strip().lower()
    if ":" in candidate:
        return True
    return candidate in {value.lower() for value in active_map.values()}


@dataclass(frozen=True)
class RoutePlan:
    """Plano imutavel de roteamento hibrido para uma requisicao."""

    primary_alias: str
    local_failover_alias: str | None
    cloud_model: str
    local_only: bool
    multimodal_transversal: bool


def resolve_route_plan(
    requested_model: str | None,
    *,
    has_multimodal: bool = False,
    model_map: dict[str, str] | None = None,
) -> RoutePlan:
    """Constroi o plano de execucao: rota multimodal transversal e failover local para e4b."""
    primary = normalize_model(requested_model, model_map=model_map)
    local_only = names_local_engine(requested_model, model_map=model_map)
    multimodal_transversal = False

    if has_multimodal and not local_only and primary not in MULTIMODAL_CAPABLE_ALIASES:
        primary = MULTIMODAL_TRANSVERSAL_ALIAS
        multimodal_transversal = True

    local_failover: str | None = None
    if not local_only and primary not in {"31b_cloud", LOCAL_FAILOVER_ALIAS}:
        local_failover = LOCAL_FAILOVER_ALIAS

    cloud_model = CLOUD_MODEL_MAP.get(primary, "gemma-4-31b-it")
    return RoutePlan(
        primary_alias=primary,
        local_failover_alias=local_failover,
        cloud_model=cloud_model,
        local_only=local_only,
        multimodal_transversal=multimodal_transversal,
    )
