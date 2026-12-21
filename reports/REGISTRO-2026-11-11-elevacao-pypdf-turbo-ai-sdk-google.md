---
id: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
tipo: registro
escopo: Site -- pypdf 7.0.1, turbo 2.11.11, @ai-sdk/google 4.0.118, ai 7.0.170; tenacity 9.2.1 avaliado e mantido <9.2.0 por constraint upstream
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-11T10:05:00-03:00'
atualizado_em: '2026-11-11T10:05:00-03:00'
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
- reports/REGISTRO-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google.md
pendencias_resolvidas: []
verificado:
  - 'PyPI JSON API: pypdf latest 7.0.1 (2026-11-10), tenacity latest 9.2.1 (2026-10-07), google-genai 3.2.0 Requires-Dist tenacity<9.2.0'
  - 'npm view: turbo 2.11.11, @ai-sdk/google 4.0.118, ai 7.0.170 (todos publicados 2026-11-11)'
  - 'uv lock: 269 pacotes, somente pypdf 7.0.0->7.0.1; uv sync --all-extras aplicado; import pypdf 7.0.1 OK'
  - 'npm install: lock com turbo 2.11.11, ai 7.0.170, @ai-sdk/google 4.0.118'
nao_verificado:
  - 'pypdf 7.0.1 publicado em 2026-11-10 e turbo/@ai-sdk/google/ai em 2026-11-11 (janela supply-chain <7 dias): patches aplicados por pedido explicito do Tier 0'
  - 'tenacity 9.2.1 NAO aplicada: google-genai 3.2.0 exige tenacity<9.2.0; subir o piso quebraria a resolucao. Reavaliar quando o upstream relaxar a constraint'
  - google-genai 3.2.0 emite SyntaxWarning upstream em types.py (escape \/ invalido) -- defeito do pacote
---
---

# Elevacao pypdf 7.0.1, turbo 2.11.11, @ai-sdk/google 4.0.118, ai 7.0.170

- `pyproject.toml` + `requirements.txt` + `uv.lock`: `pypdf>=7.0.0` -> `>=7.0.1`
  (latest PyPI 2026-11-10). Lock: exatamente 1 update.
- `package.json` + `package-lock.json` raiz: `turbo` 2.11.10->2.11.11,
  `@ai-sdk/google` ^4.0.117->^4.0.118, `ai` ^7.0.169->^7.0.170
  (todos latest npm, publicados 2026-11-11).
- `tenacity`: 9.2.1 existe (PyPI 2026-10-07) mas NAO foi aplicada --
  `google-genai 3.2.0` exige `tenacity<9.2.0`. Comentario do pin atualizado
  para registrar a decisao. Desbloqueio depende de release upstream.

## Reconciliacao de ancoras

60 registros vigentes ancorados nos caminhos tocados receberam
`revisoes_de_ancora` neste commit.
