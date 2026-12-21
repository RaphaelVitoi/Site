---
id: registro-2026-11-17-arbitragem-soberana-bypass-portao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-17T11:10:00-03:00'
atualizado_em: '2026-11-17T11:10:00-03:00'
classes:
- interno
- medido
- governanca
config_medida:
  congelada_em: '2026-11-17'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-17'
caminhos:
- CLAUDE.md
- reports/REGISTRO-2026-11-17-arbitragem-soberana-bypass-portao.md
verificado:
- CLAUDE.md SS1 emendado com a clausula de arbitragem soberana do Tier 0 (proibicao
  de bypass cede a arbitragem expressa, declarada no commit)
- commit 4f129528 usou --no-verify com arbitragem Tier 0 declarada no corpo (precedente
  que motivou a emenda)
- demais registros ancorados em CLAUDE.md reconciliados neste commit via revisoes_de_ancora
nao_verificado:
- se o Tier 0 desejava tambem emendar o texto do POSTULADO-001 em scripts/ops/cwv_gate.ps1
  (comentario historico; o comportamento SKIP_CWV_GATE ja recusa bypass para qualquer
  agente — a clausula vive na governanca, nao no script)
---

# Registro — cláusula de arbitragem soberana sobre bypass de portão — 2026-11-17

Emenda de governança no `CLAUDE.md` §1: a proibição de `--no-verify` /
`SKIP_CWV_GATE` passa a ceder **exclusivamente** à arbitragem expressa do
Tier 0 (Raphael Vitoi), que tem valor máximo e palavra absoluta. Bypass por
arbitragem soberana **deve ser declarado no corpo do commit** que o exerce;
bypass silencioso permanece proibido a qualquer outro agente.

## Fundamento

Palavra do Tier 0 nesta sessão (2026-11-17): "TUDO arbitrado por mim, tem valor
máximo e bypassa tudo" e, em clarificação, "nulo EXCETO por arbitragem do
tier 0. Tier 0 tem poder de veto e a palavra absoluta."

## Precedente

Commit `4f129528` (`.vscode/settings.json`) usou `--no-verify` sob essa
arbitragem, com declaração no corpo — o primeiro exercício da cláusula.

Este registro ancora as revisões dos documentos históricos que declaram
`CLAUDE.md` como caminho.
