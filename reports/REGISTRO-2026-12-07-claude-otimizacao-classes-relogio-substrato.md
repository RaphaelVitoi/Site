---
id: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
tipo: registro
escopo:
  Site -- otimizacao documental do CLAUDE.md (classes de fato EXTERNOS, relógio
  de revisao quinzenal, substrato do harness e justificativa do enforcement
  warn-only) e localização da rule de indexação, por ordem do Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T13:28:05-03:00"
atualizado_em: "2026-12-07T13:28:05-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - CLAUDE.md
  - reports/REGISTRO-2026-12-07-claude-otimizacao-classes-relogio-substrato.md
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
verificado:
  - localizacao da rule de indexacao em kernel compilado, skills_library/CONTEXT
    e control-plane-protocol (pre-sessao, demanda, semantica, gatilhos)
  - atividade provada em runtime (core/skill_router.py,
    engine/skills_mcp_server.py, hook UserPromptSubmit catalogado, consumidores
    em cognitive, handlers, cli e code_mode)
  - sync_rules_ssot --verificar zero drift apos as edicoes (adapters compilados
    conferem com a SSOT)
  - test_governanca_kernel_ponteiro e test_governanca_agents verdes apos
    desambiguacao das referencias ao M.O. (25 passed)
  - test_limites_de_contexto e test_rules_ssot verdes na raiz apos reancoragem
    de Site/CLAUDE.md (27776 para 29517)
nao_verificado:
  - redesenho do maquinario de calibracao §8.3 (fora do escopo documental desta
    ordem; permanece como esta)
  - CLAUDE.md da raiz e MODUS_OPERANDI.md nao otimizados nesta rodada (mesma
    classe de observacao; aplicacao graduada por ordem propria)
  - suite completa e portoes reais de pre-commit (executam no commit, sob
    demanda do Tier 0)
referencias_nao_resolviveis:
  - engine/cognitive.py
  - nucleo/rules_ssot/kernel.md
---

# REGISTRO 2026-12-07 — CLAUDE.md otimizado (classes, relógio, substrato, warn-only)

Duas ordens do Tier 0 na mesma sessão: (1) localizar a rule que emenda o index
pré-sessão, o index por demanda, o padrão/semântica, gatilhos e palavras-chave —
e dizer onde está e se está ativa; (2) otimizar o `CLAUDE.md` com a análise
crítica do condutor, preservando a cadeia temporal de decisões (operadores e
modelos evoluindo juntos desde a origem — poda só por supersessão, nunca por
reescrita).

## A rule localizada (e ativa, com uma ressalva de harness)

Não é um arquivo: é um desenho em três endereços.

| camada                       | endereço                                                                                                                                                                                                       | papel                                                                                                                               |
| :--------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------- |
| Pré-sessão (always-on)       | `nucleo/rules_ssot/kernel.md` compilado nos adapters (`GEMINI.md`, `AGENTS.md`, Codex, Copilot) via `manifest.json`                                                                                            | item “Skills & Cookbooks sob Demanda” manda rotear 1× por turno, domínio único, ≤2400 tok                                           |
| Índice por demanda/semântico | `Site/skills_library/CONTEXT.md` (Master Routing Index) + Layer-2 por domínio                                                                                                                                  | tabela MECE de 6 domínios com coluna _Primary Trigger Intents_ (os gatilhos/palavras-chave) e protocolo de carregamento progressivo |
| Execução                     | `core/skill_router.py` + MCP `icm_route_skills` (`engine/skills_mcp_server.py`, via Gateway `:8933`; ver módulo `control-plane-protocol`) + hook `UserPromptSubmit` → `scripts/ops/hook_icm_skill_injector.py` | consumidores reais em `engine/cognitive.py`, `api/v1/handlers.py`, `cli/commands.py`, `code_mode/ecosystem_tools.py`                |

Atividade: **ativa** — adapters compilados com zero drift (verificado hoje) e
consumidores de runtime reais. O hook `UserPromptSubmit` é apenas um dos
veículos de disparo (o campo `harness` do catálogo diz onde ele está fisicamente
registrado, não o escopo da regra): ela é **agnóstica e vale para todos os
operadores até o Tier 4, sem feudo de harness** — o kernel compilado chega a
cada superfície, o MCP `icm_route_skills` está no Gateway compartilhado e o
roteador vive em `core/skill_router.py`.

## Otimizações no Site/CLAUDE.md (só adições; zero renumeração)

1. **Classes de fato (nova subseção sem número no §0).** Fatos EXTERNOS
   (gerações, preços, disponibilidade) declarados snapshot dos catálogos com
   reconsulta obrigatória, em vez de invariante cravado em prosa.
2. **Relógio de revisão (cabeçalho).** Auditoria quinzenal declarada no próprio
   documento; subseções datadas preservadas como cadeia temporal intencional. A
   data de revisão foi alinhada ao frontmatter (estava 2026-12-02 contra
   `updated_at` 2026-12-05; agora 2026-12-07).
3. **Substrato do harness (nova subseção sem número no §8).** Onde moram
   permissões, slots e interpretadores de cada condutor, com o exemplo medido do
   scanner do OpenCode — a cegueira de camada vira regra explícita de feudo.
4. **Warn-only justificado no texto.** Os avisos (3)/(4) do hook de identidade
   ganharam a razão de desenho escrita: bloquear quebraria o commit-bootstrap de
   condutor novo; a trava dura continua sendo pre-commit + catálogo. Nenhuma
   mudança de comportamento do hook.

Referências cruzadas ao M.O. foram grafadas por extenso (“seção 13 do M.O.”)
porque o guard de integridade lê `§13` como seção interna inexistente —
desambiguação sem tocar em endereços. O maquinário de calibração (§8.3) ficou
fora desta otimização documental por decisão explícita: redesenhá-lo é
arbitragem de mecanismo, não de texto.
