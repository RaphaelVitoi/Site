---
id: registro-2026-12-01-deps-s1-vegaml-auditoria-sonar
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen [Tier 1] -- sessao d69cb557-beae-459b-83a6-ae1c5cc50d24
criado_em: '2026-12-01T04:40:00-03:00'
atualizado_em: '2026-12-01T04:40:00-03:00'
commit: HEAD
title: Registro - upgrade deps SOTA, remediacao auditoria S1/Vegaml/TimesFM e SonarLint frontend
type: registro
status: active
owner: gemini-4-hydrogen
updated_at: '2026-12-01'
verificado:
- 'uv sync --all-groups --all-extras --inexact --no-install-project: 10 deps atualizadas/harmonizadas
  (pandas 3.1.2, regex 2026.11.30, edge-tts 7.4.2, laya 0.5.10, vegaml 0.20.5, pylint 4.1.5, cmake 4.5.1,
  hypothesis 6.170.27, openai 3.61.0, anthropic 2.15.0)'
- 'ruff check + ruff format --check nos 15 arquivos Python tocados/criados: 0 erros'
- 'pyright nos 14 modulos/scripts/testes Python editados/criados: 0 errors, 0 warnings, 0 informations'
- 'pytest em 9 suites focadas (test_vegaml_bridge, test_gemini_decisions, test_laya_bridge, test_s1_probe_and_pipeline,
  test_engine_capability_registry, test_declarado_e_lido, test_sota_deps_roi_2026_11, test_dream_rsi_consumidores,
  test_dream_rsi_integration): 149 passed in 79.51s'
- 'tsc.cmd -p frontend/tsconfig.json --noEmit: exit 0'
- 'eslint.cmd nos 3 TSX modificados (s1-cascade, dashboard/files, UniversalDocumentViewer): 0 erros, 0
  warnings'
- 'Vitest focado (files|UniversalDocumentViewer|s1): 2 suites, 15 passed'
- 'scripts/ops/record_anchor_gate.ps1: APROVADO em stage'
- 'npm audit fix + npm audit --audit-level=moderate: cross-spawn 7.0.6 -> 7.1.2 (GHSA-ghv9-86vm-4v8m critico)
  e glob 14.0.4 -> 14.0.7 (GHSA-qxr8-q827-836c); 0 vulnerabilities; package-lock.json sem alteracoes em
  package.json e 15 testes Vitest verdes'
- 'npm run typecheck (tsc --build tsconfig.json) + tsc -p frontend/tsconfig.test.json --noEmit: exit 0
  apos inclusao de src/**/*.json (TS6307) e decomposicao final S3776 em s1-cascade/page.tsx e UniversalDocumentViewer.tsx'
nao_verificado:
- Chamadas de rede live ao endpoint Gemini Decision-1 no momento do fechamento (coberto hermeticamente
  por mocks em test_s1_probe_and_pipeline.py e test_gemini_decisions.py)
- Execucao local de vegaml-0.8b Qwen3-0.8B real com pesos em disco no fechamento final (testes de cascata/failover/calibration
  validados via fixtures hermeticamente)
- Servidor Next.js :3000 e suite Playwright E2E completa serao avaliados pelo portao cwv_gate.ps1 ou registrados
  caso indisponiveis localmente
---

# Registro — Upgrade de Deps SOTA, Remediação S1/Vegaml/TimesFM e SonarLint Frontend

## Resumo Executivo

1. **Dependências SOTA (Fase 0):** elevação e sincronização em `pyproject.toml`, `requirements.txt` e `uv.lock` de `pandas` (`3.1.2`), `regex` (`2026.11.30`), `edge-tts` (`7.4.2`), `laya` (`0.5.10`), `vegaml` (`0.20.5` promovido explicitamente), `pylint` (`4.1.5`), `cmake` (`4.5.1`), `hypothesis` (`6.170.27`), `openai` (`3.61.0`) e `anthropic` (`2.15.0`).
2. **Remediação da Auditoria Devin SWE 2.0 (Fases 1–4):**
   - `llm/gemini_decisions.py`: corrigido bypass multimodal P0 (envia mídia direto ao `gemini-decision-1` sem stringificar para o classificador textual), corrigida escalação `laya -> vegaml -> nuvem` em `_avaliar_predicao_laya_ou_escalonar` (`missing`, `band_qids` mesmo sem chave de nuvem e `min_confidence`), e eliminado re-eval duplicado em `_failover_para_laya_apos_erro_nuvem` via `_avaliar_vegaml_com_candidato` (`vegaml_existente`).
   - `llm/vegaml_bridge.py`: corrigido erro `pyright` L318 (`load_review_bands`), conectado `_load_cascade_tier` (`quantize`/`threads`) ao `Cascade`, adicionado `_observe: bool = True` evitando dupla observação no `Monitor`, ajustado `engine_id=model_used` em `vegaml_provenia` e atualizada docstring para entrada textual/estruturada.
   - `llm/laya_bridge.py` & `engine/dream_timesfm_forecaster.py`: adicionado `respect_circuit: bool | None = None` em `laya_predict_remote`; adicionado `trajectory_uncertainty` (`noul`) em `_DREAM_S1_QUESTIONS` com `respect_circuit=True` em `s1_signal_for_node()`.
   - `api/v1/handlers.py`, `scripts/laya_teacher_canary.py`, `scripts/vegaml_pseudolabel.py`: preservado dicionário completo `criteria` em `_schema_desc` / `_s1_probe_schema_desc`; IDs determinísticos `f"{pack}-{state_hash}"`, backoff de 429 (`retry_after`) e saneamento `ruff`/`pyright`.
   - `frontend/src/constants/s1-question-packs.json`, `data/vegaml_pseudo_*.jsonl`, `data/engine_capabilities.json`: renomeado `compliance_risk -> hero_action` no pack `poker`, corrigido typo no pack `support`, deduplicados IDs nos JSONLs (`61`, `47`, `39` únicos), arquivada calibração degradada em `data/archive/vegaml_calibration_20261129_n40_degraded.json` (gitignored), e adicionadas capacidades `vegaml-08b` e `vegaml-cascade` com `laya-package=0.5.10`.
   - `scripts/timesfm_spike.py` & `scripts/vegaml_finetune_local.py`: zerados erros de `pyright`.
3. **Frontend — achados SonarLint e TS6307 sanados:**
   - `frontend/tsconfig.test.json`: adicionado `src/**/*.json` ao `include` sanando `TS6307` em `s1-question-packs.json`.
   - `frontend/src/app/(lab)/templo/s1-cascade/page.tsx`: removida sobrescrita de tipo `unknown` (`S6571`), extraídos helpers (`formatScalar`, `normalizeTypedRecord`, `normalizeRawScalar`, `cascadeStepClass`, `CELL_TONE_CLASS`, `renderEngineBadge`, `formatProbeError`) reduzindo complexidade cognitiva de 28 -> 25 -> `<= 15` (`S3776`, incluindo decomposição de `normalizeTypedRecord`), sanados `S6551`, `S3358`, `S6582` e `S6772`.
   - `frontend/src/app/(user)/dashboard/files/page.tsx`: substituído handler em `<div>` de `DialogBackdrop` por `<button type="button" aria-label="Fechar diálogo" tabIndex={-1} ... />` (`S6847` / `S1082`).
   - `frontend/src/components/files/UniversalDocumentViewer.tsx`: extraídos `ViewerFindBar`, helpers puros (`computeViewerFileFlags`), `useViewerFind` e `useViewerEditing` reduzindo complexidade cognitiva (`S3776`) de 17 para `<= 15`.
4. **Arquivos adicionais incluídos no commit por ordem explícita do Tier 0:**
   - `reports/agent-calibration/daily/2026-11-29.json`, `reports/agent-calibration/daily/2026-11-30.json` e `tests/test_s1_probe_and_pipeline.py`.


5. **Segurança npm (`package-lock.json` apenas):** `npm audit fix` elevou `cross-spawn` (`7.0.6 -> 7.1.2`, crítico `GHSA-ghv9-86vm-4v8m`) e `glob` (`14.0.4 -> 14.0.7`, moderado `GHSA-qxr8-q827-836c`) com `0` vulnerabilidades no `npm audit` e `15` testes Vitest focados verdes.

## Portões Executados Antes do Commit

- `ruff check` + `ruff format --check` (15 arquivos Python): limpo.
- `pyright` (14 módulos/scripts/testes Python modificados/criados): `0 errors, 0 warnings, 0 informations` (observado pre-existente em `tests/test_laya_bridge.py` L374-376 não modificado).
- `pytest` (9 suítes): `149 passed in 79.51s`.
- `tsc --noEmit`, `eslint` (3 arquivos `.tsx`) e `Vitest` (15 testes em 2 suítes): todos verdes.
