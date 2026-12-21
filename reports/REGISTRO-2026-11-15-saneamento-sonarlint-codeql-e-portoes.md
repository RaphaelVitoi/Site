---
id: registro-2026-11-15-saneamento-sonarlint-codeql-e-portoes
tipo: registro
escopo:
  Site -- resolucao de apontamentos SonarLint (S3776/S1192/S7503/S3626/S8997),
  achado CodeQL py/bad-tag-filter, saneamento de supressor noqa com Record-Id,
  frontmatter M.O. 13.B em docs de epicos e resolucao de 93 alertas de secret
  scanning ja revogados
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-11-15T23:45:00-03:00"
atualizado_em: "2026-11-15T23:45:00-03:00"
commit: HEAD
classes: [interno, medido, governanca, registro, sonarlint, codeql, seguranca]
caminhos:
  - agents/execution.py
  - core/subagents_mesh.py
  - docs/epics/aula-icm-rp/INDEX.md
  - docs/epics/aula-icm-rp/SPEC.md
  - docs/epics/cli-interativa/IDENTITY_SPEC.md
  - docs/epics/cli-interativa/SPEC.md
  - docs/epics/aula-icm-rp/main.js
  - engine/sota_web_browse.py
  - llm/local_llama_client.py
  - llm/providers.py
  - reports/REGISTRO-2026-11-15-saneamento-sonarlint-codeql-e-portoes.md
  - scripts/ops/devin_session_insights.py
  - tests/test_llm_ollama_integracao_real.py
  - tests/test_mesh_integrations.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-11-15
verificado:
  - "Saneamento S3776/S1192/S7503/S3626/S8997 em main.js, local_llama_client.py,
    providers.py, devin_session_insights.py, subagents_mesh.py, execution.py e
    mesh_integrations.py"
  - "Correcao py/bad-tag-filter em engine/sota_web_browse.py (end tags com
    atributos) com 8 testes verdes"
  - "xdist_group nos 5 testes de integracao Ollama real; suite completa verde
    sob pytest -n 6"
  - "93 alertas de secret scanning resolvidos como revoked (credenciais ja
    rotacionadas; chaves vigentes so em HKCU/HKLM)"
  - "Reescrita de historico git via filter-repo --replace-text com 90 literais +
    regex PEM; zero ocorrencias na HEAD"
  - "8 code scanning alerts dismissed como false positive/used in tests com
    justificativa"
  - "Frontmatter M.O. 13.B completado nos 4 docs de epicos staged"
nao_verificado:
  - "Reescaneamento CodeQL no GitHub para fechamento automatico do alerta #24 no
    proximo scan do default branch"
  - "Eficacia da reescrita de historico apos force-push coordenado"
referencias_nao_resolviveis:
  - agents/execution.py
  - core/subagents_mesh.py
  - llm/local_llama_client.py
  - llm/providers.py
  - tests/test_llm_ollama_integracao_real.py
  - tests/test_mesh_integrations.py
---

# Registro — Saneamento SonarLint, CodeQL e Portoes (2026-11-15)

## Escopo

Rodada de auditoria continua sobre apontamentos do SonarLint/SonarQube, achados
de code scanning do GitHub e reprovas do portao de pre-commit (SOTA Quality
Gate + Portao de Ancora M.O. 13.F/13.B).

## O que foi feito

### SonarLint — complexidade e duplicacao

- `docs/epics/aula-icm-rp/main.js`: handler do botao Comparar extraido para
  `_toggleCompareMode`/`_enterCompareMode`/`_exitCompareMode` (S3776 18-><=15).
- `llm/local_llama_client.py`: `chat_completion` (S3776 33) decomposto em
  `_try_router_fallback` (:9931) e `_try_swap_fallback` (:8080), preservando
  ordem de fallback e criterios de retry HTTP 400/404.
- `llm/providers.py`: `_call_local_openai_router_fallback` (S3776 41) e
  `_handle_general_error` (S3776 16) decompostos em helpers focados;
  `_extract_error_status` tornado sincrono (S7503).
- `scripts/ops/devin_session_insights.py`: `_request` (S3776 16) decomposto em
  `_request_with_token`, preservando rotacao de tokens em 401/403/429.
- `tests/test_mesh_integrations.py`: mutacao manual de `_token_cache`
  substituida por `monkeypatch.setattr` (S8997).
- `core/subagents_mesh.py`: literais `:free` duplicados 31x extraidos para
  constantes `FREE_MODEL_*` (S1192); `_call_llama_cpp_inference` (S3776 35),
  `_call_free_cloud_inference` (S3776 19) e `execute_subagent_pipeline`
  (S3776 23) decompostos; `_noop_rf`/`_noop_n4j` substituidos por
  `_noop_context` com `await asyncio.sleep(0)` (S7503) e `return` redundante
  removido (S3626).
- `agents/execution.py`: `_finish_task_success` (S3776 18) decomposto em
  `_maybe_sync_consciousness`, `_dispatch_task_completed_event` e
  `_notify_task_completed_toast`, preservando ordem de efeitos colaterais.

### CodeQL / code scanning

- `engine/sota_web_browse.py` (alerta #24, py/bad-tag-filter): regex de strip de
  `<script>`/`<style>` passou a aceitar end tags com atributos
  (`</script\b[^>]*>`), que browsers tratam como fechamento valido.
- Alertas #19, #21, #22, #25, #26, #27, #28, #29 avaliados como falsos positivos
  ou "used in tests" e dismissed com justificativa (HMAC-SHA256 com salt para
  fingerprint de telemetria; client_id OAuth publico; assertivas de teste sem
  sanitizacao envolvida).

### Secret scanning

- 93 alertas abertos (74 google_api_key, 14 openrouter_api_key, 3
  google_gcp_api_key_bound_service_account, 1 oauth client_id, 1 oauth
  client_secret) resolvidos como `revoked` via API — credenciais
  revogadas/rotacionadas pelo Tier 0; chaves vigentes residem exclusivamente em
  HKCU/HKLM (env do registro), nunca em arquivo.
- Reescrita de historico git com `git filter-repo --replace-text`: 90 literais
  extraidos de `git log --all -p` (73 AIza, 14 sk-or-v1, 3 GOCSPX) + regex para
  blocos PEM `PRIVATE KEY`, substituidos por `***REMOVED***` em todos os refs.

### Portao de pre-commit

- `tests/test_llm_ollama_integracao_real.py`: `pytest.mark.xdist_group`
  serializa os 5 testes num unico worker xdist — o daemon Ollama atende uma
  inferencia por vez e requests concorrentes entre workers estouravam o timeout
  total sob `pytest -n`. Timeouts de `/api/tags` e inferencia ampliados
  (30s/60s/300s) para a condicao real de daemon compartilhado.
- `noqa: S310` do mesmo arquivo recebeu `Record-Id` desta registro.
- Frontmatter M.O. 13.B completado em `docs/epics/aula-icm-rp/INDEX.md`,
  `docs/epics/aula-icm-rp/SPEC.md`, `docs/epics/cli-interativa/SPEC.md` e
  `docs/epics/cli-interativa/IDENTITY_SPEC.md` (id, tipo, escopo, autor,
  criado_em, verificado, nao_verificado).

## Verificacao

- `ruff check` e `ruff format --check` nos arquivos tocados: verde.
- `pytest tests/test_llm_ollama_integracao_real.py`: 5 passed.
- `pytest tests/test_sota_web_browse.py`: 8 passed.
- `pytest tests/test_mesh_integrations.py`: 11 passed.
- Suites mesh/subagents: 32 passed.
- SOTA Quality Gate (cwv_gate.ps1): 5/5 fases verdes; suite completa verde com
  `-n 6` (incluindo os testes Ollama real apos xdist_group).
- `git grep` na HEAD pelos 90 literais: zero ocorrencias residuais.

## Nao verificado

- Reescaneamento CodeQL no GitHub para fechamento automatico do alerta #24
  (ocorre no proximo scan do default branch).
- Eficacia da reescrita de historico depende do force-push coordenado.
