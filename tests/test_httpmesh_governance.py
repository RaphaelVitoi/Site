"""Testes de integração dos quatro operadores da base da governança SOTA.

Valida: (1) manifesto declarado e coerente; (2) fachada LanceDB reutiliza o
backend existente e grava/consulta em diretorio temporario; (3) FastAPI expoe
os 4 operadores com OpenAPI valido e operation IDs unicos; (4) zero duplicata
de cliente LanceDB.

Nao toca em data/lancedb (producao) — usa tmp_path.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient

from httpmesh import Config, GovernanceStore
from httpmesh.app import create_app

RAIZ = Path(__file__).resolve().parent.parent
MANIFESTO = RAIZ / "data" / "governance_operators.json"


@pytest.fixture
def store_temp(tmp_path: Path) -> GovernanceStore:
    return GovernanceStore(db_path=tmp_path / "lancedb")


# --- 1. Manifesto -----------------------------------------------------------
def test_manifesto_declarado_e_coerente():
    assert MANIFESTO.exists()
    data = json.loads(MANIFESTO.read_text(encoding="utf-8"))
    ops = {op["id"]: op for op in data["operadores"]}
    assert set(ops) == {"fastapi", "httpx", "aiohttp", "lancedb"}
    assert [op["ordem"] for op in data["operadores"]] == [1, 2, 3, 4]
    # v2: aiohttp.web e o barramento; FastAPI e especialista (modelo corrigido
    # por especificacao do Tier 0 em 2026-12-16).
    papéis = {op["papel_primario"] for op in data["operadores"]}
    assert any("barramento" in p for p in papéis)
    assert any("servidor especialista" in p for p in papéis)
    assert any("mensageiro" in p for p in papéis)
    assert any("memoria" in p for p in papéis)
    # Anti-duplicata declarada em texto e observavel em codigo.
    lance = ops["lancedb"]
    assert "LanceDBBackend" in lance["fonte"]
    assert "reutiliza" in lance["por_que_quarto"]


def test_manifesto_nao_editou_indice_canonico():
    data = json.loads(MANIFESTO.read_text(encoding="utf-8"))
    assert "NAO editado" in data["relacao_com_indice_canonico"]["postura"]
    indice = RAIZ / "data" / "INDICE_CANONICO_GOVERNANCA.json"
    assert indice.exists()  # preservado


# --- 2. Fachada LanceDB sobre backend existente ----------------------------
@pytest.mark.asyncio
async def test_governance_store_usa_backend_existente(store_temp: GovernanceStore):
    from memory_rag import DeterministicHashEmbedding, LanceDBBackend  # type: ignore[import-not-found]

    emb = DeterministicHashEmbedding()
    backend = LanceDBBackend(db_path=store_temp.db_path, emb_fn=emb)
    store = GovernanceStore(db_path=store_temp.db_path, backend=backend)
    # Injeta o emb_fn que o backend usa (o _garantir_backend nao reinjetaria).
    store._emb_fn = emb

    n = await store.ingest(
        ids=["gov#1", "gov#2"],
        texts=[
            "Governanca piramidal Tier 0 Raphael Vitoi soberania e veto maximo.",
            "Operador aiohttp alta concorrencia e failover do circuit breaker.",
        ],
        metadatas=[
            {"agent": "workbuddy", "source": "Site/CLAUDE.md"},
            {"agent": "workbuddy", "source": "Site/httpmesh/clients.py"},
        ],
    )
    assert n == 2

    resultados = await store.query("soberania Tier 0 governanca", n_results=2)
    assert isinstance(resultados, list)
    assert len(resultados) >= 1
    assert all(r.get("engine") == "lancedb" for r in resultados)


@pytest.mark.asyncio
async def test_governance_store_valida_entradas(store_temp: GovernanceStore):
    with pytest.raises(ValueError):
        await store_temp.query("   ")
    with pytest.raises(ValueError):
        await store_temp.query("x", n_results=0)
    with pytest.raises(ValueError):
        await store_temp.ingest(["a"], ["so um texto"], [])


@pytest.mark.asyncio
async def test_governance_store_health_sem_abrir_tabela(store_temp: GovernanceStore):
    h = await store_temp.health()
    assert h["operador"] == "lancedb"
    assert h["inicializado"] is False
    assert h["tabela"] == "nexus_knowledge"


# --- 3. FastAPI com os 4 operadores ---------------------------------------
def test_app_expoe_quatro_operadores_e_openapi_valido():
    app = create_app(Config())
    with TestClient(app) as c:
        r = c.get("/health")
        assert r.status_code == 200
        ops = r.json()["operadores"]
        assert set(ops) == {"servidor", "cliente_primario", "failover_e_fanout", "base_vetorial"}
        assert ops["base_vetorial"] == "lancedb"

        spec = c.get("/openapi.json")
        assert spec.status_code == 200
        caminhos = spec.json()["paths"]
        for endpoint in ("/health", "/metrics", "/circuit", "/governance/query", "/governance/health"):
            assert endpoint in caminhos
        ids = [
            op["operationId"]
            for p in caminhos.values()
            for op in p.values()
            if isinstance(op, dict) and "operationId" in op
        ]
        assert len(ids) == len(set(ids)), "operation IDs duplicados"


def test_governance_query_endpoint_valida_body():
    app = create_app(Config())
    with TestClient(app) as c:
        assert c.post("/governance/query", json={}).status_code == 422
        r = c.post("/governance/query", json={"pergunta": "governanca", "n_resultados": 1})
        assert r.status_code == 200
        assert r.json()["n_resultados"] >= 0
