"""Modulo de configuracao central SOTA."""

# pylint: disable=broad-exception-caught, global-statement, line-too-long, import-outside-toplevel
from __future__ import annotations

import atexit
from datetime import UTC, datetime, timedelta
import hashlib
import hmac
import json
import logging
import os
from pathlib import Path
import re
import sys
import threading
import time
from typing import Any

from utils.env_loader import load_env
from utils.text import enforce_pure_ascii

load_env()

# ==========================================
# SOTA GOLD: Supressao de Entropia ASGI/FastAPI (WSL Bridge)
# Obliteracao imperativa de modos bloqueantes para garantir throughput nativo no ext4
# ==========================================
os.environ["FASTAPI_DEBUG"] = "0"
os.environ["UVICORN_RELOAD"] = "False"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

BASE_DIR = Path(__file__).parent.parent.resolve()
logger = logging.getLogger(__name__)

# Constantes e Paths
PATH_AGENTS_MANIFEST = BASE_DIR / "data/agents_manifest.json"
PATH_INTENTMAP = BASE_DIR / "data/intentmap.json"
PATH_SYSTEM_CONFIG = BASE_DIR / "data/system_config.json"
PATH_ROUTING_MAP = BASE_DIR / "data/routing_map.json"
MODEL_GEMINI_FLASH = "gemini-3.5-flash-lite"
# MODEL_GEMINI_FLASH_LITE removido em 2026-08-21: tinha VALOR IDENTICO ao de
# cima e zero consumidores. Dois nomes para a mesma coisa sugerem uma distincao
# que nao existe  quem lesse assumiria "flash" != "flash-lite".
# Cadeias de fallback: quem vence é data/system_config.json -> model_routing;
# data/routing_map.json é apenas o fallback sombreado quando a chave falta
# (MODEL_ROUTING = SYSTEM_CONFIG.get("model_routing", ROUTING_CONFIG) abaixo;
# contrato em tests/test_desambiguacao.py e CLAUDE.md §3).


def load_json_config(file_path: Path, default_value: Any = None) -> Any:
    """Carrega um arquivo JSON respeitando a blindagem contra Path Traversal."""
    try:
        if not file_path.resolve().is_relative_to(BASE_DIR):
            logger.critical(
                "[SEC] Caminho suspeito detectado (path traversal out of bounds): %s. Operacao abortada.",
                file_path,
            )
            return default_value
    except Exception as e:  # pylint: disable=broad-exception-caught
        logger.critical(
            "[SEC] Erro na resolucao do caminho %s: %s. Operacao abortada.",
            file_path,
            e,
        )
        return default_value

    if file_path.exists():
        try:
            with open(file_path, encoding="utf-8-sig") as f:
                content = f.read().lstrip("\ufeff").strip()
                return json.loads(content)
        except (OSError, json.JSONDecodeError) as e:
            logger.exception("Falha ao carregar ou parsear %s: %s", file_path, e)
    return default_value


# Defaults SOTA do Ecossistema
DEFAULT_GEMINI_FAST_MODEL = os.environ.get("DEFAULT_GEMINI_FAST_MODEL", MODEL_GEMINI_FLASH)
DEFAULT_WORKFLOW_FLAGS = {
    "enable_dynamic_fallback": True,
    "enable_dispatcher_schema_retry": True,
    "enable_auto_sync_consciousness": True,
    "enable_security_gate": True,
    "enable_domain_validation_gate": True,
    "enable_strategy_gate": True,
    "enable_research_gate": True,
    "enable_web_infra_gate": True,
    "enable_orchestration_gate": True,
    "prefer_cost_saving_mode": True,
    "anthropic_last": True,
}

# Estado Global Mutavel (Sincronizado via Hot-Reload)
AGENTS_MANIFEST = {}
INTENT_MAP = {}
AGENT_ROUTING_MAP = {}

# @agente -> modelo CONCRETO, resolvido por llm.routing_policy.
# AGENT_ROUTING_MAP guarda apenas a preferencia declarada ("deep_thinking" /
# "fast_operations"), que por si so nao escolhe nada: ate 2026-08-21 os 19
# agentes recebiam o MESMO primary_model no manifesto, independentemente dela.
# Este mapa e o que torna a preferencia operante.
AGENT_MODEL_MAP = {}
AGENT_COLOR_MAP = {}
VALID_AGENTS = []
AGENT_SOURCE = ""

SYSTEM_CONFIG = {}
ROUTING_CONFIG = {}
MODEL_ROUTING = {}
DEEP_THINKING_MODELS = ()
FAST_OPERATIONS_MODELS = ()
PROTECTED_AGENTS_FROM_CLEANUP = ()
HANDOFF_PIPELINE = {}
WORKFLOW_FLAGS = {}
MCP_ADDON_ROUTING = {}
ROUTING_HEURISTICS = {}
AGENT_SLA = {}
MODEL_HEALTH_GATE = {}
OPENROUTER_ALTERNATIVE_MODELS = ()
HEURISTIC_THRESHOLD = 2
TECHNICAL_AGENTS = ()
PRIORITY_WEIGHTS = {}

_CONFIG_LOCK = threading.Lock()
_CONFIG_MTIME: dict[str, float] = {}


def _resolver_modelos(manifesto: dict) -> dict:
    """Resolve @agente -> modelo concreto pela politica de roteamento.

    Import tardio de proposito: `core.config` e carregado muito cedo e por quase
    todo modulo do projeto; um import de topo para `llm.*` acoplaria a
    configuracao a camada de LLM e criaria risco de ciclo (llm/providers.py e
    llm/orchestrator.py ja importam `core.*`).

    Se a politica estiver indisponivel, cai para o `primary_model` declarado no
    manifesto  o comportamento anterior  em vez de derrubar a configuracao.
    """
    try:
        from llm.routing_policy import rotear  # noqa: PLC0415  # type: ignore[reportMissingImports]  # pyrefly: ignore[missing-import]
    except Exception:  # noqa: BLE001 - configuracao nao pode falhar por isto
        logger.warning(
            "[ROTEAMENTO] llm.routing_policy indisponivel (arquivado na 3B-2); usando primary_model do manifesto. Stub 3B-2: destino do roteamento por agente fica para a tabela B (prazo: proximo hop que tocar core.config)."
        )
        return {f"@{n}": d.get("primary_model") for n, d in manifesto.items()}

    resolvido, sem_rota, sem_modelo = {}, [], []
    for nome, dados in manifesto.items():
        try:
            resolvido[f"@{nome}"] = rotear(nome)
        except KeyError:
            sem_rota.append(nome)
            # `primary_model` pode NAO existir no manifesto. Ate 2026-08-27 o
            # None entrava no mapa em silencio e so falhava la na frente, no
            # ponto de uso, longe da causa. Medido hoje: nenhum agente cai
            # aqui  mas isso e propriedade do dado de hoje, nao do codigo.
            modelo = dados.get("primary_model")
            if not modelo:
                sem_modelo.append(nome)
            resolvido[f"@{nome}"] = modelo

    if sem_rota:
        # Nao e fatal, mas e sinal de manifesto e politica fora de sincronia.
        logger.warning("[ROTEAMENTO] sem rota declarada, usando primary_model: %s", sorted(sem_rota))
    if sem_modelo:
        logger.error(
            "[ROTEAMENTO] sem rota E sem primary_model no manifesto; o mapa recebeu None para: %s. "
            "A falha vai aparecer no ponto de uso, nao aqui.",
            sorted(sem_modelo),
        )
    return resolvido


# Avisos de fallback sao por AGENTE, nao por chamada: o caminho quente chama isto
# a cada tarefa, e um warning por tarefa vira ruido que ninguem le -- o jeito
# mais rapido de um sinal legitimo virar invisivel.
_FALLBACK_JA_AVISADO: set[str] = set()


def modelo_do_agente(agente: str, *, override: str | None = None) -> str | None:
    """Modelo concreto de um agente. **Fonte unica do caminho quente.**

    Existe porque havia quatro leitores independentes decidindo isto -- o
    orquestrador, o `llm_api`, e os dois construtores de prompt -- todos lendo
    `primary_model` do manifesto direto, enquanto `AGENT_MODEL_MAP`, resolvido
    pela politica de roteamento, nao tinha um unico consumidor de producao.
    Medido em 2026-08-28: os 19 agentes divergiam, 19 de 19, e dois dos quatro
    leitores INFORMAVAM ao agente, no proprio system prompt, um modelo diferente
    daquele em que ele ia rodar.

    Precedencia, e ela e deliberada:

    1. `override` -- `model_override` da tarefa. E designacao explicita do
       operador para AQUELA tarefa, e vence tudo.
    2. `AGENT_MODEL_MAP` -- a politica por classe de tarefa. A autoridade.
    3. `primary_model` do manifesto -- rede de seguranca com AVISO, nunca
       silenciosa. Cair aqui significa que a configuracao nao carregou na ordem
       esperada, e isso e anomalia, nao operacao normal.

    `_resolver_modelos` ja embute o degrau 3 quando a politica nao tem rota para
    o agente; o degrau 3 aqui cobre o caso diferente de o MAPA nao ter sido
    construido ainda.
    """
    if override:
        return override

    limpo = agente.replace("@", "")
    modelo = AGENT_MODEL_MAP.get(f"@{limpo}")
    if modelo:
        return modelo

    do_manifesto = AGENTS_MANIFEST.get(limpo, {}).get("primary_model")
    if limpo not in _FALLBACK_JA_AVISADO:
        _FALLBACK_JA_AVISADO.add(limpo)
        logger.warning(
            "[ROTEAMENTO] '%s' nao esta em AGENT_MODEL_MAP; usando primary_model do manifesto (%s). "
            "A politica de roteamento nao foi consultada para este agente.",
            limpo,
            do_manifesto,
        )
    return do_manifesto


def _reload_system_config() -> bool:
    # pylint: disable=global-statement
    global SYSTEM_CONFIG, ROUTING_CONFIG, MODEL_ROUTING, DEEP_THINKING_MODELS, FAST_OPERATIONS_MODELS
    global PROTECTED_AGENTS_FROM_CLEANUP, HANDOFF_PIPELINE, WORKFLOW_FLAGS, MCP_ADDON_ROUTING
    global ROUTING_HEURISTICS, AGENT_SLA, MODEL_HEALTH_GATE, OPENROUTER_ALTERNATIVE_MODELS
    global HEURISTIC_THRESHOLD, TECHNICAL_AGENTS, PRIORITY_WEIGHTS
    try:
        mtime = PATH_SYSTEM_CONFIG.stat().st_mtime
        routing_mtime = PATH_ROUTING_MAP.stat().st_mtime if PATH_ROUTING_MAP.exists() else 0.0
        if _CONFIG_MTIME.get("system_config") != mtime or _CONFIG_MTIME.get("routing_map") != routing_mtime:
            new_config = load_json_config(PATH_SYSTEM_CONFIG, {})
            if new_config:
                _CONFIG_MTIME["system_config"] = mtime
                _CONFIG_MTIME["routing_map"] = routing_mtime
                SYSTEM_CONFIG = new_config
                ROUTING_CONFIG = load_json_config(PATH_ROUTING_MAP, {})
                MODEL_ROUTING = SYSTEM_CONFIG.get("model_routing", ROUTING_CONFIG)
                DEEP_THINKING_MODELS = tuple(
                    MODEL_ROUTING.get(
                        "deep_thinking",
                        (MODEL_GEMINI_FLASH, "gemma4:12b", "nvidia/nemotron-3-ultra-550b-a55b:free"),
                    )
                )
                FAST_OPERATIONS_MODELS = tuple(
                    MODEL_ROUTING.get(
                        "fast_operations",
                        (MODEL_GEMINI_FLASH, "qwen2.5-coder:1.5b", "nvidia/nemotron-3.5-lightning:free"),
                    )
                )
                PROTECTED_AGENTS_FROM_CLEANUP = tuple(
                    SYSTEM_CONFIG.get("protected_agents_from_cleanup", ("@maverick", "@chico"))
                )
                HANDOFF_PIPELINE = SYSTEM_CONFIG.get("handoff_pipeline", {})
                WORKFLOW_FLAGS = SYSTEM_CONFIG.get("workflow_flags", {})
                MCP_ADDON_ROUTING = SYSTEM_CONFIG.get("mcp_addon_routing", {})
                ROUTING_HEURISTICS = SYSTEM_CONFIG.get("routing_heuristics", {})
                AGENT_SLA = SYSTEM_CONFIG.get("agent_sla", {})
                MODEL_HEALTH_GATE = SYSTEM_CONFIG.get("model_health_gate", {})
                PRIORITY_WEIGHTS = SYSTEM_CONFIG.get(
                    "priority_weights",
                    {"alpha": 1.0, "beta": 1.5, "gamma": 0.5, "lambda_age": 0.01},
                )

                _alt_raw = os.environ.get("OPENROUTER_ALTERNATIVE_MODELS", "")
                OPENROUTER_ALTERNATIVE_MODELS = tuple(
                    [m.strip() for m in _alt_raw.split(",") if m.strip()]
                    + [m for m in SYSTEM_CONFIG.get("openrouter_alternatives", []) if str(m).strip()]
                )

                sys_heuristics = SYSTEM_CONFIG.get("system_heuristics", {})
                HEURISTIC_THRESHOLD = sys_heuristics.get("heuristic_threshold", 2)
                TECHNICAL_AGENTS = tuple(
                    sys_heuristics.get(
                        "technical_agents",
                        [
                            "@implementor",
                            "@verifier",
                            "@skillmaster",
                            "@organizador",
                            "@sequenciador",
                        ],
                    )
                )
                logger.info(
                    "[HOT-RELOAD] system_config.json. deep_thinking=%s",
                    DEEP_THINKING_MODELS,
                )
                return True
    except OSError as e:
        logger.debug("[CONFIG] Falha ao acessar %s: %s", PATH_SYSTEM_CONFIG, e)
    return False


def _reload_agents_manifest() -> bool:
    # pylint: disable=global-statement
    global AGENTS_MANIFEST, INTENT_MAP, AGENT_ROUTING_MAP, AGENT_COLOR_MAP, VALID_AGENTS, AGENT_SOURCE
    global AGENT_MODEL_MAP
    if not PATH_AGENTS_MANIFEST.exists():
        logger.warning(
            "[RESILIENCIA] %s ausente (manifesto aposentado). Aplicando fallback de emergencia.",
            PATH_AGENTS_MANIFEST,
        )
        intent_map_disk = load_json_config(PATH_INTENTMAP, {})
        AGENT_SOURCE = str(PATH_INTENTMAP)
        AGENT_ROUTING_MAP = dict.fromkeys(intent_map_disk, "fast_operations")
        AGENT_COLOR_MAP = dict.fromkeys(intent_map_disk, "white")
        VALID_AGENTS = list(intent_map_disk.keys())
        AGENTS_MANIFEST = {
            name.lstrip("@"): {"routing_pattern": data.get("pattern")} for name, data in intent_map_disk.items()
        }
        INTENT_MAP = {f"@{n}": {"pattern": d.get("routing_pattern", "")} for n, d in AGENTS_MANIFEST.items()}
        logger.info(
            "[HOT-RELOAD] Agents Manifest ausente; fallback intentmap. %d agentes sincronizados.",
            len(VALID_AGENTS),
        )
        return bool(VALID_AGENTS)
    try:
        mtime = PATH_AGENTS_MANIFEST.stat().st_mtime
        if _CONFIG_MTIME.get("agents_manifest") != mtime:
            new_manifest = load_json_config(PATH_AGENTS_MANIFEST, {})
            if new_manifest:
                _CONFIG_MTIME["agents_manifest"] = mtime
                _FALLBACK_JA_AVISADO.clear()
                AGENT_SOURCE = str(PATH_AGENTS_MANIFEST)
                AGENTS_MANIFEST = new_manifest
                INTENT_MAP = {f"@{n}": {"pattern": d.get("routing_pattern", "")} for n, d in AGENTS_MANIFEST.items()}
                AGENT_ROUTING_MAP = {
                    f"@{n}": d.get("model_preference", "fast_operations") for n, d in AGENTS_MANIFEST.items()
                }
                AGENT_COLOR_MAP = {f"@{n}": d.get("color", "white") for n, d in AGENTS_MANIFEST.items()}
                VALID_AGENTS = list(INTENT_MAP.keys())
                AGENT_MODEL_MAP = _resolver_modelos(AGENTS_MANIFEST)
            else:
                logger.warning(
                    "[RESILIENCIA] %s vazio ou invalido. Aplicando fallback de emergencia.",
                    PATH_AGENTS_MANIFEST,
                )
                intent_map_disk = load_json_config(PATH_INTENTMAP, {})
                AGENT_SOURCE = str(PATH_INTENTMAP)
                AGENT_ROUTING_MAP = dict.fromkeys(intent_map_disk, "fast_operations")
                AGENT_COLOR_MAP = dict.fromkeys(intent_map_disk, "white")
                VALID_AGENTS = list(intent_map_disk.keys())
                AGENTS_MANIFEST = {
                    name.lstrip("@"): {"routing_pattern": data.get("pattern")} for name, data in intent_map_disk.items()
                }
            logger.info(
                "[HOT-RELOAD] Agents Manifest. %d agentes sincronizados.",
                len(VALID_AGENTS),
            )
            return True
    except OSError:
        pass
    return False


def maybe_reload_config() -> bool:
    """Aciona hot-reload de manifesto e configuracoes se houver alteracao."""
    with _CONFIG_LOCK:
        c_reloaded = _reload_system_config()
        m_reloaded = _reload_agents_manifest()
        return c_reloaded or m_reloaded


def get_agent_color(agent: str) -> str:
    """Retorna a cor associada ao agente."""
    return AGENT_COLOR_MAP.get(agent, "white")


def feature_enabled(flag_name: str) -> bool:
    """Verifica se uma flag de funcionalidade esta ativa."""
    if flag_name in WORKFLOW_FLAGS:
        return bool(WORKFLOW_FLAGS.get(flag_name))
    return DEFAULT_WORKFLOW_FLAGS.get(flag_name, False)


def heuristic_terms(group_name: str) -> dict[str, int]:
    """Retorna os termos de roteamento heuristico associados ao grupo."""
    configured_terms = ROUTING_HEURISTICS.get(group_name, {})
    return {str(k).lower(): int(v) for k, v in configured_terms.items()}


def agent_sla_value(agent: str, key: str, default: int) -> int:
    """Extrai os SLAs operacionais mapeados para cada agente."""
    agent_cfg = AGENT_SLA.get(agent, {})
    default_cfg = AGENT_SLA.get("default", {})
    if key in agent_cfg:
        return int(agent_cfg[key])
    if key in default_cfg:
        return int(default_cfg[key])
    return default


def health_gate_value(key: str, default: Any) -> Any:
    """Extrai a heuristica do health gate para roteamento dinamico."""
    if key in MODEL_HEALTH_GATE:
        return MODEL_HEALTH_GATE.get(key)
    return default


# Inicializacao Direta (Cold-Start)
_reload_system_config()
_reload_agents_manifest()

if not VALID_AGENTS:
    logger.critical("CRITICAL: intentmap.json nao encontrado ou vazio. O sistema nao tem consciencia de seus agentes.")
    sys.exit(1)

# Circuit breaker para chaves bloqueadas temporariamente
KEY_BLOCK_DURATION = timedelta(minutes=15)
KEY_BLOCKLIST: dict[str, datetime] = {}
_BLOCKLIST_LOCK = threading.RLock()
_KEY_FINGERPRINT_SALT: bytes = b"sota_budget_pool_salt"

# Teto do blocklist sincrono (paralelo ao async de llm/budget.py -- os dois
# servem subsistemas distintos e convergir as assinaturas e refactor maior que
# o escopo da Fase 3; o bound, porem, e a mesma classe de defeito medida la).
_CONFIG_BLOCKLIST_MAX = 1024


def _key_identifier(provider: str, key: str) -> str:
    if ":sha256:" in key:
        return f"{provider}:{key}"
    digest = hmac.new(_KEY_FINGERPRINT_SALT, f"{provider}:{key}".encode(), hashlib.sha256).hexdigest()[:24]
    return f"{provider}:sha256:{digest}"


def _purgar_blocklist_config(bloco: dict[str, datetime]) -> None:
    agora = datetime.now(UTC)
    with _BLOCKLIST_LOCK:
        if len(bloco) <= _CONFIG_BLOCKLIST_MAX:
            return
        for chave in [k for k, exp in bloco.items() if exp <= agora]:
            bloco.pop(chave, None)
        while len(bloco) > _CONFIG_BLOCKLIST_MAX:
            bloco.pop(next(iter(bloco)), None)


def _is_key_blocked(provider_key: str) -> bool:
    with _BLOCKLIST_LOCK:
        _purgar_blocklist_config(KEY_BLOCKLIST)
        expiry = KEY_BLOCKLIST.get(provider_key)
        if expiry:
            if expiry > datetime.now(UTC):
                return True
            KEY_BLOCKLIST.pop(provider_key, None)
        return False


def _block_key(provider_key: str):
    with _BLOCKLIST_LOCK:
        _purgar_blocklist_config(KEY_BLOCKLIST)
        KEY_BLOCKLIST[provider_key] = datetime.now(UTC) + KEY_BLOCK_DURATION


# ==========================================
# BUFFER DE TELEMETRIA WASM SOTA (Friccao Zero / Anti-Entropia)
# ==========================================
_TELEMETRY_BUFFER: list[dict[str, Any]] = []
_TELEMETRY_LOCK = threading.Lock()
PATH_NEXUS_ZONE = BASE_DIR / "temp/nexus_zone"
PATH_TELEMETRY_DUMP = PATH_NEXUS_ZONE / "logs/wasm_telemetry_dump.jsonl"
PATH_AUDIT_LOGS = PATH_NEXUS_ZONE / "logs/audit"
PATH_PID_FILE = PATH_NEXUS_ZONE / "nexus_worker.pid"


def push_wasm_telemetry(payload: dict[str, Any]) -> None:
    """Ingestao O(1) na memoria para blindar o Event Loop contra a concorrencia de I/O."""
    with _TELEMETRY_LOCK:
        # Bounded buffer: evita OOM se o flusher estiver atrasado.
        if len(_TELEMETRY_BUFFER) >= 5000:
            _TELEMETRY_BUFFER.pop(0)
        _TELEMETRY_BUFFER.append(payload)


def _flush_telemetry_buffer() -> None:
    with _TELEMETRY_LOCK:
        if not _TELEMETRY_BUFFER:
            return
        try:
            PATH_TELEMETRY_DUMP.parent.mkdir(parents=True, exist_ok=True)
            if PATH_TELEMETRY_DUMP.exists() and PATH_TELEMETRY_DUMP.stat().st_size > 10 * 1024 * 1024:
                rotated_dump = PATH_TELEMETRY_DUMP.with_name(f"{PATH_TELEMETRY_DUMP.name}.1")
                PATH_TELEMETRY_DUMP.replace(rotated_dump)
            with open(PATH_TELEMETRY_DUMP, "a", encoding="ascii", errors="backslashreplace") as f:
                f.writelines(json.dumps(item, ensure_ascii=True) + "\n" for item in _TELEMETRY_BUFFER)
            _TELEMETRY_BUFFER.clear()
        except Exception as e:  # pylint: disable=broad-exception-caught
            logger.exception("[SOTA TELEMETRY] Falha catastrofica ao persistir telemetria: %s", e)


def _telemetry_worker_loop() -> None:
    while True:
        time.sleep(5.0)
        _flush_telemetry_buffer()


_telemetry_thread = threading.Thread(target=_telemetry_worker_loop, daemon=True, name="WasmTelemetryFlusher")
_telemetry_thread.start()

atexit.register(_flush_telemetry_buffer)

REDACTED_SECRET_MASK = "[REDACTED_SECRET]"  # noqa: S105


class SecretMaskingFilter(logging.Filter):
    """Filtro SOTA para ofuscar chaves de API e segredos nos logs."""

    def __init__(self, name: str = ""):
        super().__init__(name)
        # Padrao para chaves: sk-..., gsk_..., tvly-..., AIza..., github tokens, Bearer, etc.
        self.secret_pattern = re.compile(
            r"(sk-[a-zA-Z0-9_-]{20,}|gsk_[a-zA-Z0-9_-]{20,}|tvly-[a-zA-Z0-9_-]{16,}|"
            r"AIza[a-zA-Z0-9\-_]{35}|gh[opsu]_[a-zA-Z0-9_]{36,}|github_pat_[a-zA-Z0-9_]{22,}|"
            r"xox[pb]-[0-9]{12}-[a-zA-Z0-9]{12,}|Bearer\s+[A-Za-z0-9._\-]{20,}|"
            r"(?:api[-_])?key[=:][\s\"']?([a-zA-Z0-9\-_]{20,})[\s\"']?)",
            re.IGNORECASE,
        )

    def _mask_text(self, value: str) -> str:
        return self.secret_pattern.sub(REDACTED_SECRET_MASK, value)

    def _mask_args(self, args: Any) -> Any:
        if isinstance(args, dict):
            return {k: (self._mask_text(v) if isinstance(v, str) else v) for k, v in args.items()}
        if isinstance(args, tuple):
            return tuple(self._mask_text(v) if isinstance(v, str) else v for v in args)
        if isinstance(args, str):
            return (self._mask_text(args),)
        return args

    def _mask_exc(self, record: logging.LogRecord) -> None:
        if isinstance(record.exc_text, str):
            record.exc_text = self._mask_text(record.exc_text)
        if record.exc_info and record.exc_info[1] is not None:
            formatted_exc = logging.Formatter().formatException(record.exc_info)
            if self.secret_pattern.search(formatted_exc):
                record.exc_text = self._mask_text(formatted_exc)
                record.exc_info = None

    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.msg, str):
            record.msg = self._mask_text(record.msg)
        if record.args:
            record.args = self._mask_args(record.args)
        self._mask_exc(record)
        return True


class AsciiEnforcementFilter(logging.Filter):
    """Filtro global SOTA para forcar Pure ASCII em todos os logs emitidos."""

    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.msg, str):
            record.msg = enforce_pure_ascii(record.msg)
        if record.args:
            if isinstance(record.args, dict):
                record.args = {k: (enforce_pure_ascii(v) if isinstance(v, str) else v) for k, v in record.args.items()}
            elif isinstance(record.args, tuple):
                record.args = tuple(enforce_pure_ascii(v) if isinstance(v, str) else v for v in record.args)
            elif isinstance(record.args, str):
                record.args = (enforce_pure_ascii(record.args),)
        return True


def _ensure_handler_filters(handler: logging.Handler) -> None:
    if not any(isinstance(f, SecretMaskingFilter) for f in handler.filters):
        handler.addFilter(SecretMaskingFilter())
    if not any(isinstance(f, AsciiEnforcementFilter) for f in handler.filters):
        handler.addFilter(AsciiEnforcementFilter())


def attach_filters_to_root_handlers() -> None:
    """Garante SecretMaskingFilter e AsciiEnforcementFilter em todos os handlers do root logger."""
    root = logging.getLogger()
    for handler in root.handlers:
        _ensure_handler_filters(handler)


# Registra os filtros de forma global no root logger e nos seus handlers (atuais e futuros)
root_logger = logging.getLogger()
root_logger.addFilter(SecretMaskingFilter())
root_logger.addFilter(AsciiEnforcementFilter())
attach_filters_to_root_handlers()

_ORIG_ROOT_ADD_HANDLER = root_logger.addHandler


def _filtered_root_add_handler(hdlr: logging.Handler) -> None:
    _ensure_handler_filters(hdlr)
    _ORIG_ROOT_ADD_HANDLER(hdlr)


vars(root_logger)["addHandler"] = _filtered_root_add_handler
