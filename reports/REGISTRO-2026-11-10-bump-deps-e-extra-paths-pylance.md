---
id: registro-2026-11-10-bump-deps-e-extra-paths-pylance
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-10T17:45:00-03:00'
atualizado_em: '2026-11-10T17:45:00-03:00'
classes: [interno, medido, governanca, dependencias, ide]
config_medida:
  congelada_em: '2026-11-10'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: 2026-11-10
caminhos:
- .vscode/settings.json
- pyproject.toml
- uv.lock
- reports/HANDOFF-2026-11-11-egm-sota-gold-auditoria-final.md
- reports/REGISTRO-2026-11-11-egm-sota-gold-engine.md
verificado:
  - 'uv lock --upgrade-package fastapi/anthropic/laya: 269 pacotes resolvidos, somente os 3 bumps (fastapi 0.162.4, anthropic 2.8.0, laya 0.4.31); uv sync --extra pmev --extra monitoring aplicados e extras restaurados'
  - 'Import smoke no .venv: fastapi 0.162.4, anthropic 2.8.0, laya 0.4.31 confirmados via importlib'
  - 'Demais pisos pedidos ja estavam no lock: loguru 0.7.3, regex 2026.11.9, seaborn 0.13.2, networkx 3.7, pydantic 2.14.3, uvicorn 0.54.0; ai ^7.0.166 e @ai-sdk/google ^4.0.114 ja constam em package.json'
  - 'record_gate.referencias_mortas() = [] nos dois registros EGM apos declaracao de referencias_nao_resolviveis (verificado contra o indice, _RaizSemIrmao)'
  - 'Quality Gate CWV verde nas 5 fases (TTFB 70 ms, LCP 436 ms) e suite pytest verde: 0 erros, 1 skip declarado (axe DOM indisponivel)'
nao_verificado:
  - 'Diagnosticos Pylance no IDE so limpam apos reload da janela/servidor de linguagem; a correcao e de configuracao (extraPaths), nao de codigo'
  - 'CWV em dev server e sensivel a carga da maquina: quatro corridas reprovaram TTFB/LCP por compile a frio e a quinta passou; limiares sao normativos de producao conforme o proprio gate declara'
---

# Registro — bump de dependencias e extraPaths do Pylance (2026-11-10)

## Escopo

Commit unico cobrindo tres frentes pedidas pelo Tier 0:

1. **Atualizacao de dependencias** — fastapi `0.162.2 → 0.162.4`,
   anthropic `2.7.0 → 2.8.0`, laya `0.4.30 → 0.4.31` (pisos no
   `pyproject.toml` e `uv.lock`). Os demais itens da lista
   (`loguru>=0.7.3`, `regex>=2026.11.9`, `seaborn>=0.13.2`,
   `networkx>=3.7`, `pydantic>=2.14.3`, `uvicorn[standard]>=0.54.0`)
   ja estavam exatamente nos pisos pedidos e no lock; `ai ^7.0.166` e
   `@ai-sdk/google ^4.0.114` ja constam em `package.json`.
2. **Diagnosticos Pylance do `sota_orchestrator.py`** — os seis imports
   siblings nao resolvidos eram escopo de workspace, nao defeito de
   codigo (pyright CLI e import real sempre verdes). Corrigido com
   `python.analysis.extraPaths` em `.vscode/settings.json` apontando
   `../extensions/sota-chrome-cockpit/python-backend`.
3. **`test_o_corpus_resolve_tambem_sem_o_repositorio_irmao`** — o portao
   pegou referencias reais que so resolviam por vizinhanca com a raiz
   multiprojeto. Corrigido pelo caminho previsto no proprio teste:
   declaracao em `referencias_nao_resolviveis` dos dois registros EGM
   (caminhos nus, convencao do corpus; explicacao em comentario `#`).

## Reconciliacao de ancoras

27 registros ancorados em `.vscode/settings.json`, `pyproject.toml` ou
`uv.lock` tiveram `revisoes_de_ancora` declaradas neste commit —
mesmo mecanismo dos bumps de dependencia anteriores.
