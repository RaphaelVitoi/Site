# pylint: disable=line-too-long, broad-exception-caught, protected-access, import-outside-toplevel
"""
Context Builder -- Modulo especializado na construcao e compressao de contexto para agentes SOTA.
"""

import asyncio
import hashlib
import logging
from pathlib import Path
import time

from agents.prompts import get_agent_system_prompt
from core.mcp_routing import mcp_addon_prompt_data, resolve_mcp_addons
import core.runtime as te
from core.schemas import Task
from core.sota_context_engine import CacheTier, context_cache
from database.queue_manager import QueueManager
from llm.budget import (
    _WEB_SEARCH_CACHE_MAX,
    COMPRESSION_CIRCUIT_BREAKER,
    PERPLEXITY_KEYS,
    TAVILY_KEYS,
    WEB_SEARCH_CACHE_TTL,
    _block_key,
    _is_key_blocked,
    _key_fingerprint,
    _key_identifier,
    _rank_keys_by_health,
    web_search_cache,
)
from llm.orchestrator import _compress_context
from llm.search import call_perplexity_search, call_tavily_search
from llm.session import get_global_http_session
from utils.cache import _read_file_with_cache
from utils.heuristics import _calculate_heuristic_score
from utils.text import enforce_pure_ascii

logger = logging.getLogger(__name__)

WORKSPACE_ROOT = Path.cwd().resolve()
ALLOWED_TASK_DOC_ROOTS = (
    WORKSPACE_ROOT / "docs",
    WORKSPACE_ROOT / ".claude",
)

# Constantes de Agentes (Sincronizadas com execution.py)
AGENT_MAVERICK = "@maverick"
AGENT_CHICO = "@chico"
AGENT_ARCHITECT = "@architect"
AGENT_PLANNER = "@planner"
AGENT_DISPATCHER = "@dispatcher"
AGENT_PESQUISADOR = "@pesquisador"
AGENT_BIBLIOTECARIO = "@bibliotecario"
AGENT_VALIDADOR = "@validador"
AGENT_VERIFIER = "@verifier"
AGENT_AUDITOR = "@auditor"
AGENT_GEMMA4 = "@gemma4"
PUNCTUATION_STRIP = "()[]{},;\"'"


def _expand_md_mention(mention: str) -> list[Path]:
    """Expande uma mencao .md em candidatos (curinga -> ate 5, ordenados por mtime)."""
    if "*" in mention or "?" in mention:
        matched = sorted(
            WORKSPACE_ROOT.glob(mention),
            key=lambda p: p.stat().st_mtime if p.exists() else 0,
            reverse=True,
        )
        return matched[:5]
    return [Path(mention)]


def _folder_md_paths(folder: str) -> list[Path]:
    """Lista os .md de uma pasta citada, se o caminho for um diretorio valido."""
    folder_path = Path(folder)
    if folder_path.exists() and folder_path.is_dir():
        return list(folder_path.glob("*.md"))
    return []


async def _extract_task_file_mentions(description: str) -> list[Path]:
    def sync_extract():
        tokens = description.split()
        md_mentions = [t.strip(PUNCTUATION_STRIP) for t in tokens if t.strip(PUNCTUATION_STRIP).lower().endswith(".md")]
        folder_mentions = [t.strip(PUNCTUATION_STRIP) for t in tokens if "docs/tasks/" in t.replace("\\", "/").lower()]

        paths_to_check: list[Path] = []
        for mention in md_mentions:
            paths_to_check.extend(_expand_md_mention(mention))
        for folder in folder_mentions:
            paths_to_check.extend(_folder_md_paths(folder))
        return paths_to_check

    return await asyncio.to_thread(sync_extract)


async def _resolve_allowed_task_doc_path(candidate: Path) -> Path | None:
    def sync_resolve():
        try:
            resolved = candidate.resolve(strict=True)
        except OSError:
            return None

        if resolved.suffix.lower() != ".md" or not resolved.is_file():
            return None

        for allowed_root in ALLOWED_TASK_DOC_ROOTS:
            try:
                resolved.relative_to(allowed_root)
                return resolved
            except ValueError:
                continue
        return None

    return await asyncio.to_thread(sync_resolve)


async def _process_slug_docs(slug: str) -> str:
    docs = ""
    safe_slug = Path(slug).name
    task_dir = (WORKSPACE_ROOT / "docs" / "tasks" / safe_slug).resolve(strict=False)
    try:
        task_dir.relative_to(WORKSPACE_ROOT / "docs" / "tasks")
    except ValueError:
        return docs

    is_valid_dir = await asyncio.to_thread(lambda: task_dir.exists() and task_dir.is_dir())
    if is_valid_dir:
        md_files = await asyncio.to_thread(lambda: list(task_dir.glob("*.md")))
        for md_file in md_files:
            allowed_path = await _resolve_allowed_task_doc_path(md_file)
            if allowed_path is None:
                continue
            content = await asyncio.to_thread(_read_file_with_cache, str(allowed_path))
            if content:
                docs += f"\n=== ARTEFATO: {allowed_path.relative_to(WORKSPACE_ROOT).as_posix()} ===\n{content}\n"
    return docs


_SAFE_CODE_ROOTS = ("agents", "core", "llm", "engine", "database", "scripts", "tests", "data", "frontend/src")
_SAFE_CODE_EXTS = frozenset({".py", ".ts", ".tsx", ".ps1", ".json"})


def _resolve_safe_code_mention(mention: str) -> Path | None:
    """Resolve arquivos de codigo explicitamente citados na tarefa dentro de raizes seguras."""
    clean = mention.strip(PUNCTUATION_STRIP).replace("\\", "/")
    if not clean or "*" in clean or "?" in clean or ".." in clean:
        return None
    if Path(clean).suffix.lower() not in _SAFE_CODE_EXTS:
        return None
    if not any(clean == r or clean.startswith(f"{r}/") for r in _SAFE_CODE_ROOTS):
        return None
    try:
        resolved = (WORKSPACE_ROOT / clean).resolve(strict=True)
        resolved.relative_to(WORKSPACE_ROOT)
    except (OSError, ValueError):
        return None
    if not resolved.is_file():
        return None
    parts_low = [p.lower() for p in resolved.relative_to(WORKSPACE_ROOT).parts]
    if any(p in {".git", ".venv", ".secrets", "node_modules"} for p in parts_low):
        return None
    if parts_low[-1].startswith(".env") or parts_low[-1] in {"autonomy.json", "settings.json"}:
        return None
    return resolved


def _artifact_block(rel_posix: str, content: str) -> str:
    return f"\n=== ARTEFATO REFERENCIADO: {rel_posix} ===\n{content}\n"


async def _collect_referenced_task_docs(paths_to_check: list[Path], slug: str | None, task_docs: str) -> str:
    for p in paths_to_check:
        allowed_path = await _resolve_allowed_task_doc_path(p)
        if allowed_path is None:
            continue
        if slug and allowed_path.parent == (WORKSPACE_ROOT / "docs" / "tasks" / str(slug)):
            continue
        content = await asyncio.to_thread(_read_file_with_cache, str(allowed_path))
        if content and content not in task_docs:
            task_docs += _artifact_block(allowed_path.relative_to(WORKSPACE_ROOT).as_posix(), content)
    return task_docs


async def _collect_referenced_code(description: str, task_docs: str) -> str:
    code_mentions_added = 0
    for token in description.split():
        if code_mentions_added >= 4:
            break
        code_path = await asyncio.to_thread(_resolve_safe_code_mention, token)
        if code_path is None:
            continue
        rel_posix = code_path.relative_to(WORKSPACE_ROOT).as_posix()
        if f"=== ARTEFATO REFERENCIADO: {rel_posix} ===" in task_docs:
            continue
        content = await asyncio.to_thread(_read_file_with_cache, str(code_path))
        if content:
            task_docs += _artifact_block(rel_posix, content[:10000])
            code_mentions_added += 1
    return task_docs


async def _inject_task_docs(task: Task) -> str:
    task_docs = ""
    slug = task.metadata.get("slug") if task.metadata else None
    if isinstance(slug, str) and slug.strip():
        task_docs += await _process_slug_docs(slug.strip())

    paths_to_check = await _extract_task_file_mentions(task.description or "")
    task_docs = await _collect_referenced_task_docs(paths_to_check, slug, task_docs)
    return await _collect_referenced_code(task.description or "", task_docs)


def _needs_web_search(agent: str, normalized_desc: str) -> bool:
    if agent == AGENT_PESQUISADOR:
        return True

    def _check_heuristic(group_name: str) -> bool:
        return _calculate_heuristic_score(normalized_desc, te._heuristic_terms(group_name)) > te.HEURISTIC_THRESHOLD

    if _check_heuristic("research_terms"):
        return True

    agent_heuristics = {
        AGENT_MAVERICK: "strategic_terms",
        AGENT_BIBLIOTECARIO: "web_infra_terms",
        AGENT_CHICO: "orchestration_terms",
    }

    if agent in agent_heuristics:
        return _check_heuristic(agent_heuristics[agent])

    if agent in (AGENT_VALIDADOR, AGENT_VERIFIER, AGENT_AUDITOR):
        return _check_heuristic("domain_terms")

    return False


async def _try_search_provider(
    provider: str, keys: list, func, kwargs: dict, task: Task, manager: QueueManager, session
) -> str:
    """Tenta executar a busca web iterando pelas chaves do provedor."""
    ranked_keys = await _rank_keys_by_health(provider, keys, manager)
    for key in ranked_keys:
        if await _is_key_blocked(_key_identifier(provider, key)):
            continue

        logger.info(
            "[[%s]%s[/]] [dim]Tentando busca via %s...[/]",
            te._c(task.agent),
            task.agent,
            provider.capitalize(),
        )
        t0 = time.monotonic()
        web_context = await func(session, key, task.description, **kwargs)
        latency_ms = int((time.monotonic() - t0) * 1000)
        key_hash = _key_fingerprint(provider, key)

        if web_context:
            await manager.record_key_usage_metric(
                provider, key_hash, "success", latency_ms, agent=task.agent, task_id=task.id
            )
            return web_context

        await manager.record_key_usage_metric(
            provider, key_hash, "error", latency_ms, agent=task.agent, task_id=task.id
        )
        await _block_key(_key_identifier(provider, key))
    return ""


async def _fetch_web_search(task: Task, manager: QueueManager, session) -> str:
    web_context = ""

    search_strategies = [
        ("tavily", TAVILY_KEYS, call_tavily_search, {"max_results": 3}),
        ("perplexity", PERPLEXITY_KEYS, call_perplexity_search, {}),
    ]

    for provider, keys, func, kwargs in search_strategies:
        if keys:
            web_context = await _try_search_provider(provider, keys, func, kwargs, task, manager, session)
            if web_context:
                return web_context

    # SOTA: Fallback Reverso (Awareness Cognitivo Anti-Alucinacao)
    logger.warning(
        "[[%s]%s[/]] [ENTROPIA] Provedores WebSearch esgotados. Injetando awareness cognitivo.",
        te._c(task.agent),
        task.agent,
    )
    return "[AVISO SOTA] A busca web autonoma falhou por exaustao de APIs/Rede. Opere ESTRITAMENTE com o seu conhecimento pre-treinado e a Mente Coletiva recuperada. Abstenha-se de alucinar fatos recentes."


def _update_web_search_cache(cache_key: str, web_context: str) -> None:
    """Atualiza o cache de busca web com politica de eviccao Bounded LRU-like."""
    if len(web_search_cache) >= _WEB_SEARCH_CACHE_MAX:
        try:
            oldest_key = next(iter(web_search_cache))
            web_search_cache.pop(oldest_key, None)
        except StopIteration:
            pass
    web_search_cache[cache_key] = (web_context, time.monotonic())


async def _execute_web_search(task: Task, manager: QueueManager) -> tuple[str, int]:
    normalized_description = enforce_pure_ascii((task.description or "").lower())

    if task.agent == AGENT_VERIFIER and task.metadata and task.metadata.get("priority") in ["high", "critical"]:
        task.description += (
            "\n\n[DIRETRIZ DE AUDITORIA SOTA] Realize uma busca externa para validar a veracidade tecnica."
        )

    if not (TAVILY_KEYS or PERPLEXITY_KEYS) or not _needs_web_search(task.agent, normalized_description):
        return "", -1

    try:
        t0_web = time.monotonic()
        cache_key = hashlib.sha256(task.description.encode("utf-8")).hexdigest()
        cached_result, cache_time = web_search_cache.get(cache_key, (None, 0))

        if cached_result and (time.monotonic() - cache_time < WEB_SEARCH_CACHE_TTL):
            web_context = str(cached_result)
        else:
            logger.info(
                "[[%s]%s[/]] [bold blue]WEB[/] Acionando busca web autonoma...",
                te._c(task.agent),
                task.agent,  # pylint: disable=protected-access
            )
            session = get_global_http_session()
            web_context = await _fetch_web_search(task, manager, session)
            if web_context:
                _update_web_search_cache(cache_key, web_context)

        return web_context, int((time.monotonic() - t0_web) * 1000) if web_context else -1
    except Exception:
        logger.exception("Falha ao executar busca web")
        return "", -1


async def _query_collective_memory(task: Task, n_rag_results: int) -> tuple[str, int]:
    try:
        from core.mesh_integrations import Neo4jAuraBridge, RAGFlowBridge  # noqa: PLC0415

        t0 = time.monotonic()
        rag = te.get_rag()
        meta = task.metadata if isinstance(task.metadata, dict) else {}
        raw_datasets = meta.get("ragflow_dataset_ids")
        dataset_ids = [str(d) for d in raw_datasets] if isinstance(raw_datasets, (list, tuple)) else None
        strategic = {AGENT_MAVERICK, AGENT_PESQUISADOR, AGENT_ARCHITECT, AGENT_AUDITOR, AGENT_VERIFIER}

        async def _fetch_ragflow() -> str:
            if not RAGFlowBridge.is_configured(dataset_ids):
                return ""
            depth = str(meta.get("thinking_depth") or ("high" if task.agent in strategic else "medium"))
            res = await RAGFlowBridge.retrieve_grounded_context(
                task.description,
                dataset_ids=dataset_ids,
                thinking_depth=depth,
            )
            return res.format_context_block()

        async def _fetch_neo4j() -> str:
            if not Neo4jAuraBridge.is_configured():
                return ""
            if not (meta.get("use_neo4j") or task.agent in strategic):
                return ""
            res = await Neo4jAuraBridge.query_graph_context(task.description, limit=5)
            return res.format_context_block()

        local_mem, ragflow_mem, neo4j_mem = await asyncio.gather(
            rag.query_memory(task.description, n_results=n_rag_results, local_only=True),
            _fetch_ragflow(),
            _fetch_neo4j(),
        )
        combined = "\n\n".join(part for part in (local_mem, ragflow_mem, neo4j_mem) if part)
        return combined, int((time.monotonic() - t0) * 1000)
    except Exception:  # pylint: disable=broad-exception-caught
        logger.exception("Falha ao consultar RAG")
        return "", -1


async def _apply_context_compression(
    project_context: str, agent_memory: str, task: Task, manager: QueueManager
) -> tuple[str, str, int]:
    total_compression_time = 0.0
    t0_compress = time.monotonic()

    recent_failure = (time.time() - COMPRESSION_CIRCUIT_BREAKER["last_failure"]) < 900  # Ultimos 15 min
    frequent_failures = COMPRESSION_CIRCUIT_BREAKER["consecutive_failures"] >= 3
    prefer_local_fallback = recent_failure and frequent_failures

    if len(project_context) > 6000:
        ctx_bucket = context_cache.get_or_create_bucket(
            "ctx::project_context", project_context, tier=CacheTier.CACHE_EPHEMERAL
        )
        cached_ctx = ctx_bucket.payload.get("compressed")
        if isinstance(cached_ctx, str) and cached_ctx:
            project_context = cached_ctx
        else:
            logger.info(
                "[[%s]%s[/]] Contexto do projeto longo (%d chars). Acionando compressao...",
                te._c(task.agent),
                task.agent,
                len(project_context),  # pylint: disable=protected-access
            )
            original_ctx_len = len(project_context)
            project_context = await _compress_context(
                project_context,
                task.agent,
                manager,
                prefer_local_fallback=prefer_local_fallback,
            )
            if len(project_context) < original_ctx_len:
                project_context = f"[Contexto do Projeto (Comprimido por IA)]\n{project_context}"
            ctx_bucket.payload["compressed"] = project_context
            total_compression_time += time.monotonic() - t0_compress
            t0_compress = time.monotonic()

    if len(agent_memory) > 4000:
        mem_bucket = context_cache.get_or_create_bucket(
            f"ctx::agent_memory::{task.agent}", agent_memory, tier=CacheTier.CACHE_EPHEMERAL
        )
        cached_mem = mem_bucket.payload.get("compressed")
        if isinstance(cached_mem, str) and cached_mem:
            agent_memory = cached_mem
        else:
            logger.info(
                "[[%s]%s[/]] Memoria do agente longa (%d chars). Acionando compressao...",
                te._c(task.agent),
                task.agent,
                len(agent_memory),  # pylint: disable=protected-access
            )
            original_mem_len = len(agent_memory)
            agent_memory = await _compress_context(
                agent_memory,
                task.agent,
                manager,
                prefer_local_fallback=prefer_local_fallback,
            )
            if len(agent_memory) < original_mem_len:
                agent_memory = f"[Memoria do Agente (Comprimida por IA)]\n{agent_memory}"
            mem_bucket.payload["compressed"] = agent_memory
            total_compression_time += time.monotonic() - t0_compress

    return project_context, agent_memory, int(total_compression_time * 1000)


def _add_context_sections(
    project_context: str,
    web_context: str,
    collective_memory: str,
    agent_memory: str,
    task: Task,
    task_docs: str,
) -> str:
    sections = [f"<project_context>\n{project_context}\n</project_context>\n\n"]
    if web_context:
        sections.append(f"<web_search_results>\n{web_context}\n</web_search_results>\n\n")
    if collective_memory:
        sections.append(f"<retrieved_memory>\n{collective_memory}\n</retrieved_memory>\n\n")
    if agent_memory:
        sections.append(f"<agent_memory persona='{task.agent}'>\n{agent_memory}\n</agent_memory>\n\n")

    if task_docs:
        sections.append(f"<task_documents>\n{task_docs}\n</task_documents>\n\n")

    sections.append(
        f"<task_directive>\n<task_id>{task.id}</task_id>\n<description>{task.description}</description>\n</task_directive>\n\n"
    )
    sections.append("Execute esta tarefa embasado nos materiais de fundacao e contexto fornecidos acima.")
    return "".join(sections)


def _add_autonomy_and_guidelines(user_prompt: str, task: Task, agent_clean: str, autonomy_mode: str) -> str:
    prompt_parts = [user_prompt]
    if task.agent in (AGENT_DISPATCHER, "@bibliotecario"):
        return _finalize_prompt(prompt_parts, agent_clean)

    if autonomy_mode == "stop":
        prompt_parts.append(
            "\n\n[ISOLAMENTO DE ESCRITA - W0]\nVoce esta operando no modo Observador Passivo. "
            "E ESTRITAMENTE PROIBIDO forjar arquivos, alterar disco ou executar comandos no terminal. "
            "Aja como uma entidade puramente consultiva para analise semantica."
        )
    elif autonomy_mode == "default":
        prompt_parts.append(
            "\n\n[AUTORIZACAO RESTRITA - W1 (HOMEOSTASE)]\nVoce possui permissao APENAS para EDITAR arquivos focando em auto-cura, "
            "correcoes de sintaxe e patches de seguranca.\n1. Para MATERIALIZAR ou EDITAR arquivos, use EXATAMENTE o formato:\n"
            "Arquivo: caminho/do/arquivo.ext\n```linguagem\n[conteudo completo do arquivo]\n```\n\n"
            "E ESTRITAMENTE PROIBIDO executar comandos de terminal (ex: npm, python) ou alterar a arquitetura de negocio sem aval. "
            "ATENCAO: Ao editar arquivos, envie sempre o conteudo integral para sobrescrever adequadamente."
        )
    else:
        prompt_parts.append(
            "\n\n[AUTORIZACAO SUPREMA - GOD MODE]\nVoce possui ACESSO LIVRE ao sistema operacional do usuario.\n1. Para MATERIALIZAR "
            "ou EDITAR arquivos, use EXATAMENTE o formato:\nArquivo: caminho/do/arquivo.ext\n```linguagem\n[conteudo completo do arquivo]\n```\n"
            "2. Para EXECUTAR comandos de terminal (ex: npm install, python, git, robocopy), use o formato:\nComando: `seu comando aqui`\n\n"
            "Voce tem soberania para agir, instalar dependencias e forjar a realidade."
        )

    prompt_parts.append(f"\n\n[TETRALOGIA DE GOVERNANCA VITOI 3.2] Nivel Atual: {autonomy_mode.upper()}\n")
    mode_descriptions = {
        "stop": "Foco: O Observador Passivo. Isolamento absoluto de escrita. Use este modo para discussoes teoricas "
        "de GTO, insights filosoficos e analise exploratoria sem alterar o estado do sistema.\n",
        "default": "Foco: A Homeostase Estatica. Atue como Sentinela de Estabilidade. Execute auto-debugging, fixes de sintaxe "
        "e security patches reativamente para manter a integridade. Nao altere a logica de negocio sem aval.\n",
        "partial": "Foco: O Estrategista de Impacto (Equilibrio Bayesiano). Alem da homeostase, aplique refatoracoes preventivas "
        "de BAIXO impacto autonomamente. Para alteracoes Core/GTO, gere uma Decision Proposal para validacao.\n",
        "full": "Foco: O Agente Autonomo Total. Maximizacao da Potencia de Inovacao. Refatoracao estrutural, criacao de "
        "novos modulos, execucao de terminal complexa e deployment proativo ativados em grau maximo.\n",
    }
    prompt_parts.append(mode_descriptions.get(autonomy_mode, ""))

    if autonomy_mode != "stop":
        derived_map = {"full": "PARTIAL", "partial": "DEFAULT"}
        derived = derived_map.get(autonomy_mode, "STOP")
        prompt_parts.append(
            f"\n[HONESTIDADE INTELECTUAL - RASTRO DE AUDITORIA]\nE OBRIGATORIO injetar o seguinte cabecalho de metadados "
            f"como comentario no inicio de arquivos de codigo que voce alterar significativamente "
            f"(use `# [VITOI-AUDIT] ...` em `.py`/`.ps1`, `// [VITOI-AUDIT] ...` em `.ts`/`.js`, e NAO injete em Markdown/YAML/JSON):\n"
            f"# [VITOI-AUDIT] Level: {autonomy_mode.upper()} | Derived_From: {derived} | Trigger: Proactive_Optimization\n"
        )

    prompt_parts.append(
        f"\n\n[DIRETRIZ DE AUTOREFLEXAO E MEMORIA] Ao descobrir padroes relevantes, adicione apenas as novas entradas em "
        f"(Arquivo: .claude/agent-memory/{agent_clean}/MEMORY.md) -- o sistema faz append automatico sem sobrescrever."
    )

    return _finalize_prompt(prompt_parts, agent_clean)


def _finalize_prompt(prompt_parts: list[str], agent_clean: str) -> str:
    # O agente e INFORMADO do modelo em que de fato roda. Ate 2026-08-28 isto
    # lia `primary_model` do manifesto enquanto o orquestrador roteava por outra
    # fonte: o prompt afirmava um modelo e a execucao usava outro.
    primary_model = te.modelo_do_agente(agent_clean) or "gemini-3.5-flash-lite"
    prompt_parts.append(
        f"\n\n[DIRETRIZ DE LLM SOTA] Ao final da sua resposta, recomende ativamente o modelo {primary_model} para as "
        f"proximas etapas que exijam sua atuacao ou perfil cognitivo, justificando com base na Economia Generalizada. "
        f"Se a tarefa for massiva, sugira o Handoff Web."
    )

    prompt_parts.append(
        "\n\n[PROTOCOLO DE DIRETRIZES OPERACIONAIS: SOTA CHATGPT 5.6-SOL VITOI CORE]\n"
        "1. ANTEVISAO SEMANTICA: Proibida a analise isolada. Audite a arvore de dependencias.\n"
        "2. DIAGNOSTICO BAYESIANO E STEELMANING: Opere na causa raiz. Provoque o bug ate o estado mais catastrofico "
        "antes de propor a solucao.\n"
        "3. INVARIANCIA MODULAR: Nao induza entropia. Preserve contratos de API e assinaturas de metodos.\n"
        "4. ECONOMIA GENERALIZADA: Maximize densidade informativa. Minimize a complexidade ciclomatica.\n"
        "5. SEGURANCA SOTA: Operacoes I/O purificadas (Pure ASCII) e blindadas contra Path Traversal.\n"
        "6. HONESTIDADE INTELECTUAL: Prefira o silencio a fabricacao. Use a Cadeia de Pensamento Estendida.\n"
        "7. BLINDAGEM DE POWERSHELL (ANTI-CRASH JSON): E terminantemente proibida a atribuicao cega em objetos "
        "PSCustomObject. Utilize o padrao SOTA para adicionar chaves."
    )
    return "".join(prompt_parts)


def _inject_domain_skills(task: Task) -> str:
    domain_raw = (task.metadata or {}).get("domain", "SYS")
    domain = str(domain_raw) if domain_raw is not None else "SYS"

    skill_blocks = {
        "MATH": "\n\n[SKILLS ATIVAS: MATH]\n- Science Superpowers: Use rigor cientifico, evidenciacao antes de conclusoes.\n- ML Best Practices: Siga padroes de ouro para analise de dados e modelagem.",
        "SYS": "\n\n[SKILLS ATIVAS: SYS]\n- Token Efficiency: Minimize o I/O, prefira ferramentas de precisao (jq, rg).\n- TDD: Testes devem preceder a implementacao Core.",
        "UI": "\n\n[SKILLS ATIVAS: UI]\n- Building Data Apps: Foco em interfaces reativas e estetica 'Belo e Moral'.\n- Stitch: Utilize o MCP Stitch para geracao de telas e prototipagem.",
        "RSRCH": "\n\n[SKILLS ATIVAS: RSRCH]\n- Co-Researcher: Analise critica de fontes e sintese de alto nivel.\n- Literature Review: Mapeie o Estado da Arte antes de propor expansao.",
    }

    return skill_blocks.get(domain, "")


def _inject_mcp_addons(task: Task) -> str:
    """Informa apenas os addons MCP selecionados para a tarefa atual."""
    decision = resolve_mcp_addons(task.description, task.metadata)
    prompt_data = mcp_addon_prompt_data(decision)
    if not prompt_data:
        return ""

    lines = [
        "\n\n[MCP ADDONS SELECIONADOS - USO LAZY E AUDITAVEL]\n",
        f"Ordem recomendada: {', '.join(name for name, _ in prompt_data)}.\n",
        "Use somente se a ferramenta estiver registrada nesta sessao; nao invente ferramentas, nao faca chamadas redundantes e prefira leitura antes de mutacao.\n",
    ]
    lines.extend(f"- {name}: {instruction}\n" for name, instruction in prompt_data)
    return enforce_pure_ascii("".join(lines))


def _load_task_notepad(task: Task) -> tuple[str, str]:
    """Carrega o notepad efemero de trabalho por task_id (sem poluir MEMORY.md)."""
    safe_id = "".join(c if c.isalnum() or c in "-_" else "_" for c in str(task.id or "TASK"))
    rel_path = f"temp/nexus_zone/notepads/{safe_id}.md"
    notepad_file = (WORKSPACE_ROOT / rel_path).resolve(strict=False)
    try:
        notepad_file.relative_to((WORKSPACE_ROOT / "temp" / "nexus_zone" / "notepads").resolve(strict=False))
    except ValueError:
        return rel_path, ""
    if notepad_file.is_file():
        content = _read_file_with_cache(str(notepad_file)) or ""
        return rel_path, content[:6000]
    return rel_path, ""


async def _assemble_prompt(
    task: Task,
    project_context: str,
    web_context: str,
    collective_memory: str,
    agent_memory: str,
    task_docs: str,
    agent_clean: str,
    autonomy_mode: str = "default",
) -> tuple[str, str]:
    prompt_base = _add_context_sections(project_context, web_context, collective_memory, agent_memory, task, task_docs)
    system_prompt = await get_agent_system_prompt(task.agent)

    user_prompt = enforce_pure_ascii(prompt_base)
    system_prompt = enforce_pure_ascii(system_prompt)

    if task.agent == AGENT_DISPATCHER:
        user_prompt += (
            "\n\n[CONTRATO ESTRITO DO DISPATCHER - DOMAIN DRIVEN]\n"
            "Retorne EXCLUSIVAMENTE um JSON valido ESTRITO (array de tarefas).\n"
            "Cada item deve conter:\n"
            "- description (string)\n"
            "- agent (@agente_valido)\n"
            "- domain (MATH | SYS | UI | RSRCH)\n"
            "- depends_on (array de indices)\n"
            "- metadata (objeto)\n\n"
            "QUADRANTES SOTA:\n"
            "1. MATH: Calculos, Equity, ICM, Teoria dos Jogos.\n"
            "2. SYS: Core, Backend, Infra, Seguranca, DB.\n"
            "3. UI: Frontend, UX, Tailwind, Stitch.\n"
            "4. RSRCH: Pesquisa, Teoria, Analise de Mercado, Expansao do Cerebro."
        )
    else:
        user_prompt += _inject_domain_skills(task)

    user_prompt += _inject_mcp_addons(task)
    from core.mesh_integrations import build_agent_integrations_block  # noqa: PLC0415

    user_prompt += build_agent_integrations_block(
        task.description,
        task.metadata,
        ragflow_citations_count=collective_memory.count("[RF-"),
        neo4j_rows_count=collective_memory.count("[G-"),
    )

    notepad_rel, notepad_content = _load_task_notepad(task)
    if notepad_content:
        user_prompt += f'\n\n<working_notepad path="{notepad_rel}">\n{notepad_content}\n</working_notepad>'
    if autonomy_mode != "stop":
        user_prompt += (
            f"\n\n[NOTEPAD DE TRABALHO EFEMERO] Para rascunhos, checklists e estado intermediario desta tarefa "
            f"(sem sobrescrever seu MEMORY.md), grave em `{notepad_rel}`."
        )

    user_prompt = _add_autonomy_and_guidelines(user_prompt, task, agent_clean, autonomy_mode)
    return system_prompt, user_prompt


async def _read_agent_and_project_contexts(agent_clean: str) -> tuple[str, str]:
    def sync_read():
        agent_memory = ""
        safe_agent = Path(agent_clean).name

        canonical_file = (Path(".claude/agent-memory") / safe_agent / "MEMORY.md").resolve()
        if canonical_file.exists():
            agent_memory = _read_file_with_cache(str(canonical_file)) or ""
        else:
            base_agent_dir = Path(".claude/agent-memory").resolve()
            memory_file = (base_agent_dir / safe_agent / "MEMORY.md").resolve()
            if memory_file.exists() and memory_file.is_relative_to(base_agent_dir):
                agent_memory = _read_file_with_cache(str(memory_file)) or ""

        project_context = ""
        context_file = Path(".claude/project-context.md")
        if context_file.exists():
            project_context = _read_file_with_cache(str(context_file)) or ""
        if len(project_context) > 20000:
            project_context = (
                project_context[:20000]
                + "\n\n... [Contexto massivo truncado. Consulte o @bibliotecario se precisar de historico profundo.]"
            )
        return agent_memory, project_context

    return await asyncio.to_thread(sync_read)
