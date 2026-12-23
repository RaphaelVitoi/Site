---
id: registro-2026-12-22-fleuma-cadeia-e-paralelismo
tipo: registro
escopo:
  Equipe Fleuma -- cadeia de nos, reasoning vs output, contexto cacheado e
  execucao de pulsos paralelos
ecossistema: site
autor: Tinsel Alpha Free <noreply@opencode.ai>
criado_em: "2026-12-22T20:10:00-03:00"
atualizado_em: "2026-12-22T20:10:00-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - governanca
caminhos:
  - engine/fleuma_pulse.py
  - llm/client.py
  - tests/test_fleuma_pulse.py
  - tests/test_fleuma_mcp_server_rastro.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: aa79b9b3
  session_id: ses_d62c41f48ffejmm5HilfW641bu
  condutor: Tinsel Alpha Free <noreply@opencode.ai>
  modelo: subq-savant-1.4-free
  veiculo: opencode
  tier: "1"
  supervisao: assistida
  data_das_medicoes: "2026-12-22"
verificado:
  - "Cadeia medida por no (gemini-3.5-flash-lite, thinking MEDIUM), com tetos
    corrigidos: phlegma entrada=141 raciocinio=447 saida=65; scintilla
    189/423/98; acies 259/727/196; cauter 421/0/109; uso consolidado da saida do
    pulso {entrada 1010, saida 468, cache 0, cache_pct 0.0}."
  - "Defeito 1 corrigido: o transporte Gemini concatenava as thought parts ao
    texto; agora partes com thought=True sao descartadas (llm/client.py)."
  - "Defeito 2 corrigido: prova executada com cache de bytecode persistente
    servia .pyc velho (diff correto reprovado); agora cada prova usa prefixo
    descartavel e PYTHONDONTWRITEBYTECODE=1."
  - "Defeito 3 corrigido: NODE_MAX_TOKENS somava com os tokens de pensamento
    (phlegma 400 com 382 gastos em raciocinio truncava o JSON); tetos elevados
    (2048/2048/3072/8192/2048/2048)."
  - "Roster: os 6 papeis da Fleuma em gemini-3.5-flash-lite, thinking MEDIUM; o
    modelo local e o ultimo degrau (consome GPU/RAM/latencia)."
  - "Pulsos paralelos em 3 repos disjuntos: parede 22,7 s vs soma serial 49,7 s
    = 2,19x; os 3 terminaram FALHOU por causas distintas (prova vermelha na
    incisao; HTTP 429 de quota; HTTP 503 de alta demanda)."
  - "google-genai 3.12.0 instalado declara o extra aiohttp
    (aiohttp>=3.10.11,<4); o Site tem aiohttp 3.14.5, httpx 0.29.0 e httpx2
    2.16.2."
nao_verificado:
  - "Nenhuma execucao completa terminou em SUCESSO: resta uma rodada limpa
    quando houver capacidade do provedor."
  - "O ganho de ate 6x do google-genai[aiohttp] sobre httpx em 1.000 chamadas
    concorrentes nao foi verificado (busca web indisponivel nesta sessao)."
  - "O cache implicito do Gemini nao foi exercitado com hit: os prefixos por no
    sao distintos e menores que o minimo de 4.096 tokens (cache medido = 0 em
    todos os nos)."
pendencias:
  - id: pend-2026-12-22-medio-experimento
    o_que:
      Rodada limpa completa do pulso em MEDIUM quando houver capacidade, e
      decisao de manter MEDIUM nos 6 papeis.
    dono: Tier 0
pendencias_resolvidas: []
---

# Fleuma: cadeia de nós, reasoning vs output e pulsos paralelos (2026-12-22)

## Medido

Roster inteiro em `gemini-3.5-flash-lite` com thinking MEDIUM. A cadeia foi
instrumentada por nó (entrada / raciocínio / saída) e o resultado consolidado
passou a sair na saída do pulso (`uso`, com `cache_pct`).

| Nó        | Entrada | Raciocínio | Saída | Desfecho                |
| :-------- | ------: | ---------: | ----: | :---------------------- |
| phlegma   |     141 |        447 |    65 | JSON válido             |
| scintilla |     189 |        423 |    98 | JSON válido             |
| acies     |     259 |        727 |   196 | JSON válido             |
| cauter    |     421 |          0 |   109 | JSON válido             |
| crux      |       — |          — |     — | HTTP 503 (alta demanda) |

## Defeitos encontrados e corrigidos no ciclo

1. **Thought parts no texto**: o transporte concatenava o raciocínio à resposta
   e corrompia o JSON. Corrigido descartando `thought=True`.
2. **Cache de bytecode persistente**: um `.pyc` de mesmo tamanho/segundo fazia a
   prova medir o código velho (o diff tentado era a correção certa, reprovada).
   Corrigido com prefixo descartável por prova e `PYTHONDONTWRITEBYTECODE=1`.
3. **Teto de tokens vs raciocínio**: o `maxOutputTokens` inclui os tokens de
   pensamento; com teto justo o JSON saía truncado. Tetos elevados por nó.

## Níveis de raciocínio (doc oficial)

`gemini-3.5-flash-lite`: minimal, low, medium, high (default minimal).
`gemini-3.8-flash`: low, medium, high (default medium).

## Pulsos paralelos

3 pulsos concorrentes em repos disjuntos: **2,19×** de ganho de parede. O lock é
por raiz de repositório, então paralelismo seguro é sobre alvos disjuntos. Os
gargalos medidos hoje são a capacidade do provedor (429/503) e a precisão da
incisão, não a orquestração.

## Pulso Fluido V39 (`Phlegma` Sístole/Diástole + _Prefix-Forking_)

Fechamento medido em 2026-12-22 sobre a âncora imutável P0 (`systemInstruction`
= cânone das 6 lentes + Target Lock em ordem lexicográfica).

- **Chamadas HTTP:** `6 → 2` no `fork` (Sístole + Diástole bifurcada) e `1` na
  via seca; `Crux` bifurcado sem histórico nem `thoughtSignature` da Ida; em
  aborto/rollback o fechamento é determinístico (`0` chamadas extras de Cinis).
- **Correções no cliente/pool:** truncamento por CoT/teto nomeado
  (`truncated=True`) em Gemini, OpenRouter e Local, sem `pool.mark_failure()` em
  chave saudável e com curto-circuito do tier; `sticky_key` (`prefer_key`)
  corrigido contra duplo hash de `sha8`; `SCHEMA_PHLEGMA_UNIFICADO` +
  `maxOutputTokens=6144` + `thinkingLevel` constante entre Ida, Reparo e Volta.
- **Medição viva** (`gemini-3.5-flash-lite`, `P0 = 31.913 chars`,
  `key_sha8 = a35fb5d8`, `crux_mode="fork"`): `verdict=SUCESSO`, `7.541,2 ms`
  totais. `phlegma:ida` `2.322,1 ms` / `10.930` in / `460` out / `0` thought /
  `STOP`; `crux:prova_deterministica` `2.911,9 ms`; `phlegma:volta` `2.292,1 ms`
  / `11.126` in / `197` out / `0` thought / `STOP`.
- **Isolamento empírico de KV Cache implícito:** chamadas idênticas (mesmo P0,
  schema, `maxOutputTokens`, `thinkingLevel` e `sticky_key`) reaproveitaram
  `8.849/10.789` = **`82,0%`**; trocando apenas `contents[0]` (`FASE=IDA` →
  `FASE=VOLTA`), com `generationConfig` bit-a-bit idêntico, o hit foi
  **`0,0%`**. `responseSchema` fica refutado como causa; hipótese futura
  registrada: no `3.5-flash-lite` o matching do cache inclui o prefixo de
  `contents[0]`.

## Pool e cliente: multi-projeto, 400 seletivo e spillover (2026-12-22)

- **Multi-projeto GCP por chave:** `GEMINI_PROJECT_MAP` (JSON variável/sha8 →
  projeto) resolve `project_id` por chave AI Studio; sem mapa, cai no default
  `projects/913870412920`. Teste hermético com `projects/111` e `projects/222`:
  429 de projeto em A bloqueia só 111 e a chave B conclui no tier Gemini, sem
  acionar OpenRouter.
- **Regressão de projeto único:** 2 chaves no mesmo projeto → exatamente 1
  tentativa HTTP no Gemini e pivô para o próximo tier.
- **`400 API_KEY_INVALID` seletivo:** revoga a chave (`is_revoked`) apenas com
  marcador explícito (`API_KEY_INVALID` / `API key not valid` /
  `API key expired`); `400` genérico de payload não revoga.
- **Conta OpenRouter única:** `openrouter:default` em `project_id` de todas as
  chaves OpenRouter; `402` ou `429` de cota da conta acionam cooldown de conta
  (medido: 1 tentativa HTTP e pivô de tier), enquanto `401/403` e limite por
  chave rotacionam apenas a chave afetada.
- **Spillover OpenRouter:** T1→[T2,T3,T4], T2→[T3,T4,T1], T3→[T4,T2,T1],
  T4→[T3,T2,T1]; dedicadas (`ANTIGRAVITY`/`DEVIN`/`HERMES`) fora do automático.
