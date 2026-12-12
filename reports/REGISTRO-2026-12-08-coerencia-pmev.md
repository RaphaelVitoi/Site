---
id: registro-2026-12-08-coerencia-pmev
tipo: registro
escopo:
  Site -- coerencia integral da aba PMev (tags de versao removidas, motor
  experimental redesenhado, curvas e sintese explicadas, telemetria honesta)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T18:00:04-03:00"
atualizado_em: "2026-12-08T18:00:04-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/components/simulator/panels/PerspectivePanel.tsx
  - frontend/src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
  - frontend/src/components/simulator/ui/PerspectiveChart.tsx
  - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - tags de versao removidas da aba -- titulo Perspectiva Matematica sem o
    sufixo v7.0 GOLD e subtitulo da telemetria sem SOTA v8.0 GOLD; rotulo
    Protocolo SOTA virou Protocolo
  - motor experimental reorganizado didaticamente -- cabecalho Cenários e
    incerteza em linguagem simples sem chip de jargao, passos numerados 1
    (escolha do cenario), 2 (criterio) e 3 (visualizacao), criterio com leitura
    maior e botoes de modo com aria-pressed e alvos maiores
  - regua do corredor redesenhada -- sai o SVG em capsula com retangulos e
    elipse; entra trilha unica com bandas 2σ e 1σ, tiques de escala em −20% e
    +20%, tiques nas bordas, linha de equilibrio tracejada rotulada e μ como
    losango com rotulo legivel em fundo solido fora da linha (defeito apos o
    feedback de ilegitibilidade no mobile, corrigido e recapturado)
  - gaussiana normalizada pela altura util (fator 95; sino preenche a caixa em
    vez de se achatar na base), area preenchida com gradiente, linhas ±1σ nos
    mesmos limites do modo corredor e ponto no pico real da curva
  - kahneman com altura propria (h-64) para a forma concava e convexa ler na
    caixa larga, area sob a curva, rotulos Perdas e Ganhos nos cantos do grafico
    e sem marcadores terminais distorcidos pelo aspecto
  - curvas de equity explicadas -- paragrafo didatico do que o eixo X varre e
    onde a linha cruza o zero, rotulo dinamico com o equilibrio calculado dos
    dados (primeiro PM maior ou igual a zero), eixos rotulados no grafico e
    tooltip em linguagem simples (Equity X; Perspectiva Y)
  - sintese reconstruida como sintese -- titulo plano Sintese da decisao, frase
    de abertura do que ela faz, veredito em destaque, traducao em linguagem
    simples derivada deterministicamente do sinal da Perspectiva e protocolo e
    diretriz em cards proprios lado a lado
  - telemetria honesta -- subtitulo diz o que o widget e, rotulos em portugues
    com uma legenda por metrica, selo AO VIVO sobre o registro que de fato faz
    streaming, e remocao das metricas inventadas (Nash Conv. 99.9 fixo removido;
    fallbacks 0.142 ms e 1,326 nos viraram ausencia quando os logs nao os
    trazem, restando so o que o widget extrai ou recebe por prop)
  - comportamento preservado -- mesmos handlers, anchors, modos e dados;
    contrato de texto do teste do corredor restaurado (VaR -2σ e Piso Breakeven
    literais); jest 816/816, typecheck e eslint exit 0, gate CWV APPROVED SOTA
    GOLD pos-mudanca (artefato 180001)
  - conferencia visual desktop 1920 (topo, os tres modos do corredor, curvas,
    sintese e telemetria) e mobile 390 (corredor e kahneman sem overflow
    horizontal; rotulo μ legivel apos a correcao)
nao_verificado:
  - veredito visual final do Tier 0 sobre esta rodada (a ordem foi melhorar
    mais; o gosto final e dele)
  - mensagem do worker com latencia e nos reais (a extracao permanece pronta;
    hoje os logs do painel nao emitem esses padroes e os cards mostram ausencia
    em vez de numero inventado)
  - ritual das 23:30 e arbitragem do portao 8.3
revisoes_de_ancora:
  - registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
      - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-11-01-elevacao-estetica-sota-otimizacao-endpoints-e-reconciliacao
    caminhos:
      - frontend/src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-07-auditoria-quinzenal-integral
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-07-identidade-tinsel-alpha-free
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-criterio-skill-metacognicao
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-cwv-watchdog-curas
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-equipe-virtus-operacao-espelho
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-handoff-canonico
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-impacto-avancado
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-impacto-pos-handoff
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-padrao-radar-abas
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-painel-ponte
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-refinamento-pmev
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
      - frontend/src/components/simulator/panels/PerspectivePanel.tsx
      - frontend/src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-reforco-calibrado
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-review-findings-avaliador
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-ritual-2330-aeris
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-snapshot-saude-e-paralelismo
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
  - registro: registro-2026-12-08-sonar-a11y-deps
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Coerencia integral da aba PMev com tags removidas, motor redesenhado e
      telemetria honesta (2026-12-08, ordem do Tier 0); mudancas de apresentacao
      e honestidade de metricas, comportamento intacto."
---

# REGISTRO 2026-12-08 — Coerência integral da aba PMev

O Tier 0 apontou três incômodos: as tags de versão no título, o gráfico do
corredor (e os seus dois modos irmãos) e tudo o que vem depois dele sem
propósito legível. A resposta tratou a aba inteira como narrativa única: o motor
virou três passos com títulos em linguagem simples, a régua horrorosa virou
trilha de bandas com tiques de escala e μ legível até no mobile, a gaussiana
preenche a altura em vez de se achatar, a Kahneman ganhou altura própria para a
forma ler, as curvas de equity explicam o que varrem e onde zeram, a síntese
virou veredito com tradução e protocolo/diretriz em cards, e a telemetria parou
de exibir constantes inventadas como métricas ao vivo. O scanner continua
intocado.
