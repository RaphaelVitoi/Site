---
id: registro-2026-12-22-nota-mailbox-terminal-only
tipo: registro
escopo:
  Nota "mailbox do terminal e terminal-only" anexada pelo Orca as respostas da
  ponte Tier 1 <-> Equipe Orca
ecossistema: orca
autor: Tinsel Alpha Free <noreply@opencode.ai>
criado_em: "2026-12-22T10:55:00-03:00"
atualizado_em: "2026-12-22T10:55:00-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - governanca
caminhos:
  - scripts/ops/orca_bridge.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: c0203f59
  session_id: ses_d62c41f48ffejmm5HilfW641bu
  condutor: Tinsel Alpha Free <noreply@opencode.ai>
  modelo: subq-savant-1.4-free
  veiculo: opencode
  tier: "1"
  supervisao: assistida
  data_das_medicoes: "2026-12-22"
verificado:
  - 'Ping-pong L1 para os 8 bots: reply_received=True em 8/8; o reply_text
    capturado foi "PONG" (a nota nao entra no texto lido pela ponte).'
  - 'A nota aparece no chat do Orca: "Envelope entregue em msg_..., mas o
    mailbox do terminal term_... e terminal-only e o Orca nao conseguiu
    notificar o agente agora; ele le com orca orchestration check --terminal ...
    no proprio terminal."'
  - "_send_dispatch_and_poll envia com --from <handle do terminal efemero> e le
    a resposta por polling da saida do terminal (_poll_inbox); nao depende da
    notificacao do mailbox."
nao_verificado:
  - "Redesenho com remetente duravel (run/item) nao foi prototipado: mudaria o
    canal de resposta e exige spec em docs/designs/."
pendencias: []
pendencias_resolvidas: []
---

# Nota de mailbox terminal-only nas respostas da Equipe Orca (2026-12-22)

## O que se mediu

Toda resposta de bot despachado pela ponte carrega, no chat do Orca, a nota de
que o envelope foi entregue no mailbox do terminal, mas esse mailbox é
_terminal-only_ e o Orca não conseguiu notificar o agente; o agente lê com
`orca orchestration check --terminal <handle>`.

A nota se repete em todas as respostas porque `dispatch_to_bot` cria um terminal
efêmero por despacho e `_send_dispatch_and_poll` envia com `--from <handle>`
desse terminal. A ponte não depende da notificação: ela lê a resposta por
polling da saída do terminal (`_poll_inbox`), e o `reply_text` capturado não
inclui a nota.

## Decisão (Tier 0, 2026-12-22)

Opção 1 aprovada: **aceitar e documentar**. É aviso informativo do Orca, sem
perda de resposta. A alternativa (remetente durável `run:<id>`/item com polling
no run) muda o canal de resposta e fica para spec própria, se houver demanda.
