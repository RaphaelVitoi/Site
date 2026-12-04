"""Contrato de retry de escrita do ControlPlaneStore (regressao de 2026-12-04).

Motivo medido: `test_sqlite_wal_multiprocess_concurrent_writes` falhava ~25% das
vezes, isolado, sem xdist. Causa: em WAL, quatro processos `spawn` abrindo um
banco novo disputam a criacao do arquivo `-shm`; quem perde a corrida recebe
`SQLITE_READONLY` ("attempt to write a readonly database") na primeira escrita.
O retry antigo so reconhecia `locked`/`busy` e ainda por cima envolvia apenas o
`BEGIN IMMEDIATE`, nao a abertura -- e conexao nascida somente-leitura nao se cura
insistindo no mesmo handle.
"""

from __future__ import annotations

from pathlib import Path
import sqlite3

import pytest

from control_plane.config import ArtifactKind, ControlPlaneConfig
from control_plane.storage import ControlPlaneStore

READONLY = "attempt to write a readonly database"


@pytest.mark.unit
def test_exec_busy_retry_reexecuta_em_readonly() -> None:
    """`readonly` e contencao transitoria de WAL, nao defeito: tem de reexecutar."""
    tentativas = {"n": 0}

    def fn() -> str:
        tentativas["n"] += 1
        if tentativas["n"] < 3:
            raise sqlite3.OperationalError(READONLY)
        return "ok"

    assert ControlPlaneStore._exec_busy_retry(fn) == "ok"
    assert tentativas["n"] == 3


@pytest.mark.unit
def test_exec_busy_retry_nao_reexecuta_erro_permanente() -> None:
    """Erro que nao e contencao estoura na primeira tentativa, sem mascarar defeito."""
    chamadas = {"n": 0}

    def fn() -> None:
        chamadas["n"] += 1
        raise sqlite3.OperationalError("no such table: tabela_que_nao_existe")

    with pytest.raises(sqlite3.OperationalError, match="no such table"):
        ControlPlaneStore._exec_busy_retry(fn)
    assert chamadas["n"] == 1


@pytest.mark.unit
def test_exec_busy_retry_devolve_o_valor_da_funcao() -> None:
    """O contrato e devolver o valor: e assim que a abertura reaberta chega ao chamador."""
    sentinela = object()
    assert ControlPlaneStore._exec_busy_retry(lambda: sentinela) is sentinela


@pytest.mark.unit
def test_write_tx_reabre_conexao_que_nasce_somente_leitura(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Uma falha unica de readonly na abertura nao pode derrubar a escrita."""
    db_path = tmp_path / "readonly_race.db"
    store = ControlPlaneStore(ControlPlaneConfig(db_path=str(db_path), allow_external_path=True))
    store.initialize(seed_defaults=True)

    original = ControlPlaneStore._abrir_em_escrita
    chamadas = {"n": 0}

    def primeira_abertura_falha(self: ControlPlaneStore) -> sqlite3.Connection:
        chamadas["n"] += 1
        if chamadas["n"] == 1:
            raise sqlite3.OperationalError(READONLY)
        return original(self)

    try:
        monkeypatch.setattr(ControlPlaneStore, "_abrir_em_escrita", primeira_abertura_falha)
        rec = store.register_artifact(
            "engineering-and-quality",
            "core://retry/readonly-race",
            ArtifactKind.CONTRACT.value,
            "conteudo-apos-reabertura",
        )
        assert rec.record_id
        assert chamadas["n"] >= 2, "a escrita so passou porque a conexao foi reaberta"
    finally:
        store.close()
