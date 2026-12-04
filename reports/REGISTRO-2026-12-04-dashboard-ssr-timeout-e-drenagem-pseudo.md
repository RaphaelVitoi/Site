---
id: registro-2026-12-04-dashboard-ssr-timeout-e-drenagem-pseudo
tipo: registro
escopo:
  Site -- timeout SSR do dashboard elevado de 2500ms para 6000ms (cobre o
  busy_timeout=5000 do SQLite em db-summary e predictive-profile) e drenagem dos
  .pending.jsonl de pseudo-labels (+179 linhas - control-plane 96, poker 53,
  support 30) ate a cota atual do pool Gemini
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-12-04T04:10:00-03:00"
atualizado_em: "2026-12-04T04:10:00-03:00"
commit: HEAD
classes:
  - interno
  - registro
  - frontend
  - vegaml
caminhos:
  - frontend/src/app/(user)/dashboard/page.tsx
  - data/vegaml_pseudo_control-plane.jsonl
  - data/vegaml_pseudo_control-plane.pending.jsonl
  - data/vegaml_pseudo_poker.jsonl
  - data/vegaml_pseudo_poker.pending.jsonl
  - data/vegaml_pseudo_support.jsonl
  - data/vegaml_pseudo_support.pending.jsonl
  - reports/REGISTRO-2026-12-04-dashboard-ssr-timeout-e-drenagem-pseudo.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: "2026-12-04"
verificado:
  - "Causa raiz do TimeoutErrorServer diagnosticada em sessao anterior:
    AbortSignal.timeout(2500) dos fetches SSR expirava antes do
    busy_timeout=5000 do SQLite (queue_manager/predictive_forest) sob contencao
    de lock; fallback graceful por design, nao crash."
  - "Ambos os fetches SSR em dashboard/page.tsx ajustados para
    AbortSignal.timeout(6_000); tsc --noEmit -p frontend/tsconfig.json limpo
    apos a edicao."
  - "Drenagem de pendentes: vegaml_pseudolabel.py --pack {control-plane, poker,
    support} --n 500 --concurrency 6; +179 linhas rotuladas, ~1200 states seguem
    em .pending por cooldown 429 do pool Gemini (rerun retoma sem custo de
    geracao)."
nao_verificado:
  - "Episodio real de timeout em producao nao reproduzido; o ajuste e
    preventivo/corretivo por medicao (busy_timeout 5s > timeout 2.5s)."
  - "Gold labels reais seguem dependentes de aprovacao humana na bancada
    /templo/s1-cascade; data/vegaml_gold_*.jsonl ainda nao existe."
pendencias_resolvidas: []
revisoes_de_ancora:
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos:
      - frontend/src/app/(user)/dashboard/page.tsx
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): dashboard/page.tsx teve
      apenas o AbortSignal.timeout dos dois fetches SSR elevado de 2500ms para
      6000ms, alinhando ao busy_timeout=5000 do SQLite (causa do
      TimeoutErrorServer espurio no console). Contrato de fallback, headers e
      shape de retorno inalterados; tsc --noEmit limpo. Ancora e invariantes
      preservados."
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
      - frontend/src/app/(user)/dashboard/page.tsx
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): dashboard/page.tsx teve
      apenas o AbortSignal.timeout dos dois fetches SSR elevado de 2500ms para
      6000ms, alinhando ao busy_timeout=5000 do SQLite (causa do
      TimeoutErrorServer espurio no console). Contrato de fallback, headers e
      shape de retorno inalterados; tsc --noEmit limpo. Ancora e invariantes
      preservados."
  - registro: handoff-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
      - frontend/src/app/(user)/dashboard/page.tsx
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): dashboard/page.tsx teve
      apenas o AbortSignal.timeout dos dois fetches SSR elevado de 2500ms para
      6000ms, alinhando ao busy_timeout=5000 do SQLite (causa do
      TimeoutErrorServer espurio no console). Contrato de fallback, headers e
      shape de retorno inalterados; tsc --noEmit limpo. Ancora e invariantes
      preservados."
  - registro: handoff-2026-10-18-harmonizacao-malha-agentica-e-painel-nexus
    caminhos:
      - frontend/src/app/(user)/dashboard/page.tsx
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): dashboard/page.tsx teve
      apenas o AbortSignal.timeout dos dois fetches SSR elevado de 2500ms para
      6000ms, alinhando ao busy_timeout=5000 do SQLite (causa do
      TimeoutErrorServer espurio no console). Contrato de fallback, headers e
      shape de retorno inalterados; tsc --noEmit limpo. Ancora e invariantes
      preservados."
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos:
      - frontend/src/app/(user)/dashboard/page.tsx
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): dashboard/page.tsx teve
      apenas o AbortSignal.timeout dos dois fetches SSR elevado de 2500ms para
      6000ms, alinhando ao busy_timeout=5000 do SQLite (causa do
      TimeoutErrorServer espurio no console). Contrato de fallback, headers e
      shape de retorno inalterados; tsc --noEmit limpo. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
      - frontend/src/app/(user)/dashboard/page.tsx
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): dashboard/page.tsx teve
      apenas o AbortSignal.timeout dos dois fetches SSR elevado de 2500ms para
      6000ms, alinhando ao busy_timeout=5000 do SQLite (causa do
      TimeoutErrorServer espurio no console). Contrato de fallback, headers e
      shape de retorno inalterados; tsc --noEmit limpo. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
      - frontend/src/app/(user)/dashboard/page.tsx
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): dashboard/page.tsx teve
      apenas o AbortSignal.timeout dos dois fetches SSR elevado de 2500ms para
      6000ms, alinhando ao busy_timeout=5000 do SQLite (causa do
      TimeoutErrorServer espurio no console). Contrato de fallback, headers e
      shape de retorno inalterados; tsc --noEmit limpo. Ancora e invariantes
      preservados."
  - registro: registro-2026-10-18-painel-nexus-warmup-e-mesh-orchestrator
    caminhos:
      - frontend/src/app/(user)/dashboard/page.tsx
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): dashboard/page.tsx teve
      apenas o AbortSignal.timeout dos dois fetches SSR elevado de 2500ms para
      6000ms, alinhando ao busy_timeout=5000 do SQLite (causa do
      TimeoutErrorServer espurio no console). Contrato de fallback, headers e
      shape de retorno inalterados; tsc --noEmit limpo. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - frontend/src/app/(user)/dashboard/page.tsx
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): dashboard/page.tsx teve
      apenas o AbortSignal.timeout dos dois fetches SSR elevado de 2500ms para
      6000ms, alinhando ao busy_timeout=5000 do SQLite (causa do
      TimeoutErrorServer espurio no console). Contrato de fallback, headers e
      shape de retorno inalterados; tsc --noEmit limpo. Ancora e invariantes
      preservados."
---

# Registro — Dashboard SSR timeout + drenagem pseudo-labels

## Contexto

Fechamento dos itens abertos apos o commit b68948a6 (S1 Cascade 4 pilares).

## Mudancas

- `frontend/src/app/(user)/dashboard/page.tsx`: timeout dos fetches SSR
  `/db-summary` e `/predictive-profile` de 2.5s para 6.0s, alinhando ao
  `busy_timeout=5000` do SQLite. Elimina o TimeoutErrorServer espurio observado
  no console do browser sem alterar o contrato de fallback.
- `data/vegaml_pseudo_{control-plane,poker,support}.jsonl` + `.pending`: +179
  linhas rotuladas pelo pool Gemini nesta janela de cota.

## Verificacao

`tsc --noEmit` limpo; dataset pseudo-labels total ~1.055 exemplos. Portoes
pre-commit/pre-push executados pelo hook neste commit.
