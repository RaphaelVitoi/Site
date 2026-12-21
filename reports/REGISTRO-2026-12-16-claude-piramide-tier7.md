---
id: registro-2026-12-16-claude-piramide-tier7
tipo: registro
escopo:
  Site -- Emenda a constituicao (CLAUDE.md par.0) com base nos registros da auditoria
  quinzenal 2026-12-16 e do fechamento do barramento 3ac8eccd
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-16T16:20:32-03:00"
atualizado_em: "2026-12-16T16:20:32-03:00"
commit: HEAD
classes:
  - interno
  - governanca
caminhos:
  - CLAUDE.md
  - reports/REGISTRO-2026-12-16-claude-piramide-tier7.md
verificado:
  - guards de governanca (kernel-ponteiro e agents) verdes apos a emenda
  - record_gate verde com as revisoes de ancora declaradas neste envelope
  - derivacoes conferidas no codigo (server.py 66 rotas, limiar 40 no config, failover com Idempotency-Key)
nao_verificado:
  - suite completa do Site (executa no pre-commit deste commit)
  - consumo por harnesses alheios das camadas descritas (medido aqui apenas opencode)
---

# REGISTRO 2026-12-16 — Emenda à constituição: pirâmide e tiers detalhados

Emenda ao §0 do `CLAUDE.md` do Site, por ordem direta do Tier 0, a partir
dos registros medidos (auditoria integral quinzenal de 2026-12-16 com
Erratas 1–4 e o fechamento do barramento em `3ac8eccd`). Só o §0 muda;
§§1–10 intactos, sem renumeração.

- **Tier 7 detalhado**: barramento `aiohttp.web` (66 rotas reais, não 94),
  gateway httpmesh (HTTPX titular pool 100/retry 2 → aiohttp pool 300),
  limiar de in-flight 40 arbitrado com benchmark no config, failover seguro
  com `Idempotency-Key`, LanceDB no caminho do gateway (ausente do RAG de
  produto) e FastAPI como edge do gateway — não como servidor de produto.
- **Dualidade cromática explicitada**: Orca = perna azul persistente;
  Fleuma = perna vermelha efêmera, yin do yang — mesmo vértice, sinais
  invertidos. O implemento antigo da perna azul (daemon Nexus + 20 perfis)
  foi arquivado de forma reversível; a tríade Tier 0 → CHICO → Maverick
  permanece intacta.
- **Fluxo de decisão**: descida expande execução verificada; subida comprime
  sinal com ponteiros e residuais; onde é executável (commit/push, portões)
  e onde é declaração (autoridade procedimental, sem autenticação de
  intenção) — com a exceção de overlay/fechamento direto exigindo ordem
  registrada do Tier 0 no artefato.
- **Manifesto de 20 como histórico**: `agents_manifest.json` e gerados
  `.claude/agents/*.md` em sincronia entre si, lidos só para contagem e
  pelo gerador — nenhum prompt nasce deles; a camada vigente mora nos
  substratos dos bots e no `fractal-delegation`.
