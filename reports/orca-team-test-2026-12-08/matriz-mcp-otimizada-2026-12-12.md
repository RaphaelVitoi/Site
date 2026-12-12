---
id: registro-2026-12-12-matriz-mcp-otimizada
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T12:14:00-03:00
commit: 12c25687
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - "reports/orca-team-test-2026-12-08/matriz-mcp-otimizada-2026-12-12.md"
  - "~/.orca/bots/virtus/memory/mcp-architecture.md"
verificado:
  - "matriz viva antes/depois via orca bot tools --json nos 7 bots (problems={}
    nos dois estados); 16/16 operacoes tools add/rm com rc=0; probe final
    identico ao desenho (Virtus 12, Ars 5, Artifex 5, Argus 7, Sentinela 5,
    Aeris 3, Kunstwollen 8)"
  - "endpoints locais dos adds verificados por initialize HTTP 200 antes da
    aplicacao: grepai, exa e mcp-toolbox-for-databases no gateway :8933 e
    playwright em :8931"
  - "rota gateway :8933/servers/context7/mcp retornou 404 no initialize e
    context7 nao consta no /status do gateway (9 servidores listados) — medido
    em 2026-12-12"
  - "7 agentes em estado done apos a aplicacao; guardrail de uma linha aplicado
    no SOUL dos 7 bots com a linha-padrao do Never preservada (reparada e
    relida)"
nao_verificado:
  - "invocacao real por botxferramenta pos-otimizacao (calibracao por uso e
    passo seguinte sobre esta base; nao foi criterio desta otimizacao por
    desenho)"
  - "URL/forma exata de re-attach dos remotos signed-in removidos (as entradas
    nao exposam URL — registro por nome no catalogo do Orca)"
  - "destino real das entradas context7 de Virtus/Artifex/Argus (sem URL
    exposta; se apontam ao gateway, estao falso-verdes — restauracao do gateway
    e residuo nomeado)"
---

# Matriz MCP otimizada por função — equipe Orca (2026-12-12)

**Decisão:** Tier 0 delegou a otimização ao Tier 1 ("faça a otimização com base
sua expectativa; pode, adapte — funcionalidade e design"). Executada pelo Tier 1
direto sobre o runtime Orca 1.4.308 (sem cerimônia de delegação — é configuração
de superfície, não missão de equipe). Critério: **desenho por função**, não
contagem de uso — calibrar por invocação real é o passo seguinte, sobre a base
já coerente.

## Princípios aplicados

1. **Hub de escrita é a Virtus** (fractal-delegation §7, canônico): remotos de
   escrita (banco, deploy, automação) concentrados nela, executados sob ordem
   registrada. Recurso disponível no ecossistema ≠ distribuído a todos.
2. **Separação de deveres:** quem verifica (Ars), valida (Sentinela), coleta
   (Aeris) ou explora (Argus) não recebe superfície de escrita — evidência
   externa chega via hub, e a independência do canal é o que dá valor ao
   veredito.
3. **Criador mantém superfície ampla e guardrailada** (Kunstwollen): produzir e
   publicar é a função dele; a linha do SOUL dele (escrita externa só sob ordem
   expressa na thread) é o desenho correto para esse papel.
4. **Locais sempre pelo compartilhado** (gateway `:8933`, Playwright `:8931`) —
   nunca instância stdio por bot.

## Antes → depois (medido via `orca bot tools`, problems={} nos 7 nos dois estados)

| Bot          | Antes | Depois | Mudança                                                                             |
| :----------- | ----: | -----: | :---------------------------------------------------------------------------------- |
| Virtus (hub) |    12 |     12 | nenhuma — hub completo                                                              |
| Ars          |     6 |  **5** | −supabase                                                                           |
| Artifex      |     7 |  **5** | −neon, −netlify (sentry fica: leitura diagnóstica)                                  |
| Argus        |     7 |  **7** | −composio, +playwright                                                              |
| Sentinela    |     6 |  **5** | −netlify                                                                            |
| Aeris        |     8 |  **3** | −sentry, −vercel, −netlify, −context7, −supabase, −neon; +mcp-toolbox-for-databases |
| Kunstwollen  |     5 |  **8** | +grepai, +exa, +playwright                                                          |

Total de atribuições: 51 → 45. Matriz final e racional por papel em
`~/.orca/bots/virtus/memory/mcp-architecture.md` (addendum 2026-12-12).

**Por papel, em uma linha cada:**

- **Ars:** verifier com Supabase gravável era conflito estrutural — restaurado o
  desenho canônico de 2026-12-08 (5 canais próprios de evidência, zero escrita).
- **Artifex:** executor não precisa de DB/deploy próprios por padrão; escrita
  remota via Virtus sob ordem do hop. Sentry (leitura de erro em produção) é
  ferramenta diagnóstica do executor — fica.
- **Argus:** scout somente-leitura não carrega plataforma de automação
  executável (composio); ganha playwright — evidência visual/bruta com o kit
  completo de observação.
- **Sentinela:** validadora não deploya; preview é validado por URL via browser
  tools. context7 **signed-in direto fica** — ver achado abaixo.
- **Aeris:** maior desvio corrigido — coletor (SOUL: "só lê artefatos") tinha
  deploy (vercel/netlify) e escrita em dois bancos. Fica com o kit funcional do
  papel: grepai + icm + mcp-toolbox (SELECTs pré-definidos, leitura por desenho)
  como substituto seguro dos DBs remotos.
- **Kunstwollen:** criador/analista preditivo estava sub-provisionado nos canais
  locais — ganha grepai (leitura de código/diffs), exa (sinais externos
  prospectivos) e playwright (QA de renderização do que cria).

## Escada de tratamento (registro prévio às remoções)

Nenhum elemento foi excluído (degrau 5 é do Tier 0 e não foi exercido): remoções
= **arquivar a atribuição** ao bot, reversível por `orca bot tools add/connect`
pelo nome no catálogo — nada foi apagado de serviço, disco ou conta; concessões
OAuth não foram tocadas. Adições = **melhorar** (degrau 2) com endpoints locais
verificados por `initialize` HTTP 200 antes do add (grepai, exa, mcp-toolbox no
gateway; playwright :8931).

## Achado colateral: rota gateway do context7 morta (404)

`POST http://127.0.0.1:8933/servers/context7/mcp` (initialize) retornou **404**
nesta data; o `/status` do gateway lista 9 servidores e context7 não está entre
eles. As entradas `context7` de Virtus/Artifex/Argus não expõem URL nem signIn —
se apontam ao gateway (como registra o addendum de 2026-12-08 em
`mcp-architecture.md`), estão **falso-verdes** (problems={} com endpoint morto).
Por isso a Sentinela **não** foi migrada ao gateway: o context7 signed-in direto
dela é hoje o canal de docs que funciona, junto ao do Kunstwollen.

**Resíduo nomeado (fila de higienização, não executado aqui):** restaurar o
servidor context7 no gateway ou migrar Virtus/Artifex/Argus ao direto signed-in
— decisão de infraestrutura do gateway, fora do escopo desta otimização de
alocação.

## Guardrails de SOUL

Uma linha no `## Never` de cada bot, espelhando a matriz (hub só sob ordem; Ars
sem escrita; Artifex via hub; Argus sem automação; Sentinela valida por URL;
Aeris read-only com toolbox; Virtus hub). No Kunstwollen, o Composio entrou na
enumeração do guardrail já existente. Nenhuma outra linha foi tocada (uma
substituição acidental da linha-padrão em 5 SOULs foi detectada e reparada antes
da verificação final).

## Verificação

- 16/16 operações `tools add/rm` com rc=0.
- Probe final: matriz exatamente como desenhada; `problems={}` nos 7 bots.
- 7 agentes em estado `done` pós-aplicação.
- Endpoints dos adds verificados vivos (initialize 200) antes da aplicação.

## Não verificado

- Invocação real por bot×ferramenta pós-otimização (a calibração por uso das
  próximas sprints mede sobre esta base; não foi o critério desta poda).
- URL/forma exata de re-attach dos remotos signed-in removidos (as entradas não
  expõem URL — registro por nome no catálogo do Orca).
- Para onde apontam as entradas context7 de Virtus/Artifex/Argus (sem URL
  exposta; a rota gateway equivalente está morta — ver achado).
