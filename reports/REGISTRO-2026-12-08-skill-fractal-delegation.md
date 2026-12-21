---
id: registro-2026-12-08-skill-fractal-delegation
tipo: registro
escopo:
  Site -- processo de delegacao fractal da equipe Orca codificado como skill
  reutilizavel, orca.yaml do projeto e resolucao Tier 1 dos residuais
  HEAD/CDP/enforcement da Operacao Espelho
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T09:44:31-03:00"
atualizado_em: "2026-12-12T12:31:30-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - orca.yaml
  - .worktreeinclude
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - reports/orca-team-test-2026-12-08/fractal-run.md
  - skills_library/index.json
  - data/agents_manifest.json
  - .claude/agents/chico.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - skill fractal-delegation criada e descoberta pelo harness (listada entre as
    skills disponiveis na sessao seguinte a criacao)
  - orca.yaml valido por parser (chaves
    scripts/setupAgentStartupPolicy/defaultTabs; setup de 2 linhas npm install +
    uv sync)
  - HEAD medido pelo supervisor Tier 1 -- 200 em :3000/, :8933/status e
    /json/version de 9222/9223; 401/400 por contrato em 17042/ping e session
  - residuos CDP/enforcement classificados como limites declarados aceitaveis no
    escopo aprovado pelo Ars (decisao Tier 1 delegada pelo Tier 0, nao critica)
nao_verificado:
  - setup do orca.yaml nao executado em worktree novo nesta sessao (validacao
    estatica + schema da documentacao oficial)
  - fluxo autenticado real e carga formal seguem backlog de QA do produto Site
    (fora do escopo da equipe)
---

# REGISTRO 2026-12-08 — Skill fractal-delegation e orca.yaml do projeto

Adendo do Tier 0 ao exercício fractal: a decisão pode ser resolvida em qualquer
ponto da cadeia — o vértice recebe apenas “resolvido” com os pormenores que
importam, nunca o processo inteiro; e a topologia é piramidal em cada nível (a
equipe retorna à Virtus, que avalia e só então submete ao Ars).

## A skill

`.agents/skills/fractal-delegation/SKILL.md` codifica o processo completo e
otimizado: topologia piramidal, substrato por nível com ponteiros (não cópias),
decisão no nó competente com modo resolvido ao vértice, compressão de retorno
com preservação de ponteiros, protocolo de alertas por reply de mailbox,
guardrails e roteiro mínimo de seis passos — para as próximas delegações não
reexecutarem a cerimônia.

## Residuais resolvidos por decisão Tier 1

Delegados pelo Tier 0 por não serem críticos: (1) método HEAD — fechado por
medição direta do supervisor (200 GET-equivalentes de contrato nas superfícies
que aceitam HEAD; 401/400 por contrato onde não aceitam); (2) vínculo probe↔PID,
conexão CDP efetiva em nível websocket e enforcement de headers — limites
declarados aceitáveis no escopo aprovado pelo Ars, com a conexão CDP provada em
nível HTTP pelos `/json/version` 200 de 9222/9223. A Virtus foi notificada na
thread do exercício para registrar o fato.

## orca.yaml do projeto

Verificado contra a documentação oficial: o Site não tinha `orca.yaml` nem
`.worktreeinclude`. Criados na raiz do Site — setup (`npm install` +
`uv sync --all-groups --all-extras`), política `wait-for-setup`, tabs padrão
(Agent; Git status) e include dos três `.env` ignorados. Worktrees novos do Site
passam a nascer provisionados e com os envs do dono, sem segredo versionado.
