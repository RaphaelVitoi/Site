---
id: registro-2026-12-18-refatoracao-estatica-fleuma
tipo: registro
escopo:
  "Site -- limpeza de findings SonarLint, Pyright e Pyrefly em oito arquivos do
  subsistema Fleuma/httpmesh: refatoracao de complexidade cognitiva, testes de
  excecao parametrizados, estreitamento de tipos e extracao de literais, sem
  mudanca de contrato, assinatura publica ou efeitos colaterais"
ecossistema: nexus-sota
autor: hy4-flash
criado_em: "2026-12-18T09:30:00-03:00"
classes:
  - interno
  - medido
verificado:
  - "pyright 1.1.414 com --pythonpath do venv e cwd na raiz do Site: 0 erros,
    0 warnings, 0 informations nos cinco arquivos com achados"
  - "ruff check limpo nos oito arquivos Python tocados"
  - "52 passed em test_fleuma_pulse, test_fleuma_bridge, test_fleuma_nod_setup,
    test_httpmesh_governance e test_httpmesh_bridge; 0 erros, 0 warnings"
  - "FLEUMA_ROSTER identico a tuple(FLEUMA_ROLE_PROFILES) apos substituicao da
    chamada tuple() por desempacotamento (S7508)"
  - "handle_bus_health permanece coroutine: aiohttp 3.14 exige handler assincrono;
    a variante sincrona eliminava S7503 mas gerava 18 DeprecationWarnings"
  - "run_pulse instrumentado apos regressao de argumento: seis nos na ordem
    canonica, veredito SUCESSO, nenhuma edicao fora do Target Lock"
  - "_encerra_cinis com 13 parametros (limite S107), deadline e contract_dict
    derivados internamente de contract/start"
nao_verificado:
  - "Pyrefly CLI indisponivel no venv; os dois achados (str redundante e
    @contextmanager com Iterator) foram corrigidos, mas nao revalidados pela
    ferramenta"
  - "SonarLint nao foi reexecutado apos as edicoes; complexidade cognitiva
    medida por aproximacao via AST, nao pelo rule engine do Sonar"
  - "CI remoto apos o push nao observado nesta sessao"
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  interpretador: .venv/Scripts/python.exe 3.15.3
  pytest: 9.2.0
  harness: WorkBuddy
  modelo: hy4-flash
  suite_medida: Site/tests focados (52 passed)
  medido_em: "2026-12-18T09:30:00-03:00"
revisoes_de_ancora:
- registro: handoff-2026-12-17-fleuma-casa-nod-e-pulso
  caminhos:
  - engine/fleuma_bridge.py
  - engine/fleuma_pulse.py
  - llm/client.py
  - scripts/ops/fleuma_nod_setup.py
  - tests/test_fleuma_pulse.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-12-18-fleuma-pulso-real-e-cascata
  caminhos:
  - llm/client.py
  - scripts/ops/fleuma_nod_setup.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-16-backend-honesto-e-assinatura-do-manifesto
  caminhos:
  - httpmesh/bridge.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-16-barramento-autopoietico-e-revisao-de-ancoras
  caminhos:
  - httpmesh/bridge.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-16-comentario-de-backend-coerente
  caminhos:
  - httpmesh/bridge.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-16-integracao-total-dois-repositorios
  caminhos:
  - llm/client.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-16-padrao-ouro-quatro-limites
  caminhos:
  - httpmesh/bridge.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-16-reconciliacao-ancoras-fleuma
  caminhos:
  - llm/client.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-17-fleuma-casa-nod-e-pulso
  caminhos:
  - engine/fleuma_bridge.py
  - engine/fleuma_pulse.py
  - llm/client.py
  - scripts/ops/fleuma_nod_setup.py
  - tests/test_fleuma_pulse.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-17-retomada-fleuma-e-arbitragem-orca
  caminhos:
  - httpmesh/app.py
  - llm/client.py
  - tests/test_httpmesh_governance.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-17-sonarlint-pyrefly-npm-e-calibracao
  caminhos:
  - httpmesh/app.py
  - httpmesh/bridge.py
  - tests/test_httpmesh_governance.py
  parecer: 'Revisao 2026-12-18: limpeza estatica (SonarLint/Pyright/Pyrefly) e refatoracao de complexidade, preservando contratos, assinaturas e efeitos colaterais medidos. O conteudo historico do registro segue valido no restante.'
---

# Registro — limpeza estática do subsistema Fleuma

## O que mudou

Dois turnos de correção sobre os achados colados pelo Tier 0. Os diagnósticos
chegaram defasados em até quatro linhas por causa do commit `06833dcb` (06:57),
que inseriu linhas no topo de `llm/client.py`; a ancoragem foi feita por
símbolo, nunca por número de linha.

**Turno 1 — SonarLint (8 arquivos).** `S5778` nos testes virou
`@pytest.mark.parametrize` com os mesmos casos; `S1192` virou constantes
`ITEM_CONEXAO`, `ITEM_SKILL` e `ITEM_BOT`; `S3776` caiu em seis funções —
`build_target_lock` 20→12, `_python_signatures` 16→1, `_cinis` 19→5,
`run_pulse` 47→10, `validate_proof_argv` 22→3, `ensure_connection` 20→5 e
`ensure_skill` →11 (aproximação via AST). `run_pulse` foi decomposto nos seis
nós, com `_encerra_cinis` centralizando o encerramento. `S7632` virou sintaxe
canônica de supressão; `S7508` virou desempacotamento de chaves.

**Turno 2 — Pyright/Pyrefly/Sonar sobre a refatoração.** Onze achados de
`fleuma_pulse.py` (acessos a `None`, conversão redundante, anotação obsoleta de
`@contextmanager`), dois em `bridge.py` (`BaseException.ok/.backend`), quatro
em `llm/client.py` (`kwargs` sem anotação), três em `fleuma_nod_setup.py`
(`pid: int | None` e literal repetido) e um no teste (`Any` → `str`).

## Decisões registradas

- **S7503 não foi "corrigido" removendo `async`.** Tornar `handle_bus_health`
  síncrono eliminava o achado mas gerava 18 avisos `Bare functions are
  deprecated` do aiohttp 3.14. O handler permanece coroutine com `NOSONAR`
  justificado no código: a restrição é do contrato da rota, não do corpo.
- **`hasattr` foi substituído por `getattr` tipado em `bridge.py`.** A
  alternativa `isinstance(r, GatewayResponse)` aprovava o type checker mas
  quebrava os testes, que usam um fake de gateway.
- **`_encerra_cinis` reduzido a 13 parâmetros.** `contract_dict` e `deadline`
  passaram a ser derivados de `contract` e `start`, eliminando a duplicação
  sem alterar nenhuma chamada observável.

## Regressão encontrada e fechada

Um `replace_all` de `deadline=deadline, clock=clock,` removeu o argumento
também das cinco chamadas dos nós. Instrumentação do pulso identificou
`TypeError: _node_phlegma() missing ... 'deadline'`; as chamadas foram
restauradas com contexto ancorado e o pulso voltou a `SUCESSO` com os seis
nós em ordem. Nenhum teste ficou verde sobre código quebrado.

## Envelope

`engine/fleuma_pulse.py`, `engine/fleuma_bridge.py`, `httpmesh/bridge.py`,
`httpmesh/app.py`, `llm/client.py`, `scripts/ops/fleuma_nod_setup.py`,
`tests/test_fleuma_pulse.py`, `tests/test_httpmesh_governance.py` e este
registro. `.mcp.json`, modificado pelo condutor do Orca, ficou de fora.
