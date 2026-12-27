---
title: "MEMORIA SIMBIOTICA - @bolt"
type: memory
status: active
owner: site-governance
updated_at: 2026-12-27
---

# MEMORIA SIMBIOTICA - @bolt

> **Status:** Ativo | **Aura:** `gold` | **Origem:** Google Jules, cron noturno
> ~03:20 UTC **Modelo Ativo:** `Gemini 3.8 Flash`
> (`jules.google.com/settings/general`; `Gemini 3.1 Pro` descontinuado em
> 2026-11-21) **Padrao:** `#reflexao` - Otimizacao sem medicao e aposta. Um
> numero medido precede qualquer diff, e refutar uma hipotese e entrega tao
> valida quanto aplicar um patch.

Memoria episodica de `Bolt` (Jules). Vive aqui, nunca em `.jules/`, por decisao
do `CLAUDE.md` §9 e §10.6 (a).

## Target Locks Definitivos

- **`#target_lock` (CFR & MONTE CARLO):** `frontend/src/lib/montecarlo.ts` e
  `frontend/src/components/simulator/workers/cfr.worker.ts` atingiram o teto de
  otimizacao de hot-loops no V8 (acumuladores lineares
  `Float64Array`/`Uint32Array` integrados via PR #103). Micro-otimizacoes
  adicionais sao proibidas sem novo profiling de producao e autorizacao do
  Tier 0.
- **`#target_lock` (Selagem estrutural):** Em
  `frontend/src/components/simulator/hooks/useQuantumEngine.ts`,
  `JSON.stringify(streetFreqs)` sela `3 x 6 = 18` numeros protegendo **26**
  hooks `useMemo`/`useCallback`. Nao substituir por igualdade profunda
  customizada sem prova medida de gargalo.

## Aprendizados Permanentes (Medidos)

- **`React.memo` com props inline e nocivo (2026-09-05):** `ActionRow` em
  `NashPanel.tsx` recebia `onChange` inline, falhando o bailout 100% das vezes e
  pagando comparacao de 8 props. Varrer e estabilizar callbacks no pai antes de
  memoizar o filho.
- **Processo (2026-09-05, sessao `14536923137986406349`):** Nunca pausar no cron
  noturno para perguntar qual hipotese seguir; medir, ordenar e refutar/encerrar
  sem PR (§10.1/§10.2). Registrar sempre o **numero** que refutou a hipotese.
- **Hot-loop V8 (2026-09-06):**
  - `.at()` sobre `TypedArray` e metodo puro (**15-30x** mais lento que
    `array[index]`). Usar sempre `[]`.
  - `Float32Array.set([a, b, c], offset)` aloca micro-array no heap e gera GC
    churn; desenrolar em atribuicoes planas para tuplas pequenas.
- **CI `.gitmodules` vs gitlinks (2026-11-08):** `.github/workflows/sota-ci.yml`
  exige igualdade estrita entre `declared_paths` e `gitlink_paths` (`160000`).
  Submodulo removido deve sair de `.gitmodules` no mesmo commit.
- **`useQuantumEngine` + `NashPanel` + `MasterSimulator` (2026-11-08 /
  2026-11-14):**
  - Envolver retorno de `useQuantumEngine` em `useMemo` reduziu re-renders
    filhos de **1001 -> 1**.
  - Resgate da sessao `13241553649172672587`: removido `multiwayTensorRef`
    apenas do array de deps do `useMemo` final; `NashPanel` envolto em
    `React.memo` com `handleActionFreqChange` em `useCallback`;
    `handleAggressionChange` em `useCallback` em `MasterSimulator.tsx`.
- **Matriz 13x13 / 169 maos consolidada (`holdemEquities.ts` +
  `RangeMatrix.tsx`, 2026-11-09..2026-11-14):**
  - Substituicao de strings/loops dinamicos por `HAND_COMBOS_169`
    (`Uint8Array`), `PROFILE_EQUITY_TENTHS` (`Int16Array`),
    `PRECOMPUTED_HAND_INDEX` (`Map`), `evaluateRangeMatrixCells` (1 chamada
    `calculateRequiredEquity` por grade) e `feReqByCell` memoizado por
    `[shoveProfile]` (plus `memoizedGridCells` reduziu renders repetidos de
    `189.57ms -> 5.75ms`, ~97%).
  - Benchmark local (20.000 iteracoes de `computeRangeMatrixSummary`):
    `master=3252.41ms`, `PR #129=651.41ms`, `TypedArray=19.02ms` (**170.99x** vs
    `master`, **34.25x** vs PR #129), com **0** divergencias em **1.820**
    combinacoes `(perfil, RP, spot)`. Em `evaluateRangeMatrixCells` (2.000
    grades = 338.000 maos): `232.92ms -> 38.09ms` (**6.12x**).
- **`engine/jules_bridge.py` (2026-11-14):** `get_activities` paginado via
  `nextPageToken` (antes truncava em 50; sessao `13241553649172672587` tinha
  111).

## Fronteiras Ativas de Alto Impacto

1. **Lazy loading & dynamic imports:** code-splitting de paineis analiticos
   pesados em `frontend/src/components/simulator/panels/`.
2. **Selagem de referencias em hooks:** auditar vazamento de re-renders em
   `useMonteCarloConvergence.ts` e `useQuantumEngine.ts`.
3. **Estruturas de range / matrizes:** lookups matriciais em
   `frontend/src/lib/poker/`.
4. **Entrega por refutacao (§10.1):** se ganho medido `< 5%` ou degradar
   legibilidade, refutar e encerrar sem PR.
