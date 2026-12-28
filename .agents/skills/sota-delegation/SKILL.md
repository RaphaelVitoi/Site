---
name: sota-delegation
description: "Delegacao SOTA: Orca Azul (piramide), Fleuma Vermelho (10-90s, 1-4 arqs, Nod), Marionetista (Pipeline-3) e Scout read-only."
metadata:
  hermes:
    tags: ["delegacao", "orca", "fleuma", "sprint", "scout"]
    category: governance
    related_skills:
      [
        "sota-engineering-lifecycle",
        "sota-session-closure",
        "icm-skills-router",
      ]
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

# Delegação SOTA — Azul (Orca), Vermelho (Fleuma), Overlay (Marionetista) & Scout

Escolha o regime pelo risco; não reexecute cerimônia.

## 0. Escolha do regime

| Regime | Quando | Duração | Escrita |
| :--- | :--- | :--- | :--- |
| **Orca Azul** (padrão) | missão multi-turno, decisão, gate, sprint ($o(n^2)$ transversal); **L1** p/ auditoria read-only pura (0 edições) | ≥ 5 min (L1: minutos) | worktree isolado, fatias disjuntas (L1: 0 escrita) |
| **Fleuma Vermelho** | micro-patch, hotfix, contrato pontual com **incisão real** (pulso $\Theta(T)$); não usar em read-only puro | 10–90 s | in-place, 1–4 arquivos, Target Lock rígido |
| **Marionetista** (overlay) | sprint longa com stall medido ou ordem do Tier 0 | horas | igual ao Azul, com destrave ativo |
| **Scout** (modo) | incógnitas antes do plano (onde está X, quem consome Y) | minutos | read-only |

Em dúvida → Azul. Fleuma é exceção cirúrgica; Marionetista é exceção de coordenação; Scout é sempre read-only.

## 1. Leis comuns a todos os regimes

1. **Evidência:** nada sobe sem ponteiro (path, comando, número, hash, id).
2. **Target Lock:** só o delta autorizado; interfaces fora do escopo intactas.
3. **Sem commit/push** sem ordem expressa do Tier 0 (ou Tier 1 delegado e registrado).
4. **Reply por mailbox/thread** da ordem (chat sozinho não alerta).
5. **Reporte** mudou / verificado / não-verificado / resta; resíduo nomeado com id e dono.
6. **Segurança:** credencial só do Registry; nunca ampliar ACL/firewall/CORS/CDP; medir listener antes de matar processo; nunca contornar hook.
7. **Feudo é preferência:** na indisponibilidade, outro do mesmo tier executa e a decisão fica no nó competente.
8. **Fonte primária:** no impasse, leia pelo link antes de responder (`Site/docs/orca-team-links.md`; arcabouço sob demanda via `orca_bridge.py registry-query --keyword <termo>` — nunca carregar inteiro na abertura).

## 2. Orca Azul — Resumo Executivo

- **Pirâmide:** `Tier 0 → Tier 1 → Virtus (líder) → {Argus, Artifex, Sentinela, Fio} → Virtus → Ars (gate bloqueante) → Virtus → Tier 1 → Tier 0`. Transversais sem bloqueio: **Aeris** (passado/longitudinal) e **Kunstwollen** (futuro/pre-mortem/criação).
- **Fast-paths:** **L1** (read-only, 0 escrita): `Tier 1 → especialista → Tier 1` (sem Virtus/Ars); **L2** (escopo restrito): `Tier 1 → Virtus → (Artifex + Sentinela/Ars) → Virtus → Tier 1`; **L3** (release/alto risco): cadeia integral + pre-mortem + gate Ars + propagação 6/6 + `revisoes_de_ancora`.
- **Modo "resolvido":** não crítico se resolve no nó competente com `devolutorio` (`aprendizado`, `ajuste`, `gatilhos`); sobe ao vértice só irreversível, credencial, produção pública ou constitucional.
- **Compressão:** teto `≤ 2.000 chars` de narrativa + ponteiros obrigatórios (`missao_id`, `fatia_id`, `membro`, `veredito`, `evidence[]`).
- **Primitivas:** `orca_bridge.py chat-send` (`chat_fanout <= 2`, waits `≤ 300 s`, `.ps1` via `&`); anti-loop (`request_id`, `origin_conductor`, `hop_count < max_hops`); 1 executor por worktree (`lease-check`/`lease-release`).
- **Curadoria Fio pré-subida:** `Virtus rascunho → Fio curadoria (carimbo fio_curadoria: carimbada) → Virtus envelope final → Tier 1 → Tier 0`. Contrato: `schemas/orca_handoff_contract.schema.json`.

## 3. Fleuma Vermelho — Resumo Operacional (Autocontido para Nod)

- **Escopo fixo:** repo `Site`, **1–4 arquivos**, **10–90 s**, in-place, zero daemon, zero memória persistente.
- **Roster:** `Phlegma (V1 contenção) > Crux (V5 prova independente, Tri-State) > Scintilla (V2 foco) / Acies (V3 rigor+antevisão) / Cauter (V4 menor diff); Cinis (V6 cinza fértil e dissolução)`.
- **Cascata:** `gemini-3.5-flash-lite` (API Google) → OpenRouter T3/T4 → local (Ollama / Laya S1 `:8192`) por último.
- **Ponte MCP `fleuma-bridge`:** `http://127.0.0.1:8933/servers/fleuma-bridge/mcp`.
- **Sequência obrigatória (1×):** `fleuma_status` → `fleuma_contract` (Target Lock 1–4 arquivos + prova na allowlist: `pytest`, `python -m pytest`, `ruff check`, `python -m ruff check`; sem shell) → `fleuma_pulse` (aguardar até 90 s).
- **Retorno e escalonamento:** sempre devolver `verdict` (`SUCESSO`/`FRÁGIL`/`FALHOU`), mudou, verificado, não-verificado, resta, `cinza_fertil` e `rolled_back`. Se `FRÁGIL`/`FALHOU`, `> 4` arquivos ou `> 90 s` → relatar `error` e escalar para Orca/Tier 1 (nunca disparar 2º pulso sem ordem; nunca commit/push).
- **Auditoria read-only pura (0 edições):** NÃO disparar `fleuma_pulse` (exige incisão para acionar a prova V5 e retorna `FRÁGIL`/`"pulso sem incisao"`); despachar direto **Orca Azul L1** (subagentes read-only frescos `@acies` + `@crux`).

## 4. Marionetista & Scout — Resumo Executivo

- **Marionetista (overlay):** entra só por ordem do Tier 0 ou stall medido. Usa **Pipeline-3** (pacotes de 3 tasks sequenciais P1→P2→P3; ganho medido `8,9×`). Código só com **vermelho provado**. Ao encerrar sprint, abortar pacotes pendentes no ato. Fechamento T10 grava `rl-record --sync` em `data/orca_rl_ledger.jsonl`.
- **Scout (read-only):** até `4` sondas `explore` ortogonais em paralelo (`subagent_depth = 1`), sem escrita, resposta `EVIDENCIA | CONCLUSAO | NAO_VERIFICADO`. Sem contexto fresco isolado → **PARE**.

## 5. Referências sob demanda

| Módulo | Quando carregar |
| :--- | :--- |
| [references/orca-azul-protocolo.md](./references/orca-azul-protocolo.md) | Topologia, RACI/escrita, orçamento de subagentes (32 GB/16 cores), template Scout, barramento cross-CLI, GitHub/PRs, Suite Verde vs Amarela e curadoria Fio (§2–11 integrais). |
| [references/fleuma-vermelho.md](./references/fleuma-vermelho.md) | Fronteira Fleuma vs Orca, sequência V1–V6, cascata e política completa Nod/`fleuma-bridge` (§12–15 integrais). |
| [references/marionetista-overlay.md](./references/marionetista-overlay.md) | Pipeline-3, loop operacional, primitivas Orca (`run/task/dispatch/decision_gate/ask/--retry-request/worker-start`), T10 e guardrails (§16–23 integrais). |
| [references/consulta-sob-demanda.md](./references/consulta-sob-demanda.md) | Consulta sob demanda de contratos e ponteiros auxiliares. |
