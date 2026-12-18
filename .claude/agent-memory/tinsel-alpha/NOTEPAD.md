---
title: "NOTEPAD (memoria de trabalho) - @tinsel-alpha"
type: memory
status: active
owner: site-governance
updated_at: 2026-12-18
---

# NOTEPAD — memória de trabalho do Tinsel Alpha Free

> Scratch **da sessão corrente**: sobrevive à compactação, não à sessão. Ao
> fechar sessão não trivial: promovo o que presta (fato caro de redescobrir, com
> número) para `MEMORY.md` e limpo este arquivo. O que é "o que foi feito" (log)
> morre aqui — não vai para memória.

## Âncora da sessão (2026-12-18)

- **Poda de memória (ordem do Tier 0, "Aprovo").** 16–17/12 consolidados no
  `MEMORY.md` nesta data; frontmatter do MEMORY bumpado. Backup pré-poda:
  `MEMORY.md.bak-20261218-pre-poda` e `NOTEPAD.md.bak-20261218-pre-poda`.
- **Default do harness corrigido:** root `model` do
  `~/.config/opencode/opencode.json` estava em
  `local-ollama/qwen2.5-coder:7b-instruct-q5_K_M`; agora
  `opencode/deepseek-v4.1-flash-free` (backup
  `opencode.json.bak-20261218-pre-default-model`). Contradizia o M.O. §1.5 e o
  `model_catalog.json`.
- **Backend do condutor:** `opencode/muse-ember-1.1-free` (16/12) →
  `opencode/deepseek-v4.1-flash-free` (18/12). Identidade `tinsel-alpha-free`
  inalterada — o tier é do modelo, a identidade é do condutor.

## Fila de carry-over (pendências herdadas — dono: Tier 0)

Declaradas no frontmatter do relatório Goldfish
(`reports/reviews/goldfish_review_20261207.md`), lidas pelo `record_gate.py`;
encerram por append em registro novo (`pendencias_resolvidas:`), nunca por
edição retroativa.

- `home-sistema-editorial` — migrar a home (hex avulsos, largura bespoke, vídeo
  autoplay) para tokens e container do sistema (M10/M11).
- `navegacao-disclosure` — disclosure completo do submenu desktop do Header
  (M15) e agrupamento/onboarding das abas do simulador (M14).
- `templo-exposicao-publica` — decidir exposição pública vs. protegida do Templo
  e glossário dos módulos (M13).
- `project-context-drift` RESOLVIDO 2026-12-07 — arquivado e blindado; ver
  `REGISTRO-2026-12-07-project-context-arquivado-blindado.md`. Resíduo
  `COHERENCE_MANIFEST` camada 3 resolvido na rodada seguinte.

## Estado vivo

- Identidade: `agent_identities.json` + `model_catalog.json` (Tier 1b,
  `opencode@tinsel-alpha-free`, `noreply@opencode.ai`).
- Schedule agêntico quinzenal ATIVO: auditoria integral dias 1 e 16 09:00
  (America/Sao_Paulo), id `aut_2514a42650013X5bW5fvDN68sL`; desenho em
  `reports/REGISTRO-2026-12-07-auditoria-quinzenal-integral.md`.
- Permissão de shell: git add/commit/push = allow desde 2026-12-07 (config do
  harness).
- Malha medida em 18/12: `saude_da_malha.py` limpo; portas 3000/8788/8931/8933/
  9931/11434/17042 ouvindo; HEAD `15f81080`; 3 relatórios do ritual 17/12
  modificados e não commitados.
- R7 (destilar MEMORY) exercido nesta sessão: poda conservadora — 1282→1209
  linhas (87541→82114 B antes da entrada de fecho) em `MEMORY.md`, fatos caros
  preservados, logs efêmeros/intermediários superados descartados; ver
  `MEMORY.md` 2026-12-18. `NOTEPAD.md` 382→61 linhas no reset; backups em
  `.bak-20261218-pre-poda`. Alterações de memória não commitadas (sem ordem).
