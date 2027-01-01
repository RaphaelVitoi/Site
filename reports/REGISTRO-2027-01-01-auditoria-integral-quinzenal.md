---
id: registro-2027-01-01-auditoria-integral-quinzenal
tipo: registro
escopo:
  Site -- Auditoria integral quinzenal do ecossistema (rodada 2027-01-01,
  schedule agentico de 2026-12-07), condutor em turno OpenCode
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2027-01-01T09:03:01-03:00"
atualizado_em: "2027-01-01T09:03:01-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - reports/REGISTRO-2027-01-01-auditoria-integral-quinzenal.md
  - reports/REGISTRO-2026-12-16-auditoria-integral-quinzenal.md
  - reports/REGISTRO-2026-12-07-auditoria-quinzenal-integral.md
verificado:
  - monocracia medida -- Site limpo e sincronizado; raiz com escrita alheia em
    curso (2 staged + dailies untracked) => auditoria somente-leitura alem deste
    relatorio, sem commit/push
  - bateria executada nesta sessao (veiculo opencode, modelo muse-ember-1.1-free)
    -- record_gate/anchor_stage-awareness declarada, limites 6/6, rules_ssot 10/10,
    guards de governanca 95/95 (incl. test_model_catalog), saude da malha limpa
  - consumidores documento a documento medidos por git grep em *.py (2 repos)
  - catalogos cruzados -- 27 identidades canonicas presentes no model_catalog;
    gerados em sincronia com um manifesto agora de 4 agentes
  - runtime medido -- listeners, HTTP :17042/:3000, bots vivos e substratos
nao_verificado:
  - suite completa do Site (so guards causais; o resto executa sob demanda)
  - execucao da tarefa de calibracao diaria via schtasks (indisponivel aqui)
  - consumo por harnesses alheios alem do opencode
revisoes_de_ancora:
  - registro: registro-2026-12-16-auditoria-integral-quinzenal
    caminhos:
      - reports/REGISTRO-2026-12-16-auditoria-integral-quinzenal.md
    parecer:
      "Rodada 2027-01-01: diff estrutural contra a quinzena anterior; achados
      anteriores re-medidos, nao repetidos por inercia."
---

# REGISTRO 2027-01-01 — Auditoria integral quinzenal

Condutor em turno: **opencode / muse-ember-1.1-free** (Tier 1b). Pré-voo lido
no estado atual (não no da quinzena passada). **Monocracia:** Site limpo e
sincronizado (`abec5e09`, ahead/behind vazios); raiz com escrita alheia **em
curso** (2 arquivos staged + dailies de 30/31-12 untracked) ⇒ esta auditoria
só escreve **este relatório**; zero commit/push (proibição do prompt).

## Bateria (medido, §5)

| # | Item | Resultado |
| :--- | :--- | :--- |
| 1 | `record_gate.py` + `record_anchor_gate.ps1` | Stage vazio no Site ⇒ **vacuoso declarado** (não é verde). O sinal real veio do bloco `[PENDENCIAS]`: **5 abertas, 4 vencidas** (ver §8) |
| 2 | Raiz: limites + rules_ssot | **6/6** e **10/10** (o segundo cresceu de 7 na quinzena anterior) |
| 3 | Guards Site (4 arquivos) | **95/95** (era 87; +8 testes novos, incl. `test_google_jules_nao_consta_como_vigente_no_tier2`) |
| 4 | `saude_da_malha.py` + daily | **Limpa pela 1ª vez** ("nenhum instrumento parado em silencio" — o sinal info da calibração sumiu). Daily mais recente no Site: `ritual-2330-2026-12-29`; na raiz (não commitado): `ritual-2330-2026-12-31` |
| 5 | Consumidores | tabela abaixo |
| 6 | Referências | 66 literais não resolvidas na varredura bruta; **reais** depuradas abaixo |
| 7 | Catálogos | **mudança estrutural**: manifesto 20→**4 agentes** (`908e61ab`); skills fundidas (`09b2b87f`) |
| 8 | Pendências | **5 abertas, 4 vencidas** (detalhe abaixo) |

## 5) Consumidores — vivo / parcial / morto (estado atual)

| Documento | Consumidor medido | Classe |
| :--- | :--- | :--- |
| `CLAUDE.md` (raiz e Site) | 19 `*.py` citam o nome; consumo real via harness/ponteiros | **vivo** |
| `MODUS_OPERANDI.md` | handoff (`agent_audit_routine`) injeta integral; **vigência segue separada** (`record_index_command`) | **vivo (parcial)** — A4 da quinzena anterior **segue aberta** |
| `kernel.md` + 7 módulos | 0 leitura direta em `*.py`; compilação via `sync_rules_ssot.py` (raiz) + `hook_trilogy_post_compact.py` consome session-trilogy | **vivo via compilação** |
| `COSMOVISAO.md` | handoff injeta integral; espelho Antigravity compilado | **vivo** |
| `GLOBAL_INSTRUCTIONS.md` | RAG (`memory_rag.py`, falha silenciosa — A3 **segue**) + handoff | **vivo, frágil** |
| `ETHICAL_PLAYBOOKS/LIDERANCA/PRODUCT_OWNERSHIP` | 0 em `*.py`; ponteiros de governança | **parcial (humano)** |
| `docs/INDEX.md`, `WORKSPACE_INDEX.md` | 0 em `*.py`; índices para humanos/IDE. `WORKSPACE_INDEX` cita `KERNEL.md` e `ERRATA.md` **inexistentes** como paths vivos | **parcial, com endereço morto** |

**Padrão snapshot-congelado (2026-12-07): não reproduzido** — nenhum
consumidor injeta cópia datada como fato presente.

## 6) Referências — mortos reais depurados

Da varredura bruta (66), são **reais**: o modulo `routing_policy` sob `llm/` (arquivo inexistente) em
MODUS_OPERANDI + GLOBAL (mas §4 do M.O. já o substituiu pelos catálogos —
resíduo em 2 docs); `KERNEL.md` e `ERRATA.md` citados como vivos em
`WORKSPACE_INDEX.md` (não existem); `.claude/project-context.md` no GLOBAL
(já declara o arquivamento). O resto são falsos positivos de varredura:
globs (`*.json`, `Ellipsis.md`), placeholders (`HKCU://`, `10/10`), rotas
(`/governance/ascend`, citada no CLAUDE — é rota real do bridge),
`SKILL.md` genérico, e paths relativos válidos a partir do documento.

## 7) Catálogos — a mudança que a quinzena anterior não podia ver

- `agents_manifest.json`: **20 → 4 agentes** (`maverick`, `chico`, `gemma4`,
  `virtus`) — consolidação registrada em `908e61ab`. Consequência direta:
  `/health` agora reporta `"agents": 4` (era 20).
- Skills: `fractal-delegation` e `marionetista` **fundidas** em
  `sota-delegation` (`09b2b87f`) — os dois `SKILL.md` **não existem mais** em
  disco. As referências a eles nos documentos vivos são o novo resíduo.
- Identidades: 27 canônicas (eram 24), **todas** presentes no `model_catalog`
  (0 ausentes); gerados `.claude/agents/*.md` em sincronia (0 fora).
- O manifesto continua lido para contagem; `get_agent_system_prompt` segue
  sem consumidores. Ou seja: a tese da Errata 2 (“manifesto não sustenta
  execução”) **segue**, agora sobre 4 agentes em vez de 20.
- `updated_at: 2026-12-23` vs `Última revisão: 2026-12-21` no CLAUDE do Site:
  divergência de carimbo (o frontmatter avançou 2 dias além da revisão
  declarada).

## 8) Pendências — o achado novo mais concreto

O bloco `[PENDENCIAS]` do gate lista **5 abertas, 4 vencidas** (eram 0 na
quinzena anterior — piora medida, não retórica):

| ID | Dono | Prazo | Estado |
| :--- | :--- | :--- | :--- |
| `pend-2026-09-13-benchmark-cruzamento-hh` | Próximo condutor PMev | 2026-09-27 | **vencida** |
| `pend-2026-09-13-formato-ipoker-888` | Próximo condutor PMev | 2026-09-27 | **vencida** |
| `pend-2026-09-13-frontend-src-projects` | Tier 0 | 2026-09-27 | **vencida** |
| `pend-2026-09-13-recaptura-aula12` | Tier 0 | 2026-10-13 | **vencida** |
| `hermes-md-headroom` | site-governance (sem prazo) | — | aberta (.hermes.md a 93% de 8000 B na medição do gate) |

## Runtime/ecossistema (sonda de hoje)

- Listeners: `:3000`, `:17042`, `:8933`, `:8931`, `:8788`, `:11434`, `:9931` — **todos** os canônicos de pé (na quinzena anterior, 11434/9931 estavam ausentes da sonda).
- `/health` (:17042): ok, **109 completed / 12 failed / 2 pending**, `agents: 4`.
- `RECORD_INDEX`: **1077 registros** (974 VIGENTE / 103 OBSOLETO, gerado 2026-12-22) — SUSPEITO zerou por supersessão em massa.
- Ledger RL: 129 linhas (última: Argus, eta 120s × real 59,37s, `origin_conductor: antigravity`).
- Bots: os 6 + Kunstwollen + Fio vivos no `bot list`; substratos em `~/.orca/bots/` presentes (SOUL 2,1–4,4 KB; MEMORY 5,4–9,1 KB; Fio sem SOUL/MEMORY no disco — barramento/mailbox, chats 80).

## Tabela de achados → evidência → degrau → proposta

| # | Achado | Evidência | Degrau | Proposta |
| :--- | :--- | :--- | :--- | :--- |
| B1 | 4 pendências vencidas desde 2026-09/10 sem encerramento | bloco `[PENDENCIAS]` do gate | **CORRIGIR** | Encerrar por append (`pendencias_resolvidas:`) ou re-prazar com dono — dono: Tier 0/PMev, não esta auditoria |
| B2 | `fractal-delegation`/`marionetista` citados e inexistentes (fundidos em `sota-delegation`) | `Test-Path=False`; manifesto sem ambas | **CORRIGIR** | Atualizar os endereços nos docs vivos na próxima emenda (não nesta auditoria) |
| B3 | `updated_at` (23/12) ≠ `Última revisão` (21/12) no CLAUDE do Site | linhas 6/14 | **CORRIGIR** | Alinhar carimbos no próximo edit do arquivo |
| B4 | A2/A3/A4 da quinzena anterior **seguem** (routing_policy morto em 2 docs; RAG silencioso; handoff sem estado) | re-grep + releitura | **MELHORAR** | Idem propostas anteriores; a quinzena não as moveu |
| B5 | `paridade_de_condutores` medida 2026-11-28, sem OpenCode (A11 anterior) | `medido_em` + chaves | **MELHORAR** | Re-medir incluindo OpenCode ou marcar vencida |
| B6 | Manifesto 20→4: documentos que ainda falam em 20 agentes | manifesto atual (4) × prosa | **FUNDIR** (nota) | A nota de compressão (A8) vira atualização de fato: registrar os 4 núcleos como endereço único |
| B7 | `.hermes.md` a 93% do teto (7461/8000 B medidos pelo gate) | `[PENDENCIAS]` | **MELHORAR** | Enxugue ou realoque antes da próxima regra de governança |

## Diff contra 2026-12-16 (resolvidos / novos / reincidentes)

- **Resolvidos**: A1 (âncoras CWV — commitadas na sessão alheia); saúde da malha limpa (era 1 info); listeners 11434/9931 de volta; guards 87→**95** verdes; `rules_ssot` 7→**10** verdes.
- **Novos**: B1 (4 pendências vencidas — eram 0), B2 (skills fundidas não endereçadas), B3 (carimbos divergentes), B6 (manifesto 20→4 sem nota), B7 (.hermes.md a 93%).
- **Reincidentes**: A2 (routing_policy), A3 (RAG silencioso), A4 (handoff sem estado), A5 (memória inchada do condutor — NOTEPAD só cresceu), A11 (paridade vencida).
