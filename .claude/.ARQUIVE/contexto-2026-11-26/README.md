---
title: "Archivo de contexto congelado — 2026-11-26 (project-context)"
type: context
status: archived
owner: site-governance
updated_at: 2026-12-07
---

# Archivo de contexto congelado — 2026-11-26

Os arquivos deste diretório preservam integralmente o contexto congelado em
2026-11-26. A governança migrou para o `CLAUDE.md` (rev. 2026-12-05) e o consumo
deste snapshot foi blindado por ordem do Tier 0 em 2026-12-07: os consumidores
ativos foram transferidos para o `CLAUDE.md` (`engine/cognitive.py`,
`agents/context_builder.py`, `memory_rag.py`). Este diretório é histórico, fica
fora do índice RAG, e citação não reativa o conteúdo arquivado.

| Snapshot             | Substituto ativo     | Motivo                                                                                                                                            |
| -------------------- | -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `project-context.md` | `../../../CLAUDE.md` | Congelado em 2026-11-26; §5/§6 divergiam de `CLAUDE.md` §0/§3.2 e o inventário/roteamento vivos moram nos catálogos e em `llm/routing_policy.py`. |
