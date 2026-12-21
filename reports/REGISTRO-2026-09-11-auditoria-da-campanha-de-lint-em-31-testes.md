---
id: registro-2026-09-11-auditoria-da-campanha-de-lint-em-31-testes
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: claude-code@claude-opus-5
criado_em: '2026-09-11T15:05:00-03:00'
classes:
  - interno
  - medido
  - lint
caminhos:
  - tests/test_adapters_anthropic_http.py
  - llm/free_router.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  baseline_head: c989ad2562d07e66b48a41d06e95465228f88480
  google_genai: 2.6.0
verificado:
  - 'Suite completa apos a auditoria: 1086 testes passando, 1 pulado com motivo declarado, portao
    de qualidade com 0 erros e 0 warnings.'
  - 'llm/free_router.py: a campanha trocara types.ThinkingConfig(thinking_level=...) por dicionario
    cru. Medido no google-genai 2.6.0 instalado -- ThinkingConfig TEM o campo thinking_level, as
    duas formas produzem o mesmo objeto, e as duas rejeitam chave errada com ValidationError. A
    troca nao consertava TypeError algum: era neutra. Revertida por ser injustificada e por destoar
    do types.GenerateContentConfig da mesma linha.'
  - 'tests/test_adapters_anthropic_http.py: duas assercoes `assert headers == {}` viraram
    `assert not headers`. Esta foi a unica alteracao da campanha com perda de poder de deteccao --
    `not headers` tambem passa para None, [], "" e 0. Revertidas.'
  - 'Os 15 comentarios `# pylint: disable` foram examinados um a um e mantidos: sao falsos positivos
    conhecidos do pylint sobre idioma de pytest, nao contorno de portao.'
  - 'Imports locais promovidos ao topo (PLC0415): verifiquei o risco real -- import local em teste
    as vezes e deliberado, para controlar o momento do import depois de monkeypatch. Nao se aplica
    aqui, porque os modulos promovidos ja eram importados no topo dos mesmos arquivos.'
  - 'tests/test_governanca_agents.py estava fora do formato do ruff e bloqueou o commit. Formatado,
    e a AST comparada antes e depois e identica: a unica diferenca e uma linha em branco apos
    docstring.'
nao_verificado:
  - 'Nao reexecutei a suite sob a versao anterior dos 31 arquivos para comparar cobertura linha a
    linha. A verificacao e de aprovacao e de leitura do diff inteiro, nao de equivalencia de
    cobertura.'
  - 'Nao medi o efeito dos `# pylint: disable` no relatorio do pylint em CI: o portao local nao
    executa pylint, so ruff. A avaliacao deles e por leitura do idioma, nao por execucao.'
referencias_nao_resolviveis:
  - llm/free_router.py
---

# Auditoria da campanha de lint em 31 testes e 1 arquivo de producao

## 1. O que havia

A arvore do `Site` tinha 33 arquivos modificados e nao commitados, deixados por
uma campanha de lint anterior: 31 testes, `tools/hybrid_router/test_hybrid_router.py`
e -- o unico que importava de verdade -- `llm/free_router.py`, codigo de producao.

A regra que orientou a auditoria: **suite verde com a mudanca nao prova que a
mudanca e boa.** Prova que nada quebrou. Enfraquecer uma assercao tambem deixa a
suite verde, e e exatamente o que aconteceu em dois pontos.

## 2. Mantido, por ser correto

| Classe | Ocorrencias | Por que fica |
| :--- | ---: | :--- |
| `# pylint: disable` no topo | 15 | falso positivo conhecido em idioma de pytest |
| Import local promovido ao topo | 11 | os modulos ja eram importados no topo do mesmo arquivo |
| `from __future__ import annotations` | 3 | nenhum teste inspeciona anotacao em runtime |
| Renomeacao `nA` -> `node_a` | 1 arquivo | mesmos valores, mesma ordem, mesmas assercoes |
| Formatacao do ruff | 2 | AST comparada, identica |

Os `disable` merecem nota, porque **parecem** contorno de portao e nao sao.
`redefined-outer-name` e literalmente como fixture de pytest funciona: a funcao
recebe um parametro com o nome da fixture, que existe no escopo do modulo.
`protected-access` e o proposito declarado destes testes, que exercitam internals.
`unsubscriptable-object` sobre `model_fields[...]` e falso positivo do pylint em
pydantic, e ficou inline, estreito. Silenciar ruido conhecido de linter nao e o
mesmo que passar por cima de um portao que reprovou.

O caso dos imports exigiu medicao e nao leitura. Import local dentro de funcao de
teste **as vezes e deliberado**, para adiar o import ate depois de um `monkeypatch`
em `sys.path` ou em variavel de ambiente; promove-lo ao topo quebraria o teste de
forma sutil. Verifiquei arquivo a arquivo: nos 11 casos, o modulo promovido ja
constava do topo do mesmo arquivo. Nao havia adiamento a preservar.

## 3. Revertido

### 3.1 `llm/free_router.py` -- o unico arquivo de producao

A campanha trocou um objeto tipado do SDK por dicionario cru:

```
- cfg_kwargs["thinking_config"] = types.ThinkingConfig(thinking_level=thinking_level)
+ cfg_kwargs["thinking_config"] = {"thinking_level": thinking_level}
```

A hipotese obvia era que `ThinkingConfig` nao aceitasse `thinking_level` na versao
instalada, e o dicionario fosse contorno de `TypeError`. **Medi, e nao era.** No
`google-genai` 2.6.0 o campo existe, as duas formas produzem o mesmo
`ThinkingConfig(thinking_level=<ThinkingLevel.LOW>)`, e as duas rejeitam chave
errada com `ValidationError` -- pydantic coage o dicionario e valida igual.

Ou seja: neutra. Sem teste que a exigisse, sem justificativa, e destoando do
`types.GenerateContentConfig` da mesma linha. **Mudanca neutra e injustificada em
codigo de producao volta ao estado commitado.**

### 3.2 Duas assercoes que perderam precisao

```
- assert headers == {}
+ assert not headers
```

Um dos dois testes se chama `test_modelo_sem_beta_nao_inventa_header`. Ele existe
para fixar que o adaptador devolve **dicionario vazio**. A versao nova passa
tambem se o adaptador devolver `None`, `[]`, `""` ou `0` -- o teste deixaria de
detectar uma mudanca de contrato de retorno.

A regra de truthiness implicita esta certa em fluxo de controle e **errada em
assercao**, cujo proposito e ser exata. Foi a unica alteracao da campanha inteira
com perda real de poder de deteccao, e a unica razao pela qual esta auditoria
precisava existir.

## 4. O portao mandou comparar a AST, e eu comparei

`tests/test_governanca_agents.py` bloqueou o commit por estar fora do formato do
ruff. A mensagem do portao nao manda so formatar: manda **comparar a AST antes e
depois em vez de aceitar a mudanca**. Feito -- identicas. A diferenca e uma linha
em branco apos docstring.

## 5. Metodo, e uma correcao de processo

Os 32 pareceres de ancora deste commit foram gerados **depois** de rodar o portao
e obter a lista completa, e a partir da classificacao medida do diff de cada
caminho -- nao de suposicao sobre o conteudo dos registros.

Isto corrige um erro de processo do dia anterior, em que escrevi 3 pareceres,
descobri 19, escrevi 19 e descobri 29. Rodar o medidor antes de produzir o
documento custa um comando e evita tres rodadas. **O portao e barato de consultar
e caro de adivinhar.**
