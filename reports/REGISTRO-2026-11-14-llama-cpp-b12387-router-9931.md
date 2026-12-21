---
id: registro-2026-11-14-llama-cpp-b12387-router-9931
tipo: registro
escopo: Site -- integracao do router llama.cpp 1.0 (:9931 / b12375) e binarios Vulkan b12387 no ecossistema
  local
ecossistema: nexus-sota
autor: Gemini 4 Argon <noreply@google.com>
criado_em: '2026-11-14T20:41:00-03:00'
atualizado_em: '2026-11-14T20:41:00-03:00'
classes:
  - interno
  - medido
  - infraestrutura
  - governanca
config_medida:
  congelada_em: '2026-11-14'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-14'
caminhos:
  - core/subagents_mesh.py
  - data/engine_capabilities.json
  - engine/llama_cpp/LICENSE-LLVM-OpenMP
  - engine/llama_cpp/daemon_watchdog.ps1
  - engine/llama_cpp/ggml-base.dll
  - engine/llama_cpp/ggml-cpu-alderlake.dll
  - engine/llama_cpp/ggml-cpu-cannonlake.dll
  - engine/llama_cpp/ggml-cpu-cascadelake.dll
  - engine/llama_cpp/ggml-cpu-cooperlake.dll
  - engine/llama_cpp/ggml-cpu-haswell.dll
  - engine/llama_cpp/ggml-cpu-icelake.dll
  - engine/llama_cpp/ggml-cpu-ivybridge.dll
  - engine/llama_cpp/ggml-cpu-piledriver.dll
  - engine/llama_cpp/ggml-cpu-sandybridge.dll
  - engine/llama_cpp/ggml-cpu-sapphirerapids.dll
  - engine/llama_cpp/ggml-cpu-skylakex.dll
  - engine/llama_cpp/ggml-cpu-sse42.dll
  - engine/llama_cpp/ggml-cpu-x64.dll
  - engine/llama_cpp/ggml-cpu-zen4.dll
  - engine/llama_cpp/ggml-rpc.dll
  - engine/llama_cpp/ggml-vulkan.dll
  - engine/llama_cpp/ggml.dll
  - engine/llama_cpp/llama-batched-bench.exe
  - engine/llama_cpp/llama-bench.exe
  - engine/llama_cpp/llama-cli.exe
  - engine/llama_cpp/llama-common.dll
  - engine/llama_cpp/llama-completion.exe
  - engine/llama_cpp/llama-fit-params.exe
  - engine/llama_cpp/llama-gemma3-cli.exe
  - engine/llama_cpp/llama-gguf-split.exe
  - engine/llama_cpp/llama-imatrix.exe
  - engine/llama_cpp/llama-llava-cli.exe
  - engine/llama_cpp/llama-minicpmv-cli.exe
  - engine/llama_cpp/llama-mtmd-cli.exe
  - engine/llama_cpp/llama-mtmd-debug.exe
  - engine/llama_cpp/llama-perplexity.exe
  - engine/llama_cpp/llama-quantize.exe
  - engine/llama_cpp/llama-qwen2vl-cli.exe
  - engine/llama_cpp/llama-results.exe
  - engine/llama_cpp/llama-server.exe
  - engine/llama_cpp/llama-tokenize.exe
  - engine/llama_cpp/llama-tts.exe
  - engine/llama_cpp/llama.dll
  - engine/llama_cpp/mtmd.dll
  - engine/llama_cpp/start_vulkan_daemon.ps1
  - llm/antigravity_sdk_bridge.py
  - llm/local_engine_client.py
  - llm/local_llama_client.py
  - llm/providers.py
  - llm/routing_policy.py
  - llm/system2_local.py
  - reports/REGISTRO-2026-11-14-llama-cpp-b12387-router-9931.md
  - scripts/cli/nexus.py
  - scripts/ops/Start-LlamaVulkan.ps1
  - scripts/ops/Start-LocalLlama.ps1
  - scripts/ops/Start-NexusDashboard.ps1
  - scripts/ops/get_dashboard_telemetry.py
  - tests/test_antigravity_sdk_bridge.py
verificado:
  - py_compile nos 10 arquivos Python editados no Site e em scripts/ops/antigravity_sdk_bridge.py (raiz)
    -- exit 0
  - ruff check e ruff format --check nos 10 arquivos Python editados no Site e apos remocao de LEGACY_LLAMA_BASE
    em llm/system2_local.py -- All checks passed
  - PowerShell Parser ParseFile nos 5 scripts .ps1 editados no Site (BOM UTF-8 restaurado) -- 5/5 sem
    erros
  - pytest tests/test_antigravity_sdk_bridge.py tests/test_roteamento_especialidade.py tests/test_system2_local.py
    tests/test_subagents_mesh.py tests/test_dashboard_telemetry_contagem.py -q -- 80 passed em 14.90s
  - pytest tests/test_declarado_e_lido.py -q apos remocao de LEGACY_LLAMA_BASE -- 7 passed em 10.93s
  - npm run sota:audit (cwv_gate.ps1 em http://localhost:3000 via CDP 9223) -- exit 0 (LCP 1042.9 ms,
    CLS 0.000085, TBT 32.5 ms, TTFB 585.7 ms, MAX_HEAP 18.96 MB, AXE 0, CVEs 0, SRI VERIFIED)
  - scripts/ops/suite_verde.py apos edicao final em llm/system2_local.py -- exit 0 (0 erros, 0 warnings)
  - Probe live -- router llama.cpp 9931 (/props e /metrics HTTP 200), orchestrator 9333 (providers.llamaCpp.active=true)
    e scripts/ops/get_dashboard_telemetry.py
  - Diagnostico Chrome Dev 160 (PIDs 4116 e 2392 com WebMCP,DeclarativeWebMCP desabilitados) + webmcp-bridge
    9225 (PID 6076, 18 tools) + WEBMCP_LIVE_TESTS=1 test_chrome_webmcp_server.py 11/11 OK
  - Probe Ollama Cloud para pend-2026-11-12-ollama-cloud-credits -- POST em ollama.com/api/chat retornou
    HTTP 402 (payment failed), permanecendo pendente para Tier 0
nao_verificado:
  - Inspecao visual interativa da janela GUI de LlamaApp.exe apos o encerramento das medicoes via HTTP/props
  - Execucao individual de cada binario auxiliar CLI empacotado em engine/llama_cpp/ alem de llama-server,
    llama-bench e llama-cli
referencias_nao_resolviveis:
  - core/subagents_mesh.py
  - llm/antigravity_sdk_bridge.py
  - llm/local_engine_client.py
  - llm/local_llama_client.py
  - llm/providers.py
  - llm/routing_policy.py
  - scripts/cli/nexus.py
  - tests/test_antigravity_sdk_bridge.py
---

# Registro -- Integracao do Router llama.cpp 1.0 (:9931) e Binarios Vulkan b12387

## O que mudou
- Sincronizacao dos binarios oficiais `win-vulkan-x64` (`b12387`, incluindo `LICENSE-LLVM-OpenMP`) em `engine/llama_cpp/` (LFS).
- Roteamento System-2, cliente local, malha de subagentes, ponte Antigravity SDK e scripts PowerShell direcionados ao Router Nativo `llama.cpp 1.0` em `127.0.0.1:9931` (`llm/system2_local.py`, `llm/local_llama_client.py`, `llm/local_engine_client.py`, `llm/providers.py`, `llm/routing_policy.py`, `core/subagents_mesh.py`, `llm/antigravity_sdk_bridge.py`).
- Telemetria e scripts operacionais atualizados com `b12387`, tuning Vulkan0 (`-fa on`, `-ctk q8_0`, `-ctv q4_0`, `-t 8`, `-b 2048`, `-ub 512`, `--cache-reuse 256`, `--metrics`) e BOM UTF-8 (`data/engine_capabilities.json`, `engine/llama_cpp/daemon_watchdog.ps1`, `engine/llama_cpp/start_vulkan_daemon.ps1`, `scripts/cli/nexus.py`, `scripts/ops/Start-LlamaVulkan.ps1`, `scripts/ops/Start-LocalLlama.ps1`, `scripts/ops/Start-NexusDashboard.ps1`, `scripts/ops/get_dashboard_telemetry.py`).
- Testes de contrato adicionados em `tests/test_antigravity_sdk_bridge.py` (`test_resolve_and_build_llama_cpp_config`, `test_fetch_llama_cpp_runtime_status_mock`) usando `http.client` para evitar suppressors `S310`.
- Remocao da constante nao lida `LEGACY_LLAMA_BASE` de `llm/system2_local.py`, restaurando 100% de aprovacao em `tests/test_declarado_e_lido.py`.

## Evidencias medidas e status de pendencias externas
- `npm run sota:audit`: `0` erros, `0` warnings nas 5 fases de qualidade.
- `scripts/ops/suite_verde.py`: `0` erros, `0` warnings na suite `pytest -n 6`.
- `pend-2026-11-12-ollama-cloud-credits`: verificada ao vivo via `POST` em `https://ollama.com/api/chat` (`HTTP 402` -- credito/recarga pendente na conta), mantida aberta sob acao exclusiva do Tier 0.
