"""Cliente LLM assincrono enxuto de 3 niveis (Fleuma [Vermelho] / Site).

Cascata zero-daemon com isolamento de cota por chave, modelo e projeto GCP:
  1. ``local``:      GPU local Ollama (:11434) com fail-fast de conexao (2.5s);
  2. ``gemini``:     Gemini Flash-Lite (3.5-flash-lite / 3.8-flash) ou Decision (x-goog-api-key);
  3. ``openrouter``: OpenRouter Tier 3/4 (ou tier explicito) com rotacao adaptativa.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
import os
import re
import time
from typing import Any, Literal

import aiohttp

from llm.key_pool import UnifiedKeyPool, get_key_pool
from llm.session import get_global_http_session, make_client_timeout

TierName = Literal["local", "gemini", "openrouter"]
TransportFn = Callable[..., Awaitable[tuple[str, dict[str, Any]]]]

DEFAULT_LOCAL_OLLAMA_URL = "http://127.0.0.1:11434"
DEFAULT_LOCAL_MODEL = "qwen3.5:4b"
# Teto do tier local dentro da cascata: o qwen3.5:4b mede 13-14 s num prompt de
# 12,5k chars; sem teto ele consome o no inteiro (15-20 s) e a cascata nunca
# chega ao Gemini. 6 s preserva nos pequenos e libera o restante do orcamento.
LOCAL_TIER_MAX_S = 6.0
DEFAULT_GEMINI_FAST_MODEL = "gemini-3.5-flash-lite"
DEFAULT_GEMINI_REASON_MODEL = "gemini-3.8-flash"
DEFAULT_OPENROUTER_MODEL = "google/gemma-4-31b-it:free"
OPENROUTER_CHAT_URL = "https://openrouter.ai/api/v1/chat/completions"
GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
JSON_CONTENT_TYPE = "application/json"

# Roster canonico da Equipe Fleuma (Vermelho) -- ver .claude/agents/fleuma/ e
# .agents/skills/fleuma-dispatch/SKILL.md. Os nomes legados (acus, scalpellum,
# silex, limen) foram aposentados: papel fora do roster e erro explicito, nunca
# fallback silencioso para outro perfil.
#   phlegma  (V1 contencao)   -> decisao/arbitragem: Gemini -> OpenRouter T4 -> local
#   scintilla(V2 foco)        -> leitura focal:        local -> Gemini -> OpenRouter T3
#   acies    (V3 rigor)       -> diagnostico:          Gemini -> OpenRouter T4 -> local
#   cauter   (V4 incisao)     -> diff cirurgico:       local -> Gemini -> OpenRouter T3
#   crux     (V5 prova)       -> prova independente:   Gemini -> OpenRouter T4 -> local
#   cinis    (V6 dissolucao)  -> devolutario leve:     local -> Gemini -> OpenRouter T3
FLEUMA_ROLE_PROFILES: dict[str, tuple[tuple[TierName, ...], str, int]] = {
    "phlegma": (("gemini", "openrouter", "local"), DEFAULT_GEMINI_FAST_MODEL, 4),
    "scintilla": (("local", "gemini", "openrouter"), DEFAULT_GEMINI_FAST_MODEL, 3),
    "acies": (("gemini", "openrouter", "local"), DEFAULT_GEMINI_FAST_MODEL, 4),
    "cauter": (("local", "gemini", "openrouter"), DEFAULT_GEMINI_FAST_MODEL, 3),
    "crux": (("gemini", "openrouter", "local"), DEFAULT_GEMINI_FAST_MODEL, 4),
    "cinis": (("local", "gemini", "openrouter"), DEFAULT_GEMINI_FAST_MODEL, 3),
}
FLEUMA_ROSTER: tuple[str, ...] = (*FLEUMA_ROLE_PROFILES,)

_RE_RETRY_AFTER = re.compile(r"retry[_-]?after\s*[=:]\s*(\d+(?:\.\d+)?)", re.IGNORECASE)
_PROJECT_QUOTA_MARKERS = (
    "resource_exhausted",
    "quota exceeded for quota metric",
    "generate_requests_per_model_per_day",
)
# Medido em 2026-12-18 com prompt real de 12,5k chars: 3.5-flash-lite responde em
# qualquer nivel (~5 s), mas 3.8-flash REJEITA 'minimal' (HTTP 400) e o default
# (high) estoura timeout. 'low' e o unico nivel explicito aceito pelos dois.
_GEMINI_LOW_THINKING_MODELS = ("gemini-3.5-flash-lite", "gemini-3.8-flash")
_GEMINI_HELIUM_PREFIX = "gemini-4-helium"


def _gemini_thinking_config(model: str, *, heavy: bool = False) -> dict[str, str] | None:
    if model.startswith(_GEMINI_HELIUM_PREFIX):
        return {"thinkingLevel": "high" if heavy else "minimal"}
    if model.startswith(_GEMINI_LOW_THINKING_MODELS):
        return {"thinkingLevel": "low"}
    return None


class ProviderCallError(RuntimeError):
    """Erro estruturado preservando HTTP status, retry_after e exaustao de projeto GCP."""

    def __init__(
        self,
        provider: str,
        status_code: int,
        message: str,
        *,
        retry_after_s: float = 0.0,
        project_exhausted: bool = False,
    ) -> None:
        super().__init__(f"[{provider}] HTTP {status_code}: {message}")
        self.provider = provider
        self.status_code = status_code
        self.retry_after_s = retry_after_s
        self.project_exhausted = project_exhausted


@dataclass(frozen=True, slots=True)
class LLMResponse:
    text: str
    provider: str
    model: str
    tier: TierName
    latency_ms: float
    key_sha8: str = ""
    usage: dict[str, Any] = field(default_factory=dict)
    attempts: int = 1


def _parse_retry_after(header_val: str | None, body: str = "") -> float:
    if header_val:
        try:
            return max(0.0, float(header_val.strip()))
        except ValueError:
            pass
    m = _RE_RETRY_AFTER.search(body)
    return float(m.group(1)) if m else 0.0


def _strip_think_tags(text: str) -> str:
    return re.sub(r"<think>.*?</think>", "", text or "", flags=re.DOTALL).strip()


def _local_chat_payload(
    model: str,
    messages: list[dict[str, str]],
    *,
    temperature: float,
    max_tokens: int,
    require_json: bool,
) -> dict[str, Any]:
    """Payload do /api/chat do Ollama.

    `think: false` e obrigatorio: o qwen3.5 gasta o teto de tokens em raciocinio
    e devolve content vazio (medido em 2026-12-18), derrubando o tier local.
    """
    payload: dict[str, Any] = {
        "model": model,
        "messages": messages,
        "stream": False,
        "think": False,
        "options": {"temperature": temperature, "num_predict": max_tokens},
    }
    if require_json:
        payload["format"] = "json"
    return payload


class FleumaLLMClient:
    """Cliente assincrono fino para Equipe Fleuma e consumidores diretos do Site."""

    def __init__(
        self,
        *,
        pool: UnifiedKeyPool | None = None,
        local_url: str | None = None,
        local_model: str | None = None,
        gemini_model: str = DEFAULT_GEMINI_FAST_MODEL,
        openrouter_model: str = DEFAULT_OPENROUTER_MODEL,
        session_factory: Callable[[], aiohttp.ClientSession] | None = None,
        transports: dict[TierName, TransportFn] | None = None,
    ) -> None:
        self.pool = pool or get_key_pool()
        self.local_url = (local_url or os.environ.get("OLLAMA_BASE_URL") or DEFAULT_LOCAL_OLLAMA_URL).rstrip("/")
        self.local_model = local_model or os.environ.get("SOTA_LOCAL_MODEL") or DEFAULT_LOCAL_MODEL
        self.gemini_model = gemini_model
        self.openrouter_model = openrouter_model
        self._session_factory = session_factory or get_global_http_session
        self._transports: dict[TierName, TransportFn] = dict(transports or {})

    async def _call_local_http(
        self,
        *,
        model: str,
        prompt: str,
        system: str,
        max_tokens: int,
        temperature: float,
        require_json: bool,
        timeout_s: float,
    ) -> tuple[str, dict[str, Any]]:
        msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
        payload = _local_chat_payload(
            model,
            msgs,
            temperature=temperature,
            max_tokens=max_tokens,
            require_json=require_json,
        )
        timeout = make_client_timeout(
            total=min(timeout_s, 30.0), connect=2.5, sock_connect=2.5, sock_read=min(timeout_s, 28.0)
        )
        try:
            async with self._session_factory().post(
                f"{self.local_url}/api/chat", json=payload, timeout=timeout
            ) as resp:
                if resp.status != 200:
                    raise ProviderCallError("local", resp.status, (await resp.text())[:200])
                data = await resp.json(content_type=None)
        except (TimeoutError, aiohttp.ClientError) as exc:
            raise ProviderCallError("local", 503, f"local offline: {type(exc).__name__}") from exc
        text = _strip_think_tags(str((data.get("message") or {}).get("content", ""))) if isinstance(data, dict) else ""
        if not text:
            raise ProviderCallError("local", 502, "empty local response")
        return text, {
            "prompt_tokens": int(data.get("prompt_eval_count", 0) or 0),
            "completion_tokens": int(data.get("eval_count", 0) or 0),
        }

    async def _call_gemini_http(
        self,
        *,
        key: str,
        model: str,
        prompt: str,
        system: str,
        max_tokens: int,
        temperature: float,
        require_json: bool,
        timeout_s: float,
    ) -> tuple[str, dict[str, Any]]:
        gen_cfg: dict[str, Any] = {"temperature": temperature, "maxOutputTokens": max_tokens}
        thinking_cfg = _gemini_thinking_config(model)
        if thinking_cfg is not None:
            gen_cfg["thinkingConfig"] = thinking_cfg
        if require_json:
            gen_cfg["responseMimeType"] = JSON_CONTENT_TYPE
        payload: dict[str, Any] = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": gen_cfg,
        }
        if system:
            payload["systemInstruction"] = {"parts": [{"text": system}]}
        headers = {"Content-Type": JSON_CONTENT_TYPE, "x-goog-api-key": key}
        timeout = make_client_timeout(total=timeout_s, connect=8.0, sock_read=timeout_s)
        try:
            async with self._session_factory().post(
                f"{GEMINI_API_BASE}/{model}:generateContent", json=payload, headers=headers, timeout=timeout
            ) as resp:
                if resp.status != 200:
                    body = await resp.text()
                    is_proj = resp.status == 429 and any(m in body.lower() for m in _PROJECT_QUOTA_MARKERS)
                    raise ProviderCallError(
                        "gemini",
                        resp.status,
                        body[:200],
                        retry_after_s=_parse_retry_after(resp.headers.get("Retry-After"), body),
                        project_exhausted=is_proj,
                    )
                data = await resp.json(content_type=None)
        except (TimeoutError, aiohttp.ClientError) as exc:
            raise ProviderCallError("gemini", 503, f"network error: {type(exc).__name__}") from exc
        cands = data.get("candidates", []) if isinstance(data, dict) else []
        parts = cands[0].get("content", {}).get("parts", []) if cands else []
        text = "".join(str(p.get("text", "")) for p in parts if isinstance(p, dict)).strip()
        if not text:
            raise ProviderCallError("gemini", 502, "empty gemini response")
        return text, (data.get("usageMetadata", {}) if isinstance(data, dict) else {})

    async def _call_openrouter_http(
        self,
        *,
        key: str,
        model: str,
        prompt: str,
        system: str,
        max_tokens: int,
        temperature: float,
        require_json: bool,
        timeout_s: float,
    ) -> tuple[str, dict[str, Any]]:
        msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
        payload: dict[str, Any] = {
            "model": model,
            "messages": msgs,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if require_json:
            payload["response_format"] = {"type": "json_object"}
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": JSON_CONTENT_TYPE,
            "HTTP-Referer": "https://github.com/RaphaelVitoi/Site",
            "X-Title": "Fleuma-Site-Client",
        }
        timeout = make_client_timeout(total=timeout_s, connect=10.0, sock_read=timeout_s)
        try:
            async with self._session_factory().post(
                OPENROUTER_CHAT_URL, json=payload, headers=headers, timeout=timeout
            ) as resp:
                if resp.status != 200:
                    body = await resp.text()
                    raise ProviderCallError(
                        "openrouter",
                        resp.status,
                        body[:200],
                        retry_after_s=_parse_retry_after(resp.headers.get("Retry-After"), body),
                    )
                data = await resp.json(content_type=None)
        except (TimeoutError, aiohttp.ClientError) as exc:
            raise ProviderCallError("openrouter", 503, f"network error: {type(exc).__name__}") from exc
        choices = data.get("choices", []) if isinstance(data, dict) else []
        text = str(choices[0].get("message", {}).get("content", "")).strip() if choices else ""
        if not text:
            raise ProviderCallError("openrouter", 502, "empty openrouter response")
        return text, (data.get("usage", {}) if isinstance(data, dict) else {})

    async def _attempt_local_tier(
        self, model: str, call_kwargs: dict[str, Any]
    ) -> tuple[LLMResponse | None, list[str]]:
        t0 = time.monotonic()
        try:
            transport = self._transports.get("local") or self._call_local_http
            kwargs: dict[str, Any] = {
                **call_kwargs,
                "timeout_s": min(float(call_kwargs.get("timeout_s", 45.0)), LOCAL_TIER_MAX_S),
            }
            text, usage = await transport(model=model, **kwargs)
        except ProviderCallError as exc:
            return None, [str(exc)]
        elapsed_ms = round((time.monotonic() - t0) * 1000.0, 1)
        return LLMResponse(text, "ollama-local", model, "local", elapsed_ms, usage=usage), []

    @staticmethod
    def _fallback_groups(tier: TierName, openrouter_tier: int, gemini_group: str) -> list[str]:
        if tier == "gemini" and gemini_group == "gemini_decision":
            return ["gemini_decision_fallback"]
        if tier == "openrouter" and openrouter_tier == 3:
            return ["openrouter_t4"]
        if tier == "openrouter" and openrouter_tier == 4:
            return ["openrouter_t3"]
        return []

    async def _attempt_keyed_tier(
        self,
        tier: TierName,
        *,
        model: str,
        group: str,
        fallback_groups: list[str],
        transport: TransportFn,
        max_key_tries: int,
        call_kwargs: dict[str, Any],
    ) -> tuple[LLMResponse | None, list[str]]:
        errs: list[str] = []
        is_gem = tier == "gemini"
        for attempt in range(1, max_key_tries + 1):
            rec = self.pool.acquire(group, model=model, fallback_groups=tuple(fallback_groups))
            if rec is None:
                errs.append(f"[{tier}] pool '{group}' sem chaves saudaveis")
                return None, errs
            t0 = time.monotonic()
            try:
                text, usage = await transport(key=rec.key, model=model, **call_kwargs)
                elapsed_ms = round((time.monotonic() - t0) * 1000.0, 1)
                self.pool.mark_success(rec.key, latency_ms=elapsed_ms, model=model)
                return (
                    LLMResponse(
                        text,
                        tier,
                        model,
                        tier,
                        elapsed_ms,
                        key_sha8=rec.sha8,
                        usage=usage,
                        attempts=attempt,
                    ),
                    errs,
                )
            except ProviderCallError as exc:
                self.pool.mark_failure(
                    rec.key,
                    status_code=exc.status_code,
                    retry_after_s=exc.retry_after_s,
                    model=model,
                    project_scope=is_gem and exc.project_exhausted,
                )
                errs.append(str(exc))
                if (is_gem and exc.project_exhausted) or (tier == "openrouter" and exc.status_code == 404):
                    return None, errs
        return None, errs

    async def _attempt_tier(
        self,
        tier: TierName,
        *,
        model: str,
        openrouter_tier: int,
        gemini_group: str,
        max_key_tries: int,
        call_kwargs: dict[str, Any],
    ) -> tuple[LLMResponse | None, list[str]]:
        if tier == "local":
            return await self._attempt_local_tier(model, call_kwargs)

        is_gem = tier == "gemini"
        transport = self._transports.get(tier)
        if transport is None:
            transport = self._call_gemini_http if is_gem else self._call_openrouter_http
        group = gemini_group if is_gem else f"openrouter_t{openrouter_tier}"
        fallback_groups = self._fallback_groups(tier, openrouter_tier, gemini_group)
        return await self._attempt_keyed_tier(
            tier,
            model=model,
            group=group,
            fallback_groups=fallback_groups,
            transport=transport,
            max_key_tries=max_key_tries,
            call_kwargs=call_kwargs,
        )

    async def complete(
        self,
        prompt: str,
        system: str = "",
        *,
        tier_order: tuple[TierName, ...] = ("local", "gemini", "openrouter"),
        model_overrides: dict[TierName, str] | None = None,
        openrouter_tier: int = 3,
        gemini_group: str = "gemini_flash_lite",
        max_tokens: int = 2048,
        temperature: float = 0.2,
        require_json: bool = False,
        timeout_s: float = 45.0,
        max_key_tries: int = 2,
    ) -> LLMResponse:
        overrides = model_overrides or {}
        defaults: dict[TierName, str] = {
            "local": self.local_model,
            "gemini": self.gemini_model,
            "openrouter": self.openrouter_model,
        }
        call_kw = {
            "prompt": prompt,
            "system": system,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "require_json": require_json,
            "timeout_s": timeout_s,
        }
        all_errs: list[str] = []
        for tier in tier_order:
            resp, errs = await self._attempt_tier(
                tier,
                model=overrides.get(tier, defaults[tier]),
                openrouter_tier=openrouter_tier,
                gemini_group=gemini_group,
                max_key_tries=max_key_tries,
                call_kwargs=call_kw,
            )
            all_errs.extend(errs)
            if resp is not None:
                return resp
        raise RuntimeError("Cascata Fleuma/Site esgotada: " + " | ".join(all_errs))

    async def pulse(
        self,
        agent_role: str,
        prompt: str,
        system: str = "",
        *,
        max_tokens: int = 2048,
        temperature: float = 0.2,
        require_json: bool = False,
        timeout_s: float = 45.0,
        max_key_tries: int = 2,
    ) -> LLMResponse:
        """Executa um no da Equipe Fleuma com o perfil canonico do papel.

        Papel fora do roster (inclusive os nomes legados ``acus``, ``scalpellum``,
        ``silex``, ``limen``) levanta ``ValueError`` -- nunca cai em fallback
        silencioso, que mascarava qual no realmente respondeu.
        """
        role = agent_role.strip().lower().lstrip("@")
        if role not in FLEUMA_ROLE_PROFILES:
            raise ValueError(f"papel Fleuma desconhecido: {agent_role!r}; roster canonico={list(FLEUMA_ROSTER)}")
        tiers, gem_model, or_tier = FLEUMA_ROLE_PROFILES[role]
        return await self.complete(
            prompt,
            system,
            tier_order=tiers,
            model_overrides={"gemini": gem_model},
            openrouter_tier=or_tier,
            max_tokens=max_tokens,
            temperature=temperature,
            require_json=require_json,
            timeout_s=timeout_s,
            max_key_tries=max_key_tries,
        )

    async def execute_by_complexity(
        self, prompt: str, system_instruction: str = "", complexity_score: int = 2
    ) -> dict[str, Any]:
        heavy = complexity_score >= 4
        resp = await self.complete(
            prompt,
            system_instruction,
            tier_order=("gemini", "openrouter", "local") if heavy else ("local", "gemini", "openrouter"),
            model_overrides={"gemini": DEFAULT_GEMINI_REASON_MODEL if heavy else DEFAULT_GEMINI_FAST_MODEL},
            openrouter_tier=4 if heavy else 3,
            max_tokens=4096 if heavy else 2048,
        )
        return {
            "output": resp.text,
            "provider": resp.provider,
            "model": resp.model,
            "tier": resp.tier,
            "latency_ms": resp.latency_ms,
            "key_sha8": resp.key_sha8,
            "usage": resp.usage,
        }


fleuma_client = FleumaLLMClient()


async def complete(prompt: str, system: str = "", **kwargs: Any) -> LLMResponse:
    return await fleuma_client.complete(prompt, system, **kwargs)
