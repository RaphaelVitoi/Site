---
id: politica-retencao-reports-site
tipo: politica
escopo: Site/reports
autor: Gemini 4 Helium
criado_em: '2026-12-30'
atualizado_em: '2026-12-30'
caminhos:
- reports/POLITICA_RETENCAO_REPORTS.md
- scripts/ops/ciclo_obsolescencia.py
- scripts/ops/ritual_2330_coleta.ps1
- scripts/ops/Write-AgentCalibrationDailyEvidence.ps1
- scripts/ops/auditar_calibracao.py
- scripts/ops/saude_da_malha.py
- docs/governanca/LAPIDE_OBSOLESCENCIA.md
verificado:
- 'Despacho cirurgico 2026-12-30 executado sobre Site @ 43e260c1: 254 arquivos (3.749 MB) arquivados blindados com SHA-256 (0 divergencias) em raiz-multiprojeto @ 2ba4d7a2 e 478 arquivos purgados com zero quebra de referencia viva'
- 'Portao 1 (routing/wiring) e Portao 2 (merito aditivo) aplicados: 20 itens em archive/ (6 refs + 8 leitores AST/test_record_index), quantum_tensor_engine.pyi, scenarios_toygame.js, patches/skills/README.md, 23 relatorios citados, curation/pmev-2026-09-09, pmev-regime-prior-2026-12-14 e 2 notas em memory/ retidos intactos'
- 'geradores de rituais/calibracao redirecionados para raiz-multiprojeto/relatorios/site-ops/agent-calibration/daily/ com override NEXUS_PRIVATE_REPORTS_DIR e fallback local em CI isolado'
nao_verificado:
- 'push remoto em raiz-multiprojeto e Site pendente de autorizacao explicita do Tier 0'
---

# Política de Retenção e Anti-Envenenamento de `Site/reports/`

> Vigência: `2026-12-30` (régua definitiva `14d / 90d / >90d` + cláusula anti-envenenamento). Complementa [`scripts/ops/ciclo_obsolescencia.py`](../scripts/ops/ciclo_obsolescencia.py) e [`docs/governanca/LAPIDE_OBSOLESCENCIA.md`](../docs/governanca/LAPIDE_OBSOLESCENCIA.md).

## 1. Régua temporal definitiva (`14d / 15d..90d / >90d`)

| Faixa temporal | Destino | Condição de saída |
| :--- | :--- | :--- |
| **`<= 14 dias`** | **Mantido** em `Site/reports/` | Dentro da janela operacional recente. |
| **`15 dias .. 90 dias`** | **Arquivado blindado** em `raiz-multiprojeto/relatorios/arquivo-site-90d/` | Cópia + manifesto SHA-256 (`0` divergências) + commit no privado antes do `git rm` no `Site`; `0` referências vivas em código/testes/CI. |
| **`> 90 dias`** | **Purgado** do `Site` | `0` referências vivas em código/testes/CI e classificação `SEM_MERITO_ADITIVO` (Portão 2: uso-zero != valor-zero). |

## 2. Lista branca permanente em `Site/reports/` (independente de data)

- `reports/POLITICA_RETENCAO_REPORTS.md`
- `reports/auditoria_sprint1_pmev.{json,md}` e `reports/auditoria_sprint2_adversarial_timesfm.{json,md}`
- `reports/RESUMO_SPRINT1_BENCHMARK_A100.md`
- `reports/POSTULADO-001-portao-cwv-fases-1-2-nao-medem.md` e `reports/POSTULADO-002-roi-sem-peso-de-sensibilidade.md`
- `reports/cwv/latest_lighthouse_production.json` e `reports/threat-modeling/pmev-site.tc.json`
- `reports/revisoes_ancora_ledger.jsonl` e shards `reports/revisoes_ancora_historico_01.jsonl`, `reports/revisoes_ancora_historico_02.jsonl` e `reports/revisoes_ancora_historico_03.jsonl` (consumidos por `compactar_revisoes_historicas.py`)
- `reports/agent-calibration/README.md`, `feedback-ledger.jsonl` e `outlier-evidence-ledger.jsonl`
- `reports/agent-calibration/daily/` dos últimos `7` dias (fallback de leitura para CI isolado)
- `reports/review_candidates.json` (consumido por `scripts/maintenance/apply_sanitize.py`)
- Artefatos científicos com referência viva ou mérito `ADITIVO_NAO_LIGADO` (`reports/curation/pmev-2026-09-09/**`, `reports/pmev-regime-prior-2026-12-14/**`) e qualquer relatório citado por código, teste, `data/`, `CLAUDE.md` ou CI.

## 3. Cláusula Anti-Envenenamento de Contexto

1. Nenhum `PLANO-*`, `ROADMAP-*` ou `protocolo_*` gerado por agente Tier 1 sem assinatura ou promoção explícita do **Tier 0** tem valor de diretriz vigente.
2. Rascunhos ou planos não promovidos não permanecem na árvore ativa do `Site`; quando houver histórico útil, seguem para quarentena/arquivo no `raiz-multiprojeto` privado.
3. Antes de qualquer purga de arquivo fora de rotina, dois portões são obrigatórios: **Portão 1** (referências textuais e grafo de routing/wiring) e **Portão 2** (mérito aditivo: `SEM_MERITO_ADITIVO` vs `ADITIVO_NAO_LIGADO`).

## 4. Fronteira público vs. privado e teto operacional

- Os geradores `scripts/ops/ritual_2330_coleta.ps1` e `scripts/ops/Write-AgentCalibrationDailyEvidence.ps1` resolvem o destino com precedência: `NEXUS_PRIVATE_REPORTS_DIR` → `raiz-multiprojeto/relatorios/site-ops/agent-calibration/daily/` → fallback local `reports/agent-calibration/daily/`.
- Arquivo histórico `2026-12-30` (`254` arquivos / `3.749 MB`) selado em `raiz-multiprojeto/relatorios/arquivo-site-90d/` (`MANIFEST_ARQUIVO_90D_2026_12_30.json`, commit `2ba4d7a2`).
- Teto operacional congelado: **`scripts/ops/` reduzido de `105` para `102` arquivos** (Onda 2, 2026-12-30: `3` scripts obsoletos arquivados blindados em `raiz-multiprojeto @ de880b32`).
- Dois registros de `reports/` (`REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode.md` e `REGISTRO-2026-12-07-recomendacoes-fechamento-e-impacto-avancado.md`) são retidos por contrato cross-repo (`test_divida_declarada.py` do repositório irmão `raiz-multiprojeto` → `mcp-nucleos-divergentes`).
