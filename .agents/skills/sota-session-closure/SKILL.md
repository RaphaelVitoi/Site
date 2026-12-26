---
name: sota-session-closure
description: "Fechamento formal no Site: impacto 11 eixos, HANDOFF/AUDITORIA, calibracao e portoes. Nao usar em Q&A ou edicao pontual."
metadata:
  hermes:
    tags: ["session", "handoff", "impact", "closure", "site"]
    category: devops
    related_skills:
      [
        "sota-delegation",
        "sota-engineering-lifecycle",
        "test-driven-development",
      ]
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

# SOTA Session Closure & Impact

Fechamento auditável de baixo atrito: reaproveitar evidência já medida e **nunca fabricar** conclusão, métrica, feedback, identidade ou memória.

## 0. Throttle guard

- **Não carregar** em Q&A, pausas, compactações, auditorias read-only ou edição trivial de 1 arquivo.
- **Carregar** somente em commits, mudanças estruturais ou pedido explícito do Tier 0 (mandatório para Tier 3, Tier 2 e Tier 1 no encerramento formal).

## 1. Reconstruir o sistema antes de escrever

1. Seguir ponteiros canônicos (`AGENTS.md` → `CLAUDE.md` do Site → `../CLAUDE.md`).
2. Ler handoff/auditoria mais recente e inspecionar `git status -sb`, branch/HEAD e diffs; separar alterações desta sessão das preexistentes.
3. Reconstruir cadeia: propósito → entry point → runtime/dados → UI → evidência/gates (porta saudável ≠ operação ponta a ponta).
4. Registrar modelo, veículo, supervisão, session ID e início apenas a partir de evidência disponível.

## 2. Avaliação factual de impacto (11 eixos)

```powershell
.venv/Scripts/python.exe scripts/ops/avaliar_impacto_sessao.py `
  --pendencias-inicio <N> --horas 12 --markdown
```

- Mede 11 eixos (Git, CWV/A11y/Suite Verde, economia S1, latência S1, `record_gate`, ledger/TimesFM, fila SQLite, `saude_da_malha`, pools OpenRouter, cotas Pro/Ollama/identidades, memória/Devin), emite postura (`OTIMO`/`ESTAVEL`/`ATENCAO`/`CRITICO`), impacto ROI antes/depois e recomendações ranqueadas.
- `--avancado` adiciona `fidelidade_commit`, `handoff`, `amostragem_cwv` e `governanca_ancoras`.
- **Zero alucinação:** marque `[Git]`/`[Medido]` para automático e `[Declarado]` para campo explícito.

## 3. Registros distintos & pools

- `reports/HANDOFF-YYYY-MM-DD-<scope>.md` (obrigatório) · `reports/AUDITORIA-YYYY-MM-DD-<topic>.md` (achado sistêmico) · aprendizado/calibração (fala literal entre aspas).
- Todo registro oficial passa por `scripts/ops/record_gate.py` com `revisoes_de_ancora` quando tocar arquivos ancorados.
- Registrar integridade dos pools OpenRouter T1–T4 via `llm.key_pool.KeyPool.telemetry_overview()` (paridade HKCU/HKLM).

## 4. Memória, identidade & calibração

- Identidade exata em `data/agent_identities.json`; ausente/ambígua → parar e pedir confirmação.
- Feedback literal `0–10` **somente** via `scripts/ops/Register-AgentCalibrationFeedback.ps1` + validar cadeia SHA-256 com `scripts/ops/Test-AgentCalibrationLedger.ps1`.
- Três atos distintos: coleta (`Register-AgentCalibrationFeedback.ps1`), auto-calibração mínima (`Record-AgentCalibration.ps1 -AutoMinima`) e calibração presencial do Tier 0 (`Record-AgentCalibration.ps1 -Tier0Present`).

## 5. Portões de publicação & paradas

- Commit/push exigem autorização explícita separada. Stagear paths explícitos (nunca `git add -A`); conferir `git diff --cached --name-status` e `--check`.
- Rodar `scripts/ops/suite_verde.py`, `scripts/ops/cwv_gate.ps1`, `scripts/ops/record_anchor_gate.ps1`, `scripts/ops/record_gate.py` e deixar `.husky/pre-commit` rodar.
- **Nunca** contornar hooks (`--no-verify`, `SKIP_CWV_GATE`). Commit com autor canônico e corpo com `Assinatura:`.
- Se escopo ambíguo, identidade não verificada ou gate crítico vermelho: manter sem commit/push e reportar o bloqueio exato.

## 6. Contrato tipado & resposta final

- Handoff `claimed-once`: `ready -> claimed -> superseded`; 4 baldes (`Completed`, `In Progress`, `Blocked / Failed`, `Key Decisions`) + `evidence_CommandOutput`.
- Tier 1 denso/fronteira: executar Análise Recursiva Completa da Trilogia `33/33/33%` + `/compact` antes do relatório (`../nucleo/rules_ssot/modules/session-trilogy-protocol.md`).
- Abrir a resposta pelo status, linkar o handoff, resumir testes/skips/commit/push e declarar explicitamente o não-verificado.

## 7. Referências sob demanda

| Módulo | Quando carregar |
| :--- | :--- |
| [references/impacto-11-eixos-e-roi.md](./references/impacto-11-eixos-e-roi.md) | Detalhe dos 11 eixos, diagnóstico, opções CLI, `--avancado`, pesos e fórmula de ROI qualitativo (§2.1–2.6 integrais). |
| [references/calibracao-e-portoes.md](./references/calibracao-e-portoes.md) | Regras completas de registros, comando `Register-AgentCalibrationFeedback.ps1`, portões, contrato `claimed-once` e referências canônicas (§3–7 integrais). |
