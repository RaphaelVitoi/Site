> Referência sob demanda de `sota-delegation` — seções 2–11 integrais.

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
