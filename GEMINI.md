---
title: "Adaptador de contexto do Gemini CLI — projeto Site"
type: technical
status: active
owner: site-governance
updated_at: 2026-11-28
---

# Adaptador de contexto do Gemini CLI — projeto Site

Este arquivo trata apenas da entrada do Gemini CLI; nao cria uma governanca
paralela.

- Leia `AGENTS.md` e siga o `CLAUDE.md` deste projeto (`Site/CLAUDE.md`) como
  governanca canonica; o `../CLAUDE.md` da raiz e a camada global.
- O kernel always-on (Soberania Tier 0, Target Lock) reside em
  `../nucleo/rules_ssot/kernel.md`; politica de codigo em
  `../nucleo/rules_ssot/modules/coding-policy.md` e metacognicao C1..C8 em
  `../nucleo/rules_ssot/modules/metacognition-c1-c8.md`.
- Preserve escopo, interfaces, autoria e alteracoes existentes conforme as
  regras do projeto.
- Use `.venv`/`uv` e respeite `pyproject.toml` (`requires-python >=3.12`).
- Antes de delegar ao Jules, confirme a disponibilidade real do bridge e siga o
  fluxo de aprovacao e revisao documentado; configuracao nao prova runtime.
- Nao presuma bypass, permissao para acao destrutiva, credencial disponivel ou
  uso de modelo especifico.

Contexto de produto e runtime: `CLAUDE.md` (raiz do Site); o antigo
`.claude/project-context.md` foi arquivado e blindado em 2026-12-07.
