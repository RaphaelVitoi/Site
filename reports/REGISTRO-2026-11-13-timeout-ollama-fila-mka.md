---
id: registro-2026-11-13-timeout-ollama-fila-mka
tipo: registro
escopo:
  Site -- Correção do sock_read do cliente Ollama em engine/gemma_server.py
  (90s->240s, env SOTA_OLLAMA_SOCK_READ) após SocketTimeoutError sob fila do
  benchmark MKA
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <devin@cognition.ai>
criado_em: "2026-11-13T19:15:00-03:00"
atualizado_em: "2026-11-13T19:15:00-03:00"
commit: HEAD
classes: [interno, medido, engine, ollama, benchmark, mka]
caminhos:
  - engine/gemma_server.py
  - reports/REGISTRO-2026-11-13-timeout-ollama-fila-mka.md
config_medida:
  congelada_em: "2026-11-13"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: "3.14.9"
  so: Windows
  session_id: 008d56c0-057e-4e0f-8977-d947d396834a
  session_started_at: "2026-11-13T18:30:00-03:00"
  condutor: Devin (SWE-2 Flash) <devin@cognition.ai>
  modelo: swe-2-flash
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-11-13
verificado:
  - "ast.parse OK em engine/gemma_server.py antes e depois de ruff format"
  - "ruff format aplicado; diff final cirúrgico: apenas o bloco _OLLAMA_TIMEOUT"
  - "servidor reiniciado em http://127.0.0.1:17043; /health retorna status ok"
  - "causa raiz confirmada no log uvicorn: SocketTimeoutError em _stream_local
    durante fila do MKA --all (gemma4:e4b)"
nao_verificado:
  - "comportamento sob fila >240s (limite superior do novo sock_read)"
  - "métrica de latência pós-fix em produção com MKA ainda em execução"
---

# Registro — Timeout do cliente Ollama sob fila (MKA)

## Fato

`engine/gemma_server.py` usava `_OLLAMA_TIMEOUT(sock_read=90s)`. Sob contenção
do benchmark MKA (`gemma4:e4b` processando requests de minutos no Ollama),
requests enfileiradas do gateway :17043 morriam em `SocketTimeoutError` — o
daemon segura a conexão em silêncio durante a fila e 90 s foi calibrado para
Ollama ocioso.

## Correção

`sock_read` 90→240 s (default), configurável via `SOTA_OLLAMA_SOCK_READ`.
`total=600 s` inalterado; stall real continua cortado muito antes do teto.
Servidor reiniciado em `http://127.0.0.1:17043` (`/health` ok).

## Evidência

Log uvicorn colado pelo Tier 0: `SocketTimeoutError` em `_stream_local` para
`e2b`, latências `openai_chat_completions` de 92–120 s (sucesso, não erro).
