---
id: registro-2026-12-08-padrao-radar-abas
tipo: registro
escopo:
  Site -- containers das abas abaixo do Atlas harmonizados no padrao da aba
  Radar (wrapper nu, moldura unica do proprio painel)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T17:21:13-03:00"
atualizado_em: "2026-12-08T17:21:13-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/components/simulator/ui/ToolContent.tsx
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - causa medida -- cada painel (Perspective, Equity, Matchup, PostFlop, CFR) ja
    declara container proprio completo (glass-panel ou rounded-3xl com padding e
    borda); o ToolContent empilhava um segundo container sota-card por cima,
    criando a moldura dupla de fundo claro rejeitada pelo Tier 0 na captura de
    tela
  - padrao Radar confirmado no codigo -- aba comparar usa wrapper w-full nu em
    ToolContent e um unico container interno; busca por sota-card no simulador
    encontrou somente os 5 wrappers do ToolContent
  - harmonizacao aplicada nos 5 wrappers (calculadora, matchup, perspectiva,
    posflop, cfr) para w-full, preservando apenas min-h-140 do CFR como altura
    minima de layout; aba Cenario ja era nua por desenho e nao mudou
  - alturas medidas antes e depois via Playwright -- PMev 4829 para 4779 px,
    Calculadora 5464 para 5395 px, CFR 1224 para 1174 px (a moldura removida
    ocupava a faixa de padding somado)
  - conferencia visual das 7 abas em navegador real apos a mudanca -- moldura
    unica encostada nas bordas em Cenario, PMev, Calculadora, Matchups, Radar,
    Pos-Flop e CFR, sem faixa clara intermediaria; capturas antes em
    aba-pmev-antes e aba-radar-antes e depois em aba-*-depois
  - validacao formal -- jest 816/816 em 125 suites, typecheck e eslint exit 0
    nos tocados, gate CWV APPROVED SOTA GOLD pos-mudanca (artefato 172104)
nao_verificado:
  - contorno fino de telas pequenas (mobile) das abas -- a verificacao visual
    foi em viewport desktop 1920; a mudanca remove apenas o wrapper, sem alterar
    breakpoints dos paineis
  - revisao humana do Tier 0 sobre as capturas depois (a ordem foi aplicar o
    padrao Radar; o veredito visual final e dele)
  - ritual das 23:30 e arbitragem do portao 8.3
revisoes_de_ancora:
  - registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
    caminhos:
    - frontend/src/components/simulator/ui/ToolContent.tsx
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
    - frontend/src/components/simulator/ui/ToolContent.tsx
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
    - frontend/src/components/simulator/ui/ToolContent.tsx
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-auditoria-quinzenal-integral
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-identidade-tinsel-alpha-free
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-sonarlint-12achados-deps
    caminhos:
    - frontend/src/components/simulator/ui/ToolContent.tsx
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-criterio-skill-metacognicao
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-cwv-watchdog-curas
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-equipe-virtus-operacao-espelho
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-handoff-canonico
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-impacto-avancado
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-impacto-pos-handoff
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-painel-ponte
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-reforco-calibrado
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-review-findings-avaliador
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-ritual-2330-aeris
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-snapshot-saude-e-paralelismo
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-sonar-a11y-deps
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Containers das abas abaixo do Atlas harmonizados no padrao Radar com moldura unica (2026-12-08, ordem do Tier 0); remocao do wrapper sota-card, nenhuma declaracao anterior invalidada."
---

# REGISTRO 2026-12-08 — Todas as abas abaixo do Atlas no padrão Radar

O Tier 0 rejeitou as bordas de cor clara em volta dos painéis das ferramentas e
apontou o container da aba Radar como padrão preferido. A medição explicou o
defeito: cada painel já traz container completo (`glass-panel` ou card próprio
com padding e borda), mas o `ToolContent` embrulhava cinco deles num segundo
container `sota-card` de fundo sólido claro — moldura dupla com padding somado,
exatamente a faixa visível na captura. A aba Radar nunca teve esse embrulho. A
harmonização remove os cinco wrappers, deixando cada painel com sua moldura
única, como no Radar; a aba Cenário já era nua e não mudou.
