---
id: registro-2026-12-11-cifix-wcag-animacao-py313
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T19:08:45-03:00
commit: c38a6748
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "run 48883977901 dissecada: Frontend falhou so no WCAG desktop (1 failed/15 passed) e Python 3.13 so no teste novo do homologar; 3.15 verde, 3.12 cancelada por fail-fast"
  - "elemento do contraste identificado em probe contra o build de producao: p.text-text-muted.mb-8 opacity-90 assentado a ~9:1; o CI o capturou mid-animacao (~35% de opacidade, falso 3.85:1)"
  - "apos encerrarAnimacoes, o mesmo build stale reprova o simulador SO por aria-required-* (codigo pre-fix) com zero color-contrast — corrida eliminada localmente"
  - "teste do homologar registra sys.modules antes do exec_module (correcao do AttributeError __dict__ no 3.13); suite laya local verde (6 passed no arquivo novo)"
nao_verificado:
  - "veredito final nas matrizes 3.12/3.13 e no WCAG: run de CI pos-push deste commit"
revisoes_de_ancora:
  - registro: "auditoria-2026-10-08-integralidade-frontend"
    caminhos:
      - "frontend/tests/accessibility/qualitySmoke.spec.ts"
    parecer: "Helper encerrarAnimacoes antes do axe no loop auditado e no runAxe: animações de entrada finalizadas para a auditoria medir a UI assentada (o CI capturou um elemento a ~35% de opacidade com contraste falso de 3.85:1; assentado ~9:1). Nenhuma asserção ou rota alterada."
  - registro: "handoff-2026-10-08-remediacao-e-evolucao-frontend"
    caminhos:
      - "frontend/tests/accessibility/qualitySmoke.spec.ts"
    parecer: "Helper encerrarAnimacoes antes do axe no loop auditado e no runAxe: animações de entrada finalizadas para a auditoria medir a UI assentada (o CI capturou um elemento a ~35% de opacidade com contraste falso de 3.85:1; assentado ~9:1). Nenhuma asserção ou rota alterada."
  - registro: "registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system"
    caminhos:
      - "frontend/tests/accessibility/qualitySmoke.spec.ts"
    parecer: "Helper encerrarAnimacoes antes do axe no loop auditado e no runAxe: animações de entrada finalizadas para a auditoria medir a UI assentada (o CI capturou um elemento a ~35% de opacidade com contraste falso de 3.85:1; assentado ~9:1). Nenhuma asserção ou rota alterada."
  - registro: "registro-2026-10-08-auditoria-e-evolucao-frontend"
    caminhos:
      - "frontend/tests/accessibility/qualitySmoke.spec.ts"
    parecer: "Helper encerrarAnimacoes antes do axe no loop auditado e no runAxe: animações de entrada finalizadas para a auditoria medir a UI assentada (o CI capturou um elemento a ~35% de opacidade com contraste falso de 3.85:1; assentado ~9:1). Nenhuma asserção ou rota alterada."
  - registro: "registro-2026-10-27-estabilizacao-completa-esteira-ci-github-actions"
    caminhos:
      - "frontend/tests/accessibility/qualitySmoke.spec.ts"
    parecer: "Helper encerrarAnimacoes antes do axe no loop auditado e no runAxe: animações de entrada finalizadas para a auditoria medir a UI assentada (o CI capturou um elemento a ~35% de opacidade com contraste falso de 3.85:1; assentado ~9:1). Nenhuma asserção ou rota alterada."
  - registro: "registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke"
    caminhos:
      - "frontend/tests/accessibility/qualitySmoke.spec.ts"
    parecer: "Helper encerrarAnimacoes antes do axe no loop auditado e no runAxe: animações de entrada finalizadas para a auditoria medir a UI assentada (o CI capturou um elemento a ~35% de opacidade com contraste falso de 3.85:1; assentado ~9:1). Nenhuma asserção ou rota alterada."
---

# REGISTRO — CI: animação assentada antes do axe + exec_module no Py3.13

A run `48883977901` falhou em dois pontos independentes, nenhum deles
regressão de produto:

1. **WCAG desktop (1/16)**: `color-contrast` 3.85:1 num `<p class="mb-8…">`
   do simulador, capturado **durante a animação de entrada** (~35% de
   opacidade efetiva). Assentado, o mesmo elemento está a ~9:1 (medido em
   probe local contra build de produção: cor computada `rgb(199,207,219)`,
   `opacity-90`). Correção de determinismo no spec: finalizar as animações
   (`getAnimations().finish()`) antes do axe, no loop auditado e no
   `runAxe`. Prova local: no build stale (pré-fix ARIA), o simulador
   reprova só por `aria-required-*` — zero `color-contrast`.
2. **Py3.13 (1 teste)**: o teste novo do homologar carregava o módulo via
   `exec_module` sem registrar em `sys.modules`; dataclasses resolvem
   anotações via `sys.modules[cls.__module__].__dict__` e quebram no 3.13
   do CI. Registro explícito antes do exec (receita padrão importlib).

Evidência (comandos literais desta rodada):

```text
gh run 48883977901 jobs/steps/logs        -> WCAG 1 failed/15 passed; py3.13 FAILED test_homologar... (__dict__)
probe prod :3100 (build stale)            -> .mb-8 unico: p.text-text-muted opacity-90 #c7cfdb assentado
qualitySmoke --grep "simulator has no axe" (stale, pos-fix) -> so aria-required-*; zero color-contrast
pytest test_laya_gpu_sidecar_bridge       -> 6 passed (3.15 local)
eslint/prettier qualitySmoke.spec.ts      -> EXIT 0
```
