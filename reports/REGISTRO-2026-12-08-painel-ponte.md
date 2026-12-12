---
id: registro-2026-12-08-painel-ponte
tipo: registro
escopo:
  Site -- fechamento do residuo de borda do painel de submenu do Header (saida
  lateral pela ponte pt-4) na fonte unica HeaderDesktopNav
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T15:18:05-03:00"
atualizado_em: "2026-12-08T15:18:05-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/tests/app/headerDesktopNav.test.tsx
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - mapa do painel medido por busca -- classe sota-submenu-panel e group/nav
    existem somente em Header.tsx (mais o CSS global); o Header e montado pelo
    SiteShell em todas as paginas, logo o HeaderDesktopNav e a fonte unica do
    padrao
  - teste vermelho antes da correcao -- pointermove para fora do item nao
    fechava (1 failed, 6 passed na suite do componente)
  - correcao aplicada no painel em si -- com o submenu aberto, listener
    pointermove passivo fecha quando o ponteiro cruza para fora da raiz do item,
    com guarda de foco dentro; refs por item via callback no li estrutural sem
    handlers JSX no elemento
  - depois da correcao -- testes do componente verdes incluindo ponte mantendo
    aberto, saida fechando e foco dentro preservando; suite completa 816/816;
    typecheck e eslint exit 0 sem warnings
  - navegador real via Playwright em localhost -- hover no trigger abre; ponto
    sobre a ponte pt-4 mantem; saida lateral fecha (nenhum painel block);
    reabertura e hover no primeiro item mantem; captura com painel aberto
    conferida visualmente
  - gate CWV APPROVED SOTA GOLD pos-correcao no perfil 9226 sem fallback
    (artefato 151759)
nao_verificado:
  - painel SonarLint do IDE reexecutado apos o commit (conformidade provada por
    teste estrutural e eslint local)
  - comportamento touch do painel em viewport mobile (o HeaderDesktopNav e
    oculto abaixo de lg por desenho; drawer mobile nao usa este painel)
  - primeira execucao do ritual das 23:30 e arbitragem do portao 8.3 pelo Tier 0
revisoes_de_ancora:
  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-24-auditoria-sota-gemma-health-check-e-estabilidade
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-19-refinamento-sota-frontend-header-layout-e-surface
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-24-resolucao-health-check-gemma-e-estabilidade-dev
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-onda-5-benchmark-pmev-e-mente-coletiva
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-auditoria-quinzenal-integral
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-identidade-tinsel-alpha-free
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-pendencias-goldfish-m10-m15
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-criterio-skill-metacognicao
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-cwv-watchdog-curas
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-equipe-virtus-operacao-espelho
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-handoff-canonico
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-impacto-avancado
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-impacto-pos-handoff
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-reforco-calibrado
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-ritual-2330-aeris
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-snapshot-saude-e-paralelismo
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-sonar-a11y-deps
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/tests/app/headerDesktopNav.test.tsx
    parecer: "Residuo de borda do painel do Header corrigido por fechamento por saida de regiao pointermove (2026-12-08, ordem do Tier 0); comportamento de hover, foco e teclado preservado, nenhuma declaracao anterior invalidada."
---

# REGISTRO 2026-12-08 — Painel do Header fecha em qualquer saída lateral

Por ordem do Tier 0, o resíduo de borda nomeado no registro anterior foi fechado
no próprio painel. A ponte `pt-4` entre o trigger e o card é região
não-interativa por desenho — sair por ela não passa por nenhum elemento com
handler, e o painel ficava aberto. A correção é fechamento por saída de região:
enquanto um submenu está aberto, um `pointermove` passivo observa a raiz do item
e fecha ao primeiro cruzamento para fora, sempre respeitando o foco dentro (a
mesma guarda do M15). Como o `HeaderDesktopNav` é a fonte única desse painel via
`SiteShell`, a correção vale em todas as páginas de uma vez — que é exatamente
onde o padrão se reproduz.
