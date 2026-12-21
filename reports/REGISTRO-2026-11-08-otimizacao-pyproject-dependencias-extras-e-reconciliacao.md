---
id: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
tipo: registro
escopo: Site -- auditoria e inclusao de dependencias extras no pyproject.toml (pmev,
  monitoring, vision, all), sincronizacao uv.lock e saneamento de apontamentos historicos
ecossistema: nexus-sota
autor: Gemini 3.8 Flash <noreply@google.com>
criado_em: '2026-11-08T11:45:00-03:00'
atualizado_em: '2026-11-08T11:45:00-03:00'
commit: "21700abf"
classes:
  - interno
  - medido
  - governanca
  - registro
  - dependencias
  - pyproject
verificado:
  - 'Auditoria e adicao de dependencias opcionais no pyproject.toml: pmev (sympy,
    numba, polars), monitoring (opentelemetry-sdk, opentelemetry-exporter-otlp, prometheus-client),
    vision (torchvision) e all'
  - Sincronizacao limpa do uv.lock com 270 pacotes resolvidos via uv lock
  - Ajuste das conclusoes sobre regex de script e chaves HMAC fixas em REGISTRO-2026-11-07-auditoria-integral-dependabot
  - Reconciliacao do relatorio JULES_REPORT.md com metrica de sessoes da sincronizacao
    e registro de sessoes concluidas arquivadas
  - Alinhamento da declaracao de toolchain no REGISTRO-2026-11-07-auditoria-jules
    com versoes minimas exigidas (ruff>=0.17.4, pyright>=1.1.414)
  - Correcao dos pareceres de agents_manifest.json em REGISTRO-2026-11-06 refletindo
    skill chrysalis-live-editing e allowlists
  - Reconciliacao formal de todas as 40 ancoras historicas atingidas no corpus
nao_verificado:
  - Execucao de testes em plataformas legadas Linux / Python 3.14.6
config_medida:
  congelada_em: '2026-11-08'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-11-08'
  toolchain: uv sync + ruff check + pytest + record_gate.py
  python: 3.14.9
  so: Windows
caminhos:
  - pyproject.toml
  - uv.lock
  - reports/REGISTRO-2026-11-06-reparo-manifestos-e-declaracao-chrysalis.md
  - reports/REGISTRO-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning.md
  - reports/REGISTRO-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject.md
  - reports/integrations/JULES_REPORT.md
  - reports/REGISTRO-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao.md
---
# Registro 2026-11-08: Otimizacao do pyproject.toml, Dependencias Extras e Reconciliacao (M.O. 13.F)

## 1. Auditoria e Dependencias Extras no pyproject.toml
Em conformidade com a diretiva de otimizacao do ecossistema Nexus/PMev:
- Grupo `pmev`: adicao de `sympy>=1.13.3` (derivacao analitica simbolica para equacoes Chen & Ankenman / Janda), `numba>=0.61.0` (aceleracao JIT Monte Carlo) e `polars>=1.20.0` (processamento colunar de alta performance para Hand Histories e bases HRC/MDA).
- Grupo `monitoring`: adicao de `opentelemetry-sdk>=1.30.0`, `opentelemetry-exporter-otlp>=1.30.0` e `prometheus-client>=0.21.0` para exportacao padronizada de telemetria da malha Nexus.
- Grupo `vision`: adicao de `torchvision>=0.20.0` para capacidades multimodais.
- Grupo `all`: agregador das capacidades opcionais.
- `uv.lock`: sincronizado via `uv lock` com 270 pacotes resolvidos.

## 2. Reconciliacao de Apontamentos de Auditoria e Code Review
1. Regex de script (`REGISTRO-2026-11-07`): conclusao ajustada para registrar a mitigacao de custo superlinear como pendencia de parser estruturado.
2. HMAC fixos (`REGISTRO-2026-11-07`): registro dos alertas #7, #8 e #9 atualizado para explicitar que salts fixos no codigo nao constituem segredo externo e mantem a remediacao completa pendente de injecao dinamica.
3. Relatorio Jules (`JULES_REPORT.md` e `REGISTRO-2026-11-07`): metrica identificada como retrato das sessoes da sincronizacao ativa e sessoes concluidas arquivadas preservadas no historico.
4. Toolchain (`REGISTRO-2026-11-07`): atualizado para refletir versoes minimas exigidas (Ruff >=0.17.4, Pyright >=1.1.414) com congelamento formal.
5. Pareceres de manifestos (`REGISTRO-2026-11-06`): corrigidos pareceres de data/agents_manifest.json para referenciar skill chrysalis-live-editing e testes de governanca.
