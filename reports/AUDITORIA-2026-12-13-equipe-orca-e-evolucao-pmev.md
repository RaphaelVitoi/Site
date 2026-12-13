---
id: auditoria-2026-12-13-equipe-orca-e-evolucao-pmev
tipo: auditoria
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T12:48:00-03:00'
atualizado_em: '2026-12-13T12:48:00-03:00'
classes:
- auditoria
- medido
- pmev
- orca
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-12-13'
caminhos:
- data/agents_manifest.json
- data/pmev_evidence_bundle.v1.json
- docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md
- engine/pmev_empirical_feeder.py
- engine/pmev_hypothesis_solver_bridge.py
- frontend/src/lib/pmevEvidenceContract.ts
- reports/agent-calibration/dossie-calibracao-pos-seq107-2026-12-13.md
- scripts/ops/orca_bridge.py
- scripts/ops/orca_roi_telemetry.py
verificado:
- Telemetria cross-harness (?mode=ro) e prova viva com 4 familias Orca em dossie-calibracao-pos-seq107-2026-12-13.md
- Funil empirico 100% HM2 e vereditos H1-H12 em data/pmev_evidence_bundle.v1.json (bundle SHA 0e64737125d343163fe08e2deccb1a694baf67e2ca13a98e8091d14e2bdd3d22)
nao_verificado:
- Carga concorrente real >=10 chat-send zero-PTY (H-KW-01) e 8x4 subagentes (H-KW-02)
- Injecao dinamica de priors empiricos (kappa_by_regime, theta_opt) nos consumidores ativos de decisao PMev
---

# Auditoria Oficial: Equipe Orca Tier 1.5 e Evolucao Insumos <-> Consumidores PMev

## 1. Objetivo 1 — Avaliacao Honesta da Equipe Orca (Tier 1.5)

### 1.1 O que entregou ROI real e provado
1. **Quebra de correlacao cognitiva multi-familia (`H_norm = 0.6038`):** os 8 bots distribuem-se em 4 familias (`DeepSeek: 3`, `Muse: 3`, `Hy4: 1`, `Nemotron: 1`). Na auditoria da Onda 2, `bot:Ars` (`deepseek-v4.1-flash-free max`) confrontou o codigo do Tier 1 contra fontes primarias e condicionou o `pass` ao controle negativo estrutural em `spin_wta` (`structural_collapse_wta`) e as contagens exatas de `H1`.
2. **Transporte zero-PTY e governanca fechada:** `Argus` (`85.62s`), `Kunstwollen` (`86.44s`), `Sentinela` (`38.37s`) e `Ars` (`209.29s`) responderam via `chat-send` com contrato valido em `reports/agent-calibration/dossie-calibracao-pos-seq107-2026-12-13.md`, enquanto `@virtus` ingressou como 20o agente (`Tier 1.5`) em `data/agents_manifest.json`.
3. **Economia de orcamento:** operacao sobre modelos `:free` preservando cota Pro para o raciocinio arquitetural Tier 1.

### 1.2 Limitacoes reais e custos ocultos medidos
1. **Custo de RAM do harness Orca (`1.4.309`):** `2413.03 MB` de working set e `7563.85 MB` privados com 7 plugins ativos, impondo limite rigido `chat_fanout <= 2` para evitar pressao concorrente junto com Next.js, FastAPI, DuckDB e `pytest -n 6`.
2. **Latencia de turno inadequada para micro-tarefas acopladas:** na serie longitudinal da `Aeris` (`11` hops), a mediana real e `102.0s` (p95 `1846.0s`, erro relativo mediano de ETA `0.392`, aderencia a faixa `63.64%`). Tarefas pequenas e acopladas tem ROI negativo se despachadas.
3. **Fronteiras nao exercitadas sob carga (`H-KW-01..03`):** rajadas `>= 10` em `chat-send`, saturacao `8 bots x 4 subagentes` e relay unico por `Fio` seguem como hipoteses nao testadas sob estresse.
4. **Atrito operacional:** bloqueio de `-ExecutionPolicy Bypass` no scanner do `Argus` (mitigado com `& <path.ps1>`) e restricao nativa do Orca que impede fechar `bot item` / `orchestration task` fora do chat nativo do proprio bot.

---

## 2. Objetivo 2 — Evolucao dos Insumos e dos Consumidores (PMev)

### 2.1 Evolucao dos insumos empiricos (100% HM2 estratificado)
- `engine/pmev_empirical_feeder.py` e `engine/pmev_hypothesis_solver_bridge.py` produziram `data/pmev_evidence_bundle.v1.json` em `35.5s` (`seed=20261213`, `bootstrap_resamples=2000`, `digest_amostra=d55f93da69c8e4e6387ee821d8b86c1f81ad4a4805eb856752205a6a1feda2b5`):
  - **Funil:** `18.476` torneios distintos -> `9.163` nao-NLHE excluidos -> `9.313` NLHE elegiveis -> `9.268` com finish -> `1.995.047` maos varridas -> `1.114.201` maos pareadas.
  - **Estratificacao ortogonal (`speed x format x field`):** `vanilla_regular=4.165`, `turbo=3.791`, `hyper_turbo=1.139`, `unknown_speed=218`; `vanilla_freezeout=6.104`, `pko_bounty=3.066`, `spin_wta=73`, `rebuy_reentry=57`, `satellite=11`, `don_fifty50=2`, com split temporal estrito 70/30 por `tournament_id`.
- **Estado epistemico:** `10/12` hipoteses com `evidencia_reproduzivel`; `H2` (Kim 2025) e `H11` (estudo cego com pros) mantidas honestamente em `sem_evidencia`.

### 2.2 Vereditos medidos e pontos criticos para a proxima iteracao cientifica
| Classe | Hipoteses | Evidencia e lacunas observadas |
| :--- | :--- | :--- |
| **Corroboradas (`4`)** | `H5`, `H6`, `H7`, `H9` | `H5` (`+13.7 pp` shoved `<10bb` vs `40-100bb`); `H6` (AQRE KL OOS `0.0025` vs Nash `9.8098`); `H7` (`omega=-0.3125` em `20-25bb`, `7/8` regimes); `H9` (`z3` UNSAT em late reg, `+11.39 T$` ao entrante). |
| **Parciais (`3`)** | `H1`, `H3`, `H10` | **`H1`:** forte no canonico (`-0.047287` Brier), mas no HM2 corrobora em `turbo\|vanilla_freezeout` (`-0.0008`), fica inconclusiva em `vanilla_regular\|vanilla_freezeout` (`-0.001087`, IC95 cruza 0) e **falsifica** em `hyper_turbo\|vanilla_freezeout` (`+0.001237`); falta FGS.<br>**`H3`:** `+1.20` a `+1.53 pp` (`p <= 0.000165`), mas `time_erosion_s20=+2.8408` anômalo em `hyper_turbo` vs `-5.8741` (`turbo`) e `-11.0977` (`vanilla_regular`).<br>**`H10`:** falso-positivo metodologico — `unknown_speed\|pko_bounty` (`n=42`, `p=0.037`) classificou `parcial_por_regime` apesar de `z=+2.02` a `+5.05` nos 3 maiores regimes. |
| **Falsificadas (`3`)** | `H4`, `H8`, `H12` | **`H4` (7/7 regimes):** defesa no river `0.7059..0.7890` excede MDF linear (`0.6579`) e MDF-PMev (`0.6120..0.6274`) — mistura entre norma e comportamento committed.<br>**`H8` (7/10 regimes):** bets `>=50%` sobem no late/FT (`+5.2` a `+13.6 pp`, provavel efeito all-in/short-stack).<br>**`H12` (`n_test=2.761`):** `delta_bic=-38.8555` (`expansion_admissible=true`), refutando parcimonia do modelo menor. |

### 2.3 Consumidores em producao local vs proximo passo operacional
- **Entregue:** `GET /api/v1/pmev/evidence`, `POST /api/v1/pmev/falsify`, contrato `frontend/src/lib/pmevEvidenceContract.ts`, Secao V ao vivo em `/benchmark-pmev` e Fase 6 em `docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md`.
- **Gap remanescente:** consumo atual e expositivo/auditoria; `kappa_by_regime` e `theta_opt` ainda nao alimentam dinamicamente os motores de recomendacao por spot com fallback por massa de celula.
