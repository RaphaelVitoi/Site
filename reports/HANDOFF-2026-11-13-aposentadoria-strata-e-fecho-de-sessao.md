---
id: handoff-2026-11-13-aposentadoria-strata-e-fecho-de-sessao
tipo: handoff
escopo: >-
  "Fechamento da sessao 2026-11-13: auditoria Goldfish (5 fases) do ecossistema
  llama.cpp/Strata/Avalon, remediacao completa do eixo Strata (NO-GO medido em
  gfx803), endurecimento do health-check do llama-swap e limpeza de toda a
  superficie ativa (providers, roteamento, dashboard, skills, manifestos)"
alvo: Site + ecossistema ~/.gemini
status: ativo
autor: Devin (SWE-2 Flash) [Tier 1]
criado_em: "2026-11-13"
verificado:
  - "Goldfish review 5 fases concluido; relatorio em
    reports/reviews/goldfish_review_20261113.md"
  - "Upstream C:\\Users\\rapha\\Strata v0.1.39 inspecionado: sem Vulkan, alvo
    CUDA/HIP 12GB+ VRAM, Polaris/gfx803 sem suporte -- contradiz a documentacao
    anterior"
  - "Provider/roteamento Strata removidos de llm/providers.py,
    llm/orchestrator.py, llm/routing.py e engine/llm_api.py; nomes legados
    strata* caem no Ollama e falham de forma honesta (engine/llm_api.py:641)"
  - "llama_server_online() em llm/system2_local.py agora exige identidade via
    GET /v1/models com modelo qwen* -- backend estranho na :8080 nao e mais
    classificado como llama.cpp"
  - "Superficie ativa limpa: nexus.py (comando ops strata, atalho x, sonda de
    servico), get_dashboard_telemetry.py, Start-NexusDashboard.ps1,
    dashboard.ps1, nexus.ps1, docs, Setup-NexusProfile.ps1, skills.json,
    agents_manifest.json, chico.md, timesfm SKILL.md, tests"
  - "Delecao fisica: llm/strata_client.py, scripts/ops/strata_local_node.py,
    .agents/skills/strata-inference-engine/, tests/test_strata_client.py"
  - "Quarentena externa: ~/.gemini/quarantine/strata-retired-2026-11-13/ recebeu
    Start-StrataNode.ps1 e strata-config.template.json"
  - "engine_capabilities.json: referencia orfa avalon-strata substituida por
    limitacao neutra; eixo llama-cpp-vulkan permanece canonico e medido"
  - "Verificacao: ruff All checks passed; pyright 0 erros nos 7 arquivos
    tocados; pytest focado 213 passed (cli_nexus, governanca_skills,
    antigravity_bridge, roteamento, system2_local, llm_layer, routing_policy,
    task_routing); smoke de roteamento confirma qwen3.8:27b -> ollama, strata*
    -> ollama (falha honesta), qwen2.5-coder:1.5b -> local_llama"
nao_verificado:
  - "C:\\Users\\rapha\\Strata (clone upstream) nao foi alterado; recebeu apenas
    .markdownlint.json local para silenciar MD033 do README upstream"
  - "Execucao real do tier moe via llama-swap :8080 nao foi exercitada nesta
    sessao (servico pode estar offline; health-check novo nao foi testado contra
    backend vivo)"
  - "Registros historicos que citam Strata (RECORD_INDEX, REGISTRO-2026-10-*,
    RELATORIO_IMPACTO_*) foram mantidos como trilha de auditoria imutavel; a
    aposentadoria esta registrada neste handoff e no goldfish report"
pendencias: []
referencias:
  - review: reports/reviews/goldfish_review_20261113.md
  - registro: reports/REGISTRO-2026-11-12-arquitetura-s1-s2-llama-vulkan.md
  - registro: reports/REGISTRO-2026-10-06-strata-moe-125b-e-dashboard-nexus.md
referencias_nao_resolviveis:
  - .agents/skills/strata-inference-engine/SKILL.md
  - engine/llm_api.py
  - llm/strata_client.py
  - scripts/ops/Start-StrataNode.ps1
  - scripts/ops/strata_local_node.py
  - tests/test_strata_client.py
---

# HANDOFF — Aposentadoria do eixo Strata e fecho de sessao (2026-11-13)

## O que aconteceu

Sessao conduzida por **Devin (SWE-2 Flash) [Tier 1]** (veiculo `devin-desktop`,
supervisao assistida) em duas etapas:

1. **Auditoria Goldfish** do ecossistema llama.cpp/Strata/Avalon via protocolo
   `egm-review` (5 fases, subagentes stateless read-only). Veredito: a
   arquitetura documentada era materialmente inconsistente -- llama.cpp Vulkan
   via llama-swap e a unica via medida e funcional no hardware (RX 570 Polaris
   gfx803, 8 GB VRAM); Strata declarava capacidades Vulkan/hybrid inexistentes
   no upstream e colidia na porta 8080 com o llama-swap; o shim Python podia
   fabricar respostas e telemetria apresentando-se como "Strata MoE 125B".
   Relatorio completo: `reports/reviews/goldfish_review_20261113.md`.

2. **Remediacao aprovada pelo Tier 0** ("Todas as recomendacoes estao
   aprovadas"): remocao do provider/roteamento Strata do caminho quente, limpeza
   de toda a superficie ativa e delecao fisica dos artefatos com quarentena
   externa dos arquivos fora do repo.

## Estado final da arquitetura de inferencia local

| Componente                                       | Estado                                | Porta           |
| :----------------------------------------------- | :------------------------------------ | :-------------- |
| llama-swap v272 (proxy OpenAI-compatible)        | canonico, medido ~13.45 t/s draft-mtp | 127.0.0.1:8080  |
| llama-server Vulkan b12292 (Qwen3.6-35B-A3B-MTP) | sob demanda via llama-swap / direto   | :9931           |
| Ollama (tiers fast/balanced/deep/code)           | ativo                                 | 127.0.0.1:11434 |
| Strata / shim / skill                            | **aposentados** (NO-GO gfx803)        | --              |

Proveniencia: `meta.engine = "llama-cpp-vulkan"` so e emitido apos geracao real
via `/v1/chat/completions`; `llama_server_online()` exige `/v1/models` com
modelo `qwen*`, impedindo que um backend estranho na :8080 seja classificado
como llama.cpp.

## Correcao de roteamento relevante

Antes da remediacao, `qwen3.8:27b` (modelo Ollama System-2) era capturado pelo
filtro `"qwen3.8" in model_l` e roteado para o provider Strata na :8080. Agora
resolve para `('ollama', 'qwen3.8:27b')`. Nomes legados `strata*` resolvem para
Ollama e falham de forma honesta em vez de rotear para a porta errada.

## Backups e reversao

- Git: todos os arquivos deletados sao recuperaveis via historico (`git log`).
- Quarentena externa (nao versionada):
  `C:\Users\rapha\.gemini\quarantine\strata-retired-2026-11-13\` contem
  `Start-StrataNode.ps1` e `strata-config.template.json`.
- Upstream `C:\Users\rapha\Strata` intacto (clone git limpo + .markdownlint.json
  local nao commitado).

## Avaliacao factual de impacto da sessao

Saida de `python scripts/ops/avaliar_impacto_sessao.py --markdown` (medida
quantitativa agnostica; nao e metrica causal de toda a sessao, e o painel
canonico do ecossistema no fechamento):

| Metrica de Impacto               | Valor Medido                           | Status / Observacao                                                                         |
| :------------------------------- | :------------------------------------- | :------------------------------------------------------------------------------------------ |
| **Economia de Tokens MCP (S1)**  | **-61.03%**                            | Telemetria viva da sessao (16 chamadas reais) (overhead: 496.0 us)                          |
| **Ingress Fast-Path S1**         | **0.6828 ms** (682.8 us)               | Triagem O(1) de tarefas sem compilar grafo                                                  |
| **Passivo de Pendencias**        | **1 abertas** (reducao: 0.0%)          | Resolucao formal via M.O. 13.F                                                              |
| **Integridade do Ledger**        | **91 registros** (tail: `bfb33070`)    | Portao acumulado: 0 sessoes                                                                 |
| **Resolucao de Tarefas SQLite**  | **100.0%** (0/0)                       | 0 pendencias residuais ou falhas                                                            |
| **Pools OpenRouter Multi-Tier**  | **21 chaves** (21 ativas, score: 80.0) | T1: 4 \| T2: 7 \| T3: 5 \| T4: 5 (0 bloq / 0 rev)                                           |
| **Eficiencia Economica & Infra** | **0 cloud / 16 locais**                | Cotas Pro Tier 1 prioritarias (Faixa.FLAT_FEE); Mitigacao ativa de custos de servidores     |
| **Memoria Agentica Local**       | **49 notas** (site: 47)                | Analogo ao Devin Memory/Dreaming; repo ~/.gemini/memoria: 1 dirty, ultimo commit 2026-11-13 |

Pendencia viva pre-existente (nao desta sessao):
`pend-2026-11-12-ollama-cloud-credits` -- billing Ollama Cloud (HTTP 402), dono
Tier 0, prazo 2026-11-26. Declarada em
`reports/HANDOFF-2026-11-12-supabase-mcp-mesh-e-oauth.md`.

## Aprendizados reutilizaveis (memoria)

Registrados em `memory/strata-retirement-2026-11-13.md`:

1. Health-check por status HTTP nao prova identidade de backend; exigir marcador
   de modelo/versao (`/v1/models` + prefixo esperado) antes de classificar um
   servico local.
2. Filtro de roteamento por substring de modelo (`"qwen3.8" in model_l`) captura
   modelos homonimos de outros providers; provider local deve ser opt-in
   explicito, nunca inferido por nome.
3. Shim "API-compatible" que delega a outro backend ou fabrica resposta e risco
   de proveniencia: telemetria e `meta.engine` devem refletir o motor real,
   nunca o rotulo configurado.

## Proximo passo util

Quando o llama-swap estiver no ar, exercitar o tier `moe` de
`llm/system2_local.py` uma vez para validar o novo health-check de identidade
contra backend vivo (`/v1/models` deve listar `qwen-moe` /
`qwen3.6-35b-a3b-mtp`). Nao verificado nesta sessao.
