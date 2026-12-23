---
id: registro-2026-12-23-onda1-flake-v39-credenciais
tipo: registro
escopo:
  Onda 1 pos-V39 -- fix da contencao de git sob pytest-xdist e do calculo de
  pendencias vencidas no avaliador de impacto, flags de thinking/crux no CLI do
  pulso, tentativa bloqueada do experimento V39 N=10 e estado do checklist de
  credenciais.
ecossistema: site
autor: Tinsel Alpha Free <noreply@opencode.ai>
criado_em: "2026-12-23T01:30:00-03:00"
atualizado_em: "2026-12-23T01:30:00-03:00"
classes:
  - interno
  - medido
  - qualidade
caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  - tests/test_avaliar_impacto_sessao.py
  - scripts/ops/fleuma_pulse.py
  - reports/experimento-v39-thinking-level-2026-12-23.jsonl
  - memory/prompt-de-continuidade/PROMPT_CONTINUIDADE_20261222_V39.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: aa2e40ee7d350b4c26c9c8df3dc588345232deb8
  session_id: ses_d5f2b2ed1ffdfKWQ4RJiSisr7P
  condutor: Tinsel Alpha Free <noreply@opencode.ai>
  modelo: tinsel-alpha-free
  veiculo: opencode
  tier: "1"
  supervisao: assistida
  data_das_medicoes: "2026-12-23"
verificado:
  - "10/10 rodadas de `pytest -q -n auto --dist loadfile` sobre
    test_avaliar_impacto_sessao, test_record_index, test_saude_da_malha e
    test_fleuma_pulse -- 0 falhas; ruff check e format limpos nos 3 arquivos do
    Target Lock"
  - "tests/test_avaliar_impacto_sessao.py -- 3 testes passed; o novo
    test_medir_saude_e_pendencias_conta_vencidas_e_nao_orfas prova vencidas=1 e
    orfas=3 sem confundir as duas listas que coletar_pendencias devolve"
  - "V39 N=10 NAO executado -- 1 pulso sondado em low terminou FALHOU em 9,48 s
    com cascata esgotada (gemini 503 x2, openrouter 429 x2, local offline), 0
    tokens; nenhuma chamada LLM completou, logo nao mede low vs medium"
  - "FLUID_THINKING_LEVEL mantido em low (engine/fleuma_pulse.py:1472) --
    promover medium exige aprovacao na Barreira Fisica sem truncated e sem
    regressao liquida de latencia; sem rodada valida nao ha dado para decidir"
  - "sota-chrome-cockpit @ 7bc9da1fb24d72b743f6ffc8d096b814465f67ea (HEAD medido
    no repo da extensao, sem edicao)"
nao_verificado:
  - "Experimento V39 N=10 (5 low vs 5 medium) -- bloqueado por capacidade do
    provedor; retomar quando houver rodada limpa"
  - "Checklist manual Tier 0 de credenciais e multi-projeto (Onda 1.2) --
    exige Registro Windows, Cockpit 9333 e contas OpenRouter/AI Studio, fora do
    alcance do condutor"
pendencias: []
pendencias_resolvidas:
  - pend-2026-12-22-publicar-sujo
---

# Registro -- Onda 1 pos-V39 (flake, thinking level e credenciais)

## Codigo (Target Lock de 3 arquivos)

- `scripts/ops/avaliar_impacto_sessao.py`
  - `_executar_git` usa `git --no-optional-locks` com 3 tentativas e backoff curto
    (0,1 s / 0,2 s): a contencao de `.git/index.lock` sob xdist no Windows deixa de
    reprovar a suite.
  - `medir_saude_e_pendencias` lia `(abertas, vencidas)` de
    `record_gate.coletar_pendencias()`, mas o contrato do segundo item e `orfas`
    (record_gate.py:801). Agora conta `vencida` somando os itens de `abertas` e
    expoe `pendencias_orfas` separadamente -- antes, orfas apareciam como
    "vencidas" e vencidas reais ficavam invisiveis.
- `tests/test_avaliar_impacto_sessao.py`
  - Todas as assercoes existentes preservadas; os dois testes de integracao
    ganharam `@pytest.mark.xdist_group("git_raiz")` (marcador ja registrado no
    pyproject) e o teste unitario deterministico do fix de vencidas foi
    acrescentado.
- `scripts/ops/fleuma_pulse.py`
  - `--thinking-level` (low/medium/high, default `FLUID_THINKING_LEVEL`) e
    `--crux-mode` (auto/fork/deterministic, default auto) repassados a
    `run_pulse`, permitindo o experimento sem editar `engine/fleuma_pulse.py`.

## Experimento V39 (N = 10) -- bloqueado

A unica tentativa completou a cascata inteira sem uma chamada LLM bem-sucedida:
Gemini 503 (duas), OpenRouter 429 (duas) e local offline. O JSONL
`reports/experimento-v39-thinking-level-2026-12-23.jsonl` guarda a linha medida.
Sem pulso valido, a regra de decisao nao se aplica: `low` permanece e a pendencia
`pend-2026-12-22-medio-experimento` NAO foi encerrada.

## Checklist Tier 0 (Onda 1.2) -- manual, nao executado

Ativar gemini2-491810 no pool (Registro HKCU + GEMINI_PROJECT_MAP + sonda no
Cockpit 9333), remover chaves vazadas/orfas (AI Studio e OpenRouter) e cacar o
cliente zumbi que gera 400 BadRequest. Tudo exige acesso que o condutor nao tem;
segue com o Tier 0.

## Publicacao

O conjunto sujo declarado em `pend-2026-12-22-publicar-sujo` esta publicado: a
arvore do Site esta limpa em `aa2e40ee` e os arquivos listados tem o ultimo toque
registrado em `3372287a`.
