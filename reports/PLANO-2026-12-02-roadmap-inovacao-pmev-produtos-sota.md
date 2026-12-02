---
id: plano-2026-12-02-roadmap-inovacao-pmev-produtos-sota
tipo: plano
escopo: "Site -- plano prioritario de inovacao e empacotamento de produtos SOTA (Paper Vivo PMev, PMev Live Auditor, Copiloto TimesFM, Tutor Socratico Verificado e Nexus Control Plane)"
ecossistema: nexus-sota
autor: "Gemini 4 Hydrogen <noreply@google.com>"
criado_em: "2026-12-02T04:03:00-03:00"
atualizado_em: "2026-12-02T04:03:00-03:00"
commit: HEAD
classes:
  - interno
  - plano
  - estrategia
  - produto
  - pmev
  - arquitetura
caminhos:
  - reports/PLANO-2026-12-02-roadmap-inovacao-pmev-produtos-sota.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: "3.14.9"
  so: Windows
  condutor: "Gemini 4 Hydrogen (orquestrado por Gemini 4 Neon)"
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: "2026-12-02"
verificado:
  - "Inventario real dos motores em engine/, core/, llm/, control_plane/, wasm-equity/ e rotas frontend/src/app/ conferido em 2026-12-02."
  - "Ativos verificados em disco: engine/vitoi_perspective_engine.py, engine/pmev_benchmark_publico.py, engine/pmev_hypotheses.py, engine/pmev_falsification.py, engine/pmev_postflop_matrix.py, engine/pmev_late_registration.py, engine/timesfm_engine.py, engine/r_statistical_bridge.py, control_plane/z3_gate.py, control_plane/crc.py, control_plane/cascade.py, core/decision_roi_engine.py, llm/laya_bridge.py, llm/translategemma.py, scripts/ops/record_gate.py e scripts/ops/suite_verde.py."
nao_verificado:
  - "Metricas comerciais externas (conversao, LTV, CAC) ainda nao medidas em producao aberta."
---

# Plano Prioritario de Inovacao & Empacotamento de Produtos — Ecossistema Poker Racional / PMev (30 Dias)

**Autoridade & Soberania:** Raphael Vitoi (Tier 0)  
**Orquestracao:** `Gemini 4 Neon` + `Gemini 4 Hydrogen` (`antigravity`)  
**Status:** Plano Prioritario Oficial para as proximas semanas e sessoes.

---

## 1. Diagnostico Executivo (Fossos Reais vs. Custo de Oportunidade)

A arquitetura atual combina quatro ativos rarissimos em conjunto no mercado:

1. **Teoria propria falsificavel com execucao em borda (WASM):** nucleo PMev em Python + Rust/WASM (`wasm-equity`, `engine/vitoi_perspective_engine.py`, `engine/pmev_postflop_matrix.py`, `engine/math_rio.py`, `engine/pmev_late_registration.py`) executando no browser com custo marginal de servidor proximo de zero.
2. **Plano de Controle Hibrido Verificavel:** System-1 local (`llm/laya_bridge.py`) + controle conformal de risco (`control_plane/crc.py`) + solver formal SMT (`control_plane/z3_gate.py`) + cascata zero-output (`gemini-decision-1`).
3. **Motor de Series Temporais Zero-Shot:** `engine/timesfm_engine.py` e `engine/dream_timesfm_forecaster.py` com bandas probabilisticas (Q10/Q50/Q90).
4. **Engenharia de Evidencia & Governanca Auditavel:** ledger SHA-256, hipoteses falsificaveis (`engine/pmev_hypotheses.py`, `engine/pmev_falsification.py`), ponte estatistica R (`engine/r_statistical_bridge.py`) e benchmark HRC (`engine/pmev_hh_benchmark.py`).

**Principal custo de oportunidade:** excesso de energia investida em manutencao interna de malha frente ao empacotamento desses quatro motores em fluxos fechados para usuarios externos.

---

## 2. Portfolio Priorizado de 5 Produtos / Inovacoees

### 1o — Paper Vivo & Benchmark Publico Falsificavel de PMev (PT/EN)
- **Proposta de valor:** artigo cientifico executavel bilingue (`llm/translategemma.py`) onde cada hipotese do PMev tem widget WASM ao vivo, dataset reproduzivel de spots HRC e simulacao interativa para tentar falsificar divergencias entre ChipEV, ICM linear e PMev.
- **Ativos existentes (~80%):** `engine/pmev_hypotheses.py`, `engine/pmev_falsification.py`, `engine/pmev_benchmark_publico.py`, `engine/pmev_aula12_evidence.py`, `engine/pmev_controlled_experiments.py` e `frontend/src/app/(public)/biblioteca/page.tsx`.
- **Delta para entrega:** consolidar a rota publica `benchmark-pmev` (PT/EN), exportacao JSON/CSV reproduzivel e publicacao externa (preprint/DOI) como topo de funil organico com CAC proximo de zero.

### 2o — PMev Live Auditor (Raio-X de Hand Histories & HRC no Browser)
- **Proposta de valor:** upload de export de Hand History (GGPoker/PokerStars/HRC) retornando em segundos uma auditoria causal de distorcao ICM/PMev (erros de Risk Advantage, RIO exponencial multiway, Bounty Offset PKO e Colapso de Edge), ranqueada em EV perdido com execucao WASM no browser e triagem barata via `Laya S1 -> gemini-decision-1`.
- **Ativos existentes (~70%):** `wasm-equity`, `engine/pmev_hh_canon.py`, `engine/pmev_hh_benchmark.py`, `engine/pmev_postflop_matrix.py`, `engine/icm_matrix.py`, `frontend/src/app/(lab)/simulador/page.tsx` e `frontend/src/app/(lab)/simulador/distorcoes/page.tsx`.
- **Delta para MVP vendavel:** parser unificado de upload de HH + tela de "Top 10 vazamentos de PMev da sessao" exportavel e gating por plano SaaS.

### 3o — Copiloto de Variancia, Bankroll & Late-Reg para MTTs e Times/Stables
- **Proposta de valor:** ingestao de historico de torneios (CSV/trackers) gerando projecao probabilistica de ROI/bankroll (Q10/Q50/Q90 via TimesFM), separacao entre downswing normal e downward drift tecnico real, e otimizador de grade e janela de late registration considerando bounties e risco de ruina.
- **Ativos existentes (~60%):** `engine/timesfm_engine.py`, `engine/dream_timesfm_forecaster.py`, `engine/pmev_late_registration.py`, `engine/pmev_h8_drift.py`, `engine/r_statistical_bridge.py` e `frontend/src/app/(lab)/templo/analytics/page.tsx`.
- **Delta para MVP vendavel:** ingestor padronizado de CSV de resultados + painel de "Risco de Ruina & Drift" por jogador/grade + relatorio mensal para head coaches (B2B).

### 4o — Tutor Socratico Matematicamente Verificado (*Zero-Hallucination Decision Coach*)
- **Proposta de valor:** treinamento adaptativo de spots (texto + voz via `engine/sota_voice_client.py`) onde o LLM e proibido de inventar matematica: WASM/Python calcula o equilibrio, `control_plane/z3_gate.py` valida invariantes, `control_plane/crc.py` + `Laya S1` aplicam controle conformal de confianca/abstencao e o LLM gera apenas mediacao socratica ancorada nos numeros provados.
- **Ativos existentes (~65%):** `control_plane/service.py`, `llm/laya_solver_adapter.py`, `engine/canonical_poker_theory.py` e `frontend/src/app/(lab)/quiz/page.tsx`.
- **Delta para MVP:** fechar o loop `spot -> resposta -> solver WASM/Python -> gate conformal -> feedback socratico + mapa de leaks`.

### 5o — Spin-off B2B / Open-Core: *Nexus Decision Control Plane*
- **Proposta de valor:** empacotar fora do poker a cascata System-1 + Conformal Risk Control (`control_plane/cascade.py`, `control_plane/crc.py`, `core/decision_roi_engine.py`), portoes de verdade de repositorio (`scripts/ops/record_gate.py`, `scripts/ops/suite_verde.py`) e calibracao auditavel de agentes para times multi-agente corporativos.
- **Condicao de gatilho:** executar **somente apos** tracao/validacao externa de pelo menos um produto flagship de Poker/PMev (itens 1–3), evitando dispersao de foco e distribuicao.

---

## 3. Matriz de Priorizacao `+ROI`

| Ordem | Iniciativa | Reuso do `Site` | Prazo p/ MVP | Potencial / Moat | Risco Principal |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **1o** | **Paper Vivo & Benchmark Publico PMev (PT/EN)** | ~80% | 1–2 semanas | Autoridade global + aquisicao organica | Clareza editorial para publico internacional |
| **2o** | **PMev Live Auditor (HH/HRC + WASM + S1)** | ~70% | 2–4 semanas | SaaS recorrente B2C/Pro (margem > 95%) | Cobertura de formatos de Hand History |
| **3o** | **Copiloto Variancia/Bankroll/Late-Reg (TimesFM)** | ~60% | 3–5 semanas | Ticket alto B2B para stables/times | Comunicacao rigorosa das bandas sem promessa de retorno |
| **4o** | **Tutor Socratico Verificado (WASM + Z3 + Voz)** | ~65% | 4–6 semanas | Retencao alta (LTV) | Latencia em voz + curadoria de cenarios |
| **5o** | **Spin-off *Nexus Control Plane* (B2B IA)** | ~75% | 6–8 semanas | TAM amplo de infraestrutura IA | Dispersao prematura de ICP/canal |

---

## 4. Disciplina de Custo de Oportunidade (O que NAO fazer nos proximos 30 dias)

1. **Nao adicionar nova infraestrutura de agentes/MCP/skills** salvo bloqueio critico real.
2. **Nao criar novas paginas estaticas isoladas** sem fluxo de entrada real do usuario (upload HH/CSV -> diagnostico verificavel -> valor em menos de 60 segundos).
3. **Nao abrir o spin-off B2B de IA antes de publicar e validar o motor PMev** no mercado de torneios.

---

## 5. Roteiro Executivo de 30 Dias (Marcos Verificaveis)

- **Semana 1 — Marco 1 (Autoridade & Topo de Funil):** publicar a experiencia unificada do Paper Vivo & Benchmark PMev (PT/EN) conectando `engine/pmev_benchmark_publico.py`, `engine/pmev_hypotheses.py` e o simulador WASM, validando com 5–10 jogadores/coaches reais.
- **Semanas 2–3 — Marco 2 (Produto Core / Receita):** lancar o **PMev Live Auditor** (upload de HH/HRC -> Top 10 vazamentos de Risk Advantage / RIO / PKO via WASM + S1 -> relatorio compartilhavel).
- **Semana 4 — Marco 3 (Expansao B2B / Stables):** acoplar o modulo **Variancia, Drift & Late-Reg (TimesFM)** para importacao de CSV de resultados de torneios com bandas Q10/Q50/Q90 e diagnostico de grade.
