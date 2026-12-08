---
id: registro-2026-12-08-resolver-tinsel-mailbox
tipo: registro
escopo:
  Site -- primeira missao de codigo da equipe Orca (Resolve-TinselMailbox.ps1)
  com gate previo e veredito E do Ars, deduplicacao dos terminais-mailbox e
  prova dos tres ramos em runtime pelo supervisor Tier 1
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T10:40:46-03:00"
atualizado_em: "2026-12-08T10:40:46-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - scripts/ops/Resolve-TinselMailbox.ps1
  - reports/orca-team-test-2026-12-08/fractal-code-run.md
  - reports/orca-team-test-2026-12-08/vigia-report.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - plano do Artifex avaliado pela Virtus e gate previo do Ars aprovado com 6
    condicoes antes de qualquer codigo
  - implementacao fail-closed validada pela Sentinela (parse 0 erros, contagens
    conferidas, 2 execucoes exit1 com 8 duplicados sem criar nada)
  - deduplicacao externa executada pelo supervisor Tier 1 (7 terminais
    TINSEL-CLI fechados, 1 restante) e prova em runtime dos tres ramos -- reuso
    created:false, criacao created:true apos zerar, reuso idempotente
    created:false
  - E canonico recalculado pelo supervisor -- P=4/4 provado (P_eff=1),
    eta=283/295=0,9593, A=0,85, I_Etica=1, E=1,367 (faixa ESTADO DA ARTE, limiar
    1,30625) -- substitui a conta nao-canonica de 2,7341 por pontos brutos
nao_verificado:
  - corrida list->create com resolvers simultaneos (detectada na relistagem, nao
    impedida por desenho)
  - ramos -OrcaPath invalido e timeout do cliente filho nao exercitados em
    runtime
---

# REGISTRO 2026-12-08 — Resolve-TinselMailbox.ps1: primeira missão de código da equipe

A equipe Orca (Virtus → Artifex, com gate do Ars e validação da Sentinela)
implementou `scripts/ops/Resolve-TinselMailbox.ps1`: resolve ou cria o
terminal-mailbox canônico TINSEL-CLI do supervisor Tier 1, com saída JSON-only e
fail-closed diante de duplicados — o artefato que impede a proliferação de
terminais-mailbox que os despachos ad-hoc causavam.

O caminho exercitado inicialmente foi o fail-closed (8 terminais utilizáveis →
exit 1, stdout vazio, nenhuma criação). A deduplicação externa — fechamento de 7
terminais ociosos — foi decidida e executada pelo supervisor Tier 1, e os três
ramos do contrato foram então provados em runtime: reuso idempotente, criação a
partir de zero utilizáveis com relistagem, e reuso do handle criado.

O veredito de E do Ars (2,7341) somava pontos brutos de contrato sem a saturação
canônica de `P_eff`; pela fórmula da COSMOVISAO §11.2 com a cobertura agora
provada em 4/4, E = 1,367 — faixa ESTADO DA ARTE com piso 10/10 atendido (eta
0,959 ≥ 0,95; A 0,85 ≥ 0,75; I_Etica = 1). O artefato completo da missão (plano,
gate, implementação, validação e veredito) está em
`reports/orca-team-test-2026-12-08/fractal-code-run.md`; o da Operação Vigia, no
mesmo diretório.
