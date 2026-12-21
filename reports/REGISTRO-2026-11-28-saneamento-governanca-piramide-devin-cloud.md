---
id: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
tipo: registro
escopo:
  "Site -- auditoria e saneamento de governanca: piramide de papeis por linhagem
  (CLAUDE.md secao 0), avatar 'chico' como representacao pontual, Devin Next
  re-delimitado e novo veiculo devin-cloud,
  modelo_catalog/agents_manifest/routing_map/system_config alinhados, pipeline
  de calibracao estendido para devin-cloud, ponteiros GEMINI/AGENTS/.hermes
  corrigidos"
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-11-29T00:30:00-03:00"
atualizado_em: "2026-11-28T22:25:00-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - registro
  - calibracao
  - auditoria
caminhos:
  - .hermes.md
  - AGENTS.md
  - CLAUDE.md
  - GEMINI.md
  - data/agent_identities.json
  - data/agents_manifest.json
  - data/model_catalog.json
  - data/routing_map.json
  - data/system_config.json
  - docs/GOVERNANCA_PIRAMIDAL_SOTA.md
  - docs/architecture/ROUTING_MATRIX.md
  - scripts/ops/AgentCalibrationProvenance.ps1
  - tests/test_agent_calibration_provenance.py
verificado:
  - "sync_rules_ssot.py --verificar: OK, zero drift nos adaptadores"
  - "pytest tests/test_model_catalog.py + test_hook_commit_msg.py +
    test_desambiguacao.py + test_governanca_agents.py: 100% PASSED"
  - "pytest tests/test_agent_calibration_provenance.py: 100% PASSED incl. casos
    devin-cloud (swe-2-flash e indeterminado)"
  - json.load valido em model_catalog, agent_identities, agents_manifest,
    routing_map, system_config, nucleo_compartilhado
  - "ollama list: qwen2.5-coder, qwen-poetics, qwen-pmev-math,
    qwen-code-surgical, gemma4 instalados"
nao_verificado:
  - Precos Carbon/Argon vigentes ate 30/11 e novos valores de 01/12 (mudanca
    programada, registro mantido por decisao do Tier 0)
  - test_nucleo_compartilhado.py::test_hospedeiros_batem_com_a_fonte falha por
    drift pre-existente de MCPs (claude-code/vscode/mcp_config/plugins), nao
    tocado neste commit
  - Consumo real do consumer llm/engine/llm_api.py para cada primary_model do
    manifesto
referencias_nao_resolviveis:
  - nucleo/rules_ssot/modules/metacognition-c1-c8.md
---

# Registro — Saneamento de Governança: Pirâmide de Papéis, Devin Cloud e Calibração

Auditoria completa (3 subagentes read-only + remedição local) sobre o diff
staged/unstaged da sessão de 2026-11-28, com correções aplicadas e portões
re-executados. Este registro reconcilia as âncoras dos documentos históricos que
declaram os caminhos tocados neste commit, sem reescrevê-los.

## Sumário das correções

- Pirâmide de papéis por linhagem fixada em `Site/CLAUDE.md` §0 e propagada a
  `model_catalog.json`, `MODUS_OPERANDI.md`, `COSMOVISAO_MALHA_SOTA_v8_GOLD.md`:
  Topo = Claude Fable (sem rota) / ChatGPT 6 Astra+ / Gemini 4 Carbon+;
  Orquestração = Opus 5.5 / Terra/Sol 6+ / Neon/Argon+; Executores = Sonnet 5.5
  / Luna 6+ / Hydrogen; Subagentes = Haiku 5.5 / Gemini 3.8 Flash / 3.5
  Flash-Lite.
- `chico` rebaixado a avatar de representação pontual do coletivo Tier 1.
- Devin Next re-delimitado e novo veículo `devin-cloud` registrado em
  `agent_identities.json`; `AgentCalibrationProvenance.ps1` estendido
  (`devin-cloud` nos conjuntos de veículos, regex `swe-*` ciente do veículo,
  desempate de `indeterminado` por `veiculo` declarado).
- `gemini-3.1-pro-preview` alinhado à descontinuação de 2026-11-21 no
  `MODUS_OPERANDI.md` (registry `autorizado=False`).
- Ponteiros mortos corrigidos: `GEMINI.md §4` →
  `nucleo/rules_ssot/modules/metacognition-c1-c8.md` (Site/AGENTS.md com `../`,
  DEVIN.md, HERMES.md, espelho %APPDATA%/devin/AGENTS.md); "último .md" →
  relatório mais recente `.md`/`.json`.
- `Site/AGENTS.md` pré-voo: caminho `nucleo/` corrigido para `../nucleo/`.
- `ROUTING_MATRIX.md`: frontmatter M.O. 13.B completo (id/tipo/escopo/autor/
  criado_em/verificado/nao_verificado).
- `sync_rules_ssot.py`: lista de módulos do adaptador kernel passou a derivar de
  `manifest.json` (control-plane-protocol propagado; `--verificar` OK).

## Verificações executadas

- `python scripts/ops/sync_rules_ssot.py --verificar` → OK.
- `pytest tests/test_model_catalog.py tests/test_hook_commit_msg.py tests/test_desambiguacao.py tests/test_governanca_agents.py`
  → 100% PASSED.
- `pytest tests/test_agent_calibration_provenance.py` → 100% PASSED, incluindo
  os novos casos `swe-2-flash`/`indeterminado` × `devin-cloud`.
- `pytest tests/test_nucleo_compartilhado.py` → 10/11; falha pré-existente de
  drift de MCPs em hospedeiros, fora do escopo.

## Revisão 2026-11-28 (segunda passagem — semântica de latência + seq 104)

- `CLAUDE.md` §8.3 ganhou uma linha: "latência" em feedback = **latência
  procedimental** (execução acima do ideal possível), nunca mecânica de
  harness/API, por arbitragem do Tier 0 nesta sessão. Não altera nenhum atestado
  ancorado — é acréscimo de regra de leitura, não revisão de contrato.
- Feedback seq 104 registrado no ledger (`lacy-seer`, swe-2-flash/devin-desktop,
  9,5) completou o portão estrutural 3/3; `daily/2026-11-28.{json,md}` e o
  HANDOFF do mesmo dia foram atualizados. As 87 `revisoes_de_ancora` abaixo
  seguem válidas: a única âncora tocada neste segundo commit é `CLAUDE.md`,
  coberta pelas entradas já declaradas.

## Não verificado

- Preços Carbon/Argon pós-01/12 (mudança programada; registro mantido por
  decisão do Tier 0).
- Resolução dos `primary_model` do manifesto pelo consumer de inferência real.
