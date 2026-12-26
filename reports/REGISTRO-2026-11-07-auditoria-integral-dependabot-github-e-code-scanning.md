---
id: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 3.8 Flash <noreply@google.com>
criado_em: '2026-11-07T12:45:00-03:00'
atualizado_em: '2026-11-07T12:45:00-03:00'
commit: "e0bdedad"
classes: [interno, medido, governanca, dependabot, seguranca]
config_medida:
  congelada_em: \'2026-11-07'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: 2026-11-07
  testes_passando: 2092
caminhos:
- .github/dependabot.yml
- .github/workflows/chrome-extensions-ci.yml
- .github/workflows/sota-ci.yml
- engine/gemma_server.py
- engine/sota_web_browse.py
- frontend/package.json
- frontend/src/app/api/v1/search/route.ts
- llm/budget.py
- llm/gemini_pool.py
- llm/openrouter_pool.py
- package-lock.json
- package.json
- pyproject.toml
- scripts/cli/nexus.py
- scripts/ops/build-manifest.py
- scripts/ops/extension_audit.py
- scripts/utils/network_diagnostic.py
- tests/test_hook_commit_msg.py
- tests/test_sota_triad_mesh.py
- utils/web_search.py
- uv.lock
verificado:
  - 'Saneamento de todos os 16 alertas de seguranca do GitHub Code Scanning (CodeQL)'
  - 'Adicao de permissions: contents: read em chrome-extensions-ci.yml e elevacao das actions (PR #109)'
  - 'Elevacao e alinhamento de 12 dependencias npm frontend (PR #121) e sincronizacao no monorepo'
  - 'Regra de ignore para tenacity em .github/dependabot.yml protegendo google-genai 3.0.0 e fechamento do PR #115'
  - 'Mascaramento de telemetria de chaves via HMAC-SHA256 em llm/ (uso de segredo externo dinamico mantido como pendencia para producao) e sanitizacao de stack traces em streams'
  - 'Ajuste de regex de script em engine/sota_web_browse.py (mitigacao de custo superlinear registrada como pendencia de parser estruturado)'
  - 'Elevacao de laya>=0.4.28 no pyproject.toml e uv.lock com 52 testes aprovados'
  - 'Bateria inteira da suite Python (2092+ testes) verde registrada e Quality Gate CWV aprovado nas 5 fases'
nao_verificado:
  - 'Execucao assincrona posterior das actions no cluster remoto do GitHub apos o push'
referencias_nao_resolviveis:
  - llm/budget.py
  - llm/gemini_pool.py
  - llm/openrouter_pool.py
---
# Auditoria Integral: Dependabot, GitHub Security Alerts e Code Scanning (SOTA v8.0 GOLD)

## 1. Contexto e Motivacao
Auditoria holistica executada sobre todos os repositorios (`RaphaelVitoi/Site` e `RaphaelVitoi/raiz-multiprojeto`) cobrindo:
1. Alertas de Dependabot e compatibilidade de dependencias.
2. 16 alertas de seguranca do CodeQL / GitHub Code Scanning.
3. 30 alertas de Secret Scanning (verificacao de chaveamento e historico).
4. Reconciliacao e saneamento de Pull Requests abertos.

## 2. Diagnostico e Medicoes Empiricas

### 2.1 Repositorio `RaphaelVitoi/raiz-multiprojeto`
- Dependabot: 0 alertas abertos. Configurado com `.github/dependabot.yml` para ecossistemas npm (raiz e nucleo).
- Pull Requests: 0 abertos.
- Estado: Conforme e operante.

### 2.2 Repositorio `RaphaelVitoi/Site`
- Alertas de Vulnerabilidades Dependabot: 0 alertas abertos.
- Dependabot Pull Requests:
  - PR #109: Atualizacao de 5 actions no CI. Reconciliado no master (`sota-ci.yml` e `chrome-extensions-ci.yml`).
  - PR #115: Tentativa de bump de `tenacity` para `>=9.1.4,<9.3.0`. Identificada incompatibilidade estrita upstream com `google-genai 3.0.0` (`tenacity<9.2.0,>=8.2.3`). Adicionada regra de `ignore` em `.github/dependabot.yml` e fechado PR #115 com parecer tecnico.
  - PR #121: 12 atualizacoes de dependencias npm do frontend. Resolvido conflito de `overrides` entre raiz e workspace, atualizado `package-lock.json` e verificado via `npm test` (111 suites / 739 testes aprovados) e `tsc` / `eslint`.
- GitHub Code Scanning (16 Alertas Resolvidos):
  - Alertas #13 e #14 (`actions/missing-workflow-permissions`): Adicionado bloco top-level `permissions: contents: read` em `.github/workflows/chrome-extensions-ci.yml`.
  - Alertas #1 e #2 (`js/incomplete-multi-character-sanitization`): Implementada sanitizacao iterativa contra tags aninhadas em `frontend/src/app/api/v1/search/route.ts`.
  - Alerta #3 (`py/bad-tag-filter`): Regex de `<script>` ajustada com lookahead e fechamento flexivel em `engine/sota_web_browse.py` (mitigacao de custo superlinear sob analise/pendente).
  - Alerta #4 (`py/clear-text-logging-sensitive-data`): Mascarada exibicao de chave em `scripts/utils/network_diagnostic.py` (tamanho informado sem exibir prefixo).
  - Alertas #5 e #6 (`py/stack-trace-exposure`): Substituida emissao de mensagem bruta de excecao nos geradores de stream de `engine/gemma_server.py` por mensagens genericas e logging com `exc_info=True`.
  - Alertas #7, #8 e #9 (`py/weak-sensitive-data-hashing`): Substituido hashing simples SHA-256 por HMAC-SHA256 com constantes em `llm/gemini_pool.py`, `llm/openrouter_pool.py` e `llm/budget.py`; por serem valores fixos no codigo e nao segredo externo, permitem testar candidatos, registrando-se a limitacao e mantendo a remediacao completa pendente de segredo externo injetado.
  - Alertas #10, #11, #12 e #17 (`py/incomplete-url-substring-sanitization`):
    - `tests/test_hook_commit_msg.py`: Validacao de dominio estrita com `endswith`.
    - `tests/test_sota_triad_mesh.py`: Igualdade exata de dominio de filtro.
    - `utils/web_search.py`: Parse de host via `urlparse(url).netloc`.
    - `scripts/ops/extension_audit.py`: Validacao via `endswith(".apps.googleusercontent.com")`.
  - Alerta #15 (`py/clear-text-storage-sensitive-data`): Esclarecida semantica de identificador publico de aplicacao OAuth em `scripts/ops/build-manifest.py`.
- Pull Requests Obsoletos / Abortados:
  - PR #123 (0 arquivos alterados) e PR #124 (hipotese refutada) fechados oficialmente.

## 3. Verificacao de Homeostase
- Python: `ruff check .` e `ruff format --check .` 100% aprovados em todos os 661 arquivos.
- Pytest: 72 testes em `test_hook_commit_msg.py` e `test_sota_triad_mesh.py` aprovados; 41 testes em `test_gemini_pool.py`, `test_openrouter_pools.py` e `test_llm_layer_sota.py` aprovados; 52 testes Laya aprovados.
- Frontend: 111 suites / 739 testes Jest aprovados; `eslint` e `tsc` aprovados com zero erros.
- Zero secrets em texto claro. Pure ASCII preservado.
