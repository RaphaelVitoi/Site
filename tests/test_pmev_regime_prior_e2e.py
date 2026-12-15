"""E2E HTTP do prior regime-aware PMev Fase 7 (TestServer em processo, sem servidor externo).

Espelha o padrao de tests/test_api_pmev_frontier_e2e.py (TestServer + Bearer
via API_SECRET_TOKEN monkeypatchado). Bundle sintetico em tmp_path com hash
interno canonico recomputado neste teste (mesma regra da spec).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, get_args

from aiohttp.test_utils import TestClient, TestServer
import pytest

import api.v1.handlers_pmev_frontier as frontier
from api.v1.server import create_app
from core.game_theory_schemas import Mfg1DResponse
from database.queue_manager import QueueManager

_ALLOWED_REASONS = set(get_args(Mfg1DResponse.model_fields["prior_reason"].annotation))


def _canonical(bundle: dict) -> str:
    payload = {k: v for k, v in bundle.items() if k not in ("bundle_sha256", "generated_at", "runtime_seconds")}
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def _fixture_bundle() -> dict:
    bundle: dict = {
        "schema": "pmev-evidence-fixture-v1",
        "generated_at": "2026-01-01T00:00:00-03:00",
        "runtime_seconds": 0.01,
        "buckets_summary": {
            "cells": {
                "turbo|pko_bounty|mtt_181p": {
                    "train_tourneys": 900,
                    "test_tourneys": 100,
                    "total_tourneys": 1000,
                }
            }
        },
        "kappa_by_regime": {"turbo|pko_bounty": {"kappa": 0.85, "raises": 40000, "calls": 60000, "folds": 200000}},
    }
    bundle["bundle_sha256"] = _canonical(bundle)
    return bundle


@pytest.mark.asyncio
async def test_pmev_regime_prior_http_e2e(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    token = "test-regime-prior-e2e-token-12345"
    monkeypatch.setenv("API_SECRET_TOKEN", token)
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

    bundle = _fixture_bundle()
    bundle_path = tmp_path / "pmev_evidence_bundle_fixture.json"
    bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
    internal_expected = _canonical(bundle)
    raw_expected = hashlib.sha256(bundle_path.read_bytes()).hexdigest()
    monkeypatch.setattr(frontier, "_EVIDENCE_BUNDLE_PATH", bundle_path)

    app = create_app(QueueManager(queue_path=str(tmp_path / "prior_e2e.db")))
    server = TestServer(app)
    client: TestClient[Any, Any] = TestClient(server)
    await client.start_server()
    base = {
        "grid_size": 24,
        "time_steps": 12,
        "max_mfg_iters": 40,
        "regime_speed": "turbo",
        "regime_format": "pko_bounty",
        "regime_field": "mtt_181p",
    }
    try:
        applied = await client.post(
            "/api/v1/pmev/mfg-1d/solve",
            headers=headers,
            json={**base, "effective_spr": 2.0, "prior_theta": [-2.2907, -0.2177]},
        )
        assert applied.status == 200
        applied_json = await applied.json()
        assert applied_json["status"] == "SUCCESS"
        assert applied_json["execution_provenance"]["engine_id"] == "pmev-mfg-1d-solver"
        assert applied_json["prior_reason"] in _ALLOWED_REASONS
        assert applied_json["prior_reason"] == "applied"
        assert applied_json["prior_applied"] is True
        assert applied_json["regime"] == "turbo|pko_bounty"
        assert applied_json["cell"] == "turbo|pko_bounty|mtt_181p"
        assert applied_json["mass_tourneys"] == 1000
        assert applied_json["regime_actions"] == 300000
        assert applied_json["bundle_sha256"] == internal_expected
        assert applied_json["bundle_fingerprint_raw"] == raw_expected
        assert applied_json["theta_source"] == "global_h6_offline_kkt_oos"
        assert applied_json["theta_effect"] == "none_provenance_only"
        assert any("sem efeito numerico" in item for item in applied_json["limitations"])

        locked = await client.post(
            "/api/v1/pmev/mfg-1d/solve",
            headers=headers,
            json={**base, "effective_spr": 1.0},
        )
        assert locked.status == 200
        locked_json = await locked.json()
        assert locked_json["prior_reason"] in _ALLOWED_REASONS
        assert locked_json["prior_reason"] == "river_spr_locked_h4"
        assert locked_json["prior_applied"] is False
        assert locked_json["theta_effect"] is None

        unknown = await client.post(
            "/api/v1/pmev/mfg-1d/solve",
            headers=headers,
            json=dict(base),
        )
        assert unknown.status == 200
        unknown_json = await unknown.json()
        assert unknown_json["prior_reason"] in _ALLOWED_REASONS
        assert unknown_json["prior_reason"] == "river_spr_unknown"
        assert unknown_json["prior_applied"] is False
        assert unknown_json["theta_effect"] is None
    finally:
        await client.close()


@pytest.mark.asyncio
async def test_pmev_regime_prior_http_kappa_zero_e2e(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Bundle com kappa=0.0 (fora do dominio (0,1]) => HTTP 200,
    prior_reason=regime_kappa_unavailable, prior_applied=false."""
    token = "test-regime-prior-kappa-zero-token-12345"
    monkeypatch.setenv("API_SECRET_TOKEN", token)
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

    bundle = _fixture_bundle()
    bundle["kappa_by_regime"]["turbo|pko_bounty"]["kappa"] = 0.0  # fora do domínio (0, 1]
    bundle["bundle_sha256"] = _canonical(bundle)
    bundle_path = tmp_path / "pmev_evidence_bundle_kappa_zero_fixture.json"
    bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
    internal_expected = _canonical(bundle)
    raw_expected = hashlib.sha256(bundle_path.read_bytes()).hexdigest()
    monkeypatch.setattr(frontier, "_EVIDENCE_BUNDLE_PATH", bundle_path)

    app = create_app(QueueManager(queue_path=str(tmp_path / "prior_kappa_zero_e2e.db")))
    server = TestServer(app)
    client: TestClient[Any, Any] = TestClient(server)
    await client.start_server()
    base = {
        "grid_size": 24,
        "time_steps": 12,
        "max_mfg_iters": 40,
        "regime_speed": "turbo",
        "regime_format": "pko_bounty",
        "regime_field": "mtt_181p",
    }
    try:
        resp = await client.post(
            "/api/v1/pmev/mfg-1d/solve",
            headers=headers,
            json={**base, "effective_spr": 2.0},
        )
        assert resp.status == 200
        body = await resp.json()
        assert body["status"] == "SUCCESS"
        assert body["execution_provenance"]["engine_id"] == "pmev-mfg-1d-solver"
        assert body["prior_reason"] in _ALLOWED_REASONS
        assert body["prior_reason"] == "regime_kappa_unavailable"
        assert body["prior_applied"] is False
        assert body["theta_effect"] is None
        assert body["bundle_sha256"] == internal_expected
        assert body["bundle_fingerprint_raw"] == raw_expected
    finally:
        await client.close()
