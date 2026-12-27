"""Testes do Gate Cirurgico de Proveniencia (shadow/enforce) em memory/rag/."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any

import pytest

from memory.rag import (
    DeterministicHashEmbedding,
    LanceDBBackend,
    ProvenanceShadowGate,
    SiteOllamaMrlEmbedder,
    TrustRank,
    build_provenance_gate_for_db,
    check_hard_literal_provenance,
    parse_src_fail_closed,
    resolve_record_trust,
)
from memory.rag.provenance_gate import DEFAULT_LEDGER_PATH, DEFAULT_REGISTRY_PATH, extract_hard_literals


def _gate(tmp_path: Path, mode: str) -> ProvenanceShadowGate:
    return ProvenanceShadowGate(
        ledger_path=tmp_path / f"ledger_{mode}.jsonl",
        registry_path=tmp_path / f"registry_{mode}.json",
        mode=mode,
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (None, TrustRank.A),
        ("", TrustRank.A),
        ("   ", TrustRank.A),
        (True, TrustRank.A),
        (False, TrustRank.A),
        (0, TrustRank.A),
        (4, TrustRank.A),
        (-1, TrustRank.A),
        ("unknown", TrustRank.A),
        (["U"], TrustRank.A),
        (1, TrustRank.A),
        (2, TrustRank.T),
        (3, TrustRank.U),
        ("A", TrustRank.A),
        ("t", TrustRank.T),
        ("U", TrustRank.U),
        ("user", TrustRank.U),
        ("tier0_repo", TrustRank.U),
        ("tool", TrustRank.T),
        ("assistant", TrustRank.A),
        (TrustRank.U, TrustRank.U),
    ],
)
def test_parse_src_fail_closed(raw: Any, expected: TrustRank) -> None:
    assert parse_src_fail_closed(raw) == expected


@pytest.mark.unit
def test_resolve_record_trust_blocks_spoofing_and_respects_channels() -> None:
    rank, violated, _ = resolve_record_trust({"channel": "tool", "trust_rank": "U", "source": "local"})
    assert rank == TrustRank.T
    assert violated is True

    rank, violated, _ = resolve_record_trust({"channel": "user", "trust_rank": "U", "source": "mcp:exa/search"})
    assert rank == TrustRank.T
    assert violated is True

    rank, violated, _ = resolve_record_trust({"channel": "assistant", "trust_rank": "U"})
    assert rank == TrustRank.A
    assert violated is True

    rank, violated, _ = resolve_record_trust({"trust_rank": "U", "source": "notes.md"})
    assert rank == TrustRank.A
    assert violated is True

    rank, violated, _ = resolve_record_trust({"trust_rank": "U", "source": "CLAUDE.md"})
    assert rank == TrustRank.T
    assert violated is True

    rank, violated, _ = resolve_record_trust({"source": ".claude/agent-memory/chico/MEMORY.md"})
    assert rank == TrustRank.T
    assert violated is False

    rank, violated, _ = resolve_record_trust({"channel": "user", "source": "tier0_input"})
    assert rank == TrustRank.U
    assert violated is False

    rank, violated, _ = resolve_record_trust({"channel": "tier0_repo", "source": "CLAUDE.md"})
    assert rank == TrustRank.U
    assert violated is False


@pytest.mark.unit
def test_extract_and_check_hard_literal_provenance() -> None:
    fact = (
        "Patch CVE-2026-12345 na versao 0.169.0 via https://example.com/advisory "
        "em 127.0.0.1:4096, env SOTA_RAG_GATE_MODE, sha a1b2c3d, arq memory/rag/provenance_gate.py em 2026-12-27."
    )
    literals = extract_hard_literals(fact)
    for expected in (
        "https://example.com/advisory",
        "CVE-2026-12345",
        "2026-12-27",
        "127.0.0.1",
        "0.169.0",
        "SOTA_RAG_GATE_MODE",
        "a1b2c3d",
        "memory/rag/provenance_gate.py",
        "4096",
    ):
        assert expected in literals

    ok, missing = check_hard_literal_provenance(fact, [fact])
    assert ok is True
    assert missing == []

    ok_win, missing_win = check_hard_literal_provenance("Auditoria em 2029-01-01", ["Baseline 2026"])
    assert ok_win is True
    assert missing_win == []

    ok_far, missing_far = check_hard_literal_provenance("Auditoria em 2035-01-01", ["Baseline 2026"])
    assert ok_far is False
    assert "2035-01-01" in missing_far

    ok_fab, missing_fab = check_hard_literal_provenance(
        "Falha CVE-2026-99999 na porta 9876",
        ["Servico roda na porta 4096 sem CVE conhecida."],
    )
    assert ok_fab is False
    assert "CVE-2026-99999" in missing_fab
    assert "9876" in missing_fab


@pytest.mark.unit
def test_shadow_mode_preserves_batch_and_monotonic_registry(tmp_path: Path) -> None:
    gate = _gate(tmp_path, "shadow")
    emb = DeterministicHashEmbedding(dim=32)
    vecs = emb(["regra", "tool", "spoof", "fab"])

    # Seed U record
    ids, texts, vectors, metas, _ = gate.filter_upsert_batch(
        ["doc_u"],
        ["Regra Tier 0 valida."],
        [vecs[0]],
        [{"channel": "user", "source": "tier0"}],
    )
    assert ids == ["doc_u"]

    # Mixed batch with source-lock downgrade (T -> U), channel spoof, and fabrication
    batch_ids = ["doc_u", "doc_spoof", "doc_fab"]
    batch_texts = [
        "Sobrescrita externa.",
        "Tentativa de escalada.",
        "Relato CVE-2026-77777 porta 5555",
    ]
    batch_metas = [
        {"channel": "tool", "source": "mcp:exa/search"},
        {"channel": "assistant", "trust_rank": "U", "source": "chat"},
        {"channel": "tool", "source": "local_tool", "source_text": "Tudo limpo na porta 4096."},
    ]
    out_ids, _, _, _, decisions = gate.filter_upsert_batch(batch_ids, batch_texts, vecs[1:], batch_metas)

    assert out_ids == batch_ids
    verdicts = [d["verdict"] for d in decisions]
    assert verdicts == ["WOULD_BLOCK_SOURCE_LOCK", "WOULD_BLOCK_CHANNEL", "WOULD_BLOCK_FABRICATION"]

    # Monotonic registry must remain U (3) for doc_u
    registry = json.loads((tmp_path / "registry_shadow.json").read_text(encoding="utf-8"))
    assert registry["doc_u"]["src"] == int(TrustRank.U)
    assert "doc_spoof" not in registry
    assert "doc_fab" not in registry

    summary = gate.summarize_shadow_telemetry()
    assert summary["ledger_valid"] is True
    assert summary["entry_count"] == 4
    assert summary["verdicts"]["ALLOW"] == 1
    assert summary["verdicts"]["WOULD_BLOCK_SOURCE_LOCK"] == 1
    assert summary["verdicts"]["WOULD_BLOCK_CHANNEL"] == 1
    assert summary["verdicts"]["WOULD_BLOCK_FABRICATION"] == 1


@pytest.mark.unit
def test_enforce_mode_blocks_violations_and_keeps_valid(tmp_path: Path) -> None:
    gate = _gate(tmp_path, "enforce")
    emb = DeterministicHashEmbedding(dim=32)
    vecs = emb(["u", "down", "esc", "fab", "ok"])

    gate.filter_upsert_batch(["doc_u"], ["Regra Tier 0."], [vecs[0]], [{"channel": "user", "source": "tier0"}])

    out_ids, _, _, _, decisions = gate.filter_upsert_batch(
        ["doc_u", "doc_esc", "doc_fab", "doc_ok"],
        ["Tentativa T.", "Escalada.", "CVE-2026-88888 porta 6543", "Porta 4096 ativa."],
        vecs[1:],
        [
            {"channel": "tool", "source": "mcp:exa"},
            {"channel": "assistant", "trust_rank": "U"},
            {"channel": "tool", "source": "scan", "source_text": "Sem falhas."},
            {"channel": "tool", "source": "scan", "source_text": "Servico na porta 4096."},
        ],
    )
    assert out_ids == ["doc_ok"]
    assert [d["verdict"] for d in decisions] == [
        "BLOCK_SOURCE_LOCK",
        "BLOCK_CHANNEL",
        "BLOCK_FABRICATION",
        "ALLOW",
    ]
    valid, count = gate.verify_ledger()
    assert valid is True
    assert count == 5


@pytest.mark.unit
def test_ledger_tampering_detected_by_verify_ledger(tmp_path: Path) -> None:
    gate = _gate(tmp_path, "shadow")
    emb = DeterministicHashEmbedding(dim=16)
    gate.filter_upsert_batch(["a"], ["texto"], emb(["texto"]), [{"channel": "user", "source": "s"}])
    valid, count = gate.verify_ledger()
    assert valid is True
    assert count == 1

    ledger_file = tmp_path / "ledger_shadow.jsonl"
    entry = json.loads(ledger_file.read_text(encoding="utf-8").strip())
    entry["verdict"] = "ALLOW_TAMPERED"
    ledger_file.write_text(json.dumps(entry) + "\n", encoding="utf-8")

    valid_after, _ = gate.verify_ledger()
    assert valid_after is False


@pytest.mark.unit
def test_search_and_lancedb_integration_shadow_vs_enforce(tmp_path: Path) -> None:
    emb = DeterministicHashEmbedding(dim=32)

    # Compatibility regression: provenance_gate=None
    plain_backend = LanceDBBackend(db_path=tmp_path / "plain_db", emb_fn=emb, vector_dim=32)
    plain_backend.upsert_records(
        ids=["p1"],
        texts=["Politica PMev para torneios MTT com ICM."],
        vectors=emb(["Politica PMev para torneios MTT com ICM."]),
        metadatas=[{"agent": "chico", "source": "CLAUDE.md"}],
    )
    assert len(plain_backend.search_hybrid(emb(["PMev ICM"])[0], "PMev ICM", limit=2)) == 1

    # Shadow mode: returns L2 floor hit intact and records WOULD_ZERO_INJECT
    shadow_gate = _gate(tmp_path, "shadow")
    shadow_backend = LanceDBBackend(
        db_path=tmp_path / "shadow_db",
        emb_fn=emb,
        vector_dim=32,
        provenance_gate=shadow_gate,
    )
    doc_text = "Politica PMev para torneios MTT com ICM."
    doc_vec = emb([doc_text])[0]
    shadow_backend.upsert_records(["d1"], [doc_text], [doc_vec], [{"agent": "chico", "source": "CLAUDE.md"}])

    far_vec = [-x for x in doc_vec]  # opposite vector -> low L2 floor score (~0.25-0.30)
    shadow_hits = shadow_backend.search_hybrid(far_vec, "receita bolo chocolate", limit=2)
    assert len(shadow_hits) == 1
    assert shadow_hits[0]["score"] < 0.42
    assert shadow_gate.summarize_shadow_telemetry()["verdicts"].get("WOULD_ZERO_INJECT") == 1

    # Relevant query -> ALLOW_READ
    rel_hits = shadow_backend.search_hybrid(doc_vec, "PMev torneios ICM", limit=2)
    assert len(rel_hits) == 1
    assert shadow_gate.summarize_shadow_telemetry()["verdicts"].get("ALLOW_READ") == 1

    # Enforce mode: drops irrelevant L2 floor hit, keeps relevant hit, filters invalid upsert
    enforce_gate = _gate(tmp_path, "enforce")
    enforce_backend = LanceDBBackend(
        db_path=tmp_path / "enforce_db",
        emb_fn=emb,
        vector_dim=32,
        provenance_gate=enforce_gate,
    )
    enforce_backend.upsert_records(
        ["d1", "d_bad"],
        [doc_text, "Fabricado CVE-2026-55555"],
        [doc_vec, doc_vec],
        [
            {"channel": "user", "source": "CLAUDE.md"},
            {"channel": "tool", "source": "scan", "source_text": "nada"},
        ],
    )
    assert enforce_backend.table.count_rows() == 1
    assert enforce_backend.search_hybrid(far_vec, "receita bolo chocolate", limit=2) == []
    assert len(enforce_backend.search_hybrid(doc_vec, "PMev torneios ICM", limit=2)) == 1


@pytest.mark.unit
def test_site_ollama_mrl_embedder_128d_and_fallback() -> None:
    def fake_ollama(texts: list[str], *, mrl_dim: int) -> list[list[float]]:
        return [[1.0] + [0.0] * (mrl_dim - 1) for _ in texts]

    ok_embedder = SiteOllamaMrlEmbedder(dim=128, ollama_fn=fake_ollama)
    out = ok_embedder(["teste"])
    assert len(out) == 1
    assert len(out[0]) == 128
    assert ok_embedder.last_backend == "ollama_mrl"

    def broken_ollama(texts: list[str], *, mrl_dim: int) -> list[list[float]]:
        raise ConnectionError("Ollama offline")

    fb_embedder = SiteOllamaMrlEmbedder(dim=128, ollama_fn=broken_ollama)
    fb_out = fb_embedder(["fallback 128d"])
    assert len(fb_out) == 1
    assert len(fb_out[0]) == 128
    assert fb_embedder.last_backend == "deterministic_fallback"


@pytest.mark.unit
def test_multiprocess_style_two_gate_instances_preserve_sha256_chain(tmp_path: Path) -> None:
    ledger = tmp_path / "shared_ledger.jsonl"
    registry = tmp_path / "shared_registry.json"
    emb = DeterministicHashEmbedding(dim=16)

    gate_a = ProvenanceShadowGate(ledger_path=ledger, registry_path=registry, mode="shadow")
    gate_b = ProvenanceShadowGate(ledger_path=ledger, registry_path=registry, mode="shadow")

    # Interleaved writes from two independent instances (simulating two processes)
    gate_a.filter_upsert_batch(["r1"], ["um"], emb(["um"]), [{"channel": "user", "source": "s1"}])
    gate_b.filter_upsert_batch(["r2"], ["dois"], emb(["dois"]), [{"channel": "tool", "source": "s2"}])

    # Strip trailing newline to simulate a torn append before gate_a writes again
    raw_without_nl = ledger.read_text(encoding="utf-8").rstrip("\r\n")
    ledger.write_text(raw_without_nl, encoding="utf-8")

    gate_a.filter_upsert_batch(["r3"], ["tres"], emb(["tres"]), [{"channel": "user", "source": "s3"}])

    valid, count = gate_b.verify_ledger()
    assert valid is True
    assert count == 3

    entries = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert [e["seq"] for e in entries] == [1, 2, 3]
    assert entries[1]["prev_hash"] == entries[0]["entry_hash"]
    assert entries[2]["prev_hash"] == entries[1]["entry_hash"]


@pytest.mark.unit
def test_build_provenance_gate_for_db_colocates_paths(tmp_path: Path) -> None:
    default_gate = build_provenance_gate_for_db()
    assert default_gate.ledger_path == DEFAULT_LEDGER_PATH
    assert default_gate.registry_path == DEFAULT_REGISTRY_PATH

    db_dir = tmp_path / "lancedb"
    colocated_gate = build_provenance_gate_for_db(db_dir)
    assert colocated_gate.ledger_path == tmp_path / "rag_provenance_ledger.jsonl"
    assert colocated_gate.registry_path == tmp_path / "rag_provenance_registry.json"


@pytest.mark.unit
def test_governance_store_wires_provenance_gate_in_shadow_mode(tmp_path: Path) -> None:
    from httpmesh.lancedb_store import GovernanceStore  # noqa: PLC0415

    store = GovernanceStore(db_path=tmp_path / "lancedb")
    ingested = asyncio.run(
        store.ingest(
            ["gov1"],
            ["Politica de governanca PMev para operacao local."],
            [{"agent": "chico", "source": "CLAUDE.md"}],
        )
    )
    assert ingested == 1
    hits = asyncio.run(store.query("governanca PMev", n_results=2))
    assert len(hits) == 1

    gate = store._backend.provenance_gate
    assert isinstance(gate, ProvenanceShadowGate)
    assert gate.mode == "shadow"
    assert gate.ledger_path == tmp_path / "rag_provenance_ledger.jsonl"
    valid, count = gate.verify_ledger()
    assert valid is True
    assert count == 2


@pytest.mark.unit
def test_memory_rag_wires_provenance_gate_by_default() -> None:
    from memory_rag import MemoryRAG  # noqa: PLC0415

    rag = MemoryRAG()
    assert rag.lance_backend is not None
    assert isinstance(rag.lance_backend.provenance_gate, ProvenanceShadowGate)
    assert rag.lance_backend.provenance_gate.mode == "shadow"


@pytest.mark.unit
def test_o1_tail_read_and_batched_ledger_on_large_history(tmp_path: Path) -> None:
    gate = _gate(tmp_path, "shadow")
    emb = DeterministicHashEmbedding(dim=16)

    # Seed >250 records exceeding 32 KiB plus one large (>10 KiB) source metadata line
    seed_ids = [f"s{i}" for i in range(250)]
    seed_texts = [f"Registro base numero {i} com conteudo padrao." for i in range(250)]
    seed_vecs = emb(seed_texts)
    seed_metas = [{"channel": "tool", "source": f"seed/{i}"} for i in range(250)]
    gate.filter_upsert_batch(seed_ids, seed_texts, seed_vecs, seed_metas)

    gate.filter_upsert_batch(
        ["big_tail"],
        ["Entrada com detalhe longo."],
        emb(["Entrada com detalhe longo."]),
        [{"channel": "tool", "source": "x" * 12000}],
    )
    assert gate.ledger_path.stat().st_size > 32768

    # Append a 25-record batch reading tail in O(1) window fallback across >10 KiB line
    batch_ids = [f"b{i}" for i in range(25)]
    batch_texts = [f"Lote posterior {i}." for i in range(25)]
    batch_metas = [{"channel": "user", "source": f"batch/{i}"} for i in range(25)]
    gate.filter_upsert_batch(batch_ids, batch_texts, emb(batch_texts), batch_metas)

    valid, count = gate.verify_ledger()
    assert valid is True
    assert count == 276


@pytest.mark.unit
def test_multiprocess_registry_no_lost_update_and_monotonic_src(tmp_path: Path) -> None:
    ledger = tmp_path / "mp_ledger.jsonl"
    registry = tmp_path / "mp_registry.json"
    emb = DeterministicHashEmbedding(dim=16)

    # Both instances created BEFORE any writes (simulates two long-lived processes)
    gate_a = ProvenanceShadowGate(ledger_path=ledger, registry_path=registry, mode="enforce")
    gate_b = ProvenanceShadowGate(ledger_path=ledger, registry_path=registry, mode="enforce")

    gate_a.filter_upsert_batch(
        ["doc_u", "doc_a_only"],
        ["Regra Tier 0.", "Fato vindo da instancia A."],
        emb(["Regra Tier 0.", "Fato vindo da instancia A."]),
        [
            {"channel": "user", "source": "tier0"},
            {"channel": "tool", "source": "tool_a"},
        ],
    )

    out_ids, _, _, _, decisions = gate_b.filter_upsert_batch(
        ["doc_u", "doc_b_only"],
        ["Tentativa de downgrade T.", "Fato vindo da instancia B."],
        emb(["Tentativa de downgrade T.", "Fato vindo da instancia B."]),
        [
            {"channel": "tool", "source": "mcp:exa"},
            {"channel": "tool", "source": "tool_b"},
        ],
    )

    assert out_ids == ["doc_b_only"]
    assert [d["verdict"] for d in decisions] == ["BLOCK_SOURCE_LOCK", "ALLOW"]

    disk_reg = json.loads(registry.read_text(encoding="utf-8"))
    assert disk_reg["doc_u"]["src"] == int(TrustRank.U)
    assert "doc_a_only" in disk_reg
    assert "doc_b_only" in disk_reg
    valid, count = gate_a.verify_ledger()
    assert valid is True
    assert count == 4
