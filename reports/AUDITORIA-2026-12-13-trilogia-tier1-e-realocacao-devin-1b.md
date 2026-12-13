---
id: auditoria-2026-12-13-trilogia-tier1-e-realocacao-devin-1b
tipo: auditoria
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T14:10:00-03:00'
atualizado_em: '2026-12-13T14:10:00-03:00'
classes:
- auditoria
- governanca
- medido
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-12-13'
caminhos:
- .agents/skills/site-session-handoff/SKILL.md
- CLAUDE.md
- data/agent_identities.json
- data/model_catalog.json
- llm/model_registry.py
verificado:
- Topologia em 4 camadas ortogonais com Trilogia 33/33/33% + /compact restrita aos modelos densos/fronteira do Tier 1 e ao Gemini 4 Hydrogen apenas em duo com orquestrador
- Realocacao de Devin (SWE-2 Flash, SWE-1.7 Slow e Devin Cloud) para Tier 1b em data/agent_identities.json, data/model_catalog.json, CLAUDE.md e arquivos de governanca da raiz multiprojeto, mantendo compatibilidade estrutural de chaves tier='1' / tiers['1'] com subtier='1b'
- Tabela Pre-Flight da Trilogia 100% lastreada em llm/model_registry.py (Google Gemini 4 1.048.576 -> 346.030/692.060; OpenAI Codex 6.x 1.050.000 -> 346.500/693.000; Anthropic Claude 5.5+/5 1.000.000 -> 330.000/660.000)
- Suites locais executadas sem erros antes do fechamento (raiz 124 passed in 5.34s; Site subconjunto focalizado 111 passed in 52.59s)
nao_verificado:
- Ganho empirico longitudinal em sessoes futuras do ciclo seq 114+ (hipotese preditiva a validar ao longo de >= 3 sessoes apos reset do contador)
- Hook mecanico automatico de pos-compactacao no harness Antigravity (ja operante no Claude Code e Codex CLI, residual exclusivamente no Antigravity)
---

# Auditoria Oficial: Trilogia de Sessao Tier 1 Fronteira e Realocacao de Devin para Tier 1b

## 1. Veredito Executivo

Com a exclusao integral do **Tier 1b** (`Devin`, `OpenCode` e `WorkBuddy`) e dos perfis **Fast Ops** da Trilogia de Sessao, somada a realocacao formal de **Devin** (`Devin (SWE-2 Flash)`, `Devin (SWE-1.7 Slow)` e `Devin Cloud`) para **Tier 1b**, a arquitetura cognitiva do ecossistema fecha em **4 camadas ortogonais sem sobreposicao**:

1. **Tier 1 Fronteira / Denso (+ `gemini-4-hydrogen` apenas em duo com Orquestrador):** unico conjunto submetido a Trilogia completa (`Preludio -> Interludio -> Handoff` com limiares `33/33/33% + /compact` e os 4 refinamentos cirurgicos).
2. **Tier 1 Fast Ops + `gemini-4-hydrogen` solo:** execucao rapida e pontual sem cerimonia de Trilogia (`gpt-6.0-luna`, `gemini-3.8-flash`, `gemini-3.5-flash-lite`, `claude-haiku-5.5` e `gemini-4-hydrogen` solo).
3. **Tier 1b (Engenharia Gerenciada / Foco):** `Devin` (`SWE-2 Flash`, `SWE-1.7 Slow`, `Devin Cloud`), `OpenCode` e `WorkBuddy`, operando com escopo delimitado sem overhead de janela 1M.
4. **Tier 1.5 (Equipe Orca):** 8 bots sob lideranca da `Virtus`, governados pelo aprendizado por reforco nativo, devolutiva obrigatoria e arcabouco de registros sob demanda.

## 2. Analise Qualitativa (Arquitetura, Higiene Cognitiva e Acoplamentos)

### 2.1 Limpeza 100% da Tabela Pre-Flight contra `llm/model_registry.py`
Na versao anterior da Trilogia, `Cognition Devin` constava na tabela sem entrada correspondente no catalogo estatico `llm/model_registry.py`, obrigando fallback por formula sem medicao local. Com a realocacao de `Devin` para `Tier 1b` e sua remocao da Trilogia, **100% dos modelos elegiveis** possuem `context_window_in` exato medido em `llm/model_registry.py`:

| Familia / Escopo Elegivel | Janela Efetiva (`W_eff`) | Max Output | Interludio (`floor(0.33 * W_eff)`) | Handoff (`floor(0.66 * W_eff)`) |
| :--- | :--- | :--- | :--- | :--- |
| **Google Gemini 4** (`argon`, `carbon`, `neon`, e `hydrogen` apenas em duo) | `1.048.576` tok | `65.536` | `346.030` | `692.060` |
| **OpenAI Codex 6.x** (`gpt-6.0-sol`, `gpt-6.0-terra`, `gpt-6-astra`) | `1.050.000` tok | `128.000` | `346.500` | `693.000` |
| **Anthropic Claude 5.5+/5** (`claude-opus-5.5`, `claude-sonnet-5.5`, `claude-opus-5`, `claude-sonnet-5`) | `1.000.000` tok | `131.072` | `330.000` | `660.000` |

### 2.2 Coerencia Estrutural do Tier 1b e Compatibilidade de Schema
- No catalogo `data/agent_identities.json` e `data/model_catalog.json`, `Devin (SWE-2 Flash)`, `Devin (SWE-1.7 Slow)` e `Devin Cloud` mantiveram a chave externa `tier: "1"` (e alocacao sob `tiers["1"]`) para preservar invariantes de contagem e schema do ecossistema, recebendo explicitamente `"subtier": "1b"` e anotacao de realocacao pelo Tier 0 em `2026-12-13`.
- Na raiz multiprojeto, o modulo de protocolo da Trilogia, os cabeçalhos de alma do Devin, os arquivos compilados de identidade (`DEVIN.md`, `SOUL.md`, `TINSEL.md`, `MODUS_OPERANDI.md`), o manifesto de limites de contexto e o hook de pos-compactacao ficaram alinhados por validacao mecanica (`sync_rules_ssot --verificar` e `sincronizar_nucleo --verificar`).
- No `Site`, `CLAUDE.md` (§0 e §8.3) e `.agents/skills/site-session-handoff/SKILL.md` passam a refletir exatamente a fronteira `Tier 1 fronteira vs. Tier 1b`.

### 2.3 Blindagem Anti-Burocracia pelos 4 Refinamentos Cirurgicos
1. **Disparo duplo no Interludio:** `floor(0.33 * W_eff)` OU `>= 8` chamadas de ferramenta em sessoes densas de fronteira (evita execucoes longas sem checkpoint intermediario quando o consumo de tokens e lento).
2. **Honestidade estatistica (`n >= 3`):** calculo de desvio-padrao e media ponderada no Preludio exige historico valido (`n >= 3`); abaixo disso declara-se `prior qualitativo (n < 3)` sem inventar dispersao artificial.
3. **Silencio operacional:** Preludio e Interludio permanecem compactos em `<= 2` chamadas silenciosas antes de qualquer resposta extensa ao usuario, com Checkpoint persistido em disco.
4. **Hook deterministico pos-compactacao:** reativacao automatica apos `/compact` no Claude Code e no Codex CLI via script dedicado na raiz, neutralizando o esquecimento natural apos perda de historico.

## 3. Analise Preditiva (Horizonte das Proximas 10 Sessoes — Ciclo `seq 114+`)

Tomando como linha de base a calibracao `seq 113` (`nota = 9.8`) e a abertura formal do novo ciclo `seq 114` (`115` registros historicos, contador `0/3`, meta `>= 9.85`), a progressao Bayesiana estimada para os proximos 10 turnos de fronteira evolui da seguinte forma:

| Cenario (Proximas 10 Sessoes Densas) | Probabilidade Inicial | Pos-4 Refinamentos + Corte Tier 1 Fast/Solo | Pos-Realocacao Devin 1b & Exclusao Integral Tier 1b | Impacto Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **Otimista** (execucao consistente, zero omissao de zoom-out/devolutorio, zero teatro) | `25%` | `65%` | **`75%`** | Media projetada no ledger **`>= 9.85 - 9.95`** e reducao de retrabalho |
| **Base Residual** (deriva pos-compactacao por falta de hook mecanico no harness) | `55%` | `30%` | **`20%`** | Drift agora confinado a **1 unico harness** elegivel (**Antigravity**), pois Claude Code e Codex ja rodam hooks deterministicos |
| **Degradacao** (verbosidade teatral ou pseudo-estatistica em janelas curtas) | `20%` | `5%` | **`5%`** | Contido pela regra `<= 2` calls silenciosas e corte `n >= 3` |

## 4. Riscos Remanescentes & Mitigacao
- **Unico risco estrutural aberto (`20%`):** o harness **Antigravity** nao possui hook `PostCompact` nativo equivalente ao do Claude Code e do Codex CLI. A mitigacao imediata continua ancorada na persistencia do Checkpoint em disco antes do Handoff e na regra sempre ativa de reativacao da Trilogia ao detectar resumo de contexto truncado.
- **Validacao empirica do ciclo `seq 114+`:** a hipotese de elevacao de media para `>= 9.85` depende da medicao real das proximas 3 sessoes densas apos este fechamento.
