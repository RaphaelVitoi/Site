"""Deterministic offline benchmark comparing Conventional vs Tool-Retrieval-only vs Code Mode."""

from __future__ import annotations

import json
import statistics
from typing import Any

from code_mode.config import CodeModeConfig
from code_mode.registry import ToolRegistry, ToolSpec
from code_mode.service import CodeModeService


def _estimate_tokens(obj: Any) -> int:
    text = obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=True, default=str)
    return max(1, (len(text) + 3) // 4)


def _build_benchmark_dataset() -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    customers: list[dict[str, Any]] = []
    tickets_by_customer: dict[str, list[dict[str, Any]]] = {}
    priorities = ("low", "medium", "high", "critical")
    regions = ("EU", "US", "LATAM", "APAC")
    tiers = ("gold", "silver", "free")

    for idx in range(1, 201):
        cid = f"cust_{idx:04d}"
        region = regions[idx % len(regions)]
        tier = tiers[idx % len(tiers)]
        customers.append(
            {
                "id": cid,
                "name": f"Enterprise Account {idx:04d} Holdings Ltd",
                "region": region,
                "tier": tier,
                "owner_email": f"owner{idx}@example.internal",
                "billing_notes": "Annual enterprise SLA contract with multi-region compliance audit log " * 2,
                "metadata": {"segment": "b2b", "cohort": f"2026-Q{(idx % 4) + 1}", "seats": 25 + (idx % 50)},
            }
        )
        cust_tickets: list[dict[str, Any]] = []
        for t_idx in range(1, 6):
            prio = priorities[(idx + t_idx) % len(priorities)]
            status = "open" if t_idx % 2 == 1 else "closed"
            cust_tickets.append(
                {
                    "ticket_id": f"TKT-{idx:04d}-{t_idx}",
                    "customer_id": cid,
                    "status": status,
                    "priority": prio,
                    "subject": f"Production latency spike on shard {t_idx} for customer {cid}",
                    "body": "Detailed diagnostic trace payload and stack summary across gateway replicas " * 3,
                }
            )
        tickets_by_customer[cid] = cust_tickets
    return customers, tickets_by_customer


def _build_benchmark_registry() -> tuple[ToolRegistry, list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    customers, tickets_by_customer = _build_benchmark_dataset()
    reg = ToolRegistry()

    def crm_list_customers(region: str = "", tier: str = "", page: int = 1, page_size: int = 20) -> dict[str, Any]:
        filtered = [c for c in customers if (not region or c["region"] == region) and (not tier or c["tier"] == tier)]
        start = max(0, (page - 1) * page_size)
        end = start + page_size
        return {
            "page": page,
            "has_more": end < len(filtered),
            "total": len(filtered),
            "items": filtered[start:end],
        }

    def support_list_tickets(customer_id: str, status: str = "open", page: int = 1) -> dict[str, Any]:
        items = [t for t in tickets_by_customer.get(customer_id, []) if not status or t["status"] == status]
        return {"customer_id": customer_id, "page": page, "has_more": False, "items": items}

    reg.register(
        ToolSpec(
            name="crm_list_customers",
            service="crm",
            short_description="List paginated CRM customers filtered by region and tier.",
            description="Retrieves paginated CRM customer profiles filtered by geographic region and SLA tier.",
            signature="crm_list_customers(region: str = '', tier: str = '', page: int = 1, page_size: int = 20) -> dict",
            parameters_schema={
                "type": "object",
                "properties": {
                    "region": {"type": "string", "description": "ISO macro region (EU, US, LATAM, APAC)"},
                    "tier": {"type": "string", "description": "Account tier (gold, silver, free)"},
                    "page": {"type": "integer", "description": "1-based page number"},
                    "page_size": {"type": "integer", "description": "Records per page"},
                },
            },
            tags=("crm", "customers", "pagination"),
            handler=crm_list_customers,
        )
    )
    reg.register(
        ToolSpec(
            name="support_list_tickets",
            service="support",
            short_description="List support tickets for a customer filtered by status.",
            description="Retrieves support tickets and full diagnostic bodies for a given customer_id.",
            signature="support_list_tickets(customer_id: str, status: str = 'open', page: int = 1) -> dict",
            parameters_schema={
                "type": "object",
                "properties": {
                    "customer_id": {"type": "string", "description": "Unique CRM customer ID"},
                    "status": {"type": "string", "description": "Ticket status (open, closed)"},
                    "page": {"type": "integer", "description": "1-based page number"},
                },
                "required": ["customer_id"],
            },
            tags=("support", "tickets", "pagination"),
            handler=support_list_tickets,
        )
    )

    # Populate realistic long-tail catalog (45 total tools) to measure schema bloat accurately.
    extra_services = ("billing", "analytics", "inventory", "audit", "devops", "slack", "erp", "webhooks", "iam")
    for idx in range(43):
        svc = extra_services[idx % len(extra_services)]
        name = f"{svc}_operation_{idx:02d}"
        reg.register(
            ToolSpec(
                name=name,
                service=svc,
                short_description=f"Execute {svc} catalog operation #{idx:02d} with pagination filters.",
                description=(
                    f"Enterprise {svc} connector endpoint #{idx:02d} supporting cursor pagination, "
                    "filtering, sorting, projection fields, and audit correlation."
                ),
                signature=f"{name}(filter_expr: str = '', cursor: str = '', limit: int = 50) -> dict",
                parameters_schema={
                    "type": "object",
                    "properties": {
                        "filter_expr": {"type": "string", "description": "Structured filter predicate"},
                        "cursor": {"type": "string", "description": "Opaque pagination cursor"},
                        "limit": {"type": "integer", "description": "Max items per page"},
                        "include_metadata": {"type": "boolean", "description": "Include extended audit object"},
                        "sort_by": {"type": "string", "description": "Field name to sort descending"},
                    },
                },
                tags=(svc, "long-tail"),
                handler=lambda **_kw: {"items": [], "has_more": False},
            )
        )
    return reg, customers, tickets_by_customer


def run_code_mode_benchmark(iterations: int = 3) -> dict[str, Any]:
    """Run deterministic 3-arm comparison (Conventional vs Tool Retrieval vs Code Mode)."""
    reg, customers, tickets_by_customer = _build_benchmark_registry()
    svc = CodeModeService(config=CodeModeConfig(max_tool_calls=120), registry=reg)

    # Ground-truth computation directly over dataset
    expected_counts: dict[str, int] = {"low": 0, "medium": 0, "high": 0, "critical": 0}
    eu_gold = [c for c in customers if c["region"] == "EU" and c["tier"] == "gold"]
    for c in eu_gold:
        for t in tickets_by_customer[c["id"]]:
            if t["status"] == "open":
                expected_counts[t["priority"]] += 1

    # Simulate realistic multi-turn payload accumulation in Arms A and B
    crm_fn = reg.get("crm_list_customers")
    sup_fn = reg.get("support_list_tickets")
    assert crm_fn is not None
    assert sup_fn is not None

    customer_pages: list[dict[str, Any]] = []
    page = 1
    while True:
        res = crm_fn.handler(region="EU", tier="gold", page=page, page_size=5)
        customer_pages.append(res)
        if not res["has_more"]:
            break
        page += 1
    ticket_pages = [sup_fn.handler(customer_id=c["id"], status="open") for c in eu_gold]

    all_schemas = [s.to_schema_detail() for s in reg.list_specs()]
    all_summaries = [s.to_summary() for s in reg.list_specs()]
    needed_schemas = [crm_fn.to_schema_detail(), sup_fn.to_schema_detail()]

    schema_tokens_full = _estimate_tokens(all_schemas)
    summary_tokens = _estimate_tokens(all_summaries) + _estimate_tokens(needed_schemas)
    payload_tokens_single_pass = sum(_estimate_tokens(p) for p in [*customer_pages, *ticket_pages])
    # Multi-turn conversation re-sends accumulated tool results across turns:
    turn_batches = len(customer_pages) + len(ticket_pages)
    accumulated_payload_tokens = int(payload_tokens_single_pass * (turn_batches / 4.0))

    arm_a_tokens = (schema_tokens_full * turn_batches) + accumulated_payload_tokens
    arm_b_tokens = (summary_tokens * turn_batches) + accumulated_payload_tokens

    benchmark_script = (
        "import json\n"
        "counts = {'low': 0, 'medium': 0, 'high': 0, 'critical': 0}\n"
        "page = 1\n"
        "gold_eu_ids = []\n"
        "while True:\n"
        "    res = crm_list_customers(region='EU', tier='gold', page=page, page_size=5)\n"
        "    for item in res['items']:\n"
        "        gold_eu_ids.append(item['id'])\n"
        "    if not res['has_more']:\n"
        "        break\n"
        "    page += 1\n"
        "for cid in gold_eu_ids:\n"
        "    t_res = support_list_tickets(customer_id=cid, status='open')\n"
        "    for t in t_res['items']:\n"
        "        p = t['priority']\n"
        "        counts[p] = counts.get(p, 0) + 1\n"
        "print(json.dumps({'customers': len(gold_eu_ids), 'counts': counts}, sort_keys=True))\n"
    )

    durations_ms: list[float] = []
    last_exec: dict[str, Any] = {}
    for _ in range(max(1, iterations)):
        last_exec = svc.run_code(benchmark_script, max_tool_calls=120)
        durations_ms.append(float(last_exec["duration_ms"]))

    parsed_stdout = json.loads(last_exec["stdout"])
    exact_match = parsed_stdout["counts"] == expected_counts and last_exec["status"] == "OK"
    arm_c_tokens = summary_tokens + _estimate_tokens(benchmark_script) + _estimate_tokens(last_exec["stdout"])
    reduction_vs_a = round((1.0 - (arm_c_tokens / max(1, arm_a_tokens))) * 100.0, 2)
    reduction_vs_b = round((1.0 - (arm_c_tokens / max(1, arm_b_tokens))) * 100.0, 2)

    sorted_d = sorted(durations_ms)
    p50 = round(statistics.median(sorted_d), 2)
    p95 = round(sorted_d[min(len(sorted_d) - 1, int(0.95 * len(sorted_d)))], 2)

    return {
        "status": "OK" if exact_match else "MISMATCH",
        "catalog_size": reg.count(),
        "sandbox_tool_calls": last_exec["tool_calls_count"],
        "exact_determinism_match": exact_match,
        "expected_counts": expected_counts,
        "observed_counts": parsed_stdout["counts"],
        "arm_a_conventional_tokens": arm_a_tokens,
        "arm_b_tool_retrieval_only_tokens": arm_b_tokens,
        "arm_c_code_mode_tokens": arm_c_tokens,
        "token_reduction_vs_conventional_pct": reduction_vs_a,
        "token_reduction_vs_retrieval_only_pct": reduction_vs_b,
        "sandbox_backend": last_exec["sandbox_backend"],
        "latency_p50_ms": p50,
        "latency_p95_ms": p95,
    }
