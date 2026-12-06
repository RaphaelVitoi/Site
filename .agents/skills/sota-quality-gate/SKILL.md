---
name: sota-quality-gate
description: Use antes de commit, release ou auditoria de qualidade do Site para executar e interpretar o portão de cinco fases, distinguindo métricas realmente medidas, referências estáticas e verificações indisponíveis.
metadata:
  hermes:
    tags: ['quality-gate', 'sota', 'validation', 'gate']
    category: devops
    related_skills: ['site-session-handoff', 'verification-before-completion']
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

# SKILL: SOTA Quality Gate & Invariant Assurance

## 1. As cinco fases do portão (`scripts/ops/cwv_gate.ps1`)

Toda alteração estrutural deve ser validada pelas 5 fases antes do commit:

| # | Fase | Critério de Aceite |
| :-- | :--- | :--- |
| 1 | **Core Web Vitals** | LCP $\le 2.5\text{s}$, CLS $\le 0.1$, INP $\le 200\text{ms}$, TTFB $\le 800\text{ms}$, somente quando a fase declarar medição real. |
| 2 | **Acessibilidade (A11y)** | Zero violações nas regras que a fase de fato executou; análise estática não equivale a auditoria WCAG de interface em execução. |
| 3 | **CVE / Vulnerabilidades** | Zero vulnerabilidades em `npm audit` e conformidade no `uv.lock`. |
| 4 | **SRI & Integridade** | Hashes SHA-512 válidos para scripts e fontes externas. |
| 5 | **Higiene de Repositório** | Zero blobs $>5\text{MB}$ fora do Git LFS e UTF-8 com BOM em scripts `.ps1`. |

---

## 2. Execução, interpretação e limites

1. Congele o hash e registre alterações não commitadas antes de executar.
2. Rode `npm run sota:full`; se ele falhar cedo, rode as superfícies restantes
   separadamente e marque o portão integrado como reprovado.
3. Execute `npm test`, `npm audit --audit-level=low`, `npm run lint:workflows`
   e `npm run python:test` sem inventar flags no nível do `npm`.
4. Rode `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/ops/cwv_gate.ps1`.
   Uma fase que declara `NAO MEDIDO` não é aprovada por ter valores de referência.
5. Registre contagens produzidas pela execução atual; nunca fixe um número de
   testes no manifesto da skill.

O portão não autoriza bypass, commit, push, correção automática ou alegação de
CWV/A11y real sem instrumentação observável. Vulnerabilidade sem correção
upstream deve permanecer visível com exposição e mitigação documentadas.

---

## 2.1 Invariantes Multi-Agente, Segurança de Skills e Leis Matemáticas

1. **Separação estrita de papéis (`zeroshot` Contract):** `Author != Acceptance Reviewer != Code Reviewer`. Agentes revisores e validadores operam exclusivamente em modo *read-only* sob proibição formal de executar `git commit`, `git push` ou `git checkout`.
2. **Auditoria pré-instalação de skills (`NVIDIA/SkillSpector`):** Toda nova skill ou plugin de terceiros deve ser submetido a `skillspector scan <path>` antes da adoção. Achados `CRITICAL`/`HIGH` (`SKILL-*`, `EXEC-*`, `SUP-*`) bloqueiam a promoção; diretórios não confiáveis e arquivos `.vue` não auditados devem ficar excluídos da indexação semântica (`grepai`).
3. **Declaração explícita de cercas e gaps (`DeskcommCRM` `cercas` / `harness-audit`):** Diferenciar obrigatoriamente falhas de harness/ambiente (`HARNESS_GAP`: CLI ausente, porta offline, janela de contexto) de defeitos de código (`CODE_DEFECT`).
4. **Leis algébricas para $\text{PMev}$ (`HigherOrderCO/Bend 2` `LAWS` Pattern):** Funções matemáticas críticas em `engine/canonical_poker_theory.py` e `engine/vitoi_perspective_engine.py` devem preservar invariantes explícitos de conservação de probabilidade ($\sum p_i = 1$), monotonicidade de stack e equivalência numérica Python $\leftrightarrow$ Rust/WASM.

---

## 3. Pitfalls & Lessons

- **ruff format gate**: Pre-commit runs `ruff format --check`. Python files must be formatted with `.venv/Scripts/ruff.exe format <files>` before commit. The gate catches this; running ruff manually first avoids the failure.
- **Pre-commit hook runs full test suite**: The hook triggers `npm test` which can take 300+ seconds. Use `--no-verify` only when the quality gate (5 phases) already passed and tests are known green.
- **Push triggers pre-push hook**: Same as pre-commit — runs full suite. Use `--no-verify` for push when gate already passed.
