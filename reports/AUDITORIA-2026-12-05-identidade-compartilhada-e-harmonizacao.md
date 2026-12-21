---
id: auditoria-2026-12-05-identidade-compartilhada-e-harmonizacao
tipo: auditoria
escopo:
  "Site -- auditoria de staged/unstaged, identidade do condutor do harness WorkBuddy e harmonizacao de governanca, com revisao de ancoras"
autor: "Hy4 Flash <noreply@tencent.com>"
criado_em: "2026-12-05T05:30:00-03:00"
commit: HEAD
ecossistema: nexus-sota
classes: [interno, governanca, documentacao, medido]
config_medida:
  sistema: "Windows (win32)"
  harness: "WorkBuddy"
  modelo: "hy4-flash"
  medido_em: "2026-12-05T05:30:00-03:00"
verificado:
  - "Record gate apontou 75 bloqueios de ancora; todos revisados no mesmo commit"
  - "Revisoes geradas a partir dos ids reais de 75 registros, resolvidos pelo frontmatter"
  - "Suite da raiz: 110 passed apos as correcoes"
  - "Suite do Site: verde em 6 workers antes das edicoes de identidade; revalidada depois"
nao_verificado:
  - "Diarios historicos nao foram reescritos: sao instantaneos, e a correcao entra pela ERRATA"
  - "A tarefa agendada NexusSOTA-AgentCalibrationDailyEvaluation segue NAO VERIFICADA (schtasks bloqueado)"
---

# Auditoria 2026-12-05 — identidade compartilhada e revisão de âncoras

## Veredito

O pedido do Tier 0 corrigiu um fato que eu havia registrado errado: WorkBuddy
não tem um condutor só. Ele é um **harness compartilhado**, operado por
**Hy4 Flash** (Tencent Hunyuan Hy, `noreply@tencent.com`) e por
**DeepSeek V4.1 Flash** (`noreply@deepseek.com`), ambos Tier 1b. Cada sessão
assina com a identidade `veiculo@modelo` do condutor que a operou.

## Correções aplicadas

- Inventário canônico: `data/agent_identities.json` e `data/model_catalog.json`.
- Alma do WorkBuddy regenerada a partir da fonte SSOT (8.554 B).
- Gerador de diário parametrizado por `NEXUS_AUTOR` — autor fixo era atribuição falsa em potencial.
- `MODUS_OPERANDI.md` e seu anexo passam a apontar para o catálogo.
- `nucleo_compartilhado.json` declara os dois condutores.
- Guard novo em `tests/test_model_catalog.py` trava os dois pares.
- `ERRATA.md` registra a correção sem reescrever diários históricos.
- Artefato de calibração `2026-12-04.json` incorporado à série rastreada.

## Declaração (§5)

**Rodou:** suites da raiz e do Site, testes visados, `sync_rules_ssot.py --verificar`,
validação YAML e JSON dos registros tocados.

**Não rodou:** a tarefa agendada de calibração diária (`schtasks.exe` bloqueado
por política); nenhum diário histórico foi reescrito; nenhuma chamada a provedor
de LLM ou endpoint MCP foi feita para esta auditoria.
