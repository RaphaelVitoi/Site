---
id: handoff-2026-12-07-auditoria-integral-e-correcoes
tipo: handoff
escopo: >-
  Site e raiz multiprojeto -- auditoria integral de governanca, documentacao,
  configuracoes, dependencias, roteamento de modelos, wiring backend/frontend e
  malha agentica, seguida da correcao dos portoes medidos, da realocacao da
  classe VERIFICACAO e da sincronizacao de manifests.
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T21:30:00-03:00"
atualizado_em: "2026-12-07T21:30:00-03:00"
commit: HEAD
classes: [interno, governanca, medido]
config_medida:
  sistema: "Windows (win32)"
  harness: "OpenCode"
  modelo: "tinsel-alpha-free"
  medido_em: "2026-12-07T21:30:00-03:00"
verificado:
  - "Ruff: 0 erros; 828 arquivos ja formatados (antes: 3 erros em
    tests/test_autonomy_scope_adapters.py)"
  - "Pyright: 0 erros, 0 warnings (antes: 2 erros em agents/execution.py)"
  - "TypeScript pelo comando exato do CI (npm run typecheck): 0 erros (antes: 2
    em biblioteca/page.tsx)"
  - "Jest: 124/124 suites e 805/805 testes (antes: 1 suite falhando por ESM de
    next-auth/react, com copy desatualizada escondida atras dela)"
  - "ESLint, Prettier (arquivos alterados) e Markdownlint (arquivos alterados):
    limpos"
  - "Suite Python integral via scripts/ops/suite_verde.py: verde e selada para a
    arvore d0731b61, cobertura 70,64% (piso 60)"
  - "Apos o sync das dependencias: 24 testes dirigidos verdes (requirements,
    pisos de runtime e config de editor) e uv lock --check exit 0"
  - "requirements.txt x [project.dependencies]: 46 = 46, zero divergencia
    (tests/test_requirements_sync.py)"
  - "Pools OpenRouter: 32 valores unicos (T1=5, T2=10, T3=5, T4=5, 7
    dedicadas/multimodais), score 80 em todas, zero bloqueadas, zero revogadas;
    nomes espelhados HKCU==HKLM"
  - "Runtime vivo: /health 200 com 19 agentes; paridade de rotas 55 paginas / 39
    APIs / 13 redirects"
nao_verificado:
  - "Suite integral com as versoes novas materializadas: o pre-commit desta
    operacao a executa; falha ali impede este handoff de ser publicado"
  - "frontend/Dockerfile com npm ci sem lockfile no contexto ./frontend
    permanece P0: exige ciclo medido com Docker, ausente no host"
  - "Build Next de producao, Playwright visual/qualidade, bundle budget,
    cwv_gate.ps1, builds Docker, deploy e chamadas reais a provedores nao
    executados"
  - "Validacao HTTP individual de cada chave nao executada; o inventario vem do
    Registro e da telemetria local"
  - "AUTH_SECRET ainda sem fonte no Registro; consolidacao pendente de janela do
    operador"
  - "Feedback de calibracao desta sessao: nenhum score numerico fornecido pelo
    Tier 0; nenhum evento criado -- elogio nao e nota"
---

# HANDOFF 2026-12-07 -- Auditoria integral, correcoes e realocacao de VERIFICACAO

## Estado inicial e proposito

Auditoria integral pedida pelo Tier 0 sobre governanca, fundamentos canonicos
(COSMOVISAO e CLAUDE.md), documentacao, indices, memoria, configuracoes,
dependencias, engines, roteamento, wiring backend/frontend e malha agentica. O
fechamento entrega as correcoes que puderam ser medidas, preservando o que
depende de decisao soberana ou de um ciclo de medicao que o host nao permite.

Ponto de partida: HEAD f55e2299, arvore limpa, marcador de suite valido para a
arvore 89ee038e.

## Correcoes aplicadas

| Fronteira                                   | Defeito medido                                                        | Correcao                                                                                 |
| :------------------------------------------ | :-------------------------------------------------------------------- | :--------------------------------------------------------------------------------------- |
| agents/execution.py                         | dict[str, float] recebia str; object passado a SubagentMissionRequest | anotacao dict[str, float \\                                                              | str] nos 3 pontos e cast no call site |
| tests/test_autonomy_scope_adapters.py       | import duplicado e parametrize em string                              | import unico e tupla                                                                     |
| biblioteca/page.tsx                         | LibraryCategory nao importado; catalogo orfao                         | import do tipo e remocao do orfao                                                        |
| ArticleShell.tsx                            | prop opcional presente com undefined sob exactOptionalPropertyTypes   | spread condicional                                                                       |
| app-resilience.test.tsx                     | ESM de next-auth/react, usePathname nulo e copy desatualizada         | mocks e assercoes alinhadas ao componente atual                                          |
| Dockerfile                                  | COPY math de diretorio inexistente                                    | linha removida                                                                           |
| frontend/Dockerfile                         | standalone do Next herdava .env do app                                | runner apaga os .env antes de USER node                                                  |
| .dockerignore                               | padroes da raiz nao cobriam subdiretorios                             | **/node_modules, **/.next, _*/.env*, \**/dist-workers, \**/_.tsbuildinfo, **/**pycache** |
| docker-compose.yml                          | AUTH_SECRET_FILE sem leitor e mount tasks.db fora da fila real        | AUTH_SECRET/AUTH_URL por ambiente; mount removido                                        |
| .github/workflows/sota-ci.yml               | contagens em prosa desatualizadas                                     | numeros removidos; o comando e a fonte                                                   |
| README.md                                   | 49 paginas                                                            | 55 (paridade medida)                                                                     |
| governance/KERNEL.md                        | autonomy.json declarado nunca versionado                              | correcao datada: rastreado desde 2026-12-03 (861907dc)                                   |
| docs/MCP_ECOSYSTEM_TOPOLOGY_2026.md         | retrato historico lido como estado atual                              | nota de vigencia apontando para a raiz multiprojeto                                      |
| llm/routing_policy.py                       | conflito citava claude-sonnet-5; Faixa.GRATUITA x texto pago          | 5.5 e semantica do free tier explicitada                                                 |
| llm/model_registry.py                       | alias auto-referente                                                  | nota corrigida                                                                           |
| tests/test_servico_de_arquivo_2026_09_30.py | guarda exigia secret de arquivo no compose                            | guarda revisada: se existir, continua obrigado a estar bloqueado                         |
| pyproject.toml, requirements.txt, uv.lock   | pisos antigos de uvicorn, laya, hypothesis e schemathesis             | 0.56.0, 0.5.13, 6.170.33 e 4.35.2; lock re-resolvido e conferido                         |
| nucleo compartilhado (raiz multiprojeto)    | declarava 32 chaves (6+6+10+10)                                       | 25 chaves (5+10+5+5), espelhadas HKCU/HKLM, conforme o Registro medido                   |

## Roteamento -- a decisao e os numeros

VERIFICACAO passou de gemini-3.8-flash para gemini-3.5-flash-lite como primario,
mantendo o 3.8 como segundo degrau e Gemini 4 Argon como escalonamento. Medido
em queue/tasks.db (dezembro/2026): o 3.8 teve 102 tentativas, 75 HTTP 429, 15
HTTP 5xx e 12 sucessos (11,8%), contra teto de 50 RPD na cota livre; o
3.5-flash-lite teve 120/120 sucessos e 2.000 RPD. A contagem de modelos
distintos no caminho quente caiu de 6 para 5, registrada em
data/ESTADO_DE_ROTEAMENTO.json como consolidacao deliberada, nao colapso -- o
detector continua comparando o declarado com o medido.

## Dependencias

Upgrade verificado numa worktree descartavel com venv propria, sem tocar no
ambiente vivo: 76 testes dirigidos verdes com as versoes novas e 76 com as
antigas. Aplicado depois ao pyproject, ao requirements.txt e ao uv.lock.

## Pools de chaves (paridade e saude)

| Pool                    | Valores unicos | Score | Bloqueadas | Revogadas |
| :---------------------- | -------------: | ----: | ---------: | --------: |
| OpenRouter Tier 1       |              5 |    80 |          0 |         0 |
| OpenRouter Tier 2       |             10 |    80 |          0 |         0 |
| OpenRouter Tier 3       |              5 |    80 |          0 |         0 |
| OpenRouter Tier 4       |              5 |    80 |          0 |         0 |
| Dedicadas e multimodais |              7 |    80 |          0 |         0 |

Todos os nomes de pool existem em HKCU e HKLM com o mesmo valor (medido). Gemini
texto: 5 valores distintos em 11 nomes (aliases declarados). Decision: 3. A cota
Google e por projeto; a OpenRouter e por chave -- a rotacao entrega resiliencia,
nao throughput.

## Avaliacao de impacto (proxy, com ressalva)

Tabela produzida por scripts/ops/avaliar_impacto_sessao.py. **Ressalva medida:**
a janela de 12 h incorpora 5 commits anteriores a esta sessao (b77219d4,
728784b0, 434cc97c, 51a44b20, f55e2299), entao os numeros de entrega e o indice
ROI nao sao atribuiveis integralmente a este trabalho.

| Dimensao            |  Antes | Depois |  Delta | Direcao | Peso |
| :------------------ | -----: | -----: | -----: | :------ | ---: |
| pendencias_abertas  |    0.0 |    3.0 |    3.0 | piorou  |    3 |
| economia_tokens_pct |  40.56 |  40.56 |    0.0 | estavel |    2 |
| latencia_s1_ms      | 0.0739 | 0.0991 | 0.0252 | piorou  |    2 |
| ttfb_ms             |  86.06 | 105.71 |  19.65 | piorou  |    2 |
| taxa_resolucao_pct  |  100.0 |  100.0 |    0.0 | estavel |    1 |

| Eixo       | Nivel | Evidencia                                                         |
| :--------- | :---- | :---------------------------------------------------------------- |
| entrega    | ALTO  | 5 commits, 181 arquivos, +10289/-6095 linhas (janela contaminada) |
| governanca | MEDIO | 3 pendencias abertas, 0 vencidas                                  |
| eficiencia | ALTO  | poda -40.56%, S1 0.099 ms                                         |
| qualidade  | ALTO  | APROVADO=True, TTFB 105.71 ms                                     |

Indice ROI qualitativo: **-0.07 (negativo)** -- proxy de janela, nao veredito
desta sessao.

## Pendencias abertas e proximo passo

1. **P0 de deploy:** frontend/Dockerfile sem lockfile no contexto ./frontend. O
   lock e o da raiz. Correcao recomendada: contexto na raiz, npm ci no monorepo,
   build por workspace, runner copiando frontend/.next/standalone e CMD node
   frontend/server.js (estrutura medida). Exige Docker para medir.
2. **Segredos:** API_SECRET_TOKEN existe no Registro sob o nome SOTA_SITE_TOKEN,
   mas AUTH_SECRET nao esta no Registro sob nenhum nome. Ha tres valores
   distintos de AUTH_SECRET em .env, _env.ps1, frontend/.env e
   frontend/.env.local; o de frontend/.env e igual ao token do site. Consolidar
   e rotacionar exige o operador. Nada foi apagado.
3. **Drift de versao:** .venv 3.14.9 x CI 3.12/3.13 x Docker 3.12 x Pyright
   3.12.
4. **Duas entradas de cognicao:** llm/orchestrator.py e engine/llm_api.py (esta
   em @gemma4 via engine/cognitive.py); unificar e refactor grande.
5. **Telemetria:** keys_last_audit no banco e de 2026-09-25; o Registro e o
   inventario vivo.
6. **Calibracao:** portao aberto com 3 sessoes elegiveis; nenhuma nota desta
   sessao foi fornecida, entao nenhum evento foi criado.

## Publicacao

Commit unico no Site com Assinatura individual e push para origin/master sob
demanda explicita do Tier 0; a correcao do nucleo compartilhado segue em commit
proprio no repositorio da raiz multiprojeto.
