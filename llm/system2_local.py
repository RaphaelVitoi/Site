"""System-2 local: roteador de modelos open-source via Ollama + fallback cloud.

Camada generativa que complementa a cascata System-1
(``llm/gemini_decisions.decide_s1``): quando a decisao exige geracao de
texto/JSON estruturado, este modulo escolhe o melhor motor disponivel:

  1. **Local-first**: Ollama (``data/ollama_models.json`` e a fonte unica de
     aliases) com tiers calibrados para o hardware medido
     (i9-9900K / 32GB RAM / NVIDIA GeForce GTX 1060 6GB CUDA 12.4 sm_61 /
     Vulkan0, 5.1 GiB livres + Intel UHD 630 Split-VRAM) e llama.cpp 1.0 (b12651).
  2. **Fallback cloud**: ``gemini-3.5-flash-lite`` via ``llm/gemini.py``
     (pool ``gemini_pool_manager``) quando o Ollama esta offline, o modelo
     nao cabe na RAM ou a chamada local falha.

Tiers System-2 (defaults, sobrescreviveis por env ``CHICO_S2_*_MODEL``):
  - ``fast``      -> ``qwen3.5:4b``      (~3.3GB, resposta imediata)
  - ``balanced``  -> ``qwen2.5-coder:7b-instruct-q5_K_M`` (~5.4GB)
  - ``deep``      -> ``qwen3.8:27b``     (~17GB, reasoning pesado offline)
  - ``code``      -> ``qwen-code-surgical:latest`` (finetune do projeto)
  - ``tool``      -> ``functiongemma:270m`` (~0.3GB, tool calling local)
  - ``distilled`` -> ``gemma4:e4b`` (~4.6-6.6GB / router draft-mtp Q4_0)
  - ``moe``       -> ``qwen3.6-35b-a3b-mtp`` via router llama.cpp :9931 /
                     llama-swap :8080 (fallback Ollama ``deep`` -> Flash-Lite)

Invariantes:
  - zero dependencias novas (urllib + psutil + json stdlib);
  - proveniencia explicita em ``meta``: engine local|cloud, fallback_used;
  - nunca loga conteudo de prompt nem chaves.
"""

from __future__ import annotations

import asyncio
import http.client
import json
import logging
import os
from pathlib import Path
import threading
import time
from typing import Any
import urllib.parse
import urllib.request

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OLLAMA_MANIFEST = PROJECT_ROOT / "data" / "ollama_models.json"
DEFAULT_OLLAMA_BASE = "http://127.0.0.1:11434"
DEFAULT_LLAMA_BASE = "http://127.0.0.1:9931"  # llama.cpp 1.0 (b12651) Router Nativo (llama-swap legado em :8080)
DEFAULT_GEMMA_PROXY_BASE = "http://127.0.0.1:17043"

_LLAMA_ROUTER_ALIASES: dict[str, str] = {
    "qwen3.6-35b-a3b-mtp": "Qwen3.6-35B-A3B-MTP-UD-Q4_K_XL",
    "qwen3.6-35b-a3b-eagle3": "Qwen3.6-35B-A3B-Eagle3Draft-Q5_K_M",
    "gemma4:e4b": "Gemma-4-E4B-Uncensored-HauhauCS-Aggressive-Q8_K_P",
    "gemma4:e4b-distilled": "ggml-org/gemma-4-E4B-it-GGUF:Q4_0",
    "gemma4:e2b": "ggml-org/gemma-4-E2B-it-GGUF:Q8_0",
    "gemma4:v2": "gemma4-v2-Q3_K_M",
    "gemma4:12b": "gemma-4-12b-it-Q5_K_S",
    "gemma4:12b-qat": "gemma-4-12b-it-Q5_K_S",
    "qwen2.5-coder:1.5b": "qwen2.5-coder-1.5b-q8_0",
    "qwen2.5-coder:1.5b-instruct": "ggml-org/Qwen2.5-Coder-1.5B-Instruct-Q8_0-GGUF:Q8_0",
    "gpt-oss:20b": "ggml-org/gpt-oss-20b-GGUF:MXFP4",
    "lfm3-omni:2b": "ggml-org/LFM3-Omni-2B-GGUF:Q4_K_M",
    "ai9stars:3b": "ai9stars_G9v3-3B-Q4_K_M",
    "minicpm5:1b": "MiniCPM5-1B-Q4_K_M",
    "ling:3b": "Ling-3.0-tiny-Q4_K_M",
}
_LLAMA_MODEL_CACHE: dict[str, list[str]] = {}
OLLAMA_TIMEOUT_S = float(os.environ.get("CHICO_S2_TIMEOUT_S", "120"))
_CONTENT_TYPE_JSON = "application/json"

SYSTEM2_TIERS: dict[str, str] = {
    "fast": "qwen3_5_4b",
    "balanced": "qwen_coder_7b_q5",
    "deep": "qwen3_8_27b",
    "code": "qwen_code_surgical",
    "tool": "functiongemma_270m",
    "distilled": "e4b",
    "moe": "qwen3.6-35b-a3b-mtp",
    # Gate explicito: promover para qwen3_5_4b (ou tag destilada/quantizada)
    # somente apos auditoria + Modelfile + destilacao/quantizacao; override via CHICO_S2_EDGE_MODEL.
    "edge": "12b",
    "translate": "translategemma_4b",
}

_TIER_ENV: dict[str, str] = {
    "fast": "CHICO_S2_FAST_MODEL",
    "balanced": "CHICO_S2_BALANCED_MODEL",
    "deep": "CHICO_S2_DEEP_MODEL",
    "code": "CHICO_S2_CODE_MODEL",
    "tool": "CHICO_S2_TOOL_MODEL",
    "distilled": "CHICO_S2_DISTILLED_MODEL",
    "moe": "CHICO_S2_MOE_MODEL",
    "edge": "CHICO_S2_EDGE_MODEL",
    "translate": "CHICO_S2_TRANSLATE_MODEL",
}


def _load_manifest_aliases() -> dict[str, str]:
    try:
        with OLLAMA_MANIFEST.open(encoding="utf-8") as fh:
            data = json.load(fh)
        return {m["alias"]: m["tag"] for m in data.get("models", []) if m.get("alias") and m.get("tag")}
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        return {}


_MANIFEST_ALIASES: dict[str, str] = _load_manifest_aliases()


def _load_manifest_sizes() -> dict[str, float]:
    """Mapa ``tag -> size_gb`` do manifesto Ollama (para checagem de RAM)."""
    try:
        with OLLAMA_MANIFEST.open(encoding="utf-8") as fh:
            data = json.load(fh)
        return {
            str(m["tag"]): float(m["size_gb"])
            for m in data.get("models", [])
            if m.get("tag") and isinstance(m.get("size_gb"), (int, float))
        }
    except (OSError, KeyError, TypeError, ValueError):
        return {}


_MANIFEST_SIZES: dict[str, float] = _load_manifest_sizes()

# O modelo em RAM exige folga para KV cache, ctx (num_ctx=8192) e SO:
# size_gb * headroom <= RAM disponivel no momento da decisao.
_OLLAMA_RAM_HEADROOM = 1.4

_FLASH_LITE_MODEL = "gemini-3.5-flash-lite"


def _available_ram_gb() -> float | None:
    """RAM disponivel AGORA via psutil; ``None`` quando a telemetria falha.

    ``None`` e sentinela de "nao sei" -- distinto de ``0.0``, que e uma leitura
    valida de RAM esgotada e deve reprovar o modelo.
    """
    try:
        import psutil  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        return psutil.virtual_memory().available / (1024**3)
    except Exception as e:  # pylint: disable=broad-except
        logger.debug("[system2] psutil indisponivel para available: %s", e)
        return None


def _ollama_ps_models() -> list[dict[str, Any]]:
    """Modelos carregados no Ollama (``/api/ps``); ``[]`` quando indisponivel."""
    try:
        req = urllib.request.Request(f"{_ollama_base()}/api/ps")  # noqa: S310 - endpoint loopback local (Ollama)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
        with urllib.request.urlopen(req, timeout=3.0) as resp:  # noqa: S310 - endpoint loopback local (Ollama)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
            body = json.loads(resp.read().decode("utf-8"))
    except (OSError, ValueError):
        return []
    return [e for e in body.get("models") or [] if isinstance(e, dict)]


def _ollama_model_loaded(model: str) -> bool:
    """True quando o modelo ja consta como carregado no Ollama (``/api/ps``)."""
    return any(model in (e.get("name"), e.get("model")) for e in _ollama_ps_models())


def _reclaimable_ram_gb(loaded: list[dict[str, Any]], exclude: str) -> float:
    """RAM ocupada por OUTROS modelos carregados -- recuperavel via eviction."""
    total = 0.0
    for entry in loaded:
        name = str(entry.get("name") or entry.get("model") or "")
        if name == exclude:
            continue
        size_b = entry.get("size")
        if not isinstance(size_b, (int, float)):
            continue
        vram_b = entry.get("size_vram")
        total += max(0.0, float(size_b) - float(vram_b or 0.0)) / (1024**3)
    return round(total, 1)


def _vram_total_gb() -> float:
    """VRAM total do dispositivo (teto otimista de offload do Ollama)."""
    try:
        return float(hardware_snapshot().get("vram_gb") or 0.0)
    except Exception:  # pylint: disable=broad-except
        return 0.0


def model_fits_device(model: str) -> bool:
    """Wrapper publico de admissao RAM+VRAM para consumidores locais (gemma_local/S2)."""
    return _ollama_model_fits_ram(model)


def _ollama_model_fits_ram(model: str) -> bool:
    """True quando o modelo provavelmente cabe na memoria do dispositivo.

    Usada a memoria disponivel atual (nao o total do snapshot). Um modelo ja
    carregado retorna True -- seu consumo ja esta debitado do ``available``.
    Alem da RAM, soma a memoria recuperavel de outros modelos ociosos
    (``/api/ps``: o Ollama os despeja para abrir espaco) e, na faixa em que so
    a VRAM total cobriria, delega a admissao ao proprio Ollama (offload
    parcial). Sem ``size_gb`` no manifesto ou sem telemetria de RAM, mantem a
    tentativa -- nao bloqueia hosts sem medicao.
    """
    size_gb = _MANIFEST_SIZES.get(model)
    avail_gb = _available_ram_gb()
    if not size_gb or avail_gb is None:
        return True
    loaded = _ollama_ps_models()
    if any(model in (e.get("name"), e.get("model")) for e in loaded):
        return True
    needed = size_gb * _OLLAMA_RAM_HEADROOM
    reclaimable = _reclaimable_ram_gb(loaded, exclude=model)
    if needed <= avail_gb + reclaimable:
        return True
    vram_gb = _vram_total_gb()
    return bool(vram_gb) and needed <= avail_gb + reclaimable + vram_gb


def resolve_model(alias_or_tag: str) -> str:
    """Resolve alias do manifesto para a tag Ollama concreta."""
    cleaned = (alias_or_tag or "").strip()
    if not cleaned:
        return ""
    if cleaned in _MANIFEST_ALIASES:
        return _MANIFEST_ALIASES[cleaned]
    normalized = cleaned.replace("_", "-").lower()
    for alias, tag in _MANIFEST_ALIASES.items():
        if alias.replace("_", "-").lower() == normalized:
            return tag
    return cleaned  # assume que ja e uma tag valida


def tier_model(tier: str = "fast") -> str:
    """Devolve a tag Ollama do tier (env override > manifesto > literal)."""
    tier_key = (tier or "fast").strip().lower()
    env_override = os.environ.get(_TIER_ENV.get(tier_key, ""), "").strip()
    if env_override:
        return resolve_model(env_override)
    alias = SYSTEM2_TIERS.get(tier_key, SYSTEM2_TIERS["fast"])
    return resolve_model(alias)


_HW_CACHE: dict[str, Any] | None = None


def _probe_ram_gb(snap: dict[str, Any]) -> None:
    try:
        import psutil  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        snap["ram_gb"] = round(psutil.virtual_memory().total / (1024**3), 1)
    except Exception as e:  # pylint: disable=broad-except
        logger.debug("[system2] psutil indisponivel: %s", e)


def _probe_vram_windows(snap: dict[str, Any]) -> None:
    """VRAM real via registro (WMI AdapterRAM satura em ~4GB em GPUs de 8GB)."""
    if os.name != "nt":
        return
    try:
        import winreg  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        base = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base) as cls:
            idx = 0
            while True:
                try:
                    sub = winreg.EnumKey(cls, idx)
                    idx += 1
                except OSError:
                    break
                _probe_gpu_device(cls, sub, snap)
    except Exception as e:  # pylint: disable=broad-except
        logger.debug("[system2] leitura VRAM falhou: %s", e)


def _probe_gpu_device(cls: Any, sub: str, snap: dict[str, Any]) -> None:
    import winreg  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    try:
        with winreg.OpenKey(cls, sub) as dev:
            try:
                mem, _ = winreg.QueryValueEx(dev, "HardwareInformation.qwMemorySize")
            except OSError:
                return
            if not mem:
                return
            gb = float(mem) / (1024**3)
            if gb <= snap["vram_gb"]:
                return
            snap["vram_gb"] = round(gb, 1)
            try:
                snap["gpu_name"], _ = winreg.QueryValueEx(dev, "DriverDesc")
            except OSError:
                snap["gpu_name"] = snap["gpu_name"] or ""
    except (OSError, TypeError, ValueError):
        return


def hardware_snapshot() -> dict[str, Any]:
    """Snapshot de hardware relevante ao roteamento local (cache por processo)."""
    global _HW_CACHE  # noqa: PLW0603
    if _HW_CACHE is not None:
        return _HW_CACHE
    snap: dict[str, Any] = {
        "cpu_threads": os.cpu_count() or 0,
        "ram_gb": 0.0,
        "vram_gb": 0.0,
        "gpu_name": "",
    }
    _probe_ram_gb(snap)
    _probe_vram_windows(snap)
    _HW_CACHE = snap
    return snap


def _ollama_base() -> str:
    return (os.environ.get("OLLAMA_API_BASE") or DEFAULT_OLLAMA_BASE).rstrip("/")


def ollama_online(timeout_s: float = 3.0) -> bool:
    """Health-check rapido do daemon Ollama."""
    try:
        req = urllib.request.Request(f"{_ollama_base()}/api/tags")  # noqa: S310 - endpoint loopback local (Ollama/llama-swap)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:  # noqa: S310 - endpoint loopback local (Ollama/llama-swap)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
            return resp.status == 200
    except OSError:
        return False


def _loopback_http(
    method: str,
    url: str,
    body: bytes | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 5.0,
) -> tuple[int, bytes]:
    """Requisicao HTTP sincrona sobre loopback via ``http.client``."""
    parsed = urllib.parse.urlsplit(url)
    host = parsed.hostname or "127.0.0.1"
    port = parsed.port or 80
    path = parsed.path or "/"
    if parsed.query:
        path = f"{path}?{parsed.query}"
    conn = http.client.HTTPConnection(host, port, timeout=timeout)
    try:
        conn.request(method, path, body=body, headers=headers or {})
        resp = conn.getresponse()
        return resp.status, resp.read()
    finally:
        conn.close()


def _gemma_proxy_base() -> str:
    return (os.environ.get("CHICO_GEMMA_PROXY_BASE") or DEFAULT_GEMMA_PROXY_BASE).rstrip("/")


def edge_proxy_online(timeout_s: float = 2.0) -> bool:
    """Health-check do gateway Gemma SOTA (:17043/health)."""
    try:
        status, raw = _loopback_http("GET", f"{_gemma_proxy_base()}/health", timeout=timeout_s)
        if status != 200:
            return False
        body = json.loads(raw.decode("utf-8"))
        return body.get("health") == "ok" or "Operacional" in str(body.get("status", ""))
    except (OSError, ValueError, http.client.HTTPException):
        return False


def _llama_base() -> str:
    env_url = (os.environ.get("CHICO_LLAMA_API_BASE") or os.environ.get("LLAMA_SERVER_URL") or "").strip()
    if env_url:
        return env_url.rstrip("/")
    return DEFAULT_LLAMA_BASE


def _match_cached_llama_model(cached: list[str], cleaned: str) -> str | None:
    """Faz correspondencia exata, case-insensitive, por alias ou normalizada no cache local."""
    if cleaned in cached:
        return cleaned
    cleaned_lower = cleaned.lower()
    for candidate in cached:
        if candidate.lower() == cleaned_lower:
            return candidate
    alias_target = _LLAMA_ROUTER_ALIASES.get(cleaned)
    if alias_target and alias_target in cached:
        return alias_target
    norm_req = cleaned_lower.replace("-", "").replace("_", "").replace(":", "")
    if not norm_req:
        return None
    for candidate in cached:
        norm_cand = candidate.lower().replace("-", "").replace("_", "").replace(":", "")
        if norm_req in norm_cand:
            return candidate
    return None


def _resolve_llama_router_model(base: str, requested_model: str) -> str:
    """Resolve alias System-2 para o ID concreto exposto pelo router llama.cpp (:9931)."""
    cleaned = (requested_model or "").strip()
    if not cleaned:
        return cleaned
    cached = _LLAMA_MODEL_CACHE.get(base)
    if cached:
        matched = _match_cached_llama_model(cached, cleaned)
        if matched is not None:
            return matched
    if ":9931" in base or base == DEFAULT_LLAMA_BASE:
        return _LLAMA_ROUTER_ALIASES.get(cleaned, cleaned)
    return cleaned


def llama_server_online(timeout_s: float = 3.0) -> bool:
    """Health-check do router llama.cpp (:9931) ou llama-swap legado (:8080)."""
    base = _llama_base()
    try:
        req = urllib.request.Request(f"{base}/v1/models")  # noqa: S310 - endpoint loopback local (Ollama/llama-swap)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:  # noqa: S310 - endpoint loopback local (Ollama/llama-swap)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
            if resp.status != 200:
                return False
            body = json.loads(resp.read().decode("utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    models = body.get("data") or []
    ids = [str(m.get("id", "")) for m in models if isinstance(m, dict) and m.get("id")]
    _LLAMA_MODEL_CACHE[base] = ids
    return any("qwen" in mid.lower() or "gemma" in mid.lower() for mid in ids)


def _llama_generate(
    model: str,
    prompt: str,
    system: str,
    json_mode: bool,
    timeout_s: float,
) -> tuple[str, dict[str, Any]]:
    """Chamada sincrona a /v1/chat/completions do llama-server."""
    base = _llama_base()
    wire_model = _resolve_llama_router_model(base, model)
    messages: list[dict[str, str]] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    payload: dict[str, Any] = {
        "model": wire_model,
        "messages": messages,
        "stream": False,
        "temperature": 0.4,
        "max_tokens": 2048,
    }
    if json_mode:
        payload["response_format"] = {"type": "json_object"}
    req = urllib.request.Request(  # noqa: S310 - endpoint loopback local (Ollama/llama-swap)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
        f"{base}/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": _CONTENT_TYPE_JSON},
        method="POST",
    )
    inicio = time.perf_counter()
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:  # noqa: S310 - endpoint loopback local (Ollama/llama-swap)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
        body = json.loads(resp.read().decode("utf-8"))
    latency_ms = (time.perf_counter() - inicio) * 1000.0
    choices = body.get("choices") or []
    text = str((choices[0].get("message") or {}).get("content") or "") if choices else ""
    usage = body.get("usage") or {}
    meta: dict[str, Any] = {
        "engine": "llama-cpp-vulkan",
        "model": model,
        "latency_ms": round(latency_ms, 1),
        "completion_tokens": usage.get("completion_tokens"),
        "fallback_used": False,
    }
    if wire_model != model:
        meta["resolved_model"] = wire_model
    return text, meta


def _ollama_generate(
    model: str,
    prompt: str,
    system: str,
    json_mode: bool,
    timeout_s: float,
) -> tuple[str, dict[str, Any]]:
    """Chamada sincrona a /api/generate do Ollama."""
    options: dict[str, Any] = {"num_ctx": 8192, "temperature": 0.4}
    payload: dict[str, Any] = {
        "model": model,
        "prompt": prompt,
        "system": system,
        "stream": False,
        "options": options,
    }
    if json_mode:
        payload["format"] = "json"
    req = urllib.request.Request(  # noqa: S310 - endpoint loopback local (Ollama/llama-swap)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
        f"{_ollama_base()}/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": _CONTENT_TYPE_JSON},
        method="POST",
    )
    inicio = time.perf_counter()
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:  # noqa: S310 - endpoint loopback local (Ollama/llama-swap)  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
        body = json.loads(resp.read().decode("utf-8"))
    latency_ms = (time.perf_counter() - inicio) * 1000.0
    text = str(body.get("response") or "")
    if not text.strip():
        raise RuntimeError(f"[system2] Ollama devolveu 'response' vazio para {model}.")
    meta = {
        "engine": "ollama-local",
        "model": model,
        "latency_ms": round(latency_ms, 1),
        "eval_count": body.get("eval_count"),
        "fallback_used": False,
    }
    return text, meta


_FALLBACK_LOOP: asyncio.AbstractEventLoop | None = None
_FALLBACK_LOOP_GUARD = threading.Lock()


def _shared_fallback_loop() -> asyncio.AbstractEventLoop:
    """Loop dedicado e unico para as chamadas Gemini do fallback System-2.

    ``llm/gemini_pool`` e ``llm/rate_limit`` usam ``asyncio.Lock``/``Semaphore``
    de modulo: um ``asyncio.run`` por chamada criava loops distintos que
    disputavam esses locks. Um unico loop em thread daemon isola o estado
    assincrono compartilhado.
    """
    global _FALLBACK_LOOP  # noqa: PLW0603
    with _FALLBACK_LOOP_GUARD:
        if _FALLBACK_LOOP is None or _FALLBACK_LOOP.is_closed():
            _FALLBACK_LOOP = asyncio.new_event_loop()
            threading.Thread(
                target=_FALLBACK_LOOP.run_forever,
                name="system2-gemini-loop",
                daemon=True,
            ).start()
        return _FALLBACK_LOOP


def _flash_lite_fallback(
    prompt: str,
    system: str,
    json_mode: bool,
) -> tuple[str, dict[str, Any]]:
    """Fallback cloud: gemini-3.5-flash-lite via pool existente (loop compartilhado)."""

    async def _run() -> tuple[str, dict]:
        from llm.client import complete as fleuma_complete  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        resp = await fleuma_complete(
            prompt,
            system,
            tier_order=("gemini",),
            gemini_group="gemini_flash_lite",
            require_json=json_mode,
        )
        return resp.text, resp.usage

    inicio = time.perf_counter()
    future = asyncio.run_coroutine_threadsafe(_run(), _shared_fallback_loop())
    try:
        text, raw_meta = future.result(timeout=90)
    except Exception:
        future.cancel()
        raise
    latency_ms = (time.perf_counter() - inicio) * 1000.0
    meta = dict(raw_meta) if isinstance(raw_meta, dict) else {}
    meta.update(
        {
            "engine": _FLASH_LITE_MODEL,
            "model": _FLASH_LITE_MODEL,
            "latency_ms": round(latency_ms, 1),
            "fallback_used": True,
        }
    )
    return text, meta


def _try_moe_local(
    model: str,
    prompt: str,
    system: str,
    json_mode: bool,
    timeout: float,
    meta_base: dict[str, Any],
) -> tuple[str, dict[str, Any]] | None:
    """Caminho tier ``moe``: llama-swap/llama-server -> Ollama deep degradado."""
    if llama_server_online():
        try:
            text, meta = _llama_generate(model, prompt, system, json_mode, timeout)
            meta.update(meta_base)
            return text, meta
        except Exception as e:  # pylint: disable=broad-except
            logger.warning("[system2] llama-server falhou para %s: %s", model, e)
    deep_model = tier_model("deep")
    if not _ollama_model_fits_ram(deep_model):
        logger.info("[system2] deep (%s) nao cabe na RAM disponivel; sem degradacao Ollama.", deep_model)
        return None
    if ollama_online():
        try:
            text, meta = _ollama_generate(deep_model, prompt, system, json_mode, timeout)
            meta.update(meta_base)
            meta["model"] = deep_model
            meta["degraded_from"] = "llama-cpp-vulkan"
            return text, meta
        except Exception as e:  # pylint: disable=broad-except
            logger.warning("[system2] Ollama deep falhou: %s", e)
    return None


def _try_ollama_local(
    model: str,
    prompt: str,
    system: str,
    json_mode: bool,
    timeout: float,
    meta_base: dict[str, Any],
) -> tuple[str, dict[str, Any]] | None:
    if not _ollama_model_fits_ram(model):
        logger.info("[system2] %s nao cabe na RAM disponivel; escalando para fallback.", model)
        return None
    if not ollama_online():
        return None
    try:
        text, meta = _ollama_generate(model, prompt, system, json_mode, timeout)
        meta.update(meta_base)
        return text, meta
    except Exception as e:  # pylint: disable=broad-except
        logger.warning("[system2] Ollama falhou para %s: %s", model, e)
        return None


def _invoke_edge_proxy_http(
    model: str,
    prompt: str,
    system: str,
    json_mode: bool,
    timeout: float,
    auth_token: str,
    meta_base: dict[str, Any],
) -> tuple[str, dict[str, Any]] | None:
    payload: dict[str, Any] = {
        "prompt": prompt,
        "system_prompt": system,
        "model": model,
        "max_tokens": 2048,
    }
    if json_mode:
        payload["response_format"] = {"type": "json_object"}
    inicio = time.perf_counter()
    try:
        status, raw = _loopback_http(
            "POST",
            f"{_gemma_proxy_base()}/generate",
            body=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": _CONTENT_TYPE_JSON, "X-Vitoi-Auth": auth_token},
            timeout=timeout,
        )
        if status != 200:
            raise RuntimeError(f"HTTP {status} do proxy :17043")
        text = raw.decode("utf-8")
        if text.strip():
            meta = {
                **meta_base,
                "engine": "gemma-edge-proxy",
                "model": model,
                "latency_ms": round((time.perf_counter() - inicio) * 1000.0, 1),
                "fallback_used": False,
            }
            return text, meta
    except Exception as e:  # pylint: disable=broad-except
        logger.warning("[system2] edge proxy :17043 falhou para %s: %s", model, e)
    return None


def _try_edge_proxy_local(
    model: str,
    prompt: str,
    system: str,
    json_mode: bool,
    timeout: float,
    meta_base: dict[str, Any],
) -> tuple[str, dict[str, Any]] | None:
    """Caminho tier ``edge``: Gemma Edge Proxy (:17043) -> Ollama local."""
    auth_token = os.environ.get("API_SECRET_TOKEN") or os.environ.get("VITOI_AUTH_TOKEN")
    if auth_token and _ollama_model_fits_ram(model) and edge_proxy_online():
        proxied = _invoke_edge_proxy_http(model, prompt, system, json_mode, timeout, auth_token, meta_base)
        if proxied is not None:
            return proxied
    direct = _try_ollama_local(model, prompt, system, json_mode, timeout, meta_base)
    if direct is not None:
        return direct
    if model != "e4b":
        logger.warning("[system2] edge %s indisponivel localmente; failover local para e4b.", model)
        failover = _try_ollama_local("e4b", prompt, system, json_mode, timeout, meta_base)
        if failover is not None:
            text_fb, meta_fb = failover
            meta_fb["fallback_used"] = True
            meta_fb["local_failover_from"] = model
            return text_fb, meta_fb
    return None


def system2_generate(
    prompt: str,
    system: str = "",
    tier: str = "fast",
    json_mode: bool = False,
    prefer_local: bool = True,
    allow_cloud_fallback: bool = True,
    timeout_s: float | None = None,
) -> tuple[str, dict[str, Any]]:
    """Gera texto via System-2: Ollama local primeiro, Flash-Lite cloud como fallback.

    Retorna ``(texto, meta)`` onde ``meta`` carrega engine efetiva,
    modelo, latencia e ``fallback_used`` -- proveniencia obrigatoria.
    """
    hw = hardware_snapshot()
    tier_key = (tier or "fast").strip().lower()
    model = tier_model(tier_key)
    timeout = timeout_s if timeout_s is not None else OLLAMA_TIMEOUT_S
    meta_base: dict[str, Any] = {"tier": tier_key, "requested_model": model, "hardware": hw}

    if prefer_local:
        if tier_key == "moe":
            local = _try_moe_local(model, prompt, system, json_mode, timeout, meta_base)
        elif tier_key == "edge":
            local = _try_edge_proxy_local(model, prompt, system, json_mode, timeout, meta_base)
        else:
            local = _try_ollama_local(model, prompt, system, json_mode, timeout, meta_base)
        if local is not None:
            return local

    if not allow_cloud_fallback:
        return "", {
            **meta_base,
            "engine": "none",
            "error": "local-unavailable-no-cloud-fallback",
            "fallback_used": False,
        }

    try:
        text, meta = _flash_lite_fallback(prompt, system, json_mode)
        meta.setdefault("engine", _FLASH_LITE_MODEL)
        meta.update(meta_base)
        meta["fallback_used"] = True
        return text, meta
    except Exception as e:  # pylint: disable=broad-except
        logger.warning("[system2] fallback cloud tambem falhou: %s", e)
        return "", {**meta_base, "engine": "none", "error": str(e)[:200], "fallback_used": True}


def _open_http_request(request: urllib.request.Request, timeout_s: float) -> Any:
    """Abre somente destinos HTTP(S), rejeitando esquemas como file: e customizados."""
    parsed = urllib.parse.urlsplit(request.full_url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("Local tool endpoint must use an absolute HTTP(S) URL")
    # O esquema e a autoridade sao validados acima; o endpoint e configurado pelo operador.
    return urllib.request.urlopen(request, timeout=timeout_s)  # noqa: S310  # Record-Id: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351


def _tool_call_messages(prompt: str, system: str) -> list[dict[str, Any]]:
    messages: list[dict[str, Any]] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    return messages


def _request_tool_engine(
    base_url: str,
    path: str,
    payload: dict[str, Any],
    headers: dict[str, str],
    timeout_s: float,
) -> dict[str, Any]:
    url = f"{base_url}{path}"
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("Local tool endpoint must use an absolute HTTP(S) URL")
    request = urllib.request.Request(  # noqa: S310 - validated HTTP(S)  # Record-Id: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with _open_http_request(request, timeout_s) as response:
        data = json.loads(response.read().decode("utf-8"))
    return data if isinstance(data, dict) else {}


def _dispatch_ollama_tool_call(
    messages: list[dict[str, Any]], tools: list[dict[str, Any]], model: str, timeout_s: float
) -> tuple[list[dict[str, Any]], str]:
    payload = {
        "model": model,
        "messages": messages,
        "tools": tools,
        "stream": False,
        "keep_alive": "15m",
        "options": {"num_ctx": 4096, "temperature": 0.1},
    }
    data = _request_tool_engine(_ollama_base(), "/api/chat", payload, {"Content-Type": _CONTENT_TYPE_JSON}, timeout_s)
    message = data.get("message")
    message = message if isinstance(message, dict) else {}
    calls = message.get("tool_calls")
    return (calls if isinstance(calls, list) else [], str(message.get("content", "")))


def _dispatch_llama_tool_call(
    messages: list[dict[str, Any]], tools: list[dict[str, Any]], timeout_s: float
) -> tuple[list[dict[str, Any]], str]:
    model = "ai9stars_G9v3-3B-Q4_K_M"
    payload = {
        "model": model,
        "messages": messages,
        "tools": tools,
        "tool_choice": "auto",
        "stream": False,
        "temperature": 0.1,
        "max_tokens": 512,
    }
    data = _request_tool_engine(
        _llama_base(),
        "/v1/chat/completions",
        payload,
        {"Content-Type": _CONTENT_TYPE_JSON, "Authorization": "Bearer local"},
        timeout_s,
    )
    choices = data.get("choices")
    first_choice = choices[0] if isinstance(choices, list) and choices else {}
    message = first_choice.get("message") if isinstance(first_choice, dict) else {}
    message = message if isinstance(message, dict) else {}
    calls = message.get("tool_calls")
    return (calls if isinstance(calls, list) else [], str(message.get("content") or ""))


def _tool_call_result(
    calls: list[dict[str, Any]], content: str, engine: str, model: str, fallback: bool, started: float
) -> dict[str, Any]:
    return {
        "tool_calls": calls,
        "content": content,
        "meta": {
            "engine": engine,
            "model": model,
            "fallback_used": fallback,
            "latency_ms": round((time.perf_counter() - started) * 1000.0, 1),
        },
    }


def dispatch_local_tool_call(
    prompt: str,
    tools: list[dict[str, Any]],
    *,
    system: str = "",
    timeout_s: float = 15.0,
) -> dict[str, Any]:
    """Despacha chamadas de ferramenta por Ollama, com fallback em llama.cpp."""
    started = time.perf_counter()
    model = tier_model("tool")
    messages = _tool_call_messages(prompt, system)

    if ollama_online():
        try:
            calls, content = _dispatch_ollama_tool_call(messages, tools, model, timeout_s)
            return _tool_call_result(calls, content, "ollama-functiongemma", model, False, started)
        except Exception as exc:  # pylint: disable=broad-except
            logger.debug("[system2] FunctionGemma falhou (%s); tentando router llama.cpp.", exc)

    if llama_server_online():
        llama_model = "ai9stars_G9v3-3B-Q4_K_M"
        try:
            calls, content = _dispatch_llama_tool_call(messages, tools, timeout_s)
            return _tool_call_result(calls, content, "llama-cpp-tool-fallback", llama_model, True, started)
        except Exception as exc:  # pylint: disable=broad-except
            logger.debug("[system2] fallback tool llama.cpp falhou (%s).", exc)

    result = _tool_call_result([], "", "none", model, True, started)
    result["meta"]["error"] = "local-tool-engines-offline"
    return result
