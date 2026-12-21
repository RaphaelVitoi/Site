---
id: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: "Antigravity SOTA v8.0 Gold -- sessao 605d3774-d2f3-4277-8f43-f686af721631"
criado_em: 2026-09-12T16:15:00-03:00
atualizado_em: 2026-09-12T16:15:00-03:00
commit: "1b0ee598"
classes: [interno, medido, teoria-dos-jogos, chen-ankenman, janda, cfr, a-star]
caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  - core/canonical_theory_schemas.py
  - engine/canonical_poker_theory.py
  - engine/timesfm_engine.py
  - engine/__init__.py
  - frontend/next.config.js
  - frontend/package.json
  - frontend/src/components/simulator/panels/CfrRegretPanel.tsx
  - frontend/src/lib/canonicalTheoryEngine.ts
  - frontend/src/lib/timesfm-client.ts
  - frontend/src/tests/content/editorial-registry.test.ts
  - frontend/src/tests/simulator/canonicalTheoryEngine.test.ts
  - frontend/src/tests/simulator/timesfmConvergence.test.ts
  - tests/test_api_game_theory_handlers.py
  - tests/test_canonical_poker_theory.py
  - tests/test_timesfm_engine.py
supersede: null
config_medida:
  congelada_em: '2026-09-12'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python: '3.14.6'
  pwsh: '7.6.6'
verificado:
  - >-
    INTEGRACAO ANALITICA DE CHEN & ANKENMAN (2006) E MATTHEW JANDA (2013):
    Implementados em engine/canonical_poker_theory.py os solucionadores analiticos fechados:
    Clairvoyance Game [0, 1] e Jogo AKQ (Chen & Ankenman Caps. 11, 13, 15) com equacoes exatas
    de alpha, s* e valor do jogo; MDF, Dimensionamento Geometrico Multi-Rua e Razoes de Blefe
    por rua (Janda Partes 1, 3, 5, 12, 14) com validacao estrita Pydantic v2 (Zero-Any).
  - >-
    EXPOSICAO REST V1 ASSINCRONA:
    Rotas sob /api/v1/canonical/* registradas em api/v1/server.py e handlers em api/v1/handlers.py
    com validacao estrita e resposta JSON documentada.
  - >-
    MOTOR CLIENT-SIDE E COUPLING NO HUD DO SIMULADOR:
    canonicalTheoryEngine.ts implementa calculos em TypeScript com latencia zero.
    CfrRegretPanel.tsx exibe o Dimensionamento Geometrico Canonico de Janda e a taxa
    constante de pote (% Pot / Street) ao lado do pathfinding A*, alem de badge com MDF e Alpha.
  - >-
    SUITE DE TESTES E HOMEOSTASE TOTAL APROVADA:
    Backend: 27/27 testes aprovados (test_canonical_poker_theory.py, test_game_theory_solvers.py,
    test_api_game_theory_handlers.py) em 2.71s, ruff check limpo e pyright com 0 erros e 0 warnings.
    Frontend: 50/50 suites e 398/398 testes aprovados em 5.78s, tsc e eslint limpos.
nao_verificado:
  - nenhuma verificacao omitida no escopo deste registro.
---

# Integracao da Teoria Canonica de Poker: Chen & Ankenman (2006) e Matthew Janda (2013)

## 1. Contexto e Motivacao
Apos a ativacao dos solucionadores computacionais modernos (Pluribus, Libratus, DeepStack, ReBeL),
identificou-se a necessidade de integrar as solucoes analiticas em forma fechada das duas principais
obras da literatura de poker racional:
- *The Mathematics of Poker* (Bill Chen & Jerrod Ankenman, 2006, 367 p.)
- *Applications of No-Limit Hold'em* (Matthew Janda, 2013, 508 p.)

## 2. Implementacoes Realizadas

### 2.1 Backend (Python 3.14 & Pydantic v2)
1. **Solucionadores Analiticos (`engine/canonical_poker_theory.py`):**
   - `ChenClairvoyanceSolver`: Solucao analitica do jogo continuo [0, 1] de meia-rua (Cap. 11).
   - `ChenAKQGameSolver`: Solucao fechada do jogo discreto AKQ (Caps. 13 e 15).
   - `ChenIndifferenceCalculator`: Verificador formal de indiferenca para blefe e call.
   - `JandaMDFCalculator`: Minimum Defense Frequency e responsabilidade defensiva multiway (Partes 1 e 12).
   - `JandaGeometricBetSizing`: Dimensionamento geometrico multi-rua para all-in no river (Partes 3 e 14).
   - `JandaStreetBluffValueRatio`: Razoes balanceadas de blefe/valor por rua (Parte 5).
2. **Esquemas Estritos (`core/canonical_theory_schemas.py`):**
   - Modelos com `allow_inf_nan=False`, tipagem estrita PEP 585/604 e Zero-Any.
3. **Handlers e Rotas REST (`api/v1/handlers.py`, `api/v1/server.py`):**
   - Registrados 5 novos endpoints em `/api/v1/canonical/*`.

### 2.2 Frontend (Next.js & React 19)
1. **Motor Client-Side (`frontend/src/lib/canonicalTheoryEngine.ts`):**
   - Implementacao TypeScript para execucao instantanea no browser.
2. **Coupling no HUD (`frontend/src/components/simulator/panels/CfrRegretPanel.tsx`):**
   - Exibicao da taxa geometrica de Janda (% Pot / Street) ao lado do pathfinding A*, alem de indicadores de MDF e Alpha.
3. **Suites de Testes (`frontend/src/tests/simulator/canonicalTheoryEngine.test.ts`):**
   - Cobertura completa de testes para os calculos analiticos client-side.

## 3. Evidencias de Medicao e Homeostase
- **Pytest:** 27/27 testes aprovados em 2.71s (0 erros, 0 warnings).
- **Python Quality:** `ruff check` limpo, `pyright` com 0 erros e 0 warnings.
- **Frontend Jest:** 50/50 suites e 398/398 testes aprovados em 5.78s.
- **Frontend Typecheck & Lint:** `tsc --noEmit` e `eslint` 100% limpos.
