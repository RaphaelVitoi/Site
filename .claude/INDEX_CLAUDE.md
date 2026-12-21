---
title: "Indice de contexto e documentacao do Site"
type: index
status: active
owner: site-governance
updated_at: 2026-12-21
---

# Indice de contexto e documentacao do Site

**Papel:** mapa da arvore `.claude/` — cortex, memorias e adaptadores. **Nao
e:** indice documental do repositorio (esse e `../docs/INDEX.md`) nem ordem de
autoridade (essa e a
[Ordem de autoridade](../governance/KERNEL.md#ordem-de-autoridade-do-projeto-site)).

## Autoridade e operacao

- Governanca do projeto: [`../CLAUDE.md`](../CLAUDE.md).
- Governanca multiprojeto: [`../../CLAUDE.md`](../../CLAUDE.md).
- Adaptadores de hospedeiro: [`../AGENTS.md`](../AGENTS.md) e
  [`../GEMINI.md`](../GEMINI.md); nao substituem a governanca canonica.
- Instrucoes injetadas no runtime dos agentes:
  [`GOVERNANCA/GLOBAL_INSTRUCTIONS.md`](GOVERNANCA/GLOBAL_INSTRUCTIONS.md).
- Contexto dinamico de produto e runtime: [`../CLAUDE.md`](../CLAUDE.md) (o
  antigo `project-context.md` foi arquivado em `.ARQUIVE/contexto-2026-11-26/`).

## Mapa da arvore `.claude/`

- `GOVERNANCA/` — documentos canonicos de escopo `.claude`: `COSMOVISAO.md`
  (fonte canonica; topologia/pacto continua em
  `../../COSMOVISAO_MALHA_SOTA_v8_GOLD.md`), `GLOBAL_INSTRUCTIONS.md`,
  `CLAUDE.md` (ponteiro de identidade),
  `LIDERANCA_GOVERNANCE_RAPHAEL_MAVERICK_CHICO.md`, `PRODUCT_OWNERSHIP.md`,
  `ETHICAL_PLAYBOOKS.md`. (`COHERENCE_MANIFEST.md` e
  `ESTADO_ARTE_APRENDIZADO_GENERATIVO.md` foram arquivados em `.ARQUIVE/` em
  2026-12-07 — ver `SUPERSEDED.md`.)
- `ARQUITETURA/` — invariantes, persona, roteamento e arquitetura de referencia
  (`ARCHITECTURAL_INVARIANTS.md`, `CHICO_PERSONA.md`, `SYSTEM_ROUTING_MAP.md`,
  `SOTA_REFERENCE_ARCHITECTURE.md`, `HOLOGRAPHIC_ROUTING_PROTOCOL.md`,
  `DISTRIBUTION_MATRIX.md`, `HYBRID_BRAIN_ARCHITECTURE.md` — este ultimo e
  ponteiro legado).
- `MATEMATICA/` — biblia tecnica e validacao (`BIBLIA_TECNICA.md`,
  `VITOI_PARADIGM_MANIFESTO_v7.md`, `VALIDATION_FRAMEWORKS.md`,
  `PLANO_VALIDACAO_COEFICIENTES.md`).
- `DEPLOY/` — guia de deploy, Dockerfile do backend e runbooks (`DEPLOY.md`,
  `MODUS_OPERANDI.md`, `MANUAL_WORKFLOW_AGENTES.md`,
  `SCRIPTS_E_COMANDOS_DASHBOARD.md`, `INDEX_MESTRE.md`).
- `agents/` — definicoes dos 19 agentes (`chico.md`, `planner.md`,
  `implementor.md`, `verifier.md`, etc.).
- `agent-memory/<agente>/` — memoria episodica por agente (`MEMORY.md`).
- `.ARQUIVE/` — snapshots historicos superados (`SUPERSEDED.md` declara a arvore
  arquivada; `contexto-2026-09-22/` preserva o contexto anterior a reorg;
  `settings-backups-2026-09/` guarda backups de `settings.local.json`).
  `.ARQUIVE/` nao e fonte ativa.
- `data/`, `logs/`, `settings*.json`, `launch.json`, `browser-use-sandbox.json`
  — runtime/config local; nao sao documentacao.

## Fontes de estado

- Manifestos/roteamento: `../data/agents_manifest.json`,
  `../data/system_config.json`, `../llm/routing_policy.py` e
  `../llm/model_registry.py`.
- Especificacoes, arquitetura e pesquisa: [`../docs/`](../docs/).
- Auditorias e handoffs datados: [`../reports/`](../reports/).
- Memoria episodica: `agent-memory/<agente>/MEMORY.md`.

## PMev

- Tratado:
  [`../docs/PERSPECTIVA_MATEMATICA_PMEV_MASTER.md`](../docs/PERSPECTIVA_MATEMATICA_PMEV_MASTER.md).
- Contrato de pesquisa:
  [`../docs/research/pmev/PMEV_SPEC_V0_1.md`](../docs/research/pmev/PMEV_SPEC_V0_1.md).
- Capacidade/proveniencia:
  [`../docs/architecture/ENGINE_CAPABILITY_INTEGRATION_PLAN.md`](../docs/architecture/ENGINE_CAPABILITY_INTEGRATION_PLAN.md).

Relatorios sao fotografias datadas, nao instrucoes nem prova automatica do
estado atual. Para runtime, localizar launcher, consumidor e evidencia atual.
