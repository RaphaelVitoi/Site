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
- 'inventario de Site/reports medido via git ls-files (1.167 -> 1.108 -> 726 arquivos rastreados; 22,64 MB -> 18,59 MB)'
- 'geradores de rituais/calibracao redirecionados para raiz-multiprojeto/relatorios/site-ops/agent-calibration/daily/ com override NEXUS_PRIVATE_REPORTS_DIR e fallback local em CI isolado'
- '507 arquivos (5,53 MB) migrados para raiz-multiprojeto/relatorios/arquivo-site-2026/ com manifesto SHA-256 (0 divergencias)'
- 'referencias cruzadas auditadas antes da remocao no Site'
nao_verificado:
- 'proxima execucao agendada das 23:30/23:59 gravando diretamente em raiz-multiprojeto/relatorios/site-ops/agent-calibration/daily/'
---

# Política de Retenção e Despoluição de `Site/reports/`

> Vigência: `2026-12-30` (Onda 1 — Patch 01). Complementa [`scripts/ops/ciclo_obsolescencia.py`](../scripts/ops/ciclo_obsolescencia.py) e [`docs/governanca/LAPIDE_OBSOLESCENCIA.md`](../docs/governanca/LAPIDE_OBSOLESCENCIA.md).

## 1. Três camadas de retenção no repositório público `Site`

| Camada | Exemplos | Regra de retenção |
| :--- | :--- | :--- |
| **Evidência científica & produto** | `reports/curation/pmev-*`, `reports/pmev-regime-prior-*`, `reports/POLITICA_*`, `reports/HANDOFF-*` / `REGISTRO-*` / `AUDITORIA-*` com âncora citada | Retidos no `Site` enquanto ativos ou referenciados por código, testes, `ROUTES.md` ou `data/pmev_*`. |
| **Ledgers & âncoras de CI/CWV** | `reports/revisoes_ancora_ledger.jsonl`, `reports/revisoes_ancora_historico_01.jsonl` (shards `01`–`03`), `reports/cwv/latest_lighthouse_production.json`, `reports/threat-modeling/*` | Retidos integralmente; compactação de frontmatter via `scripts/ops/compactar_revisoes_historicas.py` (shards `< 3,5 MB`). |
| **Rituais diários & lastros operacionais** | `reports/agent-calibration/daily/ritual-2330-*`, `reports/agent-calibration/daily/YYYY-MM-DD.{json,md}`, subpastas legadas sem citação externa | Janela rolante em `Site/reports/`: `14` dias para `ritual-2330-*` e `31` dias para lastros diários (alinhado a `MaxBackfillDays=31` de `Write-AgentCalibrationDailyEvidence.ps1`). Arquivos fora da janela **com zero citação externa** vão para `archive/obsoletos/YYYY-MM/` com lápide em `LAPIDE_OBSOLESCENCIA.md`. |

## 2. Fronteira público vs. privado (Patch 02B)

- Os geradores `scripts/ops/ritual_2330_coleta.ps1` e `scripts/ops/Write-AgentCalibrationDailyEvidence.ps1` (além da leitura em `scripts/ops/auditar_calibracao.py` e `scripts/ops/saude_da_malha.py`) resolvem o destino com precedência: `NEXUS_PRIVATE_REPORTS_DIR` → `raiz-multiprojeto/relatorios/site-ops/agent-calibration/daily/` → fallback local `reports/agent-calibration/daily/` (apenas em checkout isolado/CI).
- O lote histórico sem referência viva (`507` arquivos / `5,53 MB`, incluindo `382` rastreados em `Site/reports/` e `125` de `archive/obsoletos/2026-12/`) foi migrado para `raiz-multiprojeto/relatorios/arquivo-site-2026/` com manifesto SHA-256 (`MANIFEST_MIGRACAO_SITE_2026_12_30.json`).
- Os últimos `7` dias de `reports/agent-calibration/daily/` (`>= 2026-12-23`, `28` arquivos) permanecem no `Site` apenas como fallback de leitura para CI isolado (espelhados em `raiz-multiprojeto/relatorios/site-ops/agent-calibration/daily/`).
- Artefatos gerados a cada execução (`reports/cwv/cwv_report_*`, `reports/coverage/`) permanecem no `.gitignore`.
- Nenhum arquivo citado por `tests/`, `scripts/ops/saude_da_malha.py`, `.agents/skills/`, `ROUTES.md` ou por registros ativos em `reports/*.md` pode ser removido sem atualização prévia da referência.

## 3. Congelamento formal de nova infra de agentes

Até o encerramento da **Onda 2**, está congelada a criação de novos harnesses de agentes e novos scripts em `scripts/ops/` (teto atual: `105` scripts). Toda evolução operacional reutiliza os instrumentos já existentes (`canario_semanal.py`, `saude_da_malha.py`, `ciclo_obsolescencia.py`, `compactar_revisoes_historicas.py`).
