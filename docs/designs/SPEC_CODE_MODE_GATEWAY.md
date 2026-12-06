---
id: spec-2026-12-06-code-mode-gateway
tipo: spec
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Neon
criado_em: '2026-12-06T05:41:00-03:00'
atualizado_em: '2026-12-06T05:41:00-03:00'
classes: [interno, spec, mcp, code-mode]
caminhos:
  - docs/designs/SPEC_CODE_MODE_GATEWAY.md
  - code_mode/__init__.py
  - code_mode/config.py
  - code_mode/registry.py
  - code_mode/file_slicing.py
  - code_mode/sandbox.py
  - code_mode/ecosystem_tools.py
  - code_mode/service.py
  - code_mode/mcp_tools.py
  - code_mode/interactions_worker.py
  - code_mode/benchmark.py
  - engine/skills_mcp_server.py
  - scripts/cli/nexus.py
  - pyproject.toml
verificado:
  - "tests/code_mode: 24/24 aprovados (0 erros, 0 warnings)"
  - "tests/test_skills_library_icm.py e tests/control_plane: aprovados sem regressoes"
  - "ruff check e ruff format --check em code_mode, tests/code_mode, engine/skills_mcp_server.py: 0 erros"
  - "pyright (standard) em code_mode e engine/skills_mcp_server.py: 0 erros, 0 warnings"
  - "Smoke MCP stdio JSON-RPC (engine/skills_mcp_server.py): 15 tools expostas incluindo cm_search_tools, cm_describe_tools, cm_run_code, cm_slice_document"
  - "Benchmark deterministico 3-bracos (45 tools, 20 RPCs na sandbox win32_job_object): 238.545 tok (Convencional) -> 84.805 tok (Retrieval-only) -> 2.718 tok (Code Mode), reducao de 98.86% vs Convencional e 96.80% vs Retrieval-only, 100% determinismo"
nao_verificado:
  - "Chamada paga em producao contra Gemini Interactions API v1beta (coberta por testes hermeticos com cliente mockado)"
  - "Isolamento em container Docker (docker CLI ausente neste host Windows; substituido por AST Policy Gate + processo -I -B sem env + Win32 Job Object + Broker loopback autenticado)"
---

# `Code Mode + Tool Retrieval SOTA` — Especificacao Arquitetural

**Status:** Ativo (`Site/code_mode/`)
**Exposicao MCP (+ROI):** Endpoints `cm_*` fundidos em `icm-skills-router` (`Site/engine/skills_mcp_server.py`) no Gateway Compartilhado `127.0.0.1:8933` (zero processos adicionais)
**CLI:** `nexus code-mode {status,search,benchmark}` em `Site/scripts/cli/nexus.py`
**Rules SSOT:** `nucleo/rules_ssot/modules/code-mode-protocol.md` (sincronizado via `sync_rules_ssot.py`)

---

## 1. Arquitetura Hibrida (Via A + Via B)

1. **Via A — Superficie Minima no Gateway MCP (`cm_*`):**
   - `cm_search_tools`: busca ranqueada por palavra-chave e prefixo de servico, retornando apenas `name`, `service`, `short_description`, `mutating` e `tags` (zero `parameters_schema`).
   - `cm_describe_tools`: carregamento sob demanda das assinaturas Python e JSON Schemas exatos apenas das funcoes escolhidas.
   - `cm_run_code`: executa programa Python em sandbox isolada retornando apenas `stdout` limitado (`max_stdout_chars=4000`) e metricas de economia de tokens.
   - `cm_slice_document`: leitura seletiva de PDF (`toc`/`pages`), XLSX (`toc`/`range`) e texto/JSONL com guarda de path traversal e `visual_warning` explicito sempre que paginas/abas contiverem imagens ou graficos embutidos.

2. **Via B — Worker Gemini Interactions API (`InteractionsCodeModeWorker`):**
   - Construtor `build_interactions_tools` gera `FunctionParam` nativo (`google-genai>=3.7.0`) com `defer_loading=True` e `short_description`, mantendo `cm_run_code` sempre carregado.
   - **Guarda de Prompt Caching:** desativa diferimento abaixo de `prompt_caching_defer_threshold=20` ferramentas diferiveis (salvo `force_defer=True`).
   - **Guarda Anti-Conflito de System Prompt:** detecta ferramentas nomeadas literalmente em `system_instruction` e remove `defer_loading` automaticamente.

---

## 2. Contencao em 3 Camadas da Sandbox (`CodeModeSandbox`)

| Camada | Mecanismo | Invariante |
| :--- | :--- | :--- |
| **1. AST Policy Gate** | `audit_python_ast` | Bloqueia imports fora da whitelist, `open`/`eval`/`exec`/`__import__` e acesso a atributos `__dunder__`. |
| **2. Ambiente & Win32 Job Object** | `python.exe -I -B` (direto de `sys.base_prefix`, sem trampoline `uv`), `env` sanitizado sem credenciais do pai, `CreateJobObjectW` | `ActiveProcessLimit=1`, `ProcessMemoryLimit=256 MB`, `KILL_ON_JOB_CLOSE`, `timeout` rigido. |
| **3. Broker RPC Autenticado + HMAC** | Servidor loopback `127.0.0.1:0` com header `X-CodeMode-Token` efemero (256-bit) | Credenciais e handlers vivem somente no processo pai; `max_tool_calls` limita loops; ferramentas `mutating=True` exigem `allow_mutating=True` e `approval_token` HMAC-SHA256 vinculado ao payload exato. |
