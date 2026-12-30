"""
Web Server -- Micro-servidor SOTA (aiohttp) com routing e ciclo de vida.
"""

# pylint: disable=broad-exception-caught, import-outside-toplevel
import asyncio
import contextlib
import logging
import os
import time

from aiohttp import web

from api.v1.access_log import RequestCorrelationAccessLogger
from api.v1.handlers import (
    handle_add_task,
    handle_ask_oracle,
    handle_bucket_op,
    handle_calculate_perspective,
    handle_canonical_akq,
    handle_canonical_bluff_ratios,
    handle_canonical_clairvoyance,
    handle_canonical_geometric_sizing,
    handle_canonical_janda_mdf,
    handle_chrysalis_health,
    handle_chrysalis_validate_plan,
    handle_claudico_translate_action,
    handle_deepstack_resolve,
    handle_engine_capabilities,
    handle_evaluate_roi_decision,
    handle_files_create,
    handle_files_delete,
    handle_files_mkdir,
    handle_files_save,
    handle_frontend_logs,
    handle_get_db_summary,
    handle_get_key_health_summary,
    handle_get_key_observatory,
    handle_get_resource_usage,
    handle_get_skills_index,
    handle_get_state,
    handle_get_status,
    handle_get_system_status,
    handle_get_task_result,
    handle_get_tournaments,
    handle_health,
    handle_import_solver_tree,
    handle_list_files,
    handle_matrix_free_solve,
    handle_ping,
    handle_pluribus_solve,
    handle_pmev_egraph_optimize,
    handle_pmev_heatmap,
    handle_pmev_kkt_calibrate,
    handle_pmev_mfg_1d_solve,
    handle_probe_key_observatory,
    handle_prometheus_metrics,
    handle_rag_ingest,
    handle_rag_query,
    handle_rebel_pbs_evaluate,
    handle_route_skills,
    handle_s1_decide,
    handle_s1_probe,
    handle_set_state,
    handle_simulate_perspective_tree,
    handle_solver_portfolio_probe,
    handle_timesfm_forecast,
    handle_translate,
    handle_view_file,
    handle_web_search,
)
from api.v1.handlers_pmev_frontier import handle_pmev_evidence, handle_pmev_falsify, handle_pmev_live_audit
from api.v1.handlers_s1 import handle_s1_batch, handle_s1_gold, handle_s1_packs
from api.v1.http_metrics import HTTP_METRICS_KEY, RequestMetricsRegistry, http_metrics_middleware
from api.v1.keys import AUDIT_ENGINE_KEY, BG_TASKS_KEY, LAB_MANAGER_KEY, MANAGER_KEY, START_TIME_KEY
from api.v1.middleware import (
    auth_middleware,
    cookie_middleware,
    cors_middleware,
    rate_limit_middleware,
    security_headers_middleware,
)
from api.v1.middleware_correlation import request_correlation_middleware, request_id_response_prepare
from database.lab_manager import LabManager
from database.queue_manager import QueueManager

# Ponte autopoiética: os quatro operadores da base conectados ao barramento.
# Import aditivo — nenhum handler existente e alterado.
from httpmesh.bridge import mount_governance_bus  # noqa: E402
from llm.session import close_all_http_sessions

try:
    from monitoring.audit_engine import AuditEngine  # type: ignore
except Exception:  # noqa: BLE001 - fallback de resiliencia para ambientes sem modulo opcional

    class AuditEngine:
        """Fallback mock para o Motor de Auditoria."""

        def __init__(self, manager):
            self.manager = manager

        async def process_frontend_events(self, events):
            """Processamento emulando operacao assincrona (noop)."""
            _ = events
            await asyncio.sleep(0)

        async def flush(self):
            """Flush emulando operacao assincrona (noop)."""
            await asyncio.sleep(0)


logger = logging.getLogger(__name__)


async def handle_root(_request: web.Request) -> web.Response:
    """Endpoint de saude e identificacao na raiz para probes e orquestradores de nuvem."""
    await asyncio.sleep(0)
    return web.json_response(
        {
            "status": "ok",
            "service": "nexus-backend",
            "timestamp": time.time(),
        }
    )


async def handle_predictive_profile(_request: web.Request) -> web.Response:
    """Endpoint Proxy para expor o perfil preditivo ao front-end."""
    from predictive_forest import PredictiveForestEngine  # noqa: PLC0415

    def _get_profile():
        engine = PredictiveForestEngine()
        return engine.get_predictive_profile()

    profile = await asyncio.to_thread(_get_profile)
    return web.json_response({"profile": profile})


async def _on_app_cleanup(app: web.Application) -> None:
    """Drena tarefas em background, descarrega auditoria e fecha sessoes HTTP no encerramento."""
    bg_tasks = app.get(BG_TASKS_KEY)
    if isinstance(bg_tasks, set) and bg_tasks:
        pending_bg = [task for task in bg_tasks if not task.done()]
        for task in pending_bg:
            task.cancel()
        if pending_bg:
            with contextlib.suppress(TimeoutError):
                await asyncio.wait_for(asyncio.gather(*pending_bg, return_exceptions=True), timeout=5.0)

    audit_engine = app.get(AUDIT_ENGINE_KEY)
    flush_fn = getattr(audit_engine, "flush", None)
    if callable(flush_fn):
        with contextlib.suppress(Exception):
            await flush_fn()  # type: ignore[misc]

    with contextlib.suppress(Exception):
        await close_all_http_sessions()


def create_app(manager: QueueManager) -> web.Application:
    """Monta a aplicacao aiohttp com middlewares, estado e tabela de rotas."""
    app = web.Application(
        # Saves de texto da Central de Documentos podem chegar a varios MB;
        # o default do aiohttp (1MB) recusaria edicoes legitimas.
        client_max_size=32 * 1024 * 1024,
        # O primeiro da lista e o mais EXTERNO. security_headers envolve as recusas
        # dos demais middlewares e adiciona nosniff/X-Frame-Options (BK-20).
        # Correlation atribui o ID antes de rate limit/auth.
        middlewares=[
            security_headers_middleware,
            request_correlation_middleware,
            http_metrics_middleware,
            cors_middleware,
            rate_limit_middleware,
            auth_middleware,
            cookie_middleware,
        ],
    )
    app.on_response_prepare.append(request_id_response_prepare)
    app.on_cleanup.append(_on_app_cleanup)
    app[MANAGER_KEY] = manager
    app[LAB_MANAGER_KEY] = LabManager()  # Instancia o DAO do Laboratorio SOTA
    app[AUDIT_ENGINE_KEY] = AuditEngine(manager)  # Instancia o Motor de Auditoria SOTA
    app[START_TIME_KEY] = time.time()
    app[HTTP_METRICS_KEY] = RequestMetricsRegistry()
    app.add_routes(
        [
            web.get("/", handle_root),
            web.get("/ping", handle_ping),
            web.get("/metrics", handle_prometheus_metrics),
            web.get("/db-summary", handle_get_db_summary),
            web.get("/health", handle_health),
            web.get("/api/v1/health", handle_health),
            web.post("/add", handle_add_task),
            web.get("/status", handle_get_status),
            web.get("/key-health-summary", handle_get_key_health_summary),
            web.get("/api/v1/keys/observatory", handle_get_key_observatory),
            web.post("/api/v1/keys/observatory", handle_probe_key_observatory),
            web.get("/api/v1/skills/index", handle_get_skills_index),
            web.post("/api/v1/skills/route", handle_route_skills),
            web.post("/api/v1/decisions/roi", handle_evaluate_roi_decision),
            web.get("/task-result", handle_get_task_result),
            web.get("/state", handle_get_state),
            web.post("/state", handle_set_state),
            web.post("/ask-oracle", handle_ask_oracle),
            web.get("/system-status", handle_get_system_status),
            web.get("/lab/tournaments", handle_get_tournaments),
            web.post("/api/logs/frontend", handle_frontend_logs),
            web.post("/ingest", handle_rag_ingest),
            web.get("/predictive-profile", handle_predictive_profile),  # type: ignore
            web.get("/resources", handle_get_resource_usage),
            web.post("/rag/query", handle_rag_query),
            web.post("/buckets", handle_bucket_op),
            web.get("/api/files/list", handle_list_files),
            web.get("/api/files/view", handle_view_file),
            web.post("/api/files/mkdir", handle_files_mkdir),
            web.post("/api/files/create", handle_files_create),
            web.post("/api/files/save", handle_files_save),
            web.post("/api/files/delete", handle_files_delete),
            web.get("/api/web-search", handle_web_search),
            web.post("/api/v1/perspective", handle_calculate_perspective),
            web.post("/api/v1/perspective/tree", handle_simulate_perspective_tree),
            web.post("/api/v1/perspective/import-solver", handle_import_solver_tree),
            web.post("/api/v1/pmev/heatmap", handle_pmev_heatmap),
            web.post("/api/v1/perspective/heatmap", handle_pmev_heatmap),
            web.post("/api/v1/timesfm/forecast", handle_timesfm_forecast),
            web.get("/api/v1/engine-capabilities", handle_engine_capabilities),
            web.get("/api/v1/chrysalis/health", handle_chrysalis_health),
            web.post("/api/v1/chrysalis/validate-plan", handle_chrysalis_validate_plan),
            web.post("/api/v1/s1/decide", handle_s1_decide),
            web.post("/api/v1/s1/probe", handle_s1_probe),
            web.get("/api/v1/s1/packs", handle_s1_packs),
            web.post("/api/v1/s1/packs", handle_s1_packs),  # proxy Next (encaminharAoNexus) so encaminha POST
            web.post("/api/v1/s1/batch", handle_s1_batch),
            web.post("/api/v1/s1/gold", handle_s1_gold),
            web.post("/api/v1/translate", handle_translate),
            web.post("/api/v1/game-theory/pluribus/solve", handle_pluribus_solve),
            web.post("/api/v1/game-theory/deepstack/resolve", handle_deepstack_resolve),
            web.post("/api/v1/game-theory/rebel/pbs/evaluate", handle_rebel_pbs_evaluate),
            web.post(
                "/api/v1/game-theory/claudico/translate-action",
                handle_claudico_translate_action,
            ),
            web.post("/api/v1/canonical/clairvoyance/solve", handle_canonical_clairvoyance),
            web.post("/api/v1/canonical/akq/solve", handle_canonical_akq),
            web.post("/api/v1/canonical/janda/mdf", handle_canonical_janda_mdf),
            web.post(
                "/api/v1/canonical/janda/geometric-sizing",
                handle_canonical_geometric_sizing,
            ),
            web.post("/api/v1/canonical/janda/bluff-ratios", handle_canonical_bluff_ratios),
            web.post("/api/v1/game-theory/matrix-free/solve", handle_matrix_free_solve),
            web.post("/api/v1/pmev/mfg-1d/solve", handle_pmev_mfg_1d_solve),
            web.post("/api/v1/pmev/kkt-implicit/calibrate", handle_pmev_kkt_calibrate),
            web.post("/api/v1/pmev/egraph/optimize", handle_pmev_egraph_optimize),
            web.get("/api/v1/pmev/solver-portfolio/probe", handle_solver_portfolio_probe),
            web.post("/api/v1/pmev/solver-portfolio/probe", handle_solver_portfolio_probe),
            web.get("/api/v1/pmev/evidence", handle_pmev_evidence),
            web.post("/api/v1/pmev/falsify", handle_pmev_falsify),
            web.post("/api/v1/pmev/live-audit", handle_pmev_live_audit),
        ]
    )
    # Conecta os quatro operadores ao barramento nervoso (subida/descida).
    mount_governance_bus(app)
    return app


async def start_api_server(manager: QueueManager, port: int = 17042):
    """Inicializa, configura rotas e executa o servidor web SOTA na porta especificada."""
    is_container = bool(os.environ.get("K_SERVICE") or os.environ.get("DOCKER_CONTAINER"))
    env_port = os.environ.get("NEXUS_PORT") or (os.environ.get("PORT") if is_container else None)
    bind_port = int(env_port) if env_port and env_port.isdigit() else port
    default_host = (
        "0.0.0.0"  # noqa: S104, RECORD-ID: NET-SOTA-001 - Bind em todas as interfaces mandatorio em containers Cloud Run/Docker
        if is_container
        else "127.0.0.1"
    )
    bind_host = os.environ.get("HOST", default_host)

    app = create_app(manager)

    runner = web.AppRunner(app, access_log_class=RequestCorrelationAccessLogger)
    await runner.setup()
    site = web.TCPSite(runner, bind_host, bind_port, reuse_address=True, backlog=4096)
    try:
        await site.start()
        logger.info(
            "Micro-Servidor SOTA API (aiohttp) escutando em http://%s:%d",
            bind_host,
            bind_port,
        )
        # Chrysalis (:8788): kickoff fire-and-forget do ensure idempotente —
        # o serviço externo sobe junto com o runtime em vez de depender de
        # start manual (adaptação 2026-12-09; desligável com
        # CHRYSALIS_AUTOSTART=false). Nunca bloqueia nem derruba a API.
        try:
            from engine.chrysalis_bridge import ChrysalisClient  # noqa: PLC0415
            from engine.chrysalis_lifecycle import ensure_chrysalis_service  # noqa: PLC0415

            _chrysalis_task = asyncio.create_task(
                asyncio.to_thread(ensure_chrysalis_service, ChrysalisClient().base_url)
            )

            def _log_chrysalis_kickoff(task: asyncio.Task) -> None:
                # Task cancelada no shutdown do loop: exception() relanca
                # CancelledError e o callback vira traceback no teardown. Nada a registrar.
                if task.cancelled():
                    return
                exc = task.exception()
                if exc is not None:
                    logger.warning("Chrysalis ensure falhou no startup: %s", exc)
                else:
                    logger.info("Chrysalis ensure no startup: %s", task.result())

            _chrysalis_task.add_done_callback(_log_chrysalis_kickoff)
        except Exception as exc:  # kickoff é best-effort por construção
            logger.warning("Chrysalis ensure não agendado no startup: %s", exc)
        # Roda indefinidamente
        await asyncio.Event().wait()
    except OSError:
        logger.exception(
            "Falha ao iniciar o Micro-Servidor SOTA em %s:%d. (A porta pode estar em uso)",
            bind_host,
            bind_port,
        )
        raise
    finally:
        await runner.cleanup()
