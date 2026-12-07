"""Modulo de gerenciamento da fila de tarefas SOTA (Queue Manager)."""  # pylint: disable=line-too-long, import-outside-toplevel, too-many-lines

import asyncio
from collections.abc import Iterable
import contextlib
from datetime import UTC, datetime, timedelta
import gc
import logging
import os
from pathlib import Path
import re
import sqlite3
import threading
from typing import Any
import uuid
import weakref

import aiosqlite
import orjson

import core.config as _core_config
from core.schemas import Task

try:
    from monitoring.telemetry import send_toast
except ImportError:
    send_toast = None

logger = logging.getLogger(__name__)

MEMORY_DB_TARGET = ":memory:"
_PRAGMA_BUSY_TIMEOUT = "PRAGMA busy_timeout=5000;"


class QueueManager:
    """
    Gerenciador de Fila SOTA (Data Access Layer).
    Arquitetura de alta performance com operacoes 100% Assincronas via aiosqlite.
    Integra blindagem absoluta contra Path Traversal, Transacoes ACID estritas,
    Controle de Orcamento Holistico e Expurgo Termodinamico de Entropia.
    """

    def __init__(self, queue_path: str | None = None) -> None:
        self.base_path = Path(__file__).parent.parent.resolve()
        self._is_initialized = False
        self._init_locks: dict[int, asyncio.Lock] = {}
        self._init_locks_guard = threading.Lock()
        self._init_loop_refs: dict[int, weakref.ref[asyncio.AbstractEventLoop]] = {}
        self._memory_conn_async = None
        self._resolve_db_path(queue_path)
        self._validate_path_traversal()

    def _get_init_lock(self) -> asyncio.Lock:
        """Retorna lock asyncio isolado por event loop com seguranca contra reuso de id()."""
        loop = asyncio.get_running_loop()
        loop_id = id(loop)
        with self._init_locks_guard:
            prev_ref = self._init_loop_refs.get(loop_id)
            prev_loop = prev_ref() if prev_ref is not None else None
            lock = self._init_locks.get(loop_id)
            if lock is None or prev_loop is None or prev_loop is not loop or prev_loop.is_closed():
                lock = asyncio.Lock()
                self._init_locks[loop_id] = lock
                self._init_loop_refs[loop_id] = weakref.ref(loop)
            return lock

    def _resolve_db_path(self, queue_path: str | None) -> None:
        if queue_path is None:
            env_db = os.environ.get("SQLITE_DB_PATH")
            self.db_path = Path(env_db) if env_db else self.base_path / "queue" / "tasks.db"
            self.db_path = self._ensure_writable_db_path(self.db_path)
            self._is_memory = False
        elif queue_path == MEMORY_DB_TARGET:
            _mem_name = f"memdb_{uuid.uuid4().hex}"
            self.db_path = f"file:{_mem_name}?mode=memory&cache=shared"
            self._is_memory = True
        else:
            self.db_path = Path(queue_path)
            self.db_path = self._ensure_writable_db_path(self.db_path)
            self._is_memory = False

    def _validate_path_traversal(self) -> None:
        """Blindagem de Seguranca SOTA: Aniquila vetores de Path Traversal (LFI)."""
        if not self._is_memory and isinstance(self.db_path, Path):
            db_path_resolved = self.db_path.resolve(strict=False)
            try:
                db_path_resolved.relative_to(self.base_path.resolve())
            except ValueError as e:
                logger.critical(
                    "[SEC] Tentativa de Path Traversal bloqueada: '%s' fora da raiz.",
                    self.db_path,
                )
                raise PermissionError("Database path is outside the project root.") from e
            self.db_path = db_path_resolved

    def _resolve_fallback_db_path(self, name: str) -> Path:
        """Resolve fallback dentro do projeto antes de criar qualquer diretorio."""
        fallback = (_core_config.PATH_NEXUS_ZONE / "runtime" / "queue" / name).resolve(strict=False)
        try:
            fallback.relative_to(self.base_path.resolve())
        except ValueError as e:
            logger.critical("[SEC] Caminho fallback do banco escapa da raiz: '%s'.", fallback)
            raise PermissionError("Fallback database path is outside the project root.") from e
        fallback.parent.mkdir(parents=True, exist_ok=True)
        logger.warning("[DB] Caminho padrao indisponivel ou fora da raiz. Usando fallback local: %s", fallback)
        return fallback

    def _ensure_writable_db_path(self, desired_path: Path) -> Path:
        """
        Garante caminho de DB gravavel e dentro da raiz;
        forja fallback local quando necessario.
        """
        base_resolved = self.base_path.resolve()

        desired_resolved = desired_path.resolve(strict=False)
        try:
            desired_resolved.relative_to(base_resolved)
        except ValueError:
            return self._resolve_fallback_db_path(desired_path.name)

        desired_resolved.parent.mkdir(parents=True, exist_ok=True)
        probe = desired_resolved.parent / f".write_probe_{uuid.uuid4().hex}"
        try:
            with probe.open("x", encoding="ascii") as probe_file:
                probe_file.write("ok")
            probe.unlink(missing_ok=True)
            return desired_resolved
        except OSError:
            fallback = self._resolve_fallback_db_path(desired_path.name)

            fallback_probe = fallback.parent / f".write_probe_{uuid.uuid4().hex}"
            try:
                with fallback_probe.open("x", encoding="ascii") as probe_file:
                    probe_file.write("ok")
            finally:
                fallback_probe.unlink(missing_ok=True)
            return fallback

    async def _connect_raw(self) -> aiosqlite.Connection:
        """SOTA: Criacao de conexao aiosqlite com timeout configurado e WAL mode."""
        if getattr(self, "_is_memory", False):
            conn = await aiosqlite.connect(self.db_path, uri=True)
        else:
            db_path = self.db_path
            if not isinstance(db_path, Path):
                db_path = Path(db_path)
            conn = await aiosqlite.connect(str(db_path.resolve()), timeout=10.0)
        # BK-10 (auditoria 2026-09-16): PRAGMA de desempenho vale POR CONEXAO, e cada
        # operacao abre a sua. Medido nesta data, 900 escritas por modo, 3 rodadas:
        # synchronous FULL 8,40 ms/op contra NORMAL 8,26 ms/op -- 1,7%, que nao paga
        # a perda de durabilidade. Por isso so busy_timeout, que e correcao e nao
        # desempenho. O custo dominante e a conexao nova (6,8 ms contra 1,4 ms numa
        # conexao persistente), e manter uma conexao ancora aberta NAO o reduziu.
        await conn.execute(_PRAGMA_BUSY_TIMEOUT)
        # SOTA v8.0: Otimizacao termodinamica de conexao (cache de 64MB e temp_store em RAM)
        # Reduz overhead de I/O em CTEs e consultas DAG sem comprometer a durabilidade ACID do WAL.
        await conn.execute("PRAGMA temp_store=MEMORY;")
        await conn.execute("PRAGMA cache_size=-64000;")
        return conn

    @contextlib.asynccontextmanager
    async def _get_async_db_context(self):
        """Internal provider de conexoes aiosqlite sem travas DDL."""
        conn = await self._connect_raw()
        try:
            yield conn
        finally:
            await conn.close()

    @contextlib.asynccontextmanager
    async def _get_async_db(self):
        """
        SOTA: Context manager unificado para conexao async com DDL Lazy.
        """
        await self._ensure_initialized()
        conn = await self._connect_raw()
        try:
            yield conn
        finally:
            await conn.close()

    async def close(self) -> None:
        """Encerra graciosamente a conexao ancora em memoria, se aplicavel."""
        if getattr(self, "_is_memory", False) and self._memory_conn_async:
            await self._memory_conn_async.close()
            self._memory_conn_async = None

    async def _ensure_initialized(self) -> None:
        """Inicializacao Lazy SOTA: DDL Assincrono e Ancora de Memoria sob demanda."""
        if self._is_initialized:
            return

        lock = self._get_init_lock()
        async with lock:
            if self._is_initialized:
                return

            if self._is_memory and self._memory_conn_async is None:
                self._memory_conn_async = await aiosqlite.connect(self.db_path, uri=True)
                await self._memory_conn_async.execute(_PRAGMA_BUSY_TIMEOUT)

            async with self._get_async_db_context() as conn:
                # SOTA PRAGMAs: Maximizacao de concorrencia e uso eficiente de memoria
                async with conn.execute("PRAGMA journal_mode;") as cursor:
                    row = await cursor.fetchone()
                    current_mode = row[0] if row else ""
                # Bancos em memoria nao tem journal WAL: `PRAGMA journal_mode=WAL`
                # retorna 'memory' por definicao. Exigi-los seria falso positivo
                # e quebraria toda a superficie de testes em memoria.
                if not self._is_memory and current_mode.lower() != "wal":
                    # `PRAGMA journal_mode=WAL` pode falhar sob contencao (retorna
                    # 'delete' em vez de 'wal') sem levantar excecao. Sem WAL, as
                    # INSERTs concorrentes colidem com leitores e o sqlite responde
                    # 'attempt to write a readonly database'. Verificar o resultado
                    # e obrigatorio: marcar _is_initialized sem WAL e falso verde.
                    wal_mode = ""
                    for tentativa in range(3):
                        async with conn.execute("PRAGMA journal_mode=WAL;") as cursor:
                            wal_row = await cursor.fetchone()
                        wal_mode = str(wal_row[0]) if wal_row else ""
                        if wal_mode.lower() == "wal":
                            break
                        # Contencao de schema: aguarda o lock externo e tenta de novo.
                        await asyncio.sleep(0.05 * (tentativa + 1))
                    if wal_mode.lower() != "wal":
                        raise RuntimeError(
                            f"[DB] Nao foi possivel ativar WAL em {self.db_path}: modo retornado '{wal_mode}'."
                        )
                # synchronous, cache_size=256MB, temp_store, mmap_size=2GB e threads=8
                # moravam aqui e nao tinham efeito: sao por conexao, e esta conexao
                # fecha no fim do init. Removidos em vez de copiados para
                # `_connect_raw` -- ver a medicao registrada ali.

                await conn.execute("""
                CREATE TABLE IF NOT EXISTS llm_cache (
                    model TEXT NOT NULL,
                    prompt TEXT NOT NULL,
                    response TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    PRIMARY KEY (model, prompt)
                )
            """)
                await conn.execute("CREATE INDEX IF NOT EXISTS idx_model_prompt ON llm_cache (model, prompt)")

                await conn.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id TEXT PRIMARY KEY,
                    description TEXT NOT NULL,
                    status TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    agent TEXT NOT NULL,
                    priority TEXT DEFAULT 'normal',
                    metadata TEXT,
                    completedAt TEXT
                )
            """)
                await conn.execute("CREATE INDEX IF NOT EXISTS idx_status_time ON tasks (status, timestamp)")

                # BK-07/BK-11: posse e hora da reserva em colunas proprias. `claim_task`
                # gravava em `timestamp` -- a hora de CRIACAO, que ordena a fila e da o
                # bonus de espera -- e nada registrava QUAL worker detinha a tarefa.
                async with conn.execute("PRAGMA table_info(tasks)") as cursor:
                    task_columns = {row[1] for row in await cursor.fetchall()}
                if "claimed_by" not in task_columns:
                    await conn.execute("ALTER TABLE tasks ADD COLUMN claimed_by TEXT")
                if "claimed_at" not in task_columns:
                    await conn.execute("ALTER TABLE tasks ADD COLUMN claimed_at TEXT")
                if "model" not in task_columns:
                    await conn.execute("ALTER TABLE tasks ADD COLUMN model TEXT")

                # SOTA: Partial Expression Index para Extracao O(1) na Fila DAG com 10.000+ Tarefas
                await conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_sota_dag_extraction ON tasks (
                    status,
                    CASE priority WHEN 'critical' THEN 1 WHEN 'high' THEN 2 WHEN 'medium' THEN 3 WHEN 'low' THEN 4 ELSE 3 END,
                    timestamp
                ) WHERE status = 'pending';
            """)

                await conn.execute("""
                CREATE TABLE IF NOT EXISTS api_usage (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task_id TEXT NOT NULL,
                    agent TEXT NOT NULL,
                    model TEXT NOT NULL,
                    provider TEXT NOT NULL,
                    prompt_tokens INTEGER,
                    completion_tokens INTEGER,
                    total_tokens INTEGER,
                    timestamp TEXT NOT NULL
                )
            """)

                await conn.execute("""
                CREATE TABLE IF NOT EXISTS key_usage_metrics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    provider TEXT NOT NULL,
                    key_hash TEXT NOT NULL,
                    status TEXT NOT NULL,
                    latency_ms INTEGER,
                    error_class TEXT,
                    error_detail TEXT,
                    model TEXT,
                    agent TEXT,
                    task_id TEXT,
                    total_tokens INTEGER,
                    timestamp TEXT NOT NULL
                )
            """)
                await conn.execute(
                    "CREATE INDEX IF NOT EXISTS idx_key_usage_provider_hash_time ON key_usage_metrics (provider, key_hash, timestamp)"
                )

                await conn.execute("""
                CREATE TABLE IF NOT EXISTS daily_usage ( date TEXT PRIMARY KEY, call_count INTEGER NOT NULL )
                """)
                await conn.execute("CREATE TABLE IF NOT EXISTS system_state ( key TEXT PRIMARY KEY, value TEXT )")

                # SOTA: SQL View consolidada para Prometheus & Realtime Dashboard
                #
                # BK-08: a janela comparava `timestamp >= datetime('now','-1 hour')`.
                # O gravado e ISO com 'T'; datetime() devolve com espaco, e 'T' > ' '
                # fazia a "ultima hora" valer desde 00:00 UTC. strftime com 'T' casa o
                # formato. DROP antes do CREATE: `IF NOT EXISTS` manteria a view velha
                # em todo banco ja existente.
                await conn.execute("DROP VIEW IF EXISTS v_nexus_realtime_metrics")
                await conn.execute("""
                CREATE VIEW v_nexus_realtime_metrics AS
                SELECT
                    (SELECT COUNT(*) FROM tasks WHERE status = 'pending') AS tasks_pending,
                    (SELECT COUNT(*) FROM tasks WHERE status = 'running') AS tasks_running,
                    (SELECT COUNT(*) FROM tasks WHERE status = 'completed') AS tasks_completed,
                    (SELECT COUNT(*) FROM tasks WHERE status = 'failed') AS tasks_failed,
                    (SELECT COUNT(*) FROM tasks) AS tasks_total,
                    (SELECT COUNT(*) FROM llm_cache) AS cached_prompts_total,
                    (SELECT IFNULL(SUM(total_tokens), 0) FROM api_usage) AS total_tokens_consumed,
                    (SELECT IFNULL(AVG(latency_ms), 0.0) FROM key_usage_metrics WHERE timestamp >= strftime('%Y-%m-%dT%H:%M:%S', 'now', '-1 hour')) AS avg_latency_ms_1h;
                """)

                await conn.commit()
            self._is_initialized = True

    def _enforce_backup_retention_policy(self, backup_dir: Path, max_backups: int) -> None:
        """SOTA Guard: Preserva o armazenamento obliterando snapshots obsoletos."""
        try:
            # SOTA: Blindagem contra Path Traversal garantindo a relatividade de escopo.
            if not backup_dir.resolve().is_relative_to(self.base_path.resolve()):
                logger.error(
                    "[SEC] Bloqueio de Path Traversal no expurgo de backups: %s",
                    backup_dir,
                )
                return

            def _safe_mtime(p: Path) -> float:
                try:
                    return p.stat().st_mtime
                except OSError:
                    return 0.0

            backups = sorted(
                backup_dir.glob(f"{Path(self.db_path).stem}_*.db"),
                key=_safe_mtime,
                reverse=True,
            )
            if len(backups) > max_backups:
                for old_backup in backups[max_backups:]:
                    # SOTA: missing_ok=True erradica race conditions em execucoes concorrentes.
                    old_backup.unlink(missing_ok=True)
                    logger.info(
                        "[BACKUP] Snapshot termodinamico obsoleto obliterado: %s",
                        old_backup.name,
                    )
        except Exception:  # pylint: disable=broad-exception-caught
            logger.exception("[BACKUP] Falha estrutural ao aplicar a politica de retencao")

    async def online_backup(self) -> None:
        """
        Cria um snapshot ACID do banco SQLite atraves da API nativa de Backup Online.
        Assegura consistencia absoluta sem causar locks no ecossistema ativo.
        """
        if getattr(self, "_is_memory", False):
            logger.info("[BACKUP] Salvaguarda online ignorada: Target reside em memoria volatil.")
            return

        backup_dir = Path(self.db_path).parent / "backups"
        backup_dir.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now(UTC).strftime("%Y%m%d_%H%M%S_%f")
        backup_path = backup_dir / f"{Path(self.db_path).stem}_{timestamp}.db"

        try:
            async with self._get_async_db() as source_db:
                await source_db.execute("PRAGMA wal_checkpoint(FULL)")
                async with aiosqlite.connect(backup_path, timeout=10.0) as backup_db:
                    await backup_db.execute(_PRAGMA_BUSY_TIMEOUT)
                    await source_db.backup(backup_db)
            logger.info("[BACKUP] Snapshot SOTA materializado com sucesso: %s", backup_path)
            await asyncio.to_thread(self._enforce_backup_retention_policy, backup_dir, 20)
        except Exception:  # pylint: disable=broad-exception-caught
            logger.exception("[BACKUP] Colapso durante a materializacao do snapshot online")
            if backup_path.exists():
                try:
                    backup_path.unlink()
                except Exception:  # pylint: disable=broad-exception-caught
                    logger.exception("[BACKUP] Falha ao obliterar fragmento corrompido de snapshot")

    async def add_task(self, task: Task) -> None:
        """Injeta uma nova diretriz na malha de execucao (Queue)."""
        async with self._get_async_db() as db:
            await db.execute(
                """
                INSERT INTO tasks
                (id, description, status, timestamp, agent, model, priority, metadata, completedAt)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    task.id,
                    task.description,
                    task.status,
                    task.timestamp,
                    task.agent,
                    task.model,
                    task.metadata.get("priority", "normal") if task.metadata else "normal",
                    orjson.dumps(task.metadata).decode("utf-8") if task.metadata else "{}",
                    task.completedAt,
                ),
            )
            await db.commit()

    async def get_task(self, task_id: str) -> Task | None:
        """Consulta pontual de estado (O(1)) de uma tarefa."""
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            async with db.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)) as cursor:
                row = await cursor.fetchone()
                if row:
                    return self._row_to_task(row)
        return None

    async def get_next_task(self) -> Task | None:
        """
        SOTA GOLD: Extracao de Grafo DAG usando Common Table Expressions (CTEs).
        Isola a filtragem primaria da complexidade de juncao JSON, maximizando hit-rate no indice.
        """
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            query = """
                WITH pending_tasks AS (
                    SELECT * FROM tasks WHERE status = 'pending'
                ),
                ready_tasks AS (
                    SELECT t1.* FROM pending_tasks AS t1
                    WHERE NOT EXISTS (
                        SELECT 1 FROM json_each(
                            CASE WHEN json_valid(t1.metadata) THEN t1.metadata ELSE '{}' END,
                            '$.depends_on'
                        ) AS dep
                        LEFT JOIN tasks AS t2 ON t2.id = dep.value
                        WHERE t2.id IS NULL OR t2.status NOT IN ('completed', 'cancelled')
                    )
                )
                SELECT * FROM ready_tasks
                ORDER BY
                    CASE priority WHEN 'critical' THEN 1 WHEN 'high' THEN 2 WHEN 'medium' THEN 3 WHEN 'low' THEN 4 ELSE 3 END,
                    timestamp ASC
                LIMIT 1
            """
            async with db.execute(query) as cursor:
                row = await cursor.fetchone()
            if row:
                return self._row_to_task(row)
        return None

    async def get_realtime_metrics(self) -> dict[str, Any]:
        """Recupera metricas consolidadas em tempo real a partir da SQL View."""
        async with self._get_async_db() as db, db.execute("SELECT * FROM v_nexus_realtime_metrics") as cursor:
            row = await cursor.fetchone()
            if row and cursor.description:
                col_names = [d[0] for d in cursor.description]
                return dict(zip(col_names, row, strict=False))
        return {}

    async def claim_task(self, task_id: str, worker_id: str | None = None) -> bool:
        """
        Reserva atomicamente uma tarefa para execucao exclusiva (CAS: Compare-And-Swap).
        Retorna True se a tarefa estava 'pending' e foi promovida para 'running';
        Retorna False se ja foi reivindicada por outro worker concorrente.

        A reserva grava `claimed_at` e `claimed_by`, e NAO toca `timestamp`, que e a
        hora de criacao (BK-11).
        """
        async with self._get_async_db() as db:
            cursor = await db.execute(
                "UPDATE tasks SET status = 'running', claimed_at = ?, claimed_by = ? WHERE id = ? AND status = 'pending'",
                (datetime.now(UTC).isoformat(), worker_id, task_id),
            )
            await db.commit()
            return cursor.rowcount > 0

    #: Status aceitos pelo modelo `Task`. Gravar outro valor faria `_row_to_task`
    #: levantar ValidationError e derrubar `get_tasks` inteiro -- e com ele o
    #: despacho do worker.
    VALID_STATUSES = frozenset({"pending", "running", "completed", "failed", "cancelled"})

    async def update_task_status(self, task_id: str, new_status: str) -> None:
        """Transicao de estado autonoma com timestamping automatico."""
        if new_status not in self.VALID_STATUSES:
            raise ValueError(f"Status de tarefa invalido: {new_status!r}")
        completed_at = datetime.now(UTC).isoformat() if new_status in ["completed", "failed"] else None
        async with self._get_async_db() as db:
            # Sair de 'running' encerra a posse: a tarefa nao pertence mais a worker algum.
            if completed_at:
                await db.execute(
                    "UPDATE tasks SET status = ?, completedAt = ?, claimed_by = NULL WHERE id = ?",
                    (new_status, completed_at, task_id),
                )
            elif new_status == "running":
                await db.execute(
                    "UPDATE tasks SET status = ?, completedAt = NULL WHERE id = ?",
                    (new_status, task_id),
                )
            else:
                await db.execute(
                    "UPDATE tasks SET status = ?, claimed_by = NULL, claimed_at = NULL WHERE id = ?",
                    (new_status, task_id),
                )
            await db.commit()

    async def get_task_statuses(self, task_ids: Iterable[str]) -> dict[str, str | None]:
        """Status atual de cada id pedido; id inexistente mapeia para None."""
        ids = list(dict.fromkeys(task_ids))
        result: dict[str, str | None] = dict.fromkeys(ids)
        if not ids:
            return result
        async with self._get_async_db() as db:
            for start in range(0, len(ids), 500):
                chunk = ids[start : start + 500]
                placeholders = ",".join("?" for _ in chunk)
                async with db.execute(
                    f"SELECT id, status FROM tasks WHERE id IN ({placeholders})",  # noqa: S608 Record-Id: SQL-PLACEHOLDERS-2026-09-16
                    chunk,
                ) as cursor:
                    for row in await cursor.fetchall():
                        result[row[0]] = row[1]
        return result

    async def get_running_claims(self) -> list[tuple[str, str | None]]:
        """Pares (id, claimed_by) de toda tarefa em 'running'."""
        async with (
            self._get_async_db() as db,
            db.execute("SELECT id, claimed_by FROM tasks WHERE status = 'running'") as cursor,
        ):
            return [(row[0], row[1]) for row in await cursor.fetchall()]

    async def release_running_tasks(self, task_ids: Iterable[str]) -> int:
        """Devolve a 'pending' as tarefas indicadas que ainda estao 'running'."""
        ids = list(dict.fromkeys(task_ids))
        released = 0
        if not ids:
            return released
        async with self._get_async_db() as db:
            for start in range(0, len(ids), 500):
                chunk = ids[start : start + 500]
                placeholders = ",".join("?" for _ in chunk)
                cursor = await db.execute(
                    "UPDATE tasks SET status = 'pending', claimed_by = NULL, claimed_at = NULL "  # noqa: S608 Record-Id: SQL-PLACEHOLDERS-2026-09-16
                    f"WHERE status = 'running' AND id IN ({placeholders})",
                    chunk,
                )
                released += cursor.rowcount
            await db.commit()
        return released

    async def release_tasks_claimed_by(self, worker_id: str) -> int:
        """Devolve a 'pending' so as tarefas 'running' reservadas por `worker_id`."""
        async with self._get_async_db() as db:
            cursor = await db.execute(
                "UPDATE tasks SET status = 'pending', claimed_by = NULL, claimed_at = NULL "
                "WHERE status = 'running' AND claimed_by = ?",
                (worker_id,),
            )
            await db.commit()
            return cursor.rowcount

    async def update_task_metadata(self, task_id: str, metadata_patch: dict[str, Any], merge: bool = True) -> None:
        """
        Atualiza os metadados de forma cirurgica e Thread-Safe (BEGIN EXCLUSIVE).
        Preserva a integridade do JSON original durante mutacoes concorrentes.
        """
        async with self._get_async_db() as db:
            await db.execute("BEGIN EXCLUSIVE")
            db.row_factory = sqlite3.Row
            async with db.execute("SELECT metadata FROM tasks WHERE id = ?", (task_id,)) as cursor:
                row = await cursor.fetchone()

            if not row:
                await db.rollback()
                return

            current = {}
            if row["metadata"]:
                try:
                    current = orjson.loads(row["metadata"])
                except orjson.JSONDecodeError:
                    logger.exception(
                        "[DAL] Entropia semantica detectada: Corrupcao JSON na tarefa %s",
                        task_id,
                    )
                    current = {}

            updated = dict(current) if merge else {}
            updated.update(metadata_patch or {})

            await db.execute(
                "UPDATE tasks SET metadata = ?, priority = ? WHERE id = ?",
                (
                    orjson.dumps(updated).decode("utf-8"),
                    updated.get("priority", current.get("priority", "normal")),
                    task_id,
                ),
            )
            await db.commit()

    async def delete_task(self, task_id: str) -> None:
        """Obliterar tarefa do Kernel."""
        async with self._get_async_db() as db:
            await db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            await db.commit()

    async def recover_stalled_tasks(self, max_running_minutes: int = 15) -> int:
        """
        SOTA GOLD Auto-Cura: Detecta e recupera tarefas travadas no status 'running'.
        Reseta para 'pending' incrementando retentativas, ou falha se ultrapassar o limite de 3.
        Otimizacao ACID Absoluta: Resolvido via SQLite JSON1 na camada C (Zero Python Loops).
        """
        now_dt = datetime.now(UTC)
        now_iso = now_dt.isoformat()
        cutoff = (now_dt - timedelta(minutes=max_running_minutes)).isoformat()

        # A idade de uma tarefa travada conta da RESERVA (`claimed_at`); `timestamp`
        # e a criacao e nao e mais reescrito aqui (BK-11). Linhas anteriores a
        # coluna caem no COALESCE.
        query = """
            UPDATE tasks
            SET
                status = CASE WHEN COALESCE(json_extract(metadata, '$.retry_count'), 0) + 1 < 3 THEN 'pending' ELSE 'failed' END,
                claimed_by = NULL,
                claimed_at = NULL,
                completedAt = CASE WHEN COALESCE(json_extract(metadata, '$.retry_count'), 0) + 1 < 3 THEN completedAt ELSE ? END,
                metadata = json_set(
                    COALESCE(metadata, '{}'),
                    '$.retry_count', COALESCE(json_extract(metadata, '$.retry_count'), 0) + 1,
                    '$.last_stall_reason', CASE
                        WHEN COALESCE(json_extract(metadata, '$.retry_count'), 0) + 1 < 3
                        THEN 'Recuperado apos ' || ? || ' minutos travado.'
                        ELSE 'Processamento abortado: Limite maximo de retentativas de travamento atingido.'
                    END
                )
            WHERE status = 'running' AND COALESCE(claimed_at, timestamp) < ? AND json_valid(COALESCE(metadata, '{}'))
            RETURNING id, status, json_extract(metadata, '$.retry_count') as retries, description;
        """
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            async with db.execute(query, (now_iso, str(max_running_minutes), cutoff)) as cursor:
                recovered_rows = list(await cursor.fetchall())
            await db.commit()

        for row in recovered_rows:
            task_id = row["id"]
            new_status = row["status"]
            retries = int(row["retries"] or 1)
            desc = row["description"]

            if new_status == "pending":
                logger.warning(
                    "[AUTO-HEAL] Tarefa '%s' ressucitada. Retentativa %d/3.",
                    task_id,
                    retries,
                )
                if send_toast is not None:
                    send_toast(
                        "[WARN] Auto-Cura SOTA",
                        f"Tarefa '{desc[:30]}' ressuscitada (Tenta {retries}/3)",
                        "warning",
                    )
            else:
                logger.error(
                    "[AUTO-HEAL] Tarefa '%s' falhou definitivamente apos %d travamentos.",
                    task_id,
                    retries,
                )

        return len(recovered_rows)

    async def promote_starved_tasks(self, max_wait_hours: int = 2) -> int:
        """
        SOTA GOLD Anti-Starvation: Promove a prioridade de tarefas pendentes ha muito tempo.
        Evita que tarefas 'low' ou 'medium' fiquem bloqueadas indefinidamente por tarefas criticas.
        Otimizacao ACID Absoluta: Resolvido via SQLite JSON1 na camada C (Zero Python Loops).
        """
        cutoff = (datetime.now(UTC) - timedelta(hours=max_wait_hours)).isoformat()
        now_iso = datetime.now(UTC).isoformat()

        query = """
            UPDATE tasks
            SET
                metadata = json_set(
                    COALESCE(metadata, '{}'),
                    '$.original_priority', COALESCE(priority, 'normal'),
                    '$.priority', CASE COALESCE(priority, 'normal')
                        WHEN 'low' THEN 'medium'
                        WHEN 'normal' THEN 'high'
                        WHEN 'medium' THEN 'high'
                        WHEN 'high' THEN 'critical'
                        ELSE 'critical'
                    END,
                    '$.promoted_at', ?
                ),
                priority = CASE COALESCE(priority, 'normal')
                    WHEN 'low' THEN 'medium'
                    WHEN 'normal' THEN 'high'
                    WHEN 'medium' THEN 'high'
                    WHEN 'high' THEN 'critical'
                    ELSE 'critical'
                END
            WHERE status = 'pending' AND timestamp < ? AND COALESCE(priority, 'normal') != 'critical' AND json_valid(COALESCE(metadata, '{}'))
            RETURNING id, priority, json_extract(metadata, '$.original_priority') as old_priority;
        """
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            async with db.execute(query, (now_iso, cutoff)) as cursor:
                promoted_rows = list(await cursor.fetchall())

            for row in promoted_rows:
                logger.info(
                    "[ANTI-STARVATION] Tarefa '%s' promovida de '%s' para '%s' (Espera > %d horas).",
                    row["id"],
                    row["old_priority"],
                    row["priority"],
                    max_wait_hours,
                )

            await db.commit()
        return len(promoted_rows)

    async def get_tasks(
        self, status: str | None = None, since_hours: int | None = None, limit: int | None = None
    ) -> list[Task]:
        """Varredura historica da fila com filtros de estado e temporalidade."""
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            query = "SELECT * FROM tasks"
            params: list[Any] = []
            conditions: list[str] = []

            if status:
                conditions.append("status = ?")
                params.append(status)
            if since_hours is not None and since_hours > 0:
                cutoff = (datetime.now(UTC) - timedelta(hours=since_hours)).isoformat()
                conditions.append("timestamp >= ?")
                params.append(cutoff)

            if limit is not None and not 1 <= limit <= 500:
                raise ValueError("limit deve estar entre 1 e 500.")

            if conditions:
                query += " WHERE " + " AND ".join(conditions)

            query += " ORDER BY timestamp DESC"
            if limit is not None:
                query += " LIMIT ?"
                params.append(limit)
            async with db.execute(query, params) as cursor:
                rows = await cursor.fetchall()
            return [self._row_to_task(row) for row in rows]

    async def get_task_counts(self) -> dict[str, int]:
        """Fotografia termodinamica do estado atual da fila."""
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            async with db.execute("SELECT status, COUNT(*) as count FROM tasks GROUP BY status") as cursor:
                rows = await cursor.fetchall()
                counts = {"pending": 0, "running": 0, "completed": 0, "failed": 0}
                for r in rows:
                    status_name = r["status"]
                    if status_name in counts or status_name == "cancelled":
                        counts[status_name] = r["count"]
                return counts

    async def get_performance_history(self) -> list[dict[str, Any]]:
        """Extrai o ritmo de processamento sistemico diario."""
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            query = """
                SELECT date(completedAt) as day, COUNT(*) as count
                FROM tasks
                WHERE status = 'completed' AND completedAt IS NOT NULL
                GROUP BY day
                ORDER BY day ASC
            """
            async with db.execute(query) as cursor:
                rows = await cursor.fetchall()
                return [{"day": r["day"], "count": r["count"]} for r in rows]

    def _canonicalize_prompt(self, prompt: str) -> str:
        """SOTA GOLD: Normaliza o prompt reduzindo espacos redundantes e quebras de linha."""
        if not prompt:
            return ""
        # 1. Normalizar quebras de linha
        p = prompt.replace("\r\n", "\n").replace("\r", "\n")
        # 2. Substituir sequencias longas de espacos e tabulacoes por um unico espaco, preservando quebras de linha
        p = re.sub(r"[ \t]+", " ", p)
        # 3. Remover espacos no inicio e fim de cada linha
        p = "\n".join(line.strip() for line in p.split("\n"))
        # 4. Remover multiplas linhas vazias consecutivas
        p = re.sub(r"\n+", "\n", p)
        return p.strip()

    async def get_llm_cache(self, model: str, prompt: str) -> str | None:
        """Consulta otimizada a Memoria Cache (Evita chamadas redundantes e gastos de API)."""
        canon_prompt = self._canonicalize_prompt(prompt)
        async with self._get_async_db() as db:
            async with db.execute(
                "SELECT response FROM llm_cache WHERE model = ? AND prompt = ?",
                (model, canon_prompt),
            ) as cursor:
                row = await cursor.fetchone()
                if row is not None:
                    return row[0]
            if model.startswith("@"):
                async with db.execute(
                    "SELECT response FROM llm_cache WHERE prompt = ? ORDER BY timestamp DESC LIMIT 1",
                    (canon_prompt,),
                ) as cursor:
                    row = await cursor.fetchone()
                    if row is not None:
                        return row[0]
        return None

    async def get_first_cached_response(self, models: Iterable[str], prompt: str) -> str | None:
        """Consulta otimizada a primeira resposta em cache via Single-Query IN()."""
        canon_prompt = self._canonicalize_prompt(prompt)
        models_list = list(models)
        if not models_list:
            return None

        placeholders = ",".join("?" for _ in models_list)
        async with self._get_async_db() as db:
            query = f"""
                SELECT response FROM llm_cache
                WHERE prompt = ? AND model IN ({placeholders})
                ORDER BY timestamp DESC
                LIMIT 1
            """  # noqa: S608
            async with db.execute(query, (canon_prompt, *models_list)) as cursor:
                row = await cursor.fetchone()
                if row is not None:
                    return row[0]

            # SOTA: Fallback Generico reutilizando a mesma conexao
            generic_models = [m for m in models_list if m.startswith("@")]
            if generic_models:
                placeholders_gen = ",".join("?" for _ in generic_models)
                query_gen = f"""
                    SELECT response FROM llm_cache
                    WHERE prompt = ? AND model IN ({placeholders_gen})
                    ORDER BY timestamp DESC
                    LIMIT 1
                """  # noqa: S608
                async with db.execute(query_gen, (canon_prompt, *generic_models)) as cursor:
                    row = await cursor.fetchone()
                    if row is not None:
                        return row[0]
        return None

    async def update_llm_cache(self, model: str, prompt: str, response: str) -> None:
        """Injeta a resposta gerada na Memoria Cache."""
        if response is None:
            logger.warning("[CACHE] Ingestao rejeitada: Resposta nula identificada.")
            return
        canon_prompt = self._canonicalize_prompt(prompt)
        timestamp = datetime.now(UTC).isoformat()
        async with self._get_async_db() as db:
            await db.execute(
                """
                INSERT OR REPLACE INTO llm_cache (model, prompt, response, timestamp)
                VALUES (?, ?, ?, ?)
            """,
                (model, canon_prompt, response, timestamp),
            )
            await db.commit()

    async def record_api_usage(
        self,
        task_id: str,
        agent: str,
        model: str,
        provider: str,
        prompt_tokens: int,
        completion_tokens: int,
    ) -> None:
        """Telemetria Financeira SOTA: Registro imutavel de custo computacional."""
        total = prompt_tokens + completion_tokens
        timestamp = datetime.now(UTC).isoformat()
        async with self._get_async_db() as db:
            await db.execute(
                """
                INSERT INTO api_usage (task_id, agent, model, provider, prompt_tokens, completion_tokens, total_tokens, timestamp)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    task_id,
                    agent,
                    model,
                    provider,
                    prompt_tokens,
                    completion_tokens,
                    total,
                    timestamp,
                ),
            )
            await db.commit()

    async def record_key_usage_metric(
        self,
        provider: str,
        key_hash: str,
        status: str,
        latency_ms: int | None = None,
        error_class: str | None = None,
        error_detail: str | None = None,
        model: str | None = None,
        agent: str | None = None,
        task_id: str | None = None,
        total_tokens: int | None = None,
    ) -> None:
        """Telemetria Operacional SOTA: Rastreador de saude do fluxo de rede e chaves de API."""
        timestamp = datetime.now(UTC).isoformat()
        async with self._get_async_db() as db:
            await db.execute(
                """
                INSERT INTO key_usage_metrics (
                    provider, key_hash, status, latency_ms, error_class, error_detail,
                    model, agent, task_id, total_tokens, timestamp
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    provider,
                    key_hash,
                    status,
                    latency_ms,
                    error_class,
                    (error_detail[:512] if error_detail else None),
                    model,
                    agent,
                    task_id,
                    total_tokens,
                    timestamp,
                ),
            )
            await db.commit()

    async def get_key_recent_stats(
        self,
        provider: str,
        key_hash: str,
        window_minutes: int = 180,
    ) -> dict[str, Any]:
        """Antevisao termodinamica da saude da API em janela deslizante."""
        cutoff = (datetime.now(UTC) - timedelta(minutes=window_minutes)).isoformat()
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            async with db.execute(
                """
                SELECT
                    COUNT(*) AS attempts,
                    SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) AS successes,
                    SUM(CASE WHEN status!='success' THEN 1 ELSE 0 END) AS failures,
                    AVG(latency_ms) AS avg_latency_ms,
                    AVG(total_tokens) AS avg_tokens
                FROM key_usage_metrics
                WHERE provider = ? AND key_hash = ? AND timestamp >= ?
            """,
                (provider, key_hash, cutoff),
            ) as cursor:
                row = await cursor.fetchone()

        if not row or row["attempts"] is None or row["attempts"] == 0:
            return {
                "attempts": 0,
                "successes": 0,
                "failures": 0,
                "avg_latency_ms": None,
                "avg_tokens": None,
            }
        return {
            "attempts": int(row["attempts"]),
            "successes": int(row["successes"] or 0),
            "failures": int(row["failures"] or 0),
            "avg_latency_ms": float(row["avg_latency_ms"]) if row["avg_latency_ms"] is not None else None,
            "avg_tokens": float(row["avg_tokens"]) if row["avg_tokens"] is not None else None,
        }

    async def get_keys_recent_stats_batch(
        self,
        provider: str,
        key_hashes: list[str],
        window_minutes: int = 180,
    ) -> dict[str, dict[str, Any]]:
        """Consulta em lote estatisticas recentes de todas as chaves de um provider (1 query SQL)."""
        if not key_hashes:
            return {}

        cutoff = (datetime.now(UTC) - timedelta(minutes=window_minutes)).isoformat()
        query = (
            "SELECT key_hash, COUNT(*) AS attempts, "
            "SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) AS successes, "
            "SUM(CASE WHEN status!='success' THEN 1 ELSE 0 END) AS failures, "
            "AVG(latency_ms) AS avg_latency_ms, AVG(total_tokens) AS avg_tokens "
            "FROM key_usage_metrics "
            "WHERE provider = ? AND timestamp >= ? AND key_hash IN (SELECT value FROM json_each(?)) "
            "GROUP BY key_hash"
        )
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            async with db.execute(query, (provider, cutoff, orjson.dumps(key_hashes).decode("utf-8"))) as cursor:
                rows = await cursor.fetchall()

        empty = {"attempts": 0, "successes": 0, "failures": 0, "avg_latency_ms": None, "avg_tokens": None}
        out: dict[str, dict[str, Any]] = {kh: dict(empty) for kh in key_hashes}
        for row in rows:
            out[str(row["key_hash"])] = {
                "attempts": int(row["attempts"] or 0),
                "successes": int(row["successes"] or 0),
                "failures": int(row["failures"] or 0),
                "avg_latency_ms": float(row["avg_latency_ms"]) if row["avg_latency_ms"] is not None else None,
                "avg_tokens": float(row["avg_tokens"]) if row["avg_tokens"] is not None else None,
            }
        return out

    async def get_key_health_report(
        self,
        window_minutes: int = 180,
    ) -> list[dict[str, Any]]:
        """Relatorio matriz de resiliencia e estabilidade das integracoes externas."""
        cutoff = (datetime.now(UTC) - timedelta(minutes=window_minutes)).isoformat()
        async with self._get_async_db() as db:
            db.row_factory = sqlite3.Row
            async with db.execute(
                """
                SELECT
                    provider,
                    key_hash,
                    COUNT(*) AS attempts,
                    SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) AS successes,
                    SUM(CASE WHEN status!='success' THEN 1 ELSE 0 END) AS failures,
                    AVG(latency_ms) AS avg_latency_ms,
                    AVG(total_tokens) AS avg_tokens,
                    MAX(timestamp) AS last_seen
                FROM key_usage_metrics
                WHERE timestamp >= ?
                GROUP BY provider, key_hash
                ORDER BY attempts DESC, successes DESC
            """,
                (cutoff,),
            ) as cursor:
                rows = await cursor.fetchall()

        report = []
        for row in rows:
            attempts = int(row["attempts"] or 0)
            successes = int(row["successes"] or 0)
            failures = int(row["failures"] or 0)
            success_rate = (successes / attempts) if attempts else 0.0

            avg_latency = float(row["avg_latency_ms"]) if row["avg_latency_ms"] is not None else 1200.0
            latency_penalty = min(avg_latency / 50.0, 20.0)
            failure_penalty = min(failures * 5.0, 30.0)
            health_score = max(0.0, min(100.0, (success_rate * 100.0) - latency_penalty - failure_penalty))
            is_anomaly = (failures / attempts > 0.3) or (avg_latency > 3000.0)

            report.append(
                {
                    "provider": row["provider"],
                    "key_hash": row["key_hash"],
                    "attempts": attempts,
                    "successes": successes,
                    "failures": failures,
                    "success_rate": round(success_rate, 4),
                    "avg_latency_ms": float(row["avg_latency_ms"]) if row["avg_latency_ms"] is not None else None,
                    "avg_tokens": float(row["avg_tokens"]) if row["avg_tokens"] is not None else None,
                    "last_seen": row["last_seen"],
                    "health_score": round(health_score, 2),
                    "is_anomaly": is_anomaly,
                }
            )
        return report

    async def get_daily_budget_usage(self) -> int:
        """Retorna o uso do orcamento diario do LLM."""
        today = datetime.now(UTC).strftime("%Y-%m-%d")
        async with self._get_async_db() as db:
            async with db.execute("SELECT call_count FROM daily_usage WHERE date = ?", (today,)) as cursor:
                row = await cursor.fetchone()
            return row[0] if row else 0

    async def check_and_increment_usage(self, daily_budget: int = 5000) -> bool:
        """
        SOTA Guard: Impede estouramento de cota diaria de requisicoes.
        Avaliacao atomica e Thread-Safe.
        """
        today = datetime.now(UTC).strftime("%Y-%m-%d")
        async with self._get_async_db() as db:
            await db.execute("BEGIN EXCLUSIVE")
            async with db.execute("SELECT call_count FROM daily_usage WHERE date = ?", (today,)) as cursor:
                row = await cursor.fetchone()

            current_count = row[0] if row else 0
            if current_count >= daily_budget:
                await db.rollback()
                return False

            await db.execute(
                """
                INSERT INTO daily_usage (date, call_count) VALUES (?, 1)
                ON CONFLICT(date) DO UPDATE SET call_count = call_count + 1
            """,
                (today,),
            )
            await db.commit()
            return True

    async def get_system_state(self, key: str) -> str | None:
        """Consulta a malha de estado dinamico (K-V store)."""
        async with (
            self._get_async_db() as db,
            db.execute("SELECT value FROM system_state WHERE key = ?", (key,)) as cursor,
        ):
            row = await cursor.fetchone()
            return row[0] if row else None

    async def set_system_state(self, key: str, value: str) -> None:
        """Muta o estado global de sistema garantindo persistencia imediata."""
        async with self._get_async_db() as db:
            await db.execute(
                "INSERT OR REPLACE INTO system_state (key, value) VALUES (?, ?)",
                (key, value),
            )
            await db.commit()

    async def perform_maintenance(self) -> None:
        """
        Executa operacoes de manutencao profunda (VACUUM / ANALYZE).
        Otimiza a fragmentacao do disco e atualiza as estatisticas do Query Planner.
        """
        if getattr(self, "_is_memory", False):
            return

        logger.info("[DB] Iniciando manutencao profunda (VACUUM/ANALYZE)...")
        try:
            async with self._get_async_db() as db:
                # SOTA: Otimizacao de fragmentacao
                await db.execute("PRAGMA threads=8;")
                await db.execute("PRAGMA optimize;")
                await db.execute("VACUUM;")
                await db.execute("ANALYZE;")
            logger.info("[DB] Manutencao concluida com sucesso (Vazio Operacional restaurado).")
        except Exception:  # pylint: disable=broad-exception-caught
            logger.exception("[DB] Falha durante a manutencao profunda")

    async def cleanup(self, days: int = 30) -> None:
        """
        Expurgo Termodinamico SOTA.
        Transfere o estado resolvido para tabelas frias e vaporiza o lixo estatico,
        restaurando o Vazio Operacional da aplicacao.
        """
        cutoff = (datetime.now(UTC) - timedelta(days=days)).isoformat()
        cutoff_date = datetime.now(UTC) - timedelta(days=days)

        await self._archive_and_tasks(cutoff)
        await self._prune_retention_tables()
        self._purge_obsolete_files(cutoff_date)
        # SOTA: Executa manutencao apos o expurgo massivo
        await self.perform_maintenance()
        gc.collect()

    async def _prune_retention_tables(self) -> None:
        """Executa poda temporal nas tabelas historicas e caches de longa vida."""
        now_dt = datetime.now(UTC)
        cutoff_30d = (now_dt - timedelta(days=30)).isoformat()
        cutoff_90d = (now_dt - timedelta(days=90)).isoformat()
        retention_queries = (
            ("DELETE FROM archive_tasks WHERE timestamp < ?", cutoff_90d),
            ("DELETE FROM llm_cache WHERE timestamp < ?", cutoff_30d),
            ("DELETE FROM api_usage WHERE timestamp < ?", cutoff_90d),
            ("DELETE FROM key_usage_metrics WHERE timestamp < ?", cutoff_30d),
        )
        async with self._get_async_db() as db:
            for sql, limit_iso in retention_queries:
                await db.execute(sql, (limit_iso,))
            await db.commit()

    async def _archive_and_tasks(self, cutoff: str) -> None:
        """Transfere tarefas completadas/falhas para o arquivo frio."""
        async with self._get_async_db() as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS archive_tasks (
                    id TEXT PRIMARY KEY,
                    description TEXT,
                    status TEXT,
                    timestamp TEXT,
                    agent TEXT,
                    priority TEXT,
                    metadata TEXT,
                    completedAt TEXT
                )
            """)

            protected_agents = tuple(_core_config.PROTECTED_AGENTS_FROM_CLEANUP)
            placeholders = ",".join("?" for _ in protected_agents)

            # SOTA Guard: Query construida de forma direta para o Ruff acatar o noqa com precisao
            # Colunas explicitas: `tasks` ganhou claimed_by/claimed_at, e `SELECT *`
            # contra as 8 colunas de archive_tasks falharia por contagem.
            insert_query = (
                f"INSERT OR IGNORE INTO archive_tasks "  # noqa: S608 Record-Id: SQL-PLACEHOLDERS-2026-09-16
                f"(id, description, status, timestamp, agent, priority, metadata, completedAt) "
                f"SELECT id, description, status, timestamp, agent, priority, metadata, completedAt FROM tasks "
                f"WHERE status IN ('completed', 'failed') AND timestamp < ? "
                f"AND agent NOT IN ({placeholders})"
            )

            await db.execute(insert_query, (cutoff, *protected_agents))

            delete_query = (
                f"DELETE FROM tasks WHERE status IN ('completed', 'failed') "  # noqa: S608
                f"AND timestamp < ? AND agent NOT IN ({placeholders})"
            )

            cursor = await db.execute(delete_query, (cutoff, *protected_agents))

            deleted_rows = cursor.rowcount
            await db.commit()
            logger.info(
                "[CLEANUP] %d operacoes antigas arquivadas e expurgadas (Amnesia Seletiva).",
                deleted_rows,
            )

    def _purge_obsolete_files(self, cutoff_date: datetime) -> None:
        """Itera sobre os diretorios alvo aniquilando arquivos inativos."""
        directories_to_clean = [
            ".claude/AUDITORIA",
            ".claude/logs",
            ".claude/RELATORIOS",
        ]
        empty_dirs = []
        deleted_count = 0

        for dir_name in directories_to_clean:
            target_dir = self.base_path / dir_name
            if not target_dir.exists():
                continue

            deleted, dirs = self._process_directory_purge(target_dir, cutoff_date)
            deleted_count += deleted
            empty_dirs.extend(dirs)

        if deleted_count > 0:
            logger.info(
                "[CLEANUP] %d artefatos obsoletos (logs/resultados) foram desintegrados.",
                deleted_count,
            )

        self._remove_empty_dirs(empty_dirs)

    def _process_directory_purge(self, target_dir: Path, cutoff_date: datetime) -> tuple[int, list[Path]]:
        """Varre o diretorio e oblitera artefatos baseados no mtime."""
        deleted_count = 0
        empty_dirs = []
        for item in target_dir.rglob("*"):
            if item.is_dir():
                empty_dirs.append(item)
            elif item.is_file():
                try:
                    is_empty = item.stat().st_size == 0
                    mtime_dt = datetime.fromtimestamp(item.stat().st_mtime, tz=UTC)
                    if is_empty or mtime_dt < cutoff_date:
                        item.unlink()
                        deleted_count += 1
                except OSError:
                    pass
        return deleted_count, empty_dirs

    def _remove_empty_dirs(self, empty_dirs: list[Path]) -> None:
        """Remove diretorios da arvore caso nao possuam mais filhos."""
        empty_dirs.sort(key=lambda p: len(p.parts), reverse=True)
        for d in empty_dirs:
            try:
                if not any(d.iterdir()):
                    d.rmdir()
            except OSError:
                continue

    def _row_to_task(self, row: sqlite3.Row) -> Task:
        """Deserializa uma linha do banco em um objeto Task."""
        row_data: dict[str, Any] = dict(zip(row.keys(), row, strict=True))
        metadata = {}
        if row_data["metadata"]:
            try:
                metadata = orjson.loads(row_data["metadata"])
            except orjson.JSONDecodeError:
                logger.exception(
                    "[DAL] Entropia semantica extrema: Impossivel decodificar a carga JSON para a tarefa %s",
                    row_data["id"],
                )

        agent_name = row_data["agent"]
        # SOTA: Resolucao Retroativa. @seo anexado por @curator.
        legacy_agents = {"@seo": "@curator"}  # pylint: disable=line-too-long
        if agent_name in legacy_agents:
            agent_name = legacy_agents[agent_name]
        elif (
            agent_name not in {"@subagent", "@subagents"}
            and not agent_name.startswith("@sub_")
            and agent_name not in _core_config.VALID_AGENTS
        ):
            logger.warning(
                "[DAL] Agente '%s' nao encontrado no manifesto. Fallback para @chico.",
                agent_name,
            )
            agent_name = "@chico"

        task_model = row_data.get("model")

        return Task(
            id=row_data["id"],
            description=row_data["description"],
            status=row_data["status"],
            timestamp=row_data["timestamp"],
            agent=agent_name,
            model=task_model,
            completedAt=row_data["completedAt"],
            metadata=metadata,
        )
