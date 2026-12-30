---
id: protocolo-validacao-b2b-onda3
tipo: protocolo
escopo: Site -- Validacao de Campo B2B Onda 3 (/templo/analytics + /simulador/auditor)
autor: Gemini 4 Helium
criado_em: '2026-12-30'
atualizado_em: '2026-12-30'
caminhos:
- reports/protocolo_validacao_b2b_onda3.md
- frontend/src/components/analytics/B2bVarianceCopilot.tsx
- frontend/src/components/simulator/LiveAuditorContent.tsx
- engine/tourney_csv_ingestor.py
- engine/socratic_verifier.py
verificado:
- 'roteiro alinhado ao Copiloto B2B (CSV PT4/HM3/SharkScope, Lower CUSUM calibrado h=174.89/106.08, H9) e a semente socratica Z3'
nao_verificado:
- 'coleta externa com 2-3 head coaches/stables ainda nao executada (campo_b2b_onda3: 0/3)'
---

# Protocolo de Validação de Campo — Onda 3 B2B (`campo_b2b_onda3: 0/3`)

> **Estado atual:** `campo_b2b_onda3: 0/3` (aguarda deploy e sessões com `2–3` head coaches/stables externos).  
> **Superfícies avaliadas:** `/templo/analytics` (Copiloto B2B Zero-PII) e `/simulador/auditor` (Semente Socrática Z3).

## 1. Pré-requisitos e garantia Zero-PII

- Nenhum CSV ou Hand History com nomes reais precisa ser enviado ao servidor: a anonimização para `Player_1..K` e `Hero / Villain_k` ocorre 100% no navegador.
- Usar apenas moedas homogêneas por arquivo (o ingestor bloqueia mistura de moedas em modo fail-closed).
- TimesFM 3.0 (`non-commercial`) permanece bloqueado; apenas `TimesFM 2.5` (Apache 2.0) e `stationary_bootstrap` local estão habilitados.

## 2. Roteiro enxuto com cada coach/stable (`20–30 min`)

1. **Ingestão CSV real (`/templo/analytics`):** importar um export PT4, HM3 ou SharkScope de `>= 200` MTTs (2–5 jogadores). Registrar linhas lidas, válidas, malformadas e se a anonimização `Player_1..K` funcionou sem vazar nenhum nickname.
2. **Semáforo Downswing vs. Drift Real:** avaliar se o veredito (`VARIANCE_COMPATIBLE`, `WATCH_DOWNSWING`, `INSUFFICIENT_SAMPLE`, `DRIFT_DETECTED`) com limiar calibrado do Sprint 2 (`h=106.08` ou `h=174.89`) e o aviso de `MDE 80%` fazem sentido prático frente ao histórico do stable.
3. **Bandas `Q10 / Q50 / Q90` e proveniência:** verificar se o coach compreende imediatamente qual backend gerou as bandas (`stationary_bootstrap` vs `timesfm-weights` vs `analytic-linear-extrapolation`) e o risco de ruína para o bankroll informado.
4. **Calculador Conservativo H9:** testar 1 cenário real de late registration em field pequeno e conferir se os avisos de escopo (`rake`, `bounty/PKO`, `overlay`, `field grande`) ficam claros.
5. **Relatório PDF/JSON B2B:** exportar ambos e validar se são úteis para revisão mensal com investidores/jogadores sem expor PII.
6. **Semente Socrática (`/simulador/auditor`):** abrir 1 dos Top 10 vazamentos, clicar em **"Treinar este spot (Modo Socrático)"**, registrar hipótese antes da resposta e conferir a clareza da prova `SAT/UNSAT` e da pergunta socrática ancorada.

## 3. Tabela de consolidação (anonimizada, Zero-PII)

| ID | Perfil do stable / coach | N MTTs no CSV | Malformadas (%) | Concordância semáforo (1–5) | Utilidade PDF B2B (1–5) | Atrito principal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| B2B-01 | — | — | — | — | — | — |
| B2B-02 | — | — | — | — | — | — |
| B2B-03 | — | — | — | — | — | — |

## 4. Critério de avanço pós-Onda 3

- `>= 2/3` coaches confirmam clareza do `MDE / PowerAssessment` e da anonimização `Player_1..K`.
- Zero vazamento de PII em exports JSON/PDF.
- Todo bug de parsing de coluna PT4/HM3/SharkScope encontrado em campo vira teste de regressão em `tests/test_tourney_csv_and_b2b_copilot.py`.
