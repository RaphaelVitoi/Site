---
id: handoff-2026-12-18-protocolo-interconectividade-orca
tipo: handoff
escopo:
  Equipe Orca - protocolo de interconectividade para o sucessor (envelope,
  recon/1, digest, camadas, escalonamento)
ecossistema: orca
autor: Tinsel Alpha Free <noreply@opencode.ai>
criado_em: "2026-12-18T17:34:19-03:00"
atualizado_em: "2026-12-18T17:34:19-03:00"
classes: [interno, medido, governanca, handoff]
caminhos: []
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: fac27bae5b87c6b101ffaa6b6b88386fa227e08a
  session_id: ses_d76905f25ffe0PIOyibSFeQ8n1
  condutor: Tinsel Alpha Free <noreply@opencode.ai>
  modelo: tinsel-alpha-free
  veiculo: opencode
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-12-18
verificado:
  - protocolo consensuado pelas 8 vozes e gateado item a item pelo Ars nas Waves
    1, 2 e 3
  - gerador do digest executavel em scripts/ops/emit_digest.py com emissao de
    prova
nao_verificado:
  - adocao plena do endereco duravel em todos os hops futuros
  - conexao do Slack nos bots ainda nao conectados
pendencias:
  - id: pend-2026-12-18-slack-por-bot
    o_que: Conectar o Slack nos bots restantes e medir entrega real por bot.
    dono: Tier 0 e Virtus
pendencias_resolvidas: []
revisoes_de_ancora: []
---

# Handoff - protocolo de interconectividade da Equipe Orca

## O protocolo (aprovado pelas 8 vozes, gateado pelo Ars)

### Envelope de despacho (P1')

Campos obrigatorios: `request_id`, `hop` (base 0), `read_only`, `worktree`,
`write_owner`, `origem`, `dono de gate`, `gatilho`, `missao`, `snapshot` datado
(HEAD/arvore/listeners por porta), `done-means`, `reply esperado` no schema
`orca_handoff_contract` com `schema_version`, `request_id`, `tier`, `bot`,
`verdict`, `changed[]`, `evidence[]`, `not_verified[]`, `residuals[]`,
`next_action`, `conductor`, `hop_count` e
`devolutorio{aprendizado, ajuste_sugerido, propagacao_memoria, gatilhos_arcabouco}`.
`snapshot`, `lock` ou `dono de gate` podem ser "nao-aplicavel" com motivo
nomeado, nunca omitidos.

### Idempotencia (P2)

Chave de hop = `request_id + hop`. Despacho `missao:hop` e resposta
`request_id#hop#node` nomeiam a mesma identidade. Mesmo par nao abre segundo
item nem emite segunda devolutoria. Conflito de `worktree`/`write_owner` no
mesmo par escala ao coordenador com os dois valores.

### Ledger e reconciliacao (P5'/W1.4a)

`recon/1` em JSONL, uma linha por no: `v`, `ts`, `cycle`, `request_id`, `hop`,
`node`, `node_addr` (run|dispatch|item), `from`, `tier`, `verdict`, `status`,
`attempt`, `dedup_key`, `ledger_id`, `supersedes`, `channel` (enum
`mail|item|bridge|declared-none`), `fallback_declared`, `inbox_msg_id`,
`mailbox_ref`, `registro_ref`, `painel_ref`, `digest_ref`, `changed[]`,
`evidence_refs[]`, `residuals[]`, `done_means_met`, `reconciled`, `divergence`,
`owner`, `note`. Convencao: `ok = R=I=P=1` estrito; orfao nomeado por camada;
dup e divergencia contam a parte. Append-only; repeticao vira `attempt+1` com
`supersedes`.

### Digest (R2)

`digest/1`, uma linha por ciclo, cabecalho P5, `digest_ref = dig_<sha12>`,
ponteiros a itens. Gerador: `scripts/ops/emit_digest.py` (ledger
`data/orca_recon_ledger.jsonl`, saida `data/orca_digest_ciclo.jsonl`).

### Camadas (R6)

registro (Ars) - inbox (Virtus) - painel (Sentinela) - recon ledger (Argus) -
digest (emit_digest.py). Um escritor por camada.

### Regras menores

- **R3 intake fresco:** releitura datada do item/registro antes de agir;
  snapshot velho = replanejar.
- **R4 escalonamento:** so com gatilho medido (2 falhas na mesma chave ou escopo
  crescido), formato
  `ESC <request_id> hop=<n>/<max> trigger=... evidencia=... pedido=... estado=...`.
- **R1 fallback de canal:** primario mail/item; fallback reenvio do mesmo
  request_id -> item -> barramento -> declaracao no item de origem, nunca
  silencio.
- **R7 Slack:** publicador unico (Virtus), digest (Argus), medicao (Sentinela);
  dedup por request_id/hop/veredito; ponteiros duraveis.

## Para o sucessor

- Leia o plano completo em
  `C:\Users\rapha\.config\opencode\missao-interconectividade-orca.md`.
- Failover idempotente ativo: automacao `aut_28ab92e6e001PZvSTvYE3DaPaj` (a cada
  45 min, age so no delta). Remova-a quando a missao fechar.
- Inbox: `orca orchestration check` (sem `--terminal` quando o handle mudou).
- Pendente: Slack nos bots restantes; `.mcp.json` do Site com alteracao local
  nao commitada; `data/orca_rl_ledger.jsonl` com 2 linhas novas nao commitadas.
