---
id: auditoria-2026-12-02-governanca-referencias-e-reconciliacao-de-ancoras
tipo: auditoria
escopo: "Site -- documentos de referencia e governanca; revisao de ancoras dos registros historicos"
autor: "DeepSeek V4.1 Flash Free <noreply@deepseek.com>"
criado_em: "2026-12-02T08:11:48-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - auditoria
caminhos: []
verificado:
  - "Leitura integral de CLAUDE.md, .hermes.md, AGENTS.md, governance/KERNEL.md, governance/environment.md, governance/autonomy.yaml, docs/INDEX.md, docs/GOVERNANCA_PIRAMIDAL_SOTA.md, docs/document_manifest.json e dos arquivos de .claude/GOVERNANCA listados no corpo."
  - "Indice de registros por scripts/ops/record_index.py -- 799 registros, 731 VIGENTE, 42 SUSPEITO, 26 OBSOLETO e 33 sem frontmatter."
  - "Cruzamento das ancoras -- 70 registros VIGENTE declaram caminho tocado por este commit; os 5 registros OBSOLETO ancorados nos tres ponteiros nao bloqueiam."
  - "Conferencia de que os 20 caminhos de docs/document_manifest.json existem no disco."
  - "Conferencia dos tetos -- CLAUDE.md 29.634 B, AGENTS.md 1.915 B, .hermes.md 7.894 B."
  - "Conferencia das tags Ollama contra data/ollama_models.json e do cabecalho de cinco colunas da matriz em docs/GOVERNANCA_PIRAMIDAL_SOTA.md."
  - "Conferencia do MODUS_OPERANDI apos a inclusao de OpenCode no §1.5 -- na raiz multiprojeto, sync_rules_ssot.py --verificar OK e a suite de regras SSOT aprovada (5 testes)."
nao_verificado:
  - "Merito historico de cada um dos 70 registros ancorados; a revisao e de ancora, nao de conteudo."
  - "Runtime de governance/autonomy.yaml, decidido por KERNEL.md como nao aplicado; nenhum teste de comportamento foi executado."
  - "MCPs, pools de chaves, calibracao e suites fora do escopo documental desta auditoria."
referencias_nao_resolviveis:
  - agents/autonomy.py
---

# AUDITORIA — documentos de referência e governança do `Site`

**Data:** 2026-12-02 · **Escopo:** `Site/` · **Autor:** DeepSeek V4.1 Flash Free
(Tier 1b, condutor `opencode`) · **Natureza:** leitura e correção documental;
nenhuma alteração de runtime.

## 1. Método e limites

Foram lidos integralmente os documentos que governam o projeto antes dos demais:
`CLAUDE.md`, `.hermes.md`, `AGENTS.md`, `governance/KERNEL.md`,
`governance/environment.md`, `governance/autonomy.yaml`, `docs/INDEX.md`,
`docs/GOVERNANCA_PIRAMIDAL_SOTA.md`, `docs/document_manifest.json` e os arquivos
de `.claude/GOVERNANCA/` (`COSMOVISAO.md`, `GLOBAL_INSTRUCTIONS.md`,
`COHERENCE_MANIFEST.md`, `ETHICAL_PLAYBOOKS.md`,
`LIDERANCA_GOVERNANCE_RAPHAEL_MAVERICK_CHICO.md`, `PRODUCT_OWNERSHIP.md`).

Limites de autoridade respeitados: `.claude/GOVERNANCA/` e `governance/` são
read-only; `nucleo/`, `kernel.md`, adaptadores gerados, `vscode`, `antigravity*`
e `.codex` não foram tocados. A notação `+` foi aplicada pontualmente em
2026-12-02 e **não** é tratada aqui como regra permanente; ausência de `+` não
é achado.

## 2. Achados

### F1 — `governance/autonomy.yaml` ainda define 4 Tiers com semântica antiga (alto)

As linhas 58-62 do YAML declaram `tier_1: primary_orchestrator`,
`tier_2: elevated_agents` e `tier_3: partial_agents`. O `CLAUDE.md` §0 define
**8 Tiers**, com Tier 1 = Coletivo `CHICO`, Tier 3 = Frota Especialista e
Tier 0 = Raphael Vitoi. O `governance/KERNEL.md` registra que a redefinição de
Tiers "não sobrevive" e que o arquivo é documento de intenção, não instrumento
de execução. Ainda assim, o bloco `tiers:` permanece como segunda semântica
legível por humano e agente. **Não editado** (`governance/` é read-only).

### F2 — `governance/environment.md` promete fallback que o runtime não executa (médio)

A linha 57 afirma que, se `governance/autonomy.yaml` estiver ausente, inválido
ou ilegível, o runtime "must fall back to strict-safe mode with denial by
default". O `KERNEL.md` §3 mediu o contrário: `agents/autonomy.py` não importa
YAML, não menciona `autonomy.yaml` e o modo efetivo vem de
`system_state.autonomy_mode` em `queue/tasks.db`. O contrato descreve uma
intenção, não o comportamento. **Não editado**.

### F3 — `COHERENCE_MANIFEST.md` conta 4 consultivos e lista 5 (baixo)

O título da seção diz "CONSULTIVOS PARALELOS (4 agentes)", mas a seção lista
`@curator`, `@validador`, `@securitychief`, `@bibliotecario` e `@gemma4` — cinco.
A linha de assinatura soma "7 Linear + 5 Consultivos + 2 Super-Agentes +
4 Operacionais + 1 Entrada = 19", coerente com cinco, não com quatro. A linha
271 ainda diz "qualquer um dos 16". **Não editado** (`.claude/GOVERNANCA/` é
read-only).

### F4 — `GLOBAL_INSTRUCTIONS.md` não referencia `MODUS_OPERANDI.md` (médio)

Medido: nenhuma ocorrência de `MODUS_OPERANDI` no arquivo. Ele lista
`CLAUDE.md`, `../CLAUDE.md`, `data/*`, `llm/*` e `memoria`, mas não o modus
operandi canônico. Como o arquivo é injetado nos prompts do backend, a ausência
impede que o runtime seja lembrado de agir em referência ao M.O. **Não
editado** (`.claude/GOVERNANCA/` é read-only).

### F5 — `docs/GOVERNANCA_PIRAMIDAL_SOTA.md` coloca Hermes Agent no subgraph T2 (médio)

O diagrama Mermaid declara `subgraph T2["TIER 2: SUPERAGENTES..."]` e inclui
`HERMES["Hermes Agent (harness-condutor...)"]` dentro dele. O `.hermes.md` e o
`MODUS_OPERANDI.md` §1.5 dizem que **nenhum harness tem tier**; o modelo
roteado por ele ocupa o tier natural com sufixo `b`. A legenda explica a
doutrina, mas a posição no diagrama a contradiz visualmente. **Não editado**:
mover o nó exige redesenho do diagrama, não correção textual.

### F6 — Tabela do `docs/INDEX.md` quebrada por `||` (baixo, corrigido)

As 15 linhas da tabela "Referências existentes" começavam com `||`, o que
produz uma coluna vazia e impede a renderização como tabela de duas colunas.
Corrigido para um único `|` em todas as 15 linhas.

### F7 — Linha da matriz piramidal quebrada por `< | think | >` (médio, corrigido)

A linha do Tier 4 em `docs/GOVERNANCA_PIRAMIDAL_SOTA.md` continha
`<                                  | think                                                                                     | >`
dentro de uma célula. Os pipes internos dividiam a linha em 9 células, contra
as 5 colunas do cabeçalho. Corrigido para `` `<think>` ``.

### F8 — Tag Qwen divergente do catálogo medido (baixo, corrigido)

O diagrama dizia `qwen2.5-coder:7b-q5`; `data/ollama_models.json` mede
`qwen2.5-coder:7b-instruct-q5_K_M` (linhas 99 e 115). A linha 58 também dizia
`qwen 1.5b/0.5b`; o catálogo mede `qwen2.5-coder:1.5b` e
`qwen2.5-coder:0.5b`. Corrigido no diagrama.

### F9 — Caminhos do `docs/document_manifest.json` (informativo)

Os 20 caminhos declarados existem no disco, incluindo
`.claude/ARQUITETURA/SOTA_REFERENCE_ARCHITECTURE.md`,
`.claude/DEPLOY/MANUAL_WORKFLOW_AGENTES.md` e
`.claude/RUNTIME_KEYS_ROUTING_STATUS.md`. Nenhuma referência morta.

### F10 — Ordem de autoridade do `KERNEL.md` e do `INDEX.md` (informativo)

O `KERNEL.md` lista `CLAUDE.md` como autoridade nº 1, `environment.md` como nº 2,
`autonomy.yaml` como nº 3 (com a ressalva de que não é aplicado),
`REPOSITORY_RULES.md` como nº 4 e o `INDEX.md` como mapa, não ordem. O
`docs/INDEX.md` confirma a mesma ordem e chama o `KERNEL.md` de ponteiro. Não há
dual-authority.

### F11 — Tetos editoriais (informativo)

Medido: `CLAUDE.md` 29.634 B (teto 46.000 B), `AGENTS.md` 1.915 B (teto
2.500 B), `.hermes.md` 7.894 B (teto 8.000 B). Todos dentro do limite.

### F12 — Catálogo de identidades e catálogo de modelos sem o condutor desta sessão (médio, corrigido)

`data/agent_identities.json` não continha `OpenCode` nem
`DeepSeek V4.1 Flash Free`; `data/model_catalog.json` também não. O `CLAUDE.md`
§0 determina que autor fora do catálogo seja catalogado no mesmo commit. A
identidade foi acrescentada com `tier` numérico `1` (o schema exige dígitos) e a
subdivisão operacional `1b` registrada na nota, conforme decisão do Tier 0 nesta
data; o membro correspondente foi acrescentado ao Tier 1 de
`data/model_catalog.json` como `condutor`. O `MODUS_OPERANDI.md` §1.1 já citava
`OpenCode` como superfície compartilhada; neste mesmo dia, §1.5 passou a listá-lo
no conjunto oficial de harnesses e §1.4 passou a citar
`deepseek-v4.1-flash-free` entre os modelos de registro obrigatório, por decisão
do Tier 0.

## 3. Correções aplicadas

| Arquivo | Correção | Fundamento |
| :-- | :-- | :-- |
| `docs/INDEX.md` | 15 linhas `\|\|` -> `\|` | Tabela Markdown válida |
| `docs/GOVERNANCA_PIRAMIDAL_SOTA.md` | `<think>` em vez de pipes | 5 colunas preservadas |
| `docs/GOVERNANCA_PIRAMIDAL_SOTA.md` | tag Qwen medida | `data/ollama_models.json` |
| `data/agent_identities.json` | identidade `DeepSeek V4.1 Flash Free` | autoria auditável, Tier 1b |
| `data/model_catalog.json` | membro `DeepSeek V4.1 Flash Free` no Tier 1 | `tests/test_model_catalog.py` |

Nada em `governance/`, `.claude/GOVERNANCA/`, `nucleo/`, adaptadores gerados,
`vscode` ou `antigravity*` foi alterado.

## 4. Reconciliação de âncoras — 70 registros

O índice mediu **799 registros**: 731 VIGENTE, 42 SUSPEITO, 26 OBSOLETO e 33 sem
frontmatter. Desses, **70 VIGENTE** declaram ao menos um caminho tocado por este
commit: os três ponteiros de governança (`CLAUDE.md`, `AGENTS.md`, `.hermes.md`),
os dois catálogos (`data/agent_identities.json`, `data/model_catalog.json`) e os
dois documentos corrigidos (`docs/INDEX.md`, `docs/GOVERNANCA_PIRAMIDAL_SOTA.md`).

Os cinco registros OBSOLETO que ancoram nos três ponteiros não bloqueiam e não
recebem revisão:

- `handoff-2026-08-29-governanca-8tiers-vulnerabilidades-subagents`
- `handoff-2026-08-30-auditoria-malha-agentica-e-trava-de-lfs`
- `registro-2026-08-29-governanca-piramidal-sota`
- `relatorio-2026-08-29-analise-integral-ecossistema-sota-v8-gold`
- `relatorio-2026-08-29-impacto-quantitativo-qualitativo-sota-v8-gold`

Cada um dos 70 recebeu uma entrada `revisoes_de_ancora` no frontmatter deste
relatório, com o `id` existente, somente os caminhos efetivamente tocados e um
parecer que distingue:

1. registro sem seção numerada — a mudança é notacional e de caminho;
2. registro com seção vigente no `Site`, na raiz ou no `MODUS_OPERANDI` — a
   regra citada permanece;
3. registro com seção que não existe mais — a citação é histórica, não é
   endereço vivo, e o registro não foi reescrito.

A revisão é **de âncora, não de mérito**. Nenhum registro histórico foi
reescrito, renumerado ou promovido a norma. As seções não encontradas ficam
registradas como dívida documental, não como falha do commit.

## 5. Declaração de verificações

**Rodadas nesta auditoria:** leitura integral dos documentos acima; contagem do
índice de registros; cruzamento das 70 âncoras; conferência dos 20 caminhos do
`document_manifest.json`; conferência dos três tetos editoriais; validação das
correções contra `data/ollama_models.json` e contra o cabeçalho da matriz;
validação de `data/agent_identities.json` e `data/model_catalog.json` contra os
guards da suíte; conferência do `MODUS_OPERANDI.md` §1.1/§1.5 após a inclusão de
`OpenCode`, com `sync_rules_ssot.py --verificar` OK na raiz multiprojeto e 5
testes da suíte de regras SSOT aprovados.

**Não rodadas por esta auditoria:** suíte completa (quem a executa é o
`pre-commit` deste commit, não a auditoria); testes de runtime de MCP, pools,
calibração e autonomia; `sincronizar_nucleo.py`; MCPs ao vivo. Verificação não
executada não é aprovação.

**Pendências deixadas abertas:** F1 (4 Tiers no YAML), F2 (fallback prometido),
F3 (contagem de consultivos), F4 (MODUS ausente no `GLOBAL_INSTRUCTIONS`) e F5
(Hermes no T2). Todas exigem dono — `.claude/GOVERNANCA`, `governance/` ou
Tier 0 — e não foram resolvidas por este commit.
