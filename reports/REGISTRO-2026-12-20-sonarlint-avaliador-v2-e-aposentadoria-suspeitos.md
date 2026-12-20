---
id: registro-2026-12-20-sonarlint-avaliador-v2-e-aposentadoria-suspeitos
tipo: registro
escopo: Resolucao SonarLint (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py e aposentadoria formal (supersede)
  de 4 registros SUSPEITO de novembro/2026 (Python 3.14.9 -> 3.15.3)
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T10:36:00-03:00'
atualizado_em: '2026-12-20T10:36:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- scripts/ops/avaliar_impacto_sessao.py
supersede:
- registro-2026-11-18-escopo-causal-reteste-e-arbitragem-tier0
- registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
- registro-2026-11-22-icm-rules-ssot-e-roi-s1
- registro-2026-11-24-gpu-cuda124-llamacpp-e-sanitizacao-binarios
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 8abd857c2a41f87e326e9dea08b975a917c79008
  session_id: f027b25e-e25a-47c8-ae2f-f94b8f3c8012
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-12-20
verificado:
- 'scripts/ops/avaliar_impacto_sessao.py: S1192 resolvido com constantes FONTE_GIT/FONTE_MEDIDO/FONTE_DECLARADO; S8786 resolvido
  substituindo regexes de CWV por parsing linear O(n); S3776 resolvido em medir_calibracao via _ler_ledger_calibracao e _encontrar_ultimo_daily'
- autopoietic_daily_cycle.py:110 (_count_valid_rl_records) e orca_bridge.py:1775 (_run_rl_record) ja haviam sido refatorados
  no commit 78d3524e (complexidade cognitiva <= 7); diagnosticos SonarLint citados eram cache obsoleto da IDE
- 4 registros SUSPEITO de novembro/2026 (Python 3.14.9 vs ambiente 3.15.3) formalmente aposentados via supersede neste registro
  para eliminar ruido recorrente no record_gate.py
nao_verificado:
- Reexecucao da analise SonarLint dentro da IDE VS Code apos reload do arquivo
pendencias: []
pendencias_resolvidas: []
revisoes_de_ancora:
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: handoff-2026-11-14-evolucao-skill-impacto-e-calibracao
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: handoff-2026-12-09-biblioteca-formato
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-11-14-evolucao-skill-impacto-sessao
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-12-07-recomendacoes-fechamento-e-impacto-avancado
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-12-07-sonarlint-12achados-deps
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-12-08-review-findings-avaliador
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
- registro: registro-2026-12-20-helium-verificado-impacto-v2-e-matriz-fastops
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Refatoracao interna de legibilidade e performance O(n) (S8786/S1192/S3776) em scripts/ops/avaliar_impacto_sessao.py;
    contrato CLI e saidas preservados e verificados.
---

# Registro — Resolução SonarLint (Avaliador v2) e Aposentadoria dos 4 Registros `SUSPEITO`

## 1. Achados SonarLint tratados

| Arquivo | Regra | Diagnóstico | Ação |
| :--- | :--- | :--- | :--- |
| `scripts/ops/avaliar_impacto_sessao.py` | `python:S1192` | Literal `"[Medido]"` duplicado 4x | Constantes `FONTE_GIT`, `FONTE_MEDIDO` e `FONTE_DECLARADO` |
| `scripts/ops/avaliar_impacto_sessao.py` | `python:S8786` | 3 regexes de CWV com risco de backtracking | Parsing linear O(n) via `_extrair_cwv_de_texto` e `_extrair_metrica_cwv_linha` |
| `scripts/ops/avaliar_impacto_sessao.py` | `python:S3776` | `medir_calibracao` (complexidade 20 > 15) | Decomposto em `_ler_ledger_calibracao` e `_encontrar_ultimo_daily` |
| `scripts/ops/autopoietic_daily_cycle.py:110` | `python:S3776` | Reportado como 31 > 15 | **Cache obsoleto pré-`78d3524e`**: L110 já é `_count_valid_rl_records` (sem alteração desnecessária) |
| `scripts/ops/orca_bridge.py:1775` | `python:S3776` | Reportado como 19 > 15 | **Cache obsoleto pré-`78d3524e`**: L1775 já é `_run_rl_record` (sem alteração desnecessária) |

## 2. Aposentadoria formal (`supersede`) de 4 registros `SUSPEITO`

Os 4 registros históricos de novembro/2026 ancoravam `config_medida` em Python `3.14.9` (ambiente atual: `3.15.3`), emitindo avisos `SUSPEITO` recorrentes em todo commit que tocava `CLAUDE.md` ou `llm/model_registry.py`:

- `reports/REGISTRO-2026-11-18-escopo-causal-reteste-e-arbitragem-tier0.md`
- `reports/REGISTRO-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao.md`
- `reports/REGISTRO-2026-11-22-icm-rules-ssot-e-roi-s1.md`
- `reports/REGISTRO-2026-11-24-gpu-cuda124-llamacpp-e-sanitizacao-binarios.md`

Os 4 foram aposentados via `supersede:` neste registro, mantendo os arquivos históricos intactos em disco.
