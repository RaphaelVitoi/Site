---
title: "Memoria Coletiva e Acumulada - @chico (SOTA v8.0 GOLD)"
type: memory
status: active
owner: site-governance
updated_at: 2026-12-29
---

<!-- prettier-ignore -->
// [VITOI-AUDIT] Level: FULL | Derived_From: PARTIAL | Trigger: Proactive_Optimization

# Memoria Coletiva e Acumulada - @chico (SOTA v8.0 GOLD)

## Marcos Consolidados

- **2026-12-29:** Onda 1 VegaML (`9e28c910`: 4330 pseudo-rotulos + calibracao
  `3996fb8e5cac` + adapter `strategy_posture`); deps Python/JS + SonarLint
  FGS/RAG/MCP (`175905fe`); `SOTA_SUITE_WORKERS=3` e tipo `data` no
  `commit-msg` (`fa9e137f`); correcoes `provenance_gate` `:linha`, skip
  `test_laya_fase4_predict` e guardas `saude_da_malha` (`65ae3488`); fix race
  LSP do Pyrefly (`pyrefly.lspPath`), compressao Shannon de `GEMINI.md`
  (`2628->2167 B`, `77.4%`) e encerramento estrutural de `debugmcp`
  (`reparada` + leitura de `Estado` em `saude_da_malha`); feedback Tier 0
  `seq 122=9.7` (proatividade/adendo) e `seq 123=10.0`.
- **2026-12-27:** Elevacao deps Python/npm (`fastapi>=0.169.0`,
  `regex>=2026.12.28`, `typer>=0.30.1`, `edge-tts>=7.4.3`, `laya>=0.7.0`,
  `types-defusedxml/PyYAML 20261226`, `vega@^6.4.5`, `vega-embed@^8.0.1`;
  `tenacity>=9.1.4` mantido por `google-genai 3.12.0 <9.2.0`); 9 SonarLint
  (`S3776`/`S107`, `1543755e`); guard `ENABLE_LLAMA_SERVER` + consolidacao pisos
  (`a2a2e14c`); destilacao 4 memorias (`-57.5% B`, `8e4c12e9`); revisoes
  `httpmesh/bridge.py`, `autopoietic_daily_cycle.py`,
  `test_sprint1_security_and_pmev.py` e `Invoke-AnthropicTest.ps1` (stdin UTF-8
  `--data-binary '@-'` + `--fail-with-body`); OpenCode `:4096` + `orcarouter` +
  `Ensure-OpenCodeServer.ps1` + `Set-MissingApiKeys.ps1`; calibracao Tier 0
  `seq 121` (`9.8/10`, foco: refinar `TTL`, indexacao de marcos e debounce de
  lembretes da Trilogia Tier 1).
- **2026-11-22:** Higgsfield Seedance 2.5 + MCP `higgsfield` (OAuth PKCE,
  `c073003`), bumps
  `types-psutil`/`types-PyYAML`/`markdownlint-cli`/`@tanstack/react-virtual`,
  arquitetura ICM 5 camadas (`skills_library`, `sync_rules_ssot.py`,
  `core/skill_router.py`), modularizacao `CLAUDE.md` e motor `+ROI`
  (`core/decision_roi_engine.py`, `icm_evaluate_roi_decision`).
- **2026-11-21:** Elevacao `laya>=0.5.2` (`vegaml==0.18.0`) e
  `watchdog>=7.1.1,<8.0.0`, calibracao Tier 0 `seq 101`
  (`e2f14625-6123-4eeb-8b32-b889aff473d7`), propagacao anti-cold-start
  cross-harness (`AGENTS.md`, `DEVIN.md`, `HERMES.md`).
- **2026-10-08:** Auditoria backend (50 modulos, 6.038 statements,
  CVE-2026-104874, worker resiliency, Pyright) e evolucao frontend Next.js 16 /
  React 19 (SQLite unico `file:./prisma/dev.db`, touch targets `48px` 8/8 E2E
  WCAG 2.2, contraste `>=4.6:1`, pause rAF em `CfrRegretPanel`, throttling
  Canvas 60fps + `sr-only`, CLS/Quiz ICM/expurgo Supabase SSR).

## Aprendizados Sistemicos

1. Dependencias transitivas de parsers HTTP (`multidict` no `aiohttp`) requerem
   pinagem explicita em `requirements.txt` contra colisao algoritmica.
2. Persistencia em handlers de erro assincronos (`worker/loop.py`) deve ser
   encapsulada em `try/except Exception` apos `safe_release()`, impedindo que
   lock temporario do SQLite derrube o loop asyncio.
3. Evitar pastas na raiz que colidam com modulos stdlib Python (ex.: `math/`),
   pois geram shadowing de imports nativos.
4. Dependencias npm: `npm audit fix` nao-quebrante (`sharp`, `source-map-js`) +
   aceites formais em `data/npm_cve_acceptances.json` autorizados pelo Tier 0
   mantem o gate verde sem regressao.
5. Next.js + LibSQL/Prisma: harmonizar caminho relativo SQLite no `.env`
   (`file:./prisma/dev.db`) para evitar bancos fantasmas na raiz.
6. Pausar loops `requestAnimationFrame` quando inativos/convergidos para poupar
   CPU/GPU.
7. `watchdog>=7.1.1`: `PatternMatchingEventHandler` usa `PurePath.full_match()`;
   usar `["**/*.py", "*.py"]` e `ignore_patterns` com `**/<dir>/**`.
8. `laya>=0.5.2`: `PINNED_REVISIONS` reside em `laya.revisions` (stdlib-only,
   `torch_loaded=False`); `Site/AGENTS.md` tem teto duro de `2500 B` em
   `tests/test_governanca_agents.py`.
9. `https://mcp.higgsfield.ai/mcp` exige OAuth 2.0 PKCE via Clerk
   (`auth: "oauth"`, `sonda: "host"`); `HF_CREDENTIALS`/`HF_KEY` em
   `HKCU`/`HKLM` atendem SDK e REST.
10. Sincronizar `.venv` do `Site` sempre via `uv sync --all-groups --all-extras`
    (ou `--inexact`), evitando podar extras consumidos pelo `pyright`/`pytest`.
11. `llm.gemini_decisions.normalize_questions()` exige `criteria` (`dict`
    true/false em `noul`, `dict` opcao->descricao em `choice`, lista `0..N` em
    `score`); `DecisionResult.answers[qid]` devolve campos tipados.
12. Supressores `# noqa: S404` fora da whitelist do `pyproject.toml` disparam
    `record_anchor_gate.ps1` sem `# Record-Id: <id>` na mesma linha
    (`scripts/ops/*` ja liberado).

## Propostas Democraticas

- Manter suites combinadas de regressao backend + Playwright quality smoke
  integradas aos portoes locais.
