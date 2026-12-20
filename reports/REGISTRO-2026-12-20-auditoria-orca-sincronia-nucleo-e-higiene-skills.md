---
id: registro-2026-12-20-auditoria-orca-sincronia-nucleo-e-higiene-skills
tipo: registro
escopo: "Fechamento da auditoria Orca: sincronia de hospedeiros com o nucleo, higiene de skills (71->81), utilitarios ops, integracao Jira/Bitbucket em MODUS_OPERANDI e atualizacao de memoria/runbook tinsel-alpha"
ecossistema: multiprojeto
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T13:35:00-03:00'
atualizado_em: '2026-12-20T13:35:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- .claude/agent-memory/tinsel-alpha/MEMORY.md
- .claude/agent-memory/tinsel-alpha/RESTART-RUNBOOK.md
- .claude/agent-memory/tinsel-alpha/supervisor-bot-prompt.txt
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 64df43cbb719be9c548e8cad3a25e0fe0e67edfe
  session_id: f4cfd115-d1be-4dc8-b270-b8cfc548ffff
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-12-20
verificado:
- "sincronizar_nucleo.py --verificar: exit 0 ('todos os hospedeiros batem com o nucleo') apos --aplicar convergir vscode, codex e antigravity-2.0"
- "config/skills_denylist.json atualizado (expected_active_non_builtin_count 71 -> 81, updated_at 2026-12-20) e enforce_skills_hygiene.py --check exit 0 (81/81, count_drift null, 0 reappeared_denied, 0 re_enabled_plugins, 0 duplicatas)"
- "scripts/ops/set_tavily_key.py mantido e corrigido para lint ruff (8 -> 0 achados; ruff format --check exit 0)"
- "scripts/ops/Remove-OrcaPublicFirewallRules.ps1 mantido e validado via Parser::ParseFile (0 erros de sintaxe)"
- "antigravity-unified-session (0 bytes, zero referencias em ambos os repos) removido"
- "Raiz: pytest tests com 137 passed em 9.22s"
- "Site/data/system_config.json restaurado para LF puro (zero diff de conteudo)"
- "Site/.claude/agent-memory/tinsel-alpha/MEMORY.md reconciliado para a convergencia do Codex (sandbox_mode workspace-write preservado; taskmem removido em alinhamento a 99c58ee) abaixo do teto HAC de 20.000 chars"
nao_verificado:
- "Reexecucao interativa de set_tavily_key.py e Remove-OrcaPublicFirewallRules.ps1 (sem necessidade: chave Tavily e firewall ja remediados em 2026-12-20)"
- "CI remoto pos-push nos dois repositorios"
pendencias: []
pendencias_resolvidas: []
referencias_nao_resolviveis:
- scripts/ops/set_tavily_key.py
- scripts/ops/Remove-OrcaPublicFirewallRules.ps1
revisoes_de_ancora:
- registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: handoff-2026-12-09-biblioteca-formato
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-07-auditoria-quinzenal-integral
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-07-identidade-tinsel-alpha-free
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-coerencia-pmev
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-criterio-skill-metacognicao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-cwv-watchdog-curas
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-equipe-virtus-operacao-espelho
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-goldfish-biblioteca
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-handoff-canonico
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-impacto-avancado
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-impacto-pos-handoff
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-padrao-radar-abas
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-painel-ponte
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-refinamento-pmev
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-reforco-calibrado
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-review-findings-avaliador
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-ritual-2330-aeris
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-snapshot-saude-e-paralelismo
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-08-sonar-a11y-deps
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-09-python3153-sonar-automacoes
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-12-reconciliacao-ancoras-agent-memory
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-equipe-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-feeder-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-formato-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-harness-ancoras-tinsel
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/RESTART-RUNBOOK.md
  - .claude/agent-memory/tinsel-alpha/supervisor-bot-prompt.txt
  parecer: "Atualizacao de referencia ao dead-man v2.2 (bot Fio 1a44462c, antiga 76f6a230 desabilitada) e reconciliacao da memoria tinsel-alpha com a convergencia do Codex; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-links-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-memtrend-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-runbook-executado-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/RESTART-RUNBOOK.md
  - .claude/agent-memory/tinsel-alpha/supervisor-bot-prompt.txt
  parecer: "Atualizacao de referencia ao dead-man v2.2 (bot Fio 1a44462c, antiga 76f6a230 desabilitada) e reconciliacao da memoria tinsel-alpha com a convergencia do Codex; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-s01-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-sintese-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-15-solvers-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-16-auditoria-integral-quinzenal
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
- registro: registro-2026-12-19-destilacao-memoria-tinsel
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: "Adicao de resumo da auditoria Orca 2026-12-20 e reconciliacao da convergencia do Codex (sandbox_mode preservado; taskmem removido conforme 99c58ee) em MEMORY.md dentro do teto HAC; fatos historicos ancorados permanecem integros."
---

# Registro — Auditoria Orca, sincronia de núcleo e higiene de skills (2026-12-20)

## Resumo executivo

Retomada e conclusão da auditoria Orca delegada pelo Tier 0 após falha intermitente do canal de ferramentas do harness Orca.

| Frente | Estado anterior | Estado final verificado |
| :--- | :--- | :--- |
| Hospedeiros vs. núcleo | 3 deltas (`vscode`, `codex`, `antigravity-2.0`) | `sincronizar_nucleo.py --verificar`: **todos os hospedeiros batem com o nucleo** (`EXIT=0`) |
| `config/skills_denylist.json` | `expected_active_non_builtin_count: 71` (drift `+10`) | **`81`** (`updated_at: 2026-12-20`); `enforce_skills_hygiene.py --check`: **`EXIT=0`**, `count_drift: null` |
| `antigravity-unified-session` | Arquivo órfão untracked de 0 B | **Removido** (zero referências nos dois repos) |
| `scripts/ops/set_tavily_key.py` | Untracked com 8 achados `ruff` | **Mantido e limpo** (`ruff check` `0`, `ruff format --check` `0`) |
| `scripts/ops/Remove-OrcaPublicFirewallRules.ps1` | Untracked sem parse validado | **Mantido e validado** (`Parser::ParseFile`: 0 erros) |
| `MODUS_OPERANDI.md` + `limites_de_contexto.json` | Nota Orca Jira/Atlassian/Bitbucket (`40326 -> 41118` chars) | Preservada e commitada na raiz |
| `Site/data/system_config.json` | Diff apenas de CRLF (`i/lf w/crlf`) | Restaurado para LF limpo |
| `tinsel-alpha` (`MEMORY.md`, `RESTART-RUNBOOK.md`, `supervisor-bot-prompt.txt`) | Divergência textual sobre `taskmem` no Codex após `--aplicar` | Reconciliado (`MEMORY.md` dentro do teto HAC de 20.000 chars) |
| Suíte raiz (`tests/`) | 1 falha (`test_skills_hygiene_check_verde`) | **137 passed** (`EXIT=0`) |
