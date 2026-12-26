---
name: sota-engineering-lifecycle
description: "Ciclo de engenharia SOTA (/think, /nano, Target Lock, /review, /qa, /security, /ship, /guard) e portao 5 fases."
metadata:
  hermes:
    tags: ["engineering", "lifecycle", "quality-gate", "target-lock", "sota"]
    category: engineering
    related_skills: ["sota-delegation", "sota-session-closure", "test-driven-development"]
---

# SOTA Engineering Lifecycle

Unifica planejamento, execução cirúrgica (Target Lock), revisão, QA, segurança, entrega e portão de 5 fases.

## 1. Modos / Fases

| Comando | Foco | Saída |
| :--- | :--- | :--- |
| `/think` | Arquitetura, invariantes, pre-mortem | Plano mínimo + riscos |
| `/nano` | Micro-patch cirúrgico (1–4 arqs) | Menor diff + prova |
| `/review` | Revisão de código/contrato | Findings priorizados |
| `/qa` | Evidência de runtime/E2E/CWV | Exit codes + métricas |
| `/security` | Segredos, auth, OWASP, CVEs | Parecer fail-closed |
| `/ship` | Pre-commit, Suite Verde/Amarela, âncoras | Pronto para commit autorizado |
| `/guard` | Integridade/portão 5 fases | `SUCESSO` / `FRÁGIL` / `FALHOU` |

## 2. Invariantes & Proibições

- **Target Lock:** editar somente arquivos autorizados no escopo; zero Boy Scout fora do delta.
- **Evidência real:** exit code e contagem fresca após a última edição (`test-driven-development`).
- **Proibido:** `--no-verify`, `SKIP_CWV_GATE`, segredos em texto claro, commit/push sem ordem do Tier 0.

## 3. Referência Integral sob Demanda

- [references/ciclo-completo.md](./references/ciclo-completo.md) — detalhamento integral do ciclo, portão de 5 fases e regras de execução.
