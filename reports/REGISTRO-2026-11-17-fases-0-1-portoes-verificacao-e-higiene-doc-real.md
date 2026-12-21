---
id: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
tipo: registro
escopo: "Site -- Fases 0-1 da auditoria SOTA: portoes de verificacao reais (Pyright/Jest/pytest no CI e deploy), sync requirements x pyproject, higiene documento-real"
ecossistema: nexus-sota
autor: "Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>"
criado_em: "2026-11-17T13:51:54-03:00"
atualizado_em: "2026-11-17T13:51:54-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - governanca
  - registro
  - dependencias
  - ci
caminhos:
  - .github/workflows/sota-ci.yml
  - .gitignore
  - README.md
  - cloudbuild.backend.yaml
  - frontmatter.json
  - main.py
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - tests/test_requirements_sync.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-11-17
verificado:
  - "python:typecheck executa Pyright real: 229 arquivos, 0 erros, 0 warnings (flag --project pyproject.toml obrigatoria contra pyrightconfig.json do diretorio pai)"
  - "Jest no sota-ci.yml: baseline local 111 suites / 743 testes PASS em ~12 s; actionlint valido"
  - "cloudbuild.backend.yaml: pyright + pytest no quality-gate antes do docker-build; YAML valido"
  - "requirements.txt sincronizado com pyproject.toml (5 pisos) + tests/test_requirements_sync.py 4/4 PASS"
  - ".gitignore e pyproject.toml em SOTA v8.0 GOLD; README com claims ancorados em medicao"
  - "frontmatter.json pageFolders corrigidos; index.ts/stream.ts removidos; 4 deps vestigiais do package.json raiz removidas; lock -9 pacotes"
  - "main.py documentado como entrypoint API-only; core/runtime.py segue como stack completa"
  - "sota:audit verde (LCP 563ms, CLS ~0.0001, TBT 32ms, TTFB 119ms, heap 20MB, axe 0, CVEs 0, SRI ok, higiene ok)"
  - "suite_verde.py no pre-commit: 100% pytest sob 6 workers"
nao_verificado:
  - "cloudbuild.backend.yaml so sera exercido no proximo deploy real; receita identica a validada no GH CI e local"
  - "main.py x core/runtime.py documentados, nao unificados (unificacao e mudanca de comportamento fora de escopo)"
  - "Fases 2-5 do plano de auditoria seguem planejadas, nao executadas"
referencias_nao_resolviveis:
  - index.ts
  - stream.ts
---

# REGISTRO — Fases 0 e 1 da auditoria SOTA: portões de verificação reais e higiene documento↔real

## Contexto

Auditoria profissional em três frentes (governança/documentação, backend, frontend)
identificou um padrão transversal: **portão declarado ≠ portão executado** e
documento divergente do real. Este registro cobre a execução das Fases 0 e 1 do
plano aprovado pelo Tier 0, em um único commit de fase (o pre-commit do projeto é
pesado por desenho).

## O que mudou

### Fase 0 — portões de verificação

- `python:typecheck` em `package.json` executava `ruff check` — nome prometia
  Pyright. Agora executa `uv run --no-sync pyright --project pyproject.toml`
  (o flag `--project` é obrigatório: pyright puro na raiz captura o
  `pyrightconfig.json` do diretório pai `~/.gemini` e enumera projetos irmãos —
  medido: ~52.802 erros fora do escopo). Medido: 229 arquivos, 0 erros,
  0 warnings.
- `.github/workflows/sota-ci.yml`: step `npm run test` (Jest) adicionado ao job
  frontend. Baseline local medido antes: 111 suites / 743 testes, 0 falhas.
- `cloudbuild.backend.yaml`: quality-gate agora roda `pyright` e `pytest` antes
  do build Docker (o `docker-build` espera `pytest-gate` via `waitFor`).

### Fase 1 — higiene documento↔real

- `requirements.txt` sincronizado com `pyproject.toml` (5 pisos divergentes:
  fastapi, pydantic-settings, onnxruntime, playwright, regex) + guarda executável
  nova `tests/test_requirements_sync.py` (4 testes) impedindo reintrodução do
  drift.
- `.gitignore` e `pyproject.toml`: cabeçalhos de protocolo unificados em
  SOTA v8.0 GOLD (estavam v7.0 e "SOTA v2").
- `README.md`: claims não medidos corrigidos — "95% de cobertura" virou o gate
  real (`--cov-fail-under=10`); throughput 54.7k/s etiquetado como medição
  histórica com link ao checkpoint; "100% blindado" substituído por descrição
  factual.
- `frontmatter.json`: `pageFolders` apontavam para pastas sem Markdown; agora
  `frontend/src/content` e `docs`.
- `index.ts` e `stream.ts` (experimentos AI SDK órfãos na raiz) removidos;
  4 dependências vestigiais do `package.json` raiz removidas (o frontend tem as
  suas próprias); `package-lock.json` sincronizado (−9 pacotes).
- `main.py` documentado como entrypoint API-only local (:17042); a stack
  completa (worker + API + watchdog) é `core/runtime.py`, usada pelo Docker.

## Evidências medidas

- Pyright: 229 arquivos, 0 erros, 0 warnings.
- Jest: 111 suites / 743 testes PASS em ~12 s.
- `pytest tests/test_requirements_sync.py`: 4/4 PASS.
- `ruff` nos arquivos tocados: limpo.
- `actionlint` no workflow e parse YAML do cloudbuild: válidos.
- `sota:audit` (CWV/a11y/CVE/SRI/higiene): todos os gates verdes após warmup
  pelo lifecycle script (LCP 563 ms, CLS ~0.0001, TBT 32 ms, TTFB 119 ms,
  heap 20 MB, axe 0 violações, CVEs 0).
- `suite_verde.py` no pre-commit: 100% da suíte pytest sob 6 workers.

## Não verificado / limites

- O pipeline `cloudbuild.backend.yaml` só será exercido de fato no próximo
  deploy real; a receita de comandos é a mesma validada no GH CI e localmente.
- `main.py` × `core/runtime.py` foram documentados, não unificados — unificação
  é mudança de comportamento fora do escopo desta fase.
- Fases 2–5 do plano (frontend estrutural, backend estrutural, governança
  canônica, evolução das forças) permanecem planejadas e não executadas.

## Revisões de âncora

67 registros históricos vigentes declaram `caminhos:` que este commit toca
(`pyproject.toml`, `requirements.txt`, `package.json`, `package-lock.json`,
`.gitignore`, `.github/workflows/sota-ci.yml`, `README.md`, `main.py`). Todos
reconciliados neste mesmo commit via `revisoes_de_ancora` no frontmatter —
a via prevista pelo portão para auditoria central, sem reescrever registros
históricos.

## Arquivos removidos citados historicamente

`index.ts` e `stream.ts` existiam na raiz como experimentos avulsos de AI SDK,
sem consumidor no build nem no runtime. A remoção é declarada aqui para que
citações históricas a esses caminhos não sejam lidas como perda acidental.
