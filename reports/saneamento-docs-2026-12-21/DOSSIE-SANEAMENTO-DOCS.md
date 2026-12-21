---
id: saneamento-docs-2026-12-21
tipo: dossie
escopo: Site-e-raiz
ecossistema: nexus-sota
autor: virtus
criado_em: "2026-12-21T04:30:00-03:00"
atualizado_em: "2026-12-21T05:10:00-03:00"
classes:
  - interno
verificado:
  - "F0 censo Argus req_80dd7d14568a: 206 docs no recorte governanca+referencia (raiz 44, Site 162), 1.766.616 B; censo-docs-f0.json sha256 FB1750190EB08C63..."
  - "F1 Virtus+Ars req_12642a65066f (pass) + premortem Kunstwollen req_05de2977d355"
  - "F2 fatia 1 executada pelo Artifex req_f8b955704e8b: Site d8d8e796 (3arq 66+/61-), raiz 2aa3734d (4arq 246+/236-); sem push"
  - "F3 Sentinela req_002049e2d4f1 (pass): blobs do archive byte-identicos, lapides com ponteiro e motivo, name-status exato; guards Site exit0; guards da raiz na raiz real pytest 48 passed, sync_rules OK; git status limpo nos 4 checkouts"
nao_verificado:
  - "guards da raiz executados no worktree falham por ambiente (Site/ e config/ ausentes) - revalidados na raiz real"
  - "hook pre-commit exercitado como hook sobre diff staged (Sentinela rodou testes e scripts isolados)"
  - "F4 gate Ars e curadoria Fio: em andamento no fechamento deste dossie"
residuos:
  - "8 docs em CONFLITO_TIER0 aguardam arbitragem do Tier 0 (propostas de patch constitucionais em anexo)"
  - "74 docs em ATUALIZAR e os demais ARQUIVAR ficam para fatias 2+ sob clearance"
referencias_nao_resolviveis:
  - "nucleo/rules_ssot/souls/phlegma_soul.md"
  - "memoria/diario/HERMES-2026-12-B.md"
  - "docs/ARQUITETURA_CALIBRADA_SKILLS_SOTA.md"
  - "tests/test_limites_de_contexto.py"
  - "nucleo/limites_de_contexto.json"
  - "pendencias/_indice.md"
---

# Dossiê de saneamento documental e de governança (2026-12-21)

Sprint `sprint-docs-governanca-2026-12-21` (req_c4a1ac9b064b, item Orca 54), ordem explícita do Tier 0 transmitida pelo Tier 1.

## Sumário executivo (numérico)

| Métrica | Valor medido |
| --- | --- |
| Docs no recorte | **206** (raiz 44 · Site 162), 1.766.616 B |
| Duplicatas exatas (sha256) | **0** |
| Mesmo basename cross-repo | 3 (AGENTS/CLAUDE/GEMINI, shas distintos) |
| Órfãos (0 inbound, 0 consumidor) | 53 |
| Com consumidores reais | 61 |
| Docs com links quebrados | 2 (5 alvos; 1 real por item: `icm.ts`) |
| Marcadores obsoletos (palavra) | 104 |
| Portas fora do conjunto canônico | 18 |
| Sem last_commit | 0 |

F0 ETA declarado 420 s × real 63,4 s.

## Classificação F1 (buckets finais)

| Bucket | N |
| --- | --- |
| ARQUIVAR (com lápide) | 51 |
| ATUALIZAR | 74 |
| MANTER | 63 |
| CONFLITO_TIER0 | 8 entradas / 10 docs |
| CORRIGIR | 2 |
| MANTER_COMPILADO (via nucleo/rules_ssot) | 5 |
| CANONICO | 3 |

Correções de curadoria aceitas do Ars: `nucleo/rules_ssot/souls/phlegma_soul.md` e `memoria/diario/HERMES-2026-12-B.md` ficam MANTER (ativos/recentes). Critério acrescentado: ARQUIVAR exige também status não-ativo e last_commit não-recente, não só ausência de grep.

## Fatia 1 executada (F2)

| Item | Doc | Ação | Commit |
| --- | --- | --- | --- |
| S1 | Site `PENDENCIA_SUITE_VERMELHA.md` | arquivado em `docs/archive/2026-12-21/` + lápide | Site `d8d8e796` |
| S2 | raiz `HANDOFF_SESSAO_SOTA_v8_GOLD.md` | arquivado em `archive/2026-12-21/` + lápide | raiz `2aa3734d` |
| S3 | raiz `docs/ARQUITETURA_CALIBRADA_SKILLS_SOTA.md` | arquivado + lápide | raiz `2aa3734d` |
| S4 | Site `docs/architecture/frontend.md` | 1 link corrigido (`icm.ts` → `icmEngine.ts`) | Site `d8d8e796` |

Clearance Ars `req_df50154400c2`: S1-S3 CLEARED; S4 só o link real (os 3 com parênteses são falso-positivo do censo, confirmados no disco). Sem push; commits locais nos branches `docs-saneamento-*`.

## Conflitos para arbitragem do Tier 0

8 entradas (10 docs) constitucionais/divergentes, sem patch direto: `CLAUDE.md` raiz e Site, `COSMOVISAO_MALHA_SOTA_v8_GOLD.md` vs `.claude/GOVERNANCA/COSMOVISAO.md`, `MODUS_OPERANDI.md`, `GLOBAL_INSTRUCTIONS.md`, `LIDERANCA_GOVERNANCE_RAPHAEL_MAVERICK_CHICO.md`, `docs/GOVERNANCA_PIRAMIDAL_SOTA.md`. Cada um recebe proposta de patch em anexo separado, nunca edição.

## Regressões evitadas (premortem Kunstwollen)

- Hooks reais consomem estes docs: `.githooks/pre-commit` (pytest guards + sync), Site `.husky/pre-commit` (record_anchor_gate + record_gate sobre reports/INDICE/lápide), `opencode.json` → `TINSEL.md`, `tests/test_limites_de_contexto.py` → `nucleo/limites_de_contexto.json`.
- Ponteiro vivo quebrado `Site/.github/copilot-instructions.md:15` → doc arquivado: residual nomeado, dono Virtus em fatia futura.

## Cobertura de índices

Índices (`WORKSPACE_INDEX.md`, `docs/INDEX.md`, `.claude/INDEX_CLAUDE.md`, `governance/KERNEL.md`, `pendencias/_indice.md`) entram nas fatias 2+ com o mapa de entradas mortas e docs não indexados.

## Validação (F3)

Guards do Site verdes nos worktrees (`record_anchor_gate.ps1` exit0, `record_gate.py` exit0). Guards da raiz: falha no worktree só por ambiente (Site/ e config/ ausentes) e verdes na raiz real (pytest 48 passed, `sync_rules_ssot.py --verificar` OK). `git status` limpo nos dois working trees principais e nos dois worktrees.

## Resta

- Gate bloqueante do Ars sobre o patchset e carimbo de curadoria da Fio.
- Fatias 2+: ATUALIZAR 74, ARQUIVAR restantes, índices, CONFLITO_TIER0 (só Tier 0).
- Integração dos commits locais: Tier 1/Tier 0.
