---
id: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
tipo: registro
escopo: Site -- elevacao sentence-transformers 6.3.0, google-genai 3.2.0, prettier 3.10.0 e harmonizacao exa-mcp-server (TS7/zod4/vitest5)
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-11T09:45:00-03:00'
atualizado_em: '2026-11-11T09:45:00-03:00'
classes:
- interno
- medido
- governanca
- dependencias
config_medida:
  congelada_em: '2026-11-11'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-11'
caminhos:
- package-lock.json
- package.json
- pyproject.toml
- requirements.txt
- uv.lock
- skills/exa-mcp-server
- reports/REGISTRO-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp.md
pendencias_resolvidas: []
verificado:
  - 'PyPI JSON API: sentence-transformers latest 6.3.0 e google-genai latest 3.2.0 (ambos publicados 2026-11-11)'
  - 'uv lock: 269 pacotes, somente google-genai 3.1.0->3.2.0 e sentence-transformers 6.2.0->6.3.0; uv sync --all-extras aplicado'
  - import google.genai 3.2.0 e sentence_transformers 6.3.0 OK no venv
  - 'npm install: prettier 3.10.0 no lock raiz'
  - 'exa-mcp-server: npm run ci verde (prettier check, tsc --noEmit TS7, vitest 158/158) apos adaptacoes mcp-handler v2, zod4 record e z.toJSONSchema'
  - 'git push fork exa-mcp-server: a753cda..584f82f em chore/sonarlint-campaign-20260911'
nao_verificado:
  - 'sentence-transformers 6.3.0 e google-genai 3.2.0 publicados em 2026-11-11 (mesmo dia): janelas de supply-chain <7 dias aceitas por pedido explicito do Tier 0; python-docx/pypdf nao revalidados funcionalmente alem do import'
  - 'prettier 3.10.0 publicado em 2026-11-11 (mesmo dia): formatter sem install scripts; format:check verde no exa-mcp-server e suite do repo cobre formatacao raiz no pre-commit'
  - 'npm audit exa-mcp-server: 38 advisories residuais pos audit fix, quase todos na arvore dev do CLI vercel (@vercel/*, undici, js-yaml, minimatch, smol-toml, path-to-regexp) e zod<4.6.6 embutido do agnost; --force exigiria vercel@65.2.0 (downgrade) e nao foi aplicado'
  - google-genai 3.2.0 emite SyntaxWarning upstream em types.py (escape \/ invalido) -- defeito do pacote, nao do projeto
---
---

# Elevacao sentence-transformers/genai, prettier 3.10 e harmonizacao exa-mcp-server

- `pyproject.toml` + `requirements.txt` + `uv.lock`: `sentence-transformers>=6.2.0` -> `>=6.3.0`,
  `google-genai>=3.1.0` -> `>=3.2.0` (latest PyPI, publicados 2026-11-11).
  Lock regenerado: exatamente 2 updates em 269 pacotes; constraint
  `tenacity<9.2.0` segue valida (genai 3.2.0 mantem o mesmo Requires-Dist).
- `package.json` + `package-lock.json` raiz: `prettier` `3.9.10` -> `3.10.0`.
- `skills/exa-mcp-server` gitlink -> `584f82f` (commit chore(deps) no fork
  RaphaelVitoi/exa-mcp-server, branch chore/sonarlint-campaign-20260911):
  harmonizacao completa para latest -- TS 7.0.2, zod 4.6.7, vitest 5.1.0,
  mcp-handler 2.3.1, MCP SDK 1.32.2, @types/node 26.6.6, vercel 65.14.0.
  Adaptacoes cirurgicas: createMcpHandler v2 (2 args), `z.record(key,value)`
  do zod4, `z.toJSONSchema` nativo no lugar de zod-to-json-schema, stdio-cli
  sem top-level await. `npm run ci` verde: format + typecheck + 158/158 testes.

## Reconciliacao de ancoras

61 registros vigentes ancorados nos caminhos tocados receberam
`revisoes_de_ancora` neste commit.
