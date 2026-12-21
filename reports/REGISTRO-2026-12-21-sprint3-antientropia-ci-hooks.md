---
id: registro-2026-12-21-sprint3-antientropia-ci-hooks
tipo: registro
escopo: Sprint 3 da avaliacao pos-merge (2026-12-21) -- destilacao tinsel-alpha/MEMORY.md (18510->8806 B, 44%), retencao 30d em ciclo_obsolescencia.py, hardening .husky/pre-commit, gate real LaTeX em sota-ci.yml e correcao dos 6 escapes de subscrito em docs/
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-21T14:42:00-03:00'
atualizado_em: '2026-12-21T14:42:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- .claude/agent-memory/tinsel-alpha/MEMORY.md
- .github/workflows/sota-ci.yml
- .husky/pre-commit
- docs/audits/2026-06-11_SOTA_MTT_Vanilla_Purification_Audit.md
- docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
- scripts/ops/ciclo_obsolescencia.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 49c036b4c2c83efaba5ba46ca284b2ec73dbcedb
  session_id: 040f6c9f-ba13-4fe1-99e4-df792598372f
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-21'
verificado:
- 'tinsel-alpha/MEMORY.md destilado de 18510 para 8806 bytes (44% do teto HAC 20000); cronologia 2026-12-14..20 rotacionada verbatim para archive/obsoletos/agent-memory/tinsel-alpha/ (gitignored).'
- 'ciclo_obsolescencia.py: RETENCAO_MEMORIA_DIAS alinhado de 7 para 30 dias; ruff check e ruff format --check verdes.'
- '.husky/pre-commit: -c core.quotePath=false, ruff format --check em .py staged e --diff-filter=ACMRD; sintaxe validada via Git sh -n.'
- 'check_latex_integridade.py verde nos 2 docs apos correcao dos 6 escapes de subscrito invalidos.'
nao_verificado:
- 'RaphaelVitoi/security (security/mcp-server) fora de escopo nesta sprint por decisao do Tier 0.'
- 'Execucao real do novo step LaTeX em sota-ci.yml no GitHub Actions ocorrera apos push.'
---

# Registro — Sprint 3 (Anti-Entropia, CI/Hooks & LaTeX)

- **`.claude/agent-memory/tinsel-alpha/MEMORY.md`:** destilada de `18.510` para `8.806` bytes (**44%** do teto HAC); cronologia anterior arquivada verbatim em `archive/obsoletos/agent-memory/tinsel-alpha/`.
- **Retenção:** `RETENCAO_MEMORIA_DIAS` alinhado para `30` dias em `scripts/ops/ciclo_obsolescencia.py`.
- **Hooks & CI:** `.husky/pre-commit` endurecido (`core.quotePath=false`, `ruff format --check`, `--diff-filter=ACMRD`) e echo cerimonial de `sota-ci.yml` substituído por `check_latex_integridade.py`.
- **LaTeX:** 6 escapes de subscrito invalidos corrigidos em `docs/audits/2026-06-11_SOTA_MTT_Vanilla_Purification_Audit.md` e `docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md`.
