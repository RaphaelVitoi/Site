"""Domain-prefixed tool registry, lightweight search, schema lookup, and HMAC approvals."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
import hashlib
import hmac
import json
import re
from typing import Any

_TOOL_NAME_RE = re.compile(r"^[a-z][a-z0-9]*_[a-z0-9_]+$")
_TOKEN_RE = re.compile(r"[a-z0-9]+")


def _normalize_tokens(text: str) -> list[str]:
    return _TOKEN_RE.findall(text.lower())


def _canonical_payload(tool_name: str, args: list[Any], kwargs: dict[str, Any]) -> bytes:
    payload = {
        "tool": tool_name,
        "args": args,
        "kwargs": kwargs,
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True, default=str)
    return encoded.encode("utf-8")


def compute_approval_token(tool_name: str, args: list[Any], kwargs: dict[str, Any], secret: str) -> str:
    """Compute a deterministic HMAC-SHA256 approval token bound to the exact payload."""
    digest = hmac.new(secret.encode("utf-8"), _canonical_payload(tool_name, args, kwargs), hashlib.sha256)
    return digest.hexdigest()[:24]


def verify_approval_token(
    tool_name: str,
    args: list[Any],
    kwargs: dict[str, Any],
    secret: str,
    provided_token: str,
) -> bool:
    """Constant-time verification of a payload-bound mutation approval token."""
    if not provided_token:
        return False
    expected = compute_approval_token(tool_name, args, kwargs, secret)
    return hmac.compare_digest(expected, provided_token.strip())


@dataclass(frozen=True, slots=True)
class ToolSpec:
    """Specification of a callable domain tool exposed inside Code Mode."""

    name: str
    service: str
    short_description: str
    description: str
    signature: str
    parameters_schema: dict[str, Any]
    handler: Callable[..., Any]
    mutating: bool = False
    high_frequency: bool = False
    tags: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not _TOOL_NAME_RE.fullmatch(self.name):
            raise ValueError(
                f"Invalid tool name {self.name!r}: must follow '<service>_<action>' snake_case convention."
            )
        expected_prefix = f"{self.service}_"
        if not self.service or not self.name.startswith(expected_prefix):
            raise ValueError(
                f"Tool {self.name!r} must be prefixed with service {expected_prefix!r} for retrieval hygiene."
            )
        if len(self.short_description) > 160:
            raise ValueError(f"short_description for {self.name!r} exceeds 160 chars.")

    def to_summary(self) -> dict[str, Any]:
        """Return lightweight metadata without parameter schemas."""
        return {
            "name": self.name,
            "service": self.service,
            "short_description": self.short_description,
            "mutating": self.mutating,
            "tags": list(self.tags),
        }

    def to_schema_detail(self) -> dict[str, Any]:
        """Return full signature and schema metadata for code generation."""
        return {
            "name": self.name,
            "service": self.service,
            "signature": self.signature,
            "description": self.description,
            "short_description": self.short_description,
            "parameters_schema": self.parameters_schema,
            "mutating": self.mutating,
            "high_frequency": self.high_frequency,
            "tags": list(self.tags),
        }


class ToolRegistry:
    """Central catalog of domain-prefixed tools with ranked search and schema describe."""

    def __init__(self) -> None:
        self._tools: dict[str, ToolSpec] = {}

    def register(self, spec: ToolSpec) -> None:
        """Register or replace a validated ToolSpec."""
        self._tools[spec.name] = spec

    def get(self, name: str) -> ToolSpec | None:
        """Retrieve a tool specification by exact name."""
        return self._tools.get(name)

    def list_names(self) -> list[str]:
        """Return sorted tool names."""
        return sorted(self._tools)

    def list_specs(self) -> list[ToolSpec]:
        """Return all tool specs sorted by name."""
        return [self._tools[k] for k in sorted(self._tools)]

    def count(self) -> int:
        """Return total number of registered tools."""
        return len(self._tools)

    def search(
        self,
        query: str,
        *,
        service: str = "",
        include_mutating: bool = True,
        limit: int = 15,
    ) -> list[dict[str, Any]]:
        """Search tools by keyword/service without injecting full JSON parameter schemas."""
        svc_filter = service.strip().lower()
        q_clean = query.strip().lower()
        q_tokens = _normalize_tokens(q_clean)
        capped_limit = max(1, min(limit, 50))

        scored: list[tuple[int, str, dict[str, Any]]] = []
        for name in sorted(self._tools):
            spec = self._tools[name]
            if svc_filter and spec.service.lower() != svc_filter:
                continue
            if not include_mutating and spec.mutating:
                continue

            if not q_clean:
                entry = spec.to_summary()
                entry["score"] = 1
                scored.append((1, name, entry))
                continue

            score = self._score_match(spec, q_clean, q_tokens)
            if score > 0:
                entry = spec.to_summary()
                entry["score"] = score
                scored.append((score, name, entry))

        scored.sort(key=lambda item: (-item[0], item[1]))
        return [item[2] for item in scored[:capped_limit]]

    @staticmethod
    def _score_phrase_fields(
        q_clean: str,
        name_l: str,
        service_l: str,
        short_l: str,
        desc_l: str,
        tags_l: str,
    ) -> int:
        score = 0
        if q_clean == name_l:
            score += 100
        elif q_clean == service_l:
            score += 70
        elif name_l.startswith(q_clean):
            score += 55
        elif q_clean in name_l:
            score += 40

        if q_clean in tags_l:
            score += 25
        if q_clean in short_l:
            score += 20
        elif q_clean in desc_l:
            score += 10
        return score

    @staticmethod
    def _score_token_fields(
        q_tokens: list[str],
        service_l: str,
        name_tokens: set[str],
        tag_tokens: set[str],
        text_tokens: set[str],
    ) -> int:
        score = 0
        for tok in q_tokens:
            if tok == service_l:
                score += 18
            if tok in name_tokens:
                score += 15
            elif any(nt.startswith(tok) for nt in name_tokens):
                score += 10
            if tok in tag_tokens:
                score += 12
            if tok in text_tokens:
                score += 5
        return score

    @staticmethod
    def _score_match(spec: ToolSpec, q_clean: str, q_tokens: list[str]) -> int:
        name_l = spec.name.lower()
        service_l = spec.service.lower()
        short_l = spec.short_description.lower()
        desc_l = spec.description.lower()
        tags_l = " ".join(spec.tags).lower()

        score = ToolRegistry._score_phrase_fields(q_clean, name_l, service_l, short_l, desc_l, tags_l)
        score += ToolRegistry._score_token_fields(
            q_tokens,
            service_l,
            set(_normalize_tokens(name_l)),
            set(_normalize_tokens(tags_l)),
            set(_normalize_tokens(f"{short_l} {desc_l}")),
        )
        return score

    def describe(self, names: list[str]) -> dict[str, Any]:
        """Return full schemas for requested tool names and list any unknown names."""
        found: dict[str, dict[str, Any]] = {}
        missing: list[str] = []
        seen: set[str] = set()
        for raw_name in names:
            name = raw_name.strip()
            if not name or name in seen:
                continue
            seen.add(name)
            spec = self._tools.get(name)
            if spec is None:
                missing.append(name)
            else:
                found[name] = spec.to_schema_detail()
        return {"found": found, "missing": missing}
