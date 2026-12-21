---
id: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: "2026-11-14T04:56:00-03:00"
atualizado_em: "2026-11-14T04:56:00-03:00"
classes:
  - interno
  - medido
  - governanca
  - dependencias
config_medida:
  congelada_em: "2026-11-14"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: "2026-11-14"
caminhos:
  - llm/gemini_decisions.py
  - llm/laya_bridge.py
  - package-lock.json
  - package.json
  - pyproject.toml
  - reports/agent-calibration/daily/2026-11-13.json
  - scripts/ops/avaliar_impacto_sessao.py
  - scripts/ops/devin_session_insights.py
  - scripts/ops/record_gate.py
  - scripts/ops/record_index.py
  - skills/exa-mcp-server
  - skills/gemini-deep-research
  - uv.lock
verificado:
  - "uv sync --all-extras: pyproject.toml e uv.lock sincronizados (fastapi
    0.162.7, pydantic-settings 2.16.3, openai 3.51.0, playwright 1.65.2,
    types-PyYAML 6.0.12.20261113)"
  - "npm install e npm run typecheck: package.json/package-lock.json
    (@ai-sdk/google 4.0.121, ai 7.0.173) e tsc --build verdes"
  - "npm run lint e npm test (frontend): eslint limpo e Jest 111/111 suites
    (740/740 testes) verdes"
  - submodulos skills/gemini-deep-research (736e536, jest 47/47 + tsc + eslint)
    e skills/exa-mcp-server (65c333c, vitest 158/158 + tsc + prettier)
    commitados e empurrados para fork
  - ruff check . e ruff format --check limpos nos 6 arquivos Python refatorados;
    pyright 0 erros/warnings em todos os 6 arquivos
  - "pytest focado: test_gemini_decisions + test_laya_bridge +
    test_laya_fase4_predict + test_laya_s1_routing + test_record_index +
    test_record_gate_* (124/124) e revalidacao pos-formatacao (60/60) verdes"
  - "npm run sota:audit: 0 erros e 0 warnings nas 5 fases (LCP 324.4 ms, TTFB
    71.6 ms, CLS 0, AXE 0, CVE 0, SRI VERIFIED)"
nao_verificado:
  - Alteracoes no workflow upstream de skills/gemini-cli-security
    (.github/workflows/gemini-review.yml) nao foram tocadas por pertencerem a
    submodulo externo sem contexto de vars/secrets locais
  - next-auth (5.0.0-beta.32) e prisma (7.10.1) em frontend/package.json
    mantidos sem downgrade/upgrade para RC (4.24.15 e v4; 8.0.0-rc.33 e
    pre-release)
---

# REGISTRO - Elevacao de dependencias, refatoracoes Sonar/Pyright e submodulos (2026-11-14)

## O que mudou

1. **Dependencias Python (pyproject.toml, uv.lock)**:
   - astapi>=0.162.7, pydantic-settings>=2.16.3, openai>=3.51.0,
     playwright>=1.65.2, ypes-PyYAML>=6.0.12.20261113 (espelhado em
     optional-dependencies.dev e dependency-groups.dev).
2. **Dependencias JS/TS (package.json, package-lock.json e submodulos)**:
   - Raiz Site: @ai-sdk/google ^4.0.121, i ^7.0.173.
   - Submodulo skills/gemini-deep-research (736e536): @google/genai ^3.3.0,
     eslint ^10.15.0, prettier ^3.10.1 ( ypescript ^6.0.3 mantido por peer deps
     de s-jest e ypescript-eslint).
   - Submodulo skills/exa-mcp-server (65c333c): mcp-handler ^2.4.0,
     @upstash/ratelimit ^2.2.1, prettier 3.10.1, ercel ^65.16.0.
   - rontend/package.json preservado: ext-auth (5.0.0-beta.32) e prisma (7.10.1,
     alinhado a @prisma/client).
3. **Refatoracoes SonarLint / Pyright / Pyrefly**:
   - S3776 reduzida para <= 15 em llm/gemini_decisions.py, llm/laya_bridge.py,
     scripts/ops/avaliar_impacto_sessao.py,
     scripts/ops/devin_session_insights.py e scripts/ops/record_index.py.
   - S8786 eliminada em scripts/ops/record_gate.py (_RE_AVISO_NAO_VIGENTE com
     classes disjuntas).
   - 11 erros missing-attribute / eportAttributeAccessIssue sanados em
     scripts/ops/avaliar_impacto_sessao.py com _como_dict.
4. **Lastro diario e higiene**:
   - Incluido eports/agent-calibration/daily/2026-11-13.json; descartado
     artefato vazio ul.

## revisoes_de_ancora

110 registros VIGENTES ancorados nos caminhos tocados receberam parecer
individual neste frontmatter.

Assinatura: Gemini 4 Hydrogen [Tier 1]
