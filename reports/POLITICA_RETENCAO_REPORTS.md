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
- docs/governanca/LAPIDE_OBSOLESCENCIA.md
verificado:
- 'inventario de Site/reports medido via git ls-files (1.167 arquivos rastreados, 22,33 MB antes da Onda 1)'
- 'referencias cruzadas auditadas via git grep antes de qualquer arquivamento'
nao_verificado:
- 'migracao dos geradores de rituais internos para raiz-multiprojeto/relatorios/ (fora do Hard Lock da Onda 1)'
---

# Política de Retenção e Despoluição de `Site/reports/`

> Vigência: `2026-12-30` (Onda 1 — Patch 01). Complementa [`scripts/ops/ciclo_obsolescencia.py`](../scripts/ops/ciclo_obsolescencia.py) e [`docs/governanca/LAPIDE_OBSOLESCENCIA.md`](../docs/governanca/LAPIDE_OBSOLESCENCIA.md).

## 1. Três camadas de retenção no repositório público `Site`

| Camada | Exemplos | Regra de retenção |
| :--- | :--- | :--- |
| **Evidência científica & produto** | `reports/curation/pmev-*`, `reports/pmev-regime-prior-*`, `reports/POLITICA_*`, `reports/HANDOFF-*` / `REGISTRO-*` / `AUDITORIA-*` com âncora citada | Retidos no `Site` enquanto ativos ou referenciados por código, testes, `ROUTES.md` ou `data/pmev_*`. |
| **Ledgers & âncoras de CI/CWV** | `reports/revisoes_ancora_ledger.jsonl`, `reports/revisoes_ancora_historico_01.jsonl` (shards `01`–`03`), `reports/cwv/latest_lighthouse_production.json`, `reports/threat-modeling/*` | Retidos integralmente; compactação de frontmatter via `scripts/ops/compactar_revisoes_historicas.py` (shards `< 3,5 MB`). |
| **Rituais diários & lastros operacionais** | `reports/agent-calibration/daily/ritual-2330-*`, `reports/agent-calibration/daily/YYYY-MM-DD.{json,md}`, subpastas legadas sem citação externa | Janela rolante em `Site/reports/`: `14` dias para `ritual-2330-*` e `31` dias para lastros diários (alinhado a `MaxBackfillDays=31` de `Write-AgentCalibrationDailyEvidence.ps1`). Arquivos fora da janela **com zero citação externa** vão para `archive/obsoletos/YYYY-MM/` com lápide em `LAPIDE_OBSOLESCENCIA.md`. |

## 2. Fronteira público vs. privado

- Relatórios operacionais internos da malha de agentes pertencem ao repositório privado `raiz-multiprojeto/relatorios/` quando migrados fora da janela do `Site`.
- Artefatos gerados a cada execução (`reports/cwv/cwv_report_*`, `reports/coverage/`) permanecem no `.gitignore`.
- Nenhum arquivo citado por `tests/`, `scripts/ops/saude_da_malha.py`, `.agents/skills/`, `ROUTES.md` ou por registros ativos em `reports/*.md` pode ser removido sem atualização prévia da referência.

## 3. Congelamento formal de nova infra de agentes

Até o encerramento da **Onda 2**, está congelada a criação de novos harnesses de agentes e novos scripts em `scripts/ops/` (teto atual: `105` scripts). Toda evolução operacional reutiliza os instrumentos já existentes (`canario_semanal.py`, `saude_da_malha.py`, `ciclo_obsolescencia.py`, `compactar_revisoes_historicas.py`).
