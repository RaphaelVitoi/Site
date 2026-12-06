"""Tests for ToolRegistry prefix hygiene, ranked discovery, schema describe, and HMAC approval tokens."""

from __future__ import annotations

import pytest

from code_mode.registry import (
    ToolRegistry,
    ToolSpec,
    compute_approval_token,
    verify_approval_token,
)


def _dummy_spec(
    name: str,
    service: str,
    *,
    short_description: str = "Short tool summary.",
    mutating: bool = False,
    tags: tuple[str, ...] = (),
) -> ToolSpec:
    return ToolSpec(
        name=name,
        service=service,
        short_description=short_description,
        description=f"Full description for {name}",
        signature=f"{name}(x: int = 1) -> dict",
        parameters_schema={"type": "object", "properties": {"x": {"type": "integer"}}},
        mutating=mutating,
        tags=tags,
        handler=lambda x=1: {"x": x},
    )


def test_tool_spec_enforces_service_prefix_and_short_summary() -> None:
    with pytest.raises(ValueError, match="snake_case"):
        _dummy_spec("invalidName", "invalid")

    with pytest.raises(ValueError, match="prefixed with service"):
        _dummy_spec("crm_list_items", "support")

    with pytest.raises(ValueError, match="160 chars"):
        _dummy_spec("crm_list_items", "crm", short_description="x" * 161)


def test_registry_search_excludes_schemas_and_ranks_exact_matches() -> None:
    reg = ToolRegistry()
    reg.register(_dummy_spec("crm_list_customers", "crm", short_description="List CRM customers by tier."))
    reg.register(_dummy_spec("support_list_tickets", "support", short_description="List support tickets."))
    reg.register(
        _dummy_spec(
            "slack_post_message",
            "slack",
            short_description="Post message to Slack channel.",
            mutating=True,
            tags=("notify",),
        )
    )

    hits = reg.search("crm")
    assert hits
    assert hits[0]["name"] == "crm_list_customers"
    assert "parameters_schema" not in hits[0]
    assert "signature" not in hits[0]

    ro_hits = reg.search("", include_mutating=False)
    assert all(not item["mutating"] for item in ro_hits)
    assert all(item["name"] != "slack_post_message" for item in ro_hits)


def test_registry_describe_reports_found_and_missing() -> None:
    reg = ToolRegistry()
    reg.register(_dummy_spec("crm_list_customers", "crm"))

    res = reg.describe(["crm_list_customers", "unknown_tool", "crm_list_customers"])
    assert list(res["found"].keys()) == ["crm_list_customers"]
    assert res["found"]["crm_list_customers"]["signature"] == "crm_list_customers(x: int = 1) -> dict"
    assert res["missing"] == ["unknown_tool"]


def test_approval_token_is_bound_to_exact_payload() -> None:
    secret = "test-secret-0123456789"
    tok = compute_approval_token("slack_post_message", [], {"channel": "#ops", "text": "hello"}, secret)
    assert len(tok) == 24
    assert verify_approval_token("slack_post_message", [], {"channel": "#ops", "text": "hello"}, secret, tok)
    assert not verify_approval_token("slack_post_message", [], {"channel": "#ops", "text": "tampered"}, secret, tok)
    assert not verify_approval_token("slack_delete_message", [], {"channel": "#ops", "text": "hello"}, secret, tok)
