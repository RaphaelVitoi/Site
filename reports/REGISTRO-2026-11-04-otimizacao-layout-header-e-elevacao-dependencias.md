---
id: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
tipo: registro
escopo: Site -- Otimizacao de CLS/performance no Header e elevacao de openai e python-dateutil
ecossistema: nexus-sota
autor: Gemini 3.8 Flash <noreply@google.com>
criado_em: '2026-11-04T00:25:00-03:00'
atualizado_em: '2026-11-04T00:25:00-03:00'
commit: HEAD
classes:
- interno
- medido
- governanca
- registro
- frontend
- backend
- sota
caminhos:
- frontend/src/components/ui/layout/Header.tsx
- pyproject.toml
- reports/REGISTRO-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias.md
- uv.lock
config_medida:
  congelada_em: '2026-11-04'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.7
  so: Windows
  condutor: Gemini 3.8 Flash <noreply@google.com>
  modelo: gemini-3.8-flash
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-11-04
verificado:
  - Otimizacao no Header.tsx substituindo motion.header por header nativo com transicoes CSS puras eliminando CLS no first paint
  - Elevacao no pyproject.toml para openai>=3.45.0 e python-dateutil>=3.0.0,<5.0.0
  - Sincronizacao de openai 3.45.0 e python-dateutil 4.0.0 no uv.lock e .venv via uv lock e uv sync
  - Preservacao da trava de seguranca upstream do google-genai para tenacity<9.2.0,>=8.2.3
  - Pre-flight do portao de registro record_gate.py com reconciliacao formal de ancoras
nao_verificado:
  - Testes e2e de navegacao com Playwright em ambiente CI headless
---

# Registro: Otimizacao de Layout no Header e Elevacao de Dependencias

## 1. Contexto e Alteracoes

1. **Frontend (`frontend/src/components/ui/layout/Header.tsx`):**
   - Substituicao de `<motion.header>` com animacao de entrada (`initial={{ y: -100 }}`) por `<header>` semantico nativo com transicoes utilitarias Tailwind.
   - Beneficio SOTA: eliminacao de shift de layout (CLS) durante a hidratacao e first paint do cliente, preservando responsividade e drawer mobile.

2. **Backend e Dependencias (`pyproject.toml`, `uv.lock`):**
   - Atualizacao do SDK oficial OpenAI para `"openai>=3.45.0"` (instalado `3.45.0`).
   - Ampliacao da especificacao de `python-dateutil` para `>=3.0.0,<5.0.0` com upgrade sincronizado para `4.0.0` no `.venv`.
   - Preservacao estrita do teto `<9.2.0` para `tenacity`, assegurando compatibilidade com `google-genai==2.34.0`.
