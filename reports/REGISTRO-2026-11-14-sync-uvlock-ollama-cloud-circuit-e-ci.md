---
id: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
tipo: registro
escopo: Site -- lock sync cmake 4.4.5, circuit-breaker HTTP 402 Ollama Cloud, testes unitarios e auditoria
  CI/Pages
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-14T12:36:00-03:00'
atualizado_em: '2026-11-14T12:36:00-03:00'
classes:
  - interno
  - medido
  - governanca
  - resiliencia
config_medida:
  congelada_em: '2026-11-14'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-14'
caminhos:
  - llm/ollama_cloud.py
  - llm/providers.py
  - pyproject.toml
  - reports/REGISTRO-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci.md
  - tests/test_ollama_cloud.py
  - uv.lock
verificado:
  - uv lock --upgrade-package cmake (4.4.4 -> 4.4.5), uv lock --check (exit 0, 269 packages) e uv sync
    --frozen --all-extras concluido localmente (+ tokenizers==0.23.3)
  - npm run python:audit (pip_audit exit 0 -- No known vulnerabilities found, 5 ignored)
  - ruff format --check, ruff check, ruff check --select C901,PERF,FURB e pyright (0 errors, 0 warnings)
    em llm/ollama_cloud.py, llm/providers.py e tests/test_ollama_cloud.py
  - pytest tests/test_ollama_cloud.py tests/test_llm_layer_sota.py tests/test_system2_local.py tests/test_gemini_decisions.py
    (80 passed in 8.33s) e tests/test_laya_fase4_predict.py (17 passed in 18.52s -- Total de Erros 0,
    Warnings 0)
  - Sonda live POST https://ollama.com/api/chat -- reconfirmou HTTP 402 (usage credits auto reload payment
    failed), mantendo pend-2026-11-12-ollama-cloud-credits legitimamente aberta para acao Tier 0
  - Auditoria GitHub Actions run 43610332264 CodeQL COMPLETED GREEN (6 linguagens) e run 43610332696 SOTA
    v8.0 GOLD CI/CD Pipeline COMPLETED GREEN (Frontend 2m26s, Python 3.13 5m25s, Python 3.12 7m5s)
  - Causa raiz medida de pages-build-deployment errored -- build_type legacy (master /) sem _config.yml
    falha no Liquid parser em frontmatter literal de REGISTRO-2026-11-11-correcao-testes-portabilidade-ci-e-jekyll-liquid.md
nao_verificado:
  - pend-2026-11-12-ollama-cloud-credits permanece aberta (faturamento externo Tier 0 em https://ollama.com/settings)
  - Novo run remoto de GitHub Actions apos este push
referencias_nao_resolviveis:
  - llm/ollama_cloud.py
  - llm/providers.py
  - tests/test_ollama_cloud.py
---

# Sync uv.lock, Circuit-Breaker HTTP 402 Ollama Cloud e Auditoria CI/Pages

## 1. Sincronizacao `pyproject.toml` / `uv.lock`
- `uv lock --upgrade-package cmake` alinhou `uv.lock` (`cmake 4.4.4 -> 4.4.5`) ao requisito pre-existente `cmake>=4.4.5` em `pyproject.toml`.
- `uv lock --check` e `npm run python:audit` aprovaram com codigo 0 (`269 packages`, zero vulnerabilidades abertas).

## 2. Circuit-Breaker HTTP 402 e Higiene em `llm/ollama_cloud.py` / `llm/providers.py`
- Adicionado cooldown local thread-safe para HTTP 402 (`CHICO_OLLAMA_CLOUD_402_COOLDOWN_S`, padrao `300s`), `billing_cooldown_remaining_s()` e `reset_ollama_cloud_circuit()` para falhar em 0ms sem desperdicio de retries HTTP quando a conta externa estiver sem creditos.
- `_check_provider_availability("ollama", ...)` em `llm/providers.py` passa a consultar `is_configured() and billing_cooldown_remaining_s() <= 0.0`, roteando imediatamente ao redor do provider em cooldown.
- Extraidos `_build_chat_payload` e `_dispatch_chat_request` (`C901 <= 10`) e separados `TimeoutError` de `aiohttp.ClientError` (`Falha de rede Ollama Cloud`).
- Cobertura unitaria criada em `tests/test_ollama_cloud.py` (3 testes novos, zero falhas/warnings).

## 3. Pendencias Externas e GitHub Pages
- **`pend-2026-11-12-ollama-cloud-credits` (Tier 0):** Reconfirmada via sonda live hoje (HTTP 402); permanece aberta aguardando recarga em `https://ollama.com/settings`.
- **`pages-build-deployment`:** Build `legacy` (`master /`) sem `_config.yml` faz Jekyll processar `reports/`, disparando erro Liquid no frontmatter historico de `REGISTRO-2026-11-11-correcao-testes-portabilidade-ci-e-jekyll-liquid.md`. Mantida decisao conservadora de nao alterar registros historicos ou politica Pages neste commit.
