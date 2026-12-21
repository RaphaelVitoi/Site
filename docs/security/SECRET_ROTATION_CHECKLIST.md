---
title: "Secret Rotation Checklist"
id: secret-rotation-checklist
tipo: technical
escopo: site
autor: site-governance
criado_em: 2026-05-01
type: technical
status: active
owner: site-governance
updated_at: 2026-12-21
verificado:
  - "Caminhos vivos conferidos em 2026-12-21: `_env.ps1`, `_env.example.ps1`,
    `utils/env_loader.py` e `.husky/pre-push` existem; o quality-gate citado
    antes não existe em package.json e não há varredura de segredo no
    pre-commit."
nao_verificado:
  - "Estado dos provedores e das chaves não é verificável deste repositório; o
    checklist é operacional, não certificação."
---

# Secret Rotation Checklist

Status date: 2026-12-21

## Immediate Actions

- [ ] Rotate all `GEMINI_API_KEY_*` keys previously committed.
- [ ] Rotate all `OPENROUTER_API_KEY_*` keys previously committed.
- [ ] Rotate `API_SECRET_TOKEN` if ever shared in local/env artifacts.
- [ ] Revoke old keys in providers after confirming new keys are active.
- [ ] Update local `_env.ps1` with fresh values (never commit real values); a
      fonte canônica de produção é o Windows Registry (HKCU/HKLM), lido por
      `utils/env_loader.py`.

## Repository Hygiene

- [ ] Confirm `_env.ps1` is ignored (`.gitignore`) and contains placeholders
      only.
- [ ] Confirm no secret-like patterns in staged changes before each commit: não
      há varredura de segredo no pre-commit atual — rodar o `rg` abaixo no diff
      staged antes de commitar (lacuna declarada, não coberta por hook).
- [ ] Run `git log --all -- _env.ps1` and verify exposure history is known.
- [ ] If required, purge secret-bearing history with a dedicated rewrite plan.

## Developer Policy

- [ ] Keep example values only in `_env.example.ps1`.
- [ ] Never paste live keys in docs, tickets, chats, or test fixtures.
- [ ] Antes do push, rodar o portão completo: `npm run sota:audit`; o push
      executa a suíte verde/amarela via `.husky/pre-push`.

## Validation Commands

```powershell
rg -n "AIza[0-9A-Za-z_-]{20,}|sk-or-v1-[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}" -g "!node_modules/**" -g "!.venv/**"
npm run quality-gate
```
