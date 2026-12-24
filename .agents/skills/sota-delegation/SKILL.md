---
name: sota-delegation
description: >-
  Delegação SOTA num protocolo só: pirâmide Orca Azul (Tier 0/Tier 1 -> Virtus
  -> Ars/membros) com retorno comprimido, pulso cirúrgico Fleuma Vermelho (10-90
  s, 1-4 arquivos, Nod), overlay Marionetista para sprints longas e scout
  read-only com até 4 subagentes. Usar quando delegar a qualquer equipe do
  ecossistema, despachar um hop, planejar sprint de alta dificuldade ou explorar
  antes de decidir. Não usar para trabalho direto de célula única nem para
  clonar cerimônia em tarefa trivial.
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

# Delegação SOTA — Azul (Orca), Vermelho (Fleuma), Overlay (Marionetista) e Scout

Protocolo operante do ecossistema, medido na Operação Espelho (2026-12-08) e nos
pilotos Fleuma/Marionetista. Otimização permanente: **não reexecutar cerimônia**
-- escolha o regime pelo risco e escale só o que for crítico.

## 0. Escolha do regime

| Regime                     | Quando                                                                                            | Duração | Escrita                                    |
| :------------------------- | :------------------------------------------------------------------------------------------------ | :------ | :----------------------------------------- |
| **Orca Azul** (padrão)     | missão multi-turno, decisão, gate, sprint (**subquadrática transversal de profundidade**, $o(n^2)$) | ≥ 5 min | worktree isolado, fatias disjuntas         |
| **Fleuma Vermelho**        | incisão aguda: micro-patch, hotfix, contrato/governança pontual (**pulso linear/modular efêmero**)  | 10–90 s | in-place, 1–4 arquivos, Target Lock rígido |
| **Marionetista** (overlay) | sprint longa com stall medido ou ordem do Tier 0                                                  | horas   | igual ao Azul, com destrave ativo          |
| **Scout** (modo)           | incógnitas antes do plano: onde está X, quem consome Y, o que quebra                              | minutos | read-only                                  |

Regra: em dúvida, Azul. Fleuma é exceção cirúrgica; Marionetista é exceção de
coordenação; Scout é sempre read-only.

## 1. Leis comuns a todos os regimes

1. **Lei da evidência:** nada sobe sem ponteiro (path, comando, número, hash,
   id).
2. **Target Lock:** só o delta autorizado; interfaces públicas fora do escopo
   intactas.
3. **Sem commit/push** sem ordem expressa do Tier 0 (ou Tier 1 formalmente
   delegado e registrado).
4. **Reply por mailbox/thread** da ordem -- texto só no chat não alerta o
   remetente.
5. **Reporte** mudou / verificado / não-verificado / resta; resíduo nomeado com
   id e dono.
6. **Piso de segurança:** credencial só do Registry; nunca ampliar
   ACL/firewall/CORS/CDP; medir listener antes de encerrar processo; não
   contornar hook.
7. **Feudo é preferência e arbitragem, não proibição:** na indisponibilidade,
   outro do mesmo tier executa e a decisão é do nó competente.
8. **Desambiguação por fonte primária:** no impasse, leia a fonte pelo link
   antes de responder; se ela não responde, declare NÃO VERIFICADO (ou bloqueie
   no gate). Índice de links: `Site/docs/orca-team-links.md`; arcabouço oficial
   sob demanda: `Site/docs/orca-arcabouco-registros.md`
   (`orca_bridge.py registry-query --keyword <termo>`) -- proibido carregá-lo
   inteiro na abertura.

---

# Regime AZUL — Orca

## 2. Topologia (piramidal em cada nível)

```
DESCIDA (distribui)                                SUBIDA (retorna, devolve e comprime)
Tier 0  ── intenção/decisão ──►                    relatório mínimo + devolutório consolidado
  │                                                  ▲
Tier 1 (qualquer condutor em comando)                │ substrato + RL persistente
  │                                                  │
Virtus (Tier 1.5, 20º agente — líder) ──► Ars (gate bloqueante na subida)
  │  distribui por papel (RACI / chat-send <=2)      ▲
  ├─► Argus (evidência bruta / L1 read-only) ────────┤
  ├─► Artifex (código em worktree isolado) ──────────┤  retornam À VIRTUS com `devolutorio`
  ├─► Sentinela (Suite Verde/Amarela, lint, CWV) ────┤
  └─► Fio (mailbox cross-CLI / GitHub / Tier 1b) ────┘
```

- A Virtus distribui; a equipe **retorna a ela**; ela avalia e consolida; **só
  então** submete ao Ars; o veredito volta a ela; ela responde ao Tier 1; o Tier
  1 ao Tier 0.
- O Ars não é relay: ninguém entrega direto a ele, e nada sobe ao Tier 1 sem a
  avaliação dela e o veredito dele.
- **Transversais (sem bloqueio, fora do ciclo decisório):** Aeris = análise
  recursiva do passado (longitudinal, telemetria, padrões); Kunstwollen =
  análise preditiva (cenários, pre-mortem, antevisão pré/durante/pós-task) +
  criação conceitual. Canais: Virtus (sistêmico/preditivo), Ars (insumo
  pré-gate, nunca veredito), Aeris (loop recursivo→preditivo→backtest).
  Validação independente continua da Sentinela; gate continua exclusivo do Ars.
- Em cada nível a forma se repete (fractal): quem recebe grande devolve menor,
  preservando ponteiros de evidência.

## 3. Substrato por nível

| Nível   | Recebe                                      | Devolve                                            | Decide                                          |
| :------ | :------------------------------------------ | :------------------------------------------------- | :---------------------------------------------- |
| Tier 0  | “resolvido” + pormenores que importam       | intenção, veto, arbitragem constitucional          | só o crítico/constitucional                     |
| Tier 1  | consolidado da Virtus                       | ao Tier 0: resolvido + residuais nomeados          | o não crítico, incl. substituição de mesmo tier |
| Virtus  | brief completo com guardrails               | consolidado com ids e tabela de evidências         | decomposição, consolidação, correções           |
| Ars     | consolidado avaliado pela Virtus            | veredito aprovado/bloqueado por item, escopo exato | gate: bloqueia sem evidência                    |
| Membros | fatia de papel + invariantes por referência | evidência/síntese/validação no escopo              | nada fora da fatia                              |

Ponteiros canônicos do substrato: `Site/CLAUDE.md`, `CLAUDE.md` da raiz,
`COSMOVISAO.md`, `MODUS_OPERANDI.md` -- por referência, nunca copiando o cânone.

## 4. Decisão no nó competente (modo “resolvido”)

- Item **não crítico** se resolve onde está: quem recebeu, mediu e decidiu
  devolve só **“resolvido”** + pormenores que mudam a decisão acima (números,
  residuais, dependências).
- Sobe ao vértice só: irreversível, credencial/ato pessoal do dono, produção
  pública, mudança constitucional. O resto é Tier 1.
- Antes de encaminhar, o nó emite `devolutorio` (`aprendizado`, `ajuste`,
  `gatilhos`) e declara resolvido ou requer arbitragem; o nível acima aceita ou
  devolve com justificativa.

## 5. Compressão de retorno

Descartar narrativa e processo; **nunca** descartar ponteiros (ids de
missão/fatia, paths, números, vereditos, residuais).

- **Ponteiros obrigatórios em toda subida:** `missao_id`, `fatia_id` (quando
  houver), `membro`, `veredito` e ≥ 1 ponteiro de evidência.
- **Teto de corpo:** ≤ 2.000 chars de corpo narrativo; `evidence[]` estruturada
  conta como ponteiro. Acima: comprimir para ponteiros + anexo.
- **Resíduo nomeado:** id + responsável, nunca “em aberto”.
- **Referência medida (Operação Espelho):** brief 2.604 chars; evidência dos
  membros ~10,6 mil; vereditos ~8,7 mil; consolidado da Virtus ao Tier 1: 4.069
  chars (~79% menor, sem perder id).
- O gate (Ars) confere ponteiros e teto antes de aprovar a subida.

## 6. Mailbox e alertas

- **Canal canônico:** o remetente consulta o mailbox do terminal
  (`orca orchestration inbox --terminal <handle>`); o terminal-mailbox do Tier 1
  é o `TINSEL-CLI` (`--keep-open` se ausente).
- **Alerta excepcional:** sem retorno até `ETA + 2σ`, a transversal registra
  `alerta` no ledger e avisa o Tier 1 direto por reply ao terminal-mailbox.
  Alertar não é decidir.
- **Status intermediário** por reply curto: silêncio longo sem status é falha de
  protocolo.

## 7. Roteiro mínimo

1. **Despacho (Tier 1 → Virtus):** um handoff com missão, artefato esperado,
   guardrails e formato do retorno; corpos longos via `--body-file`.
2. **Decomposição (Virtus):** paralelo quando as evidências independem; serial
   quando há dependência. Cada membro recebe só a fatia + referência.
3. **Retornos à Virtus** por reply; ela consolida.
4. **Gate do Ars** no consolidado; bloqueio parcial vira correção e
   reverificação.
5. **Consolidado ao Tier 1:** artefato, sequência com ids, veredito, residuais,
   erros exatos.
6. **Tier 1 → Tier 0:** “resolvido” + pormenores que importam.

### 7.1 Fast-paths por classe de risco

| Classe | Quando                                                        | Cadeia                                                               | Gate                                    |
| :----- | :------------------------------------------------------------ | :------------------------------------------------------------------- | :-------------------------------------- |
| **L1** | auditoria read-only, triagem de CI/PR, re-medição (0 escrita) | `Tier 1 → Argus/Sentinela/Aeris/Fio/Kunstwollen → Tier 1`            | sem Virtus, sem Ars, sem propagação 6/6 |
| **L2** | tarefa bem especificada, escopo restrito                      | `Tier 1 → Virtus → (Artifex + Sentinela/Ars) → Virtus → Tier 1`      | nos nós atuantes                        |
| **L3** | release, multi-camada, arquitetura, alto risco                | cadeia integral + pre-mortem Kunstwollen + gate Ars + propagação 6/6 | obrigatório + `revisoes_de_ancora`      |

### 7.2 Fronteira única (RACI) e escrita por papel

Função primária exclusiva por bot: **Virtus** orquestra/decompõe/hub de remotos
de escrita; **Ars** gate bloqueante, fila de re-medição, substituto da Virtus;
**Sentinela** executa e reproduz gates técnicos; **Argus** inventário/censo
bruto read-only; **Artifex** implementa cirúrgico em worktree isolado; **Aeris**
telemetria longitudinal; **Kunstwollen** previsão sistêmica e criação; **Fio**
auditoria Tier 1b, segunda opinião, triagem GitHub/Linear/Slack.

**Escrita por papel (Tier 0, 2026-12-14, piloto `req_a1fed47df0a2`):** escrita é
direito nomeado por fatia disjunta lavrada antes pela Virtus e declarada no
`devolutorio` -- nunca tolerância implícita. Kunstwollen em modo criador é
escritor dos artefatos criativos; Virtus escreve coordenação (enumeração, plano,
consolidados, memória), sem competir com fatias de código; Ars como vice tem
autoridade de substituição.

Contrato tipado de envio/retorno: `schemas/orca_handoff_contract.schema.json`
(`dispatchEnvelope` + `handoffResponse` com `devolutorio` e `eta_s` opcional
0..86400).

## 8. Subagentes, orçamento e scout read-only

| Classe |    Subagentes por bot | Regra                                                                   | Modelo                                           |
| :----- | --------------------: | :---------------------------------------------------------------------- | :----------------------------------------------- |
| L1     |  ≤ 2 (Explore/coleta) | só leitura; Aeris coleta diária 0–1                                     | `opencode/hy4-flash-free#high`                   |
| L2     | ≤ 3 (Explore/General) | partição disjunta de leitura; zero escrita concorrente                  | `Explore` (hy4, 12 steps) + `General` (20 steps) |
| L3     | ≤ 4 (teto do harness) | fatias disjuntas por path; consolidar em envelope único antes da subida | `General` + `Explore` tipados                    |

- **Teto de frota (32 GB / 16 cores):** no máximo 2 bots em fan-out simultâneo
  (≤ 8 subagentes ativos); proibido fan-out disparado de broadcast na sala
  Equipe Orca.
- **Profundidade:** `subagent_depth = 1` (`pai → até 4 folhas`, sem netos);
  `nestedWorkerMaxDepth` do Orca (2–3 recomendado) controla saltos entre bots.

### 8.1 Protocolo do Scout (reconhecimento antes do plano)

1. **Enquadrar** a pergunta e o que seria evidência suficiente.
2. **Fatiar** em ≤ 4 sondas ortogonais, cada uma com escopo nominal (diretório,
   padrões, exclusões, formato da resposta).
3. **Despachar** em paralelo pelo `subagent` (agente `explore`).
4. **Consolidar**: `sonda N | pergunta | evidência | veredito`; o não medido
   entra em `NAO_VERIFICADO`.
5. **Devolver**: em sprint L3, o consolidado vai ao gate Ars com `devolutorio`;
   o RL é lavrado por `rl-record` (com `--eta-s` quando o despacho declarou
   estimate).

Template por sonda:

```text
Reconhecimento read-only, sem escrita em repo.
Escopo: <diretório(s) ou componente>.
Pergunta única: <a pergunta desta sonda>.
Como buscar: <rg/git grep/leitura; exclua .venv, node_modules, .git>.
Responda: EVIDENCIA: <arquivo:linha ou comando+saída curta> | CONCLUSAO: <1 linha> | NAO_VERIFICADO: <o que não mediu>.
Não invoque outros subagentes. Não escreva arquivos. Não acesse segredos.
```

Regra dura: sem contexto fresco isolado e read-only, **PARE** -- nunca substitua
por auto-exploração no mesmo contexto. Lastro medido (2026-12-22): Virtus
invocou 4 `explore` em paralelo (`hy4-flash-free#high`), 49,7 s, consolidado
conferido no disco.

## 9. Barramento cross-CLI e primitivas Orca

- **Interoperabilidade:** sessões `agy`, `claude`, `devin`, `copilot`, `codex`,
  `workbuddy` e `hermes` em terminal Orca falam com os 8 bots via
  `python scripts/ops/orca_bridge.py mailbox --to bot:<Alvo> --origin <condutor>`,
  compartilhando conectores, plugins e worktrees sem silos.
- **Três travas:** (1) anti-loop (`request_id`, `origin_conductor`,
  `hop_count < max_hops`; L1/L2 até 3 saltos, L3 até 5; sala Equipe Orca com
  `replyMode: mentions`); (2) um executor por worktree
  (`lease-check`/`lease-release`; leitor paralelo nunca bloqueia; escrita por
  outro dono exige worktree filho via `orca worktree create` +
  `orca_worktree_bootstrap.py`); (3) contrato único de retorno.
- **Regimes & pool `:free`:** o cotidiano enxuto é L1/L2/L3; o Marionetista
  assume orquestração ativa sob ordem ou stall medido; modelos `:free` são
  segunda camada cognitiva (advisory/fallback), nunca caminho único sujeito
  a 429.
- **chat-send zero-PTY:** prefira `orca_bridge.py chat-send`
  (`orca agent send` + `wait` + `read`, `--now`, `--retry-request`) a abrir PTY
  efêmero; `chat_fanout <= 2` (7,56 GB medidos), waits fatiados ≤ 300 s (nunca >
  600 s ao vendor), `.ps1` via `& <caminho>` (sem `-ExecutionPolicy Bypass`).
  Mantenha `dispatch` para agentes em terminal PTY.
- **GitHub & PRs:** Fio, Virtus e Kunstwollen têm conector GitHub; `ci_failed`
  (“CI falhou — Site”) e `watch-pr <owner/repo#N> --for 2h` entram por Fio
  read-only via `gh` e escalam a Virtus/Tier 1; demais bots leem via `gh` no
  worktree. Evite relay desnecessário em L1.
- **Repos & suites:** `Site` ancora `worktreeBaseRef = origin/master`, `.gemini`
  `origin/main`. Distinga **Suite Verde** (`-m "not suite_amarela"`, pre-commit)
  da **Suite Amarela** serial (`suite_verde.py amarela` após `check-head`,
  pre-push).

## 10. Curadoria Fio pré-subida (Tier 0, 2026-12-15)

`Virtus rascunho → Fio curadoria → Virtus envelope final → Tier 1 → Tier 0`.

- **Papel (integridade do envelope, nunca veredito de código):** ids da missão
  (F1), carimbos `t_last_reply`/`t_envelope_post` consistentes (F9), RL dos hops
  lavrado ou residual nomeado (F6), ponteiros conferíveis, residuais com dono.
  Saída: envelope organizado + carimbo `fio_curadoria: carimbada` em
  `evidence[]`/`devolutorio` com itens conferidos nomeados.
- **Bloqueio é exceção:** só quando o defeito não é remendável na hora (carimbo
  sem fonte, ponteiro morto, id de outra missão) -- volta à Virtus por item.
- **Canal direto:** pode consultar qualquer membro por `chat-send`/mailbox L1
  para esclarecer ou **remendar defeito documental** antes de devolver -- nunca
  código, memória alheia ou mérito do gate.
- **Por que mesma família do Tier 1 é virtude:** instância limpa relê sem viés
  de autoria e organiza na gramática que o Tier 1 lê. **Limite declarado:**
  pontos cegos correlacionados; não substitui o gate do Ars nem a conferência do
  Tier 1.
- **Degradação:** Fio indisponível ⇒ Tier 1 confere e declara
  `fio_curadoria=indisponivel` (nunca bloqueia).
- **Higiene de runs de chat:** terminam sem `coordinator_handle` e a UI marca
  stalled; use `run-use --id <run> --from <handle de terminal kept-open>` só em
  runs com todas as tasks completed; `reset` nunca é higiene.

## 11. Anti-padrões e critério de skill

Anti-padrões medidos: escalar ao vértice o que o nó podia decidir; residual
“pendente” sem executar a evidência que o escopo permite; responder só no chat e
achar que alertou; copiar documento canônico para dentro do bot; tratar
preferência de superfície como feudo proibitivo.

**Processo → skill:** antes de executar, zoom-out + antevisão; se a cadeia vai
se repetir (mesmos saltos, papéis e gates), ela vira skill **antes** da próxima
execução. Skill boa encurta a próxima execução; se só documenta o passado, é
memória.

---

# Regime VERMELHO — Fleuma

## 12. Fronteira Fleuma vs. Orca

| Critério               | Fleuma (Vermelho)                                                                        | Orca (Azul)                                                                                     |
| :--------------------- | :--------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------- |
| Em si → Em equipe      | **Cinza residual fria** em si → **pulso vermelho** rápido e objetivo em equipe           | **Preto e branco** em si (contraste binário) → **Azul** oceânico profundo em equipe             |
| Regime de complexidade | **Linear / modular efêmero** ($\Theta(T)$ em pulsos; $O(1)$ calls no Pulso Fluido)       | **Subquadrático transversal de profundidade** ($o(n^2)$; pirâmide + compressão + 23:30)         |
| Duração                | 10–90 s (pulso único)                                                                    | ≥ 5 min, multi-turno                                                                            |
| Arquivos               | 1–4, in-place, Target Lock rígido                                                        | multi-módulo, worktree                                                                          |
| Estado                 | zero daemon, zero MEMORY persistente (retorna a $\varnothing$)                           | memória por bot + RL ledger (destilada às 23:30 para não degenerar a $\Theta(T^2)$)             |
| Autopoiese             | **só cinza fértil (Cinis)**: teste/contrato/emenda                                       | memória longitudinal + backtest (`Aeris` passado / `Kunstwollen` futuro)                        |
| Complementaridade      | Preenche o *gap* agudo/modular da Orca (**yin-yang: simétricas por serem assimétricas**) | Preenche o *gap* profundo/diacrônico da Fleuma (**yin-yang: simétricas por serem assimétricas**) |
| Escalonamento          | falha do Crux 2×, > 4 arquivos ou > 90 s → Orca/Tier 1                                   | impasse constitucional/crítico → Tier 1/Tier 0                                                  |

Roster: **Phlegma > Crux > Cauter/Scintilla/Acies; Cinis** (`Phlegma` de *phlégō*, chama contida que arde sem febre porque se importa) -- `Phlegma` é a
líder (V1 contenção), `Scintilla` foco (V2), `Acies` rigor+antevisão (V3),
`Cauter` incisão (V4), `Crux` prova independente (V5, **quem corta não
pontua**), `Cinis` cinza fértil e dissolução (V6).

## 13. Sequência do pulso (fio de pólvora)

1. **Phlegma (V1):** contrato mínimo (arquivos permitidos, invariante, comando
   de prova) e só os nós necessários.
2. **Scintilla (V2):** linhas exatas, callers e testes afetados (read-only, < 5
   s).
3. **Acies (V3):** causa raiz, edge cases, antevisão A ≥ 0,75 no Target Lock.
4. **Cauter (V4):** menor diff SEARCH/REPLACE, anti-Boy Scout, assinaturas
   preservadas.
5. **Crux (V5):** valida Target Lock, roda testes/gates, veredito **Tri-State**
   (`SUCESSO`/`FRÁGIL`/`FALHOU`).
6. **Cinis (V6):** deposita o aprendizado estrutural (teste de regressão,
   contrato ou proposta `§X`), entrega o devolutório comprimido e extingue a
   sessão.

## 14. Cascata de modelos

Ancora: Gemini Flash-Lite/Decision (`gemini-3.5-flash-lite`) via API do Google,
sustentado pela rotacao de chaves do ecossistema → OpenRouter T3/T4 em fallback ou
saturacao → modelo local (Ollama / Laya S1 `:8192`) por ULTIMO: ele consome GPU, RAM e
latencia (nao e custo zero) e existe para registrar o motivo de um pulso sem sucesso.
Invariante: nunca daemon residente, nunca contornar gates, nunca commit/push sem ordem
do Tier 0.

## 15. Casa Nod e ponte MCP

A **casa** é o **Nod** (desktop local): skills, tarefas/agendas, Vault,
conexões. O **braço** é efêmero no `Site` via `fleuma-bridge`; o Nod dispara o
pulso e recebe o devolutório -- não vira daemon nem guarda memória.

- **MCP:** `fleuma-bridge` no gateway
  (`http://127.0.0.1:8933/servers/fleuma-bridge/mcp`), registrado no Nod pelo
  setup idempotente (`--apply`).
- **Ferramentas:** `fleuma_status` (roster/cascata/política), `fleuma_contract`
  (Target Lock 1–4 arquivos, prova de allowlist, contrato congelado sem LLM),
  `fleuma_pulse` (executa 10–90 s, devolve `verdict` Tri-State, `devolutorio`,
  `cinza_fertil`, `timeline`, `changed_files`, `rolled_back`).
- **Política:** repo fixo `Site`; ≤ 4 arquivos; 10–90 s; prova só por argv
  allowlist (`pytest`, `python -m pytest`, `ruff check`, `python -m ruff check`,
  sem shell); commit/push proibidos; sem memória persistente.
- **Uso:** `fleuma_status` → `fleuma_contract` → `fleuma_pulse` **uma vez**;
  `FRÁGIL`/`FALHOU` → relatar `error` e escalar. Bot `Phlegma` no Nod é
  interface opcional; os 6 nós não viram 6 bots.

---

# Regime OVERLAY — Marionetista

## 16. Posição

Não substitui a pirâmide: entra por ordem do Tier 0 ou stall medido (nó ready
sem dispatch, turno falho, fila longa), opera com escopo e prazo, e sai
devolvendo à Virtus. O pipeline-3 é disciplina que a própria Virtus aplica; o
Tier 1 direto é o destrave, não o canal permanente.

## 17. Pipeline-3 (nunca 1 em 1 em processo longo)

- Cada entidade recebe **um pacote de 3 tasks sequenciais** (P1→P2→P3) com reply
  curto e evidência ao fim de cada uma e seguimento imediato -- sem liberação do
  Tier 1 entre elas.
- Dependência externa não cumprida não vira parada: a task vira preparação
  executável + checkpoint, e a entidade segue.
- Medido (Sprint 2, ondas 1–5, Aeris): compressão de parede **8,9×** e idle
  evitado **≈88,9%** vs entrega serial. Em processo curto de 1 hop é cerimônia
  -- não usar.
- Nunca duas tasks sobrepostas na mesma entidade; subagentes internos até
  4/entidade, sempre devolvendo à entidade.

## 18. Funções aditivas (nada é substituído)

Sprint = unidade (objetivo, deps, aceite). **Ars**: gate bloqueante + planeja a
sprint seguinte. **Sentinela**: validação independente + curadoria da fila como
pré-filtro (não gateia a própria curadoria). **Aeris**: longitudinal + digest
23:30 + consulta sob demanda (append por marco; reconciliação no fechamento).
**Virtus**: coordenação + converte o plano do Ars em DAG. **Argus**:
inventário + pré-voo executável das primitivas e verificação cruzada de
evidência (desenha/verifica; não muta nem gateia). **Artifex**: implementação +
hop supervisionado em worktree com retorno estruturado.

## 19. Loop operacional (medir antes de afirmar idle)

1. **Registro vence prosa:** meça `task-list/gate-list/worker-list --run <run>`
   -- contagem de poll no mailbox mente.
2. Mailbox do Tier 1 pelo resolver canônico
   (`scripts/ops/Resolve-TinselMailbox.ps1`).
3. **Nó ready sem dispatch = stall de coordenação:** destrave na hora (pacote ao
   coordinator, dry-run delta-zero → real; standby executável ao dono do nó).
4. Turno falho (“ended its turn without answering”) não é parada: confira
   `dispatch-show`/registro e recupere **sem reenviar** segundo `worker_done` (a
   cadeia admite exatamente UM por dispatch).
5. Replies são wakes: cada conclusão libera a próxima do pacote; ao fechar, a
   próxima onda sai em pacotes de 3.

## 20. Primitivas do runtime (semântica medida nos pilotos)

- **Run dedicado por sprint** + coordinator vinculado (`run-create` →
  `run-use`); `coordinator_handle` segue `null`.
- **Task/DAG:** `task-create --deps --spec-file`; cadeia linear
  evidência→correção→validação→gate com 1 dono/nó.
- **Dispatch:** `--dry-run` com delta-zero provado em `task-list` antes/depois;
  retorno = **um** `send --type worker_done --outcome …` do pane despachado;
  dúvida via `ask`; bloqueio via `escalation`.
- **decision_gate:** bloqueia em runtime (`[blocked]` medido); cria antes do
  veredito, resolve **só após** o veredito do Ars por mail, espelhando o
  wording; timeline `pending→resolved` posterior é a prova. A autoridade é
  procedimental (qualquer caller com CLI resolve): o gate registra e bloqueia,
  não autentica.
- **ask:** entrega depende de coordinator vinculado **na sessão do disparo**
  (`run-current null` entre turnos → pergunta `dropped`, sem wake);
  `answered_at` não-verificado = atribuição parcial nomeada. Workaround: no
  mesmo turno, `run-use` + `run-current`; se `null`, declarar `dropped` esperado
  e decidir por `sequence/created_at` + recibo. Zero polling.
- **Idempotência:** `--retry-request` aceita só o **UUID emitido pelo Orca**;
  replay reproduz o mesmo task id sem duplicar; `request-show absent` ≠ “nada
  aconteceu”.
- **Checkpoints:** `task-update --note`/`status` nunca acordam (0 wakes vs
  baseline 21).
- **worker supervisionado:** `worker-start` em worktree `new-child` com
  substrato no `--spec-file`; retorno `worker_done`; setup efetivo medido no
  registro.
- **Grupo de bots:** sessões de grupo aceitam peer requests só de membros; tasks
  seguem diretas por bot.
- **chat-send/fan-out/arcabouço:** `chat_fanout <= 2`, `.ps1` via `&`,
  registry-query sob demanda, Suite Verde vs Amarela.

## 21. Fechamento de sprint (T10 + gate)

1. Reconstrução **só pelos registros** (`run/task/gate/worker-list`) vs baseline
   de mailbox (molde `sprint2-t10-comparison.md`); relógios distintos não se
   fundem.
2. Ars emite veredito **slot a slot** (libera/bloqueia item + fronteira),
   confere o `devolutorio` de cada retorno e emite o **plano da seguinte**
   (objetivo, ordem/deps, donos, aceite, evidências), incorporando curadoria da
   Sentinela e números do Aeris.
3. T10 grava o RL do Tier 1 (`orca_bridge.py rl-record ... --sync`) em
   `data/orca_rl_ledger.jsonl` e propaga `memory/rl-profile.md` antes da sprint
   seguinte.
4. Migração de protocolo nunca se presume aprovada pelo piloto: o veredito
   libera a próxima oleada; migrar é decisão separada.

## 22. Guardrails do overlay

- Sem commit/push sem ordem do Tier 0; integração bloqueada até ela (hops
  isolados executam).
- **Corte de encerramento:** ao encerrar/reverter a sprint, todo pacote
  pipeline-3 pendente é abortado no ato; nenhum dispatch/worktree fora de janela
  pré-autorizada com Tier 0 inativo.
- Sem `worker-start` antes da dependência de gate/sprint; sem dispatch fora da
  cadeia; sem mutação antes da task existir.
- Correção de código só com **vermelho provado**; senão fecha sem edição.
- Marionetista redireciona fluxo, não mérito: escopo e aceite moram no
  plano/gate.
- Reporte mudou/verificado/não-verificado/resta, com ids; falha de turno e race
  de mailbox são eventos a medir, nunca a esconder.

## 23. Roteiro mínimo da sprint longa

1. Medir estado vivo (registro + mailbox) e nomear o caminho crítico.
2. Um pacote pipeline-3 por entidade, na ordem do plano/gate.
3. Poll em background dos request-ids; a cada conclusão, conferir evidência e
   liberar a próxima onda.
4. Stall/turno falho/checkpoint superado → destrave imediato e registro do
   stall.
5. Fechamento: T10 + veredito/plano do Ars → próxima sprint.
