---
id: registro-2026-09-07-padronizacao-sistemica-markdownlint
tipo: relatorio
escopo: Site
ecossistema: nexus-sota
autor: "Gemini 3.8 Flash [Tier 1.A] -- sessao gemini-site-2026-09-07-padronizacao-markdownlint"
criado_em: 2026-09-07T15:30:00-03:00
atualizado_em: 2026-09-07T15:30:00-03:00
commit: "b5115bc9"
classes: [interno, medido, governanca]
caminhos:
  - .markdownlint.json
  - .markdownlintignore
  - .vscode/settings.json
  - GEMINI.md
  - package.json
  - .claude/RELATORIOS/INVENTARIO_FERRAMENTAS.md
config_medida:
  congelada_em: '2026-09-07'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python: '3.14.6'
  pwsh: '7.6.5'
verificado:
  - >-
    npm run lint:md e npm run lint:md:fix executados com zero erros e zero warnings
    em toda a arvore de arquivos Markdown do projeto.
  - >-
    Suite completa de testes Python via uv run pytest tests/ aprovada com 940 passed,
    1 skipped (ingestao_superseded), zero falhas e zero warnings SOTA.
  - >-
    Restauracao integral de .claude/RELATORIOS/INVENTARIO_FERRAMENTAS.md restabelecendo
    a integridade de docs/document_manifest.json e test_manifesto_de_documentos.py.
  - >-
    Invariantes de formatOnSave e fixAll de markdownlint integradas no .vscode/settings.json
    e lint-staged do package.json.
nao_verificado:
  - >-
    Execucao sob ambientes POSIX/Linux nativos (executado e validado em Windows pwsh 7.6.5).
---

# Padronizacao Sistêmica de Markdownlint e Autocura Preventiva

## 1. Contexto e Diagnostico

O ecossistema apresentava divergencias de formatacao em documentos Markdown (espacamento de titulos MD022, espacamento de listas MD032, blocos cercados MD031, e titulos irmaos duplicados MD024), exigindo trabalho corretivo manual a cada criacao de documento.

## 2. Implementacao da Solucao Sistemica

1. **Configuracao Canonica do Linter:**
   - Implementados `.markdownlint.json` e `.markdownlintignore` na raiz multiprojeto e no projeto `Site`.
   - Regras configuradas para exigir ATX headers, delimitacao de listas e blocos cercados, com flexibilizacao de tamanho de linha e permissoes para titulos repetidos em secoes distintas (`siblings_only: true`).

2. **Autocura na IDE / Editor:**
   - Adicionadas configuracoes no `.vscode/settings.json` habilitando `editor.formatOnSave` e acao `source.fixAll.markdownlint` sob salvamento para arquivos `.md`.

3. **Integracao em Pipelines e Pre-Commit:**
   - Adicionados scripts `npm run lint:md` e `npm run lint:md:fix` ao `package.json`.
   - Atualizado `lint-staged` para executar saneamento automatico de markdown no stage do Git.
   - Integrado `lint:md` na esteira `sota:full` e `format`.

4. **Governanca e Invariantes a Priori:**
   - Atualizados `MODUS_OPERANDI.md` (Secao 10.F) e `GEMINI.md` (Secao VIII.4) estabelecendo o padrao-ouro mandatorio de geracao de Markdown.

5. **Restauracao de Integridade:**
   - Restaurado `.claude/RELATORIOS/INVENTARIO_FERRAMENTAS.md` para satisfazer `docs/document_manifest.json` e o teste de integridade `tests/test_manifesto_de_documentos.py`.

## 3. Verificacao

- `npm run lint:md`: 0 erros em toda a base de documentacao.
- `uv run pytest tests/`: 940 aprovados, 1 pulado, 0 falhas.
