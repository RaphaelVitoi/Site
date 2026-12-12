---
id: registro-2026-12-11-gate-wcag-simulator-biblioteca
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T16:00:45-03:00
commit: 41cbc9e7
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "run CI 48851933763 (commit 68773ec8): loop AUTH_SECRET zerado (0 linhas no log), suite WCAG executou 10 passed/6 failed — falhas reais antes mascaradas pelo timeout de boot"
  - "simulador: fieldset removido de dentro do tablist (ownership tablist->tab restaurada); jest simulatorNavigation 3/3 verde com teste de propriedade atualizado"
  - "biblioteca: label com accent-violet-light, contraste 5.81:1 calculado vs #0f172a (formula calibrada no token atual: 4.32 calculado vs 4.31 axe)"
  - "harness: AUTH_URL com fallback no env.webServer elimina UntrustedHost do Auth.js em producao/CI"
  - "typecheck, eslint e prettier limpos nos 4 arquivos tocados"
nao_verificado:
  - "suite WCAG completa em build fresco (prova: build isolado local e/ou run CI pos-push em acompanhamento)"
  - "job Security Headers do pipeline (skipped enquanto o job frontend falhar; roda apos frontend verde)"
revisoes_de_ancora:
  - registro: "handoff-2026-09-14-pagina-icm-contra-a-mesa-real"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/page.tsx"
    parecer: "Label 'Abrir o Atlas' de text-accent-violet para text-accent-violet-light: contraste medido pelo axe 4.31:1 (< 4.5 WCAG AA em texto de 12px) -> 5.81:1 calculado na variante light; token base accent-violet inalterado."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/page.tsx"
    parecer: "Label 'Abrir o Atlas' de text-accent-violet para text-accent-violet-light: contraste medido pelo axe 4.31:1 (< 4.5 WCAG AA em texto de 12px) -> 5.81:1 calculado na variante light; token base accent-violet inalterado."
  - registro: "registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/page.tsx"
    parecer: "Label 'Abrir o Atlas' de text-accent-violet para text-accent-violet-light: contraste medido pelo axe 4.31:1 (< 4.5 WCAG AA em texto de 12px) -> 5.81:1 calculado na variante light; token base accent-violet inalterado."
  - registro: "registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/page.tsx"
    parecer: "Label 'Abrir o Atlas' de text-accent-violet para text-accent-violet-light: contraste medido pelo axe 4.31:1 (< 4.5 WCAG AA em texto de 12px) -> 5.81:1 calculado na variante light; token base accent-violet inalterado."
  - registro: "registro-2026-09-18-integracao-referencial-aula12-e-downward-drift"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/page.tsx"
    parecer: "Label 'Abrir o Atlas' de text-accent-violet para text-accent-violet-light: contraste medido pelo axe 4.31:1 (< 4.5 WCAG AA em texto de 12px) -> 5.81:1 calculado na variante light; token base accent-violet inalterado."
  - registro: "registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system"
    caminhos:
      - "frontend/playwright.quality.config.ts"
    parecer: "AUTH_URL com fallback para a origem do harness (127.0.0.1:3100) no env.webServer: sem ela o Auth.js lanca UntrustedHost em runtime de producao no CI (erros em /api/auth/*); ambiente real tem precedencia."
  - registro: "registro-2026-12-07-auditoria-visual-integral"
    caminhos:
      - "frontend/src/components/simulator/ui/SimulatorNavigation.tsx"
      - "frontend/src/tests/simulator/simulatorNavigation.test.tsx"
    parecer: "fieldset (role group implicito) removido de dentro do tablist do simulador: quebrava a propriedade tablist->tab (axe aria-required-children/parent, critico, medido no gate WCAG pos-correcao do boot). Agrupamento mantido apenas visual (div generico + separadores + flexGrow); nomes acessiveis das abas inalterados; teste atualizado para afirmar propriedade sem grupo intermediario."
  - registro: "registro-2026-12-07-m13b-m17-m21-m22"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/page.tsx"
    parecer: "Label 'Abrir o Atlas' de text-accent-violet para text-accent-violet-light: contraste medido pelo axe 4.31:1 (< 4.5 WCAG AA em texto de 12px) -> 5.81:1 calculado na variante light; token base accent-violet inalterado."
  - registro: "registro-2026-12-07-pendencias-goldfish-m10-m15"
    caminhos:
      - "frontend/src/components/simulator/ui/SimulatorNavigation.tsx"
      - "frontend/src/tests/simulator/simulatorNavigation.test.tsx"
    parecer: "fieldset (role group implicito) removido de dentro do tablist do simulador: quebrava a propriedade tablist->tab (axe aria-required-children/parent, critico, medido no gate WCAG pos-correcao do boot). Agrupamento mantido apenas visual (div generico + separadores + flexGrow); nomes acessiveis das abas inalterados; teste atualizado para afirmar propriedade sem grupo intermediario."
  - registro: "registro-2026-12-08-goldfish-fatia1"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/page.tsx"
    parecer: "Label 'Abrir o Atlas' de text-accent-violet para text-accent-violet-light: contraste medido pelo axe 4.31:1 (< 4.5 WCAG AA em texto de 12px) -> 5.81:1 calculado na variante light; token base accent-violet inalterado."
  - registro: "registro-2026-12-08-goldfish-fatia2"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/page.tsx"
    parecer: "Label 'Abrir o Atlas' de text-accent-violet para text-accent-violet-light: contraste medido pelo axe 4.31:1 (< 4.5 WCAG AA em texto de 12px) -> 5.81:1 calculado na variante light; token base accent-violet inalterado."
  - registro: "registro-2026-12-08-goldfish-fatia4"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/page.tsx"
    parecer: "Label 'Abrir o Atlas' de text-accent-violet para text-accent-violet-light: contraste medido pelo axe 4.31:1 (< 4.5 WCAG AA em texto de 12px) -> 5.81:1 calculado na variante light; token base accent-violet inalterado."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos:
      - "frontend/src/components/simulator/ui/SimulatorNavigation.tsx"
      - "frontend/src/tests/simulator/simulatorNavigation.test.tsx"
    parecer: "fieldset (role group implicito) removido de dentro do tablist do simulador: quebrava a propriedade tablist->tab (axe aria-required-children/parent, critico, medido no gate WCAG pos-correcao do boot). Agrupamento mantido apenas visual (div generico + separadores + flexGrow); nomes acessiveis das abas inalterados; teste atualizado para afirmar propriedade sem grupo intermediario."
---

# REGISTRO — Gate WCAG executando: ARIA do simulador, contraste da biblioteca, AUTH_URL

Com o boot do webServer corrigido, a run `48851933763` executou a suíte de
qualidade pela primeira vez em muito tempo: **10 passed / 6 failed**, com
três causas distintas (duplicadas desktop/mobile):

1. **/simulador (crítico)** — `aria-required-children`/`aria-required-parent`:
   o `tablist` continha `fieldset`s (role `group` implícito) e os tabs
   (`#simulator-tab-*`) estavam aninhados neles, fora da propriedade do
   tablist. Correção: agrupamento apenas visual (div genérico + separadores
   + flexGrow), nomes acessíveis inalterados; teste atualizado.
2. **/biblioteca (sério)** — `color-contrast` 4.31:1 no label "Abrir o
   Atlas" (`text-accent-violet`, 12px sobre `#0f172a`). Correção:
   `text-accent-violet-light` (5.81:1 calculado), token base intacto.
3. **Harness** — `[auth][error] UntrustedHost` em `/api/auth/*` por ausência
   de `AUTH_URL` no runtime de produção do CI. Correção: `AUTH_URL` com
   fallback para a origem do harness no `env.webServer`.

Evidência (comandos literais desta rodada):

```text
gh run 48851933763 log (job frontend)        -> AUTH_SECRET: 0 linhas; '6 failed / 10 passed (24.1s)'
blocos de falha do reporter                  -> aria-required-children/parent (simulator x3), color-contrast 4.31 (library x2 + quiz)
check_contrast.py                            -> atual 4.32 (axe 4.31); violet-light 5.81:1 vs #0f172a
jest simulatorNavigation                     -> 3 passed, EXIT 0
npm run typecheck / eslint / prettier        -> EXIT 0 nos tocados
```
