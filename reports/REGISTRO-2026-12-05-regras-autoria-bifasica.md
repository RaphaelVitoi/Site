---
id: registro-2026-12-05-regras-autoria-bifasica
tipo: registro
escopo:
  "Site -- regra de autoria em modo Orchestrator transformada em dado para validacao por hook"
autor: "Hy4 Flash <noreply@tencent.com>"
criado_em: "2026-12-05T07:22:00-03:00"
commit: HEAD
ecossistema: nexus-sota
classes: [interno, governanca, identidade]
config_medida:
  sistema: "Windows (win32)"
  modelo: "hy4-flash"
  medido_em: "2026-12-05T07:22:00-03:00"
verificado:
  - "20 bloqueios de ancora resolvidos com ids reais dos registros"
  - "Hook commit-msg da raiz valida solo, duo valido e duo invalido"
nao_verificado:
  - "Nenhuma sessao real em modo duo foi executada nesta rodada; apenas validador"
---

# Regras de autoria bifásica como dado

A regra existia em prosa (`CLAUDE.md:81` e notas do catálogo): no modo
`Orchestrator`, o **Executor** detém `Assinatura:` e `-c user.name`; o
**Orquestrador** entra como `Co-authored-by:`. Em solo, o condutor assina
individualmente.

Agora `data/agent_identities.json` → `regras_autoria` declara executores e
orquestradores, e o hook `commit-msg` da raiz valida os dois pares. Nenhuma
identidade existente foi alterada — apenas acrescentada a regra legível.
