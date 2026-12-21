---
id: registro-2026-12-08-google-genai-3-8-0
tipo: registro
escopo:
  Site -- bump cirurgico google-genai 3.7.0 para 3.8.0 (release do dia), por
  ordem do Tier 0, com detalhamento do changelog oficial aplicado
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T06:28:23-03:00"
atualizado_em: "2026-12-08T06:28:23-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - uv lock --upgrade-package google-genai cirurgico (somente o pacote e hashes;
    8 linhas no lock)
  - venv em 3.8.0 com smoke de tipos novos -- ImageConfig.background/task,
    Part.image_metadata, GenerateContentResponseUsageMetadata.service_tier e
    Candidate.finish_message presentes
  - pytest tests/test_gemini_decisions.py verde (44 testes, unico consumidor
    direto de google.genai)
  - pip-audit -r requirements.txt limpo (sem vulnerabilidades conhecidas)
  - constraint tenacity<9.2.0 do upstream mantida na 3.8.0 (conferido no
    Requires-Dist do PyPI; comentario do pin atualizado para a nova versao)
nao_verificado:
  - retry de HTTP 529 da 3.8.0 so e efetivo apos 15/01/2027 (nota do changelog
    -- habilitacao server-side)
  - tools/hybrid_router/requirements.txt mantem piso >=3.6.1 (ambiente separado,
    fora do escopo citado pelo Tier 0)
  - suite completa (pre-commit cobre no commit)
---

# REGISTRO 2026-12-08 — google-genai 3.7.0 para 3.8.0

Ordem do Tier 0: atualizar `google-genai>=3.7.0` para a linha 3.8 e detalhar as
novidades. A 3.8.0 foi publicada hoje (2026-12-08, GitHub 02:53Z / PyPI 03:14Z)
e e a unica versao apos a 3.7.0 instalada. Sem breaking changes declarados;
Requires-Dist essencialmente identico (tenacity segue <9.2.0; httpx2 segue
default).

## Novidades da 3.8.0 (changelog oficial googleapis/python-genai)

Features:

- `ImageConfig.background`, `ImageConfig.task` e `Part.image_metadata` --
  configuracao e metadados de imagem mais ricos no generate_content.
- Campos de configuracao, metadados e citacao de imagem levados tambem para a
  Interactions API (`client.interactions.create`).
- **Retry de HTTP 529 por padrao**: 529 (overloaded) passa a ser tratado como
  erro de servidor e retentado como o 429 ja era. A nota do changelog ressalva
  prontidao apos 15/01/2027 (habilitacao server-side) -- o cliente ja sabe
  retentar; o efeito prático comeca la.

Bug fixes:

- `service_tier` exposto em `GenerateContentResponseUsageMetadata`.
- `Candidate.finishMessage` preservado nas respostas da Gemini Developer API
  (antes se perdia na desserializacao).

Documentacao:

- Campos `index` documentados em `StepStart`/`StepDelta`/`StepStop` (streaming
  da Interactions API).
- Sintaxe dos exemplos `from_uri` no README corrigida.

## Aplicacao no Site

Pins `google-genai>=3.7.0` para `>=3.8.0` em `pyproject.toml` e
`requirements.txt`; lock atualizado com `--upgrade-package` (diff de 8 linhas:
versao + hashes do pacote, nenhum transitivo). Nenhum call site precisa mudar:
os campos novos sao aditivos e o codigo atual nao usa os caminhos de imagem da
Interactions API. Smoke em runtime confirmou os cinco campos novos nos tipos
instalados.
