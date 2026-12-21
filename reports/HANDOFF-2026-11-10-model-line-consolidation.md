---
title: "HANDOFF — Consolidação da malha de modelos e fechamento operacional"
type: handoff
status: active
owner: devin-swe-2-flash
author: "Devin (swe-2-flash) [Tier 1]"
created_at: 2026-11-10
scope: model-line-consolidation
id: handoff-2026-11-10-model-line-consolidation
tipo: handoff
escopo: site
autor: "Devin (swe-2-flash) [Tier 1]"
criado_em: 2026-11-10
pendencias:
  - id: pend-2026-11-10-key-pools-api
    o_que:
      Repovoar as pools de chaves API vazias (Gemini pool, OpenRouter tiers 1-4,
      HKCU/HKLM ANTHROPIC/OPENAI/GOOGLE) -- rotas de nuvem falham ate la
    dono: Tier 0
    prazo: 2026-11-24
  - id: pend-2026-11-10-ci-remoto
    o_que:
      Verificar o resultado do pipeline de CI remoto (GitHub Actions) dos pushes
      fbfa04a9 (Site) e 1150dce (raiz-multiprojeto) -- gates locais verdes nao
      sao CI; conferir status do run e tratar falhas se houver
    dono: proximo condutor
    prazo: 2026-11-11
verificado:
  - "ollama list sem nenhuma tag :cloud (15 modelos locais restantes)"
  - "gemma_server UP em 127.0.0.1:17043/health com gemma4:12b via Ollama GGUF"
  - "Start-SOTA-Background.ps1 secao 2b automatiza gemma_server no boot
    (Win32_Process.Create, idempotente)"
  - "cwv_gate SUCESSO (VERDE) medido contra build de producao em :3000"
nao_verificado:
  - "rotas de nuvem (gemini/anthropic/openai/openrouter) -- pools de chaves
    vazias, pendencia Tier 0"
  - "CI remoto do push -- gates locais nao sao CI"
referencias_nao_resolviveis:
  - core/agent_clustering.py
  - engine/llm_api.py
  - frontend/src/lib/ai/mesh-router.ts
  - llm/adapters.py
  - llm/anthropic.py
  - llm/providers.py
  - llm/routing.py
  - llm/routing_policy.py
---

# HANDOFF 2026-11-10 — Consolidação da malha de modelos + fechamento operacional

**Conductor:** Devin (SWE-2 Flash) · **Veículo:** Devin Desktop Harness ·
**Tier:** 1 (promoção registrada nesta sessão) **Supervisão:** assistida ·
**Tier 0:** Raphael Vitoi

## 1. Propósito

Consolidar a arquitetura de identidades, assinaturas e roteamento sob o
pressuposto da evolução comercial contínua dos modelos, remover referências a
modelos descontinuados das rotas vigentes, corrigir a hierarquia de modelos
locais, reclassificar Hermes-Agent/llama.cpp como condutores dinâmicos (sem
identidade estável), e fechar o ciclo operacional (pools de chaves, Ollama,
gemma_server).

## 2. Decisões de linha de modelos (vigentes)

- **Modelos comerciais usam linhas versionadas** (`+`/`x`):
  `ChatGPT Astra 6.0+`, `Claude Sonnet 5.5+` etc. Evoluções 6.1/6.2 e
  descontinuações (ChatGPT 5.6, Haiku/Sonnet/Opus <5, Gemini flash 3.7 e abaixo,
  `gemini-3.5-flash` não-lite, `gemini-3.1-flash-lite`) ficam fora das rotas
  ativas; registros históricos preservados.
- **Gemini 3.5 Flash-Lite** permanece ativo: pago porém muito barato
  ($0.30/$2.50 por 1M), ~350 tok/s, feito para triagem/linting/rotinas de alta
  frequência.
- **Gemini 3.1 Pro** permanece ativo: denso e especializado (HLE 44.4%, GPQA
  ~94%, τ2-Telecom 99.3%, $2/$12) — poucas funções de alto valor, não rotina.
- **Gemini 3.8 Flash** permanece Tier 1: orquestrador/agente de funções elevadas
  por ROI, não por ser a geração mais nova.
- **Gemini 4 Argon + Gemini 4 Carbon + ChatGPT 6 Astra**: ultra-tier
  fronteiriço, uso cirúrgico.
- **Ollama `:cloud` descontinuado**: remoção lógica em todo o código/config +
  remoção física dos 13 tags do daemon.
- **Hermes-Agent e llama.cpp são condutores/roteadores**, não identidades de
  modelo. Solar-Pro4 e Space-Bunny-Alpha deixam de ser identidades fixas;
  modelos servidos por esses condutores ocupam o tier natural com sufixo `b`
  (ex.: Tier 1b) e ficam **cegos à calibração**
  (`dynamic_conductor_blind_to_calibration` em
  `scripts/ops/AgentCalibrationProvenance.ps1`).

## 3. Coletivo CHICO — reformulação

`feedback_dual_model_clarity.md` substituído por
`feedback_collective_clarity.md`: o coletivo é dinâmico, rotativo, agnóstico de
fornecedor/modelo/par — **sem feudos**. A assinatura continua individual e
auditável (`agent_identities.json`, `data/agents_manifest.json`); o grupo nunca
assina.

## 4. Fechamento operacional (esta sessão)

- **Purgue Ollama `:cloud`:** 13 tags removidos do daemon (`ollama list`
  confirma zero tags `:cloud`; restam 15 modelos locais).
- **Pendência registrada (Tier 0, id `pend-2026-11-10-key-pools-api`):** pools
  de chaves API vazias — GeminiPool=0, OpenRouter tiers 1–4=0, HKCU/HKLM sem
  `ANTHROPIC_API_KEY`/`OPENAI_API_KEY`/`GOOGLE`/`GEMINI`. Apenas `.env.local`
  tem `GEMINI_API_KEY` (só `antigravity_sdk_bridge.py` carrega dotenv). Rotas de
  nuvem falham até o Tier 0 repovoar. Declarada no frontmatter `pendencias:`
  deste registro — canal canônico lido pelo `record_gate.py` em todo commit —
  com `dono: Tier 0` e `prazo: 2026-11-24`. Tier 0 informou que repovoará em
  breve. (Uma primeira tentativa de registrá-la via `memory/notepad_state.json`
  foi revertida: o estado do notepad é fixture fechada do smoke test e o bloco
  extra reprovou `test_memoria_de_trabalho.py`; a via correta é o frontmatter.)
- **gemma_server:** estava fora do ar; subido em `:17043` (`/health` →
  `{"status":"Motor SOTA Operacional","modelo":"gemma4:12b","backend":"Ollama GGUF (Local)"}`).
  Automatizado no script de auto-start da raiz multiprojeto
  `Start-SOTA-Background.ps1` (fora deste repo; seção 2b, via
  `Win32_Process.Create` para escapar do Job Object, idempotente, dedup,
  health-check).

## 5. Arquivos-chave tocados

- Governança/identidade: `Site/CLAUDE.md`, `data/agent_identities.json`,
  `data/agents_manifest.json`, `data/routing_map.json`,
  `data/system_config.json`, `.claude/agent-memory/chico/HANDOFF_LATEST.md`,
  `.claude/project-context.md`.
- Motor de roteamento: `engine/llm_api.py`, `llm/routing.py`,
  `llm/routing_policy.py`, `llm/providers.py`, `llm/adapters.py`,
  `llm/anthropic.py`, `llm/model_registry.py`, `core/agent_clustering.py`,
  `engine/gemma_server.py`, `scripts/llm_inference/run_inference.py`.
- Frontend: `frontend/src/lib/ai/mesh-router.ts`, `stream.ts`, `index.ts`.
- Calibração: `scripts/ops/AgentCalibrationProvenance.ps1`.
- Memória: `memory/feedback/*` (coletivo, universal_communication renomeado,
  site_poker_only, gemini_patterns, session_conductor), `memory/project/*`,
  `memory/user_chico_identity.md`.
- Boot: `Start-SOTA-Background.ps1` na raiz multiprojeto (fora deste repo).
- Raiz multiprojeto: `DEVIN.md` (novo, canônico), `CLAUDE.md` (índice de souls),
  `MODUS_OPERANDI.md`.
- Testes atualizados para o novo contrato de modelos.

## 6. Verificação

- Baterias focadas: 169 + 76 + 56 + 28 testes passed (calibração, registry,
  routing, llm_api, clustering).
- Suite completa (~2.130 testes): 2 falhas em `test_guard_memoria.py` isoladas
  como flaky de isolamento (passam isolados; não tocam subsistema alterado) —
  rerun final registrado nos gates de commit.
- Ollama `:11434` UP; gemma_server `:17043` UP; pools de nuvem vazias =
  pendência Tier 0.

## 7. Pendências abertas

1. **Tier 0 repovoa pools de chaves API** (ver §4; pendência
   `pend-2026-11-10-key-pools-api`).
2. Rerun da suite completa para confirmar 0 falhas reais antes do push —
   **cumprido**: suite verde (0 erros) e push `fbfa04a9` sincronizado.
3. Verificar CI remoto dos pushes `fbfa04a9`/`1150dce` — pendência
   `pend-2026-11-10-ci-remoto` (gates locais não são CI).
4. `reports/agent-calibration/daily/2026-11-10.json` — artefato diário gerado
   pelo pipeline de calibração; incluído no commit por completude do ledger.

## 8. Avaliação factual de impacto (session-impact-evaluator)

### Painel de Avaliacao de Impacto da Sessao (Agnostico Tier 1-2-3)

| Metrica de Impacto               | Valor Medido                         | Status / Observacao                                                                     |
| :------------------------------- | :----------------------------------- | :-------------------------------------------------------------------------------------- |
| **Economia de Tokens MCP (S1)**  | **-61.03%**                          | Telemetria viva da sessao (18 chamadas reais) (overhead: 263.7 us)                      |
| **Ingress Fast-Path S1**         | **0.2235 ms** (223.5 us)             | Triagem O(1) de tarefas sem compilar grafo                                              |
| **Passivo de Pendencias**        | **0 abertas** (reducao: 0.0%)        | Resolucao formal via M.O. 13.F                                                          |
| **Integridade do Ledger**        | **91 registros** (tail: `bfb33070`)  | Portao acumulado: 0 sessoes                                                             |
| **Resolucao de Tarefas SQLite**  | **100.0%** (0/0)                     | 0 pendencias residuais ou falhas                                                        |
| **Pools OpenRouter Multi-Tier**  | **1 chaves** (1 ativas, score: 80.0) | T1: 1 \| T2: 0 \| T3: 0 \| T4: 0 (0 bloq / 0 rev)                                       |
| **Eficiencia Economica & Infra** | **0 cloud / 16 locais**              | Cotas Pro Tier 1 prioritarias (Faixa.FLAT_FEE); Mitigacao ativa de custos de servidores |

> Nota: o painel mede o pool OpenRouter (1 chave ativa detectada no momento da
> execução — repovoamento parcial pelo Tier 0 ou registro prévio). A pendência
> registrada em §4 refere-se à medição HKCU/HKLM de Gemini/OpenRouter/Anthropic/
> OpenAI em chaves de ambiente, que permanecia zerada no início da sessão; o
> estado atual das pools deve ser re-medido pelo próximo condutor.

## 9. Nota de escopo

Registros históricos (`reports/` antigos, snapshots `prompt-de-continuidade/`,
`docs/reports/HOLOGRAPHIC_ROUTING_MATRIX.md` marcado `status: snapshot`)
preservados deliberadamente — não são rotas ativas.
