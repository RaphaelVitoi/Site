---
name: sota-session-closure
description:
  "Fechamento formal de sessao nao-trivial no Site: reconstroi o sistema, mede o
  impacto da sessao (11 eixos + diagnostico + narrativa), produz registros
  distintos (handoff/auditoria/aprendizado), persiste memoria e calibracao sem
  fabricar proveniencia e passa pelos portoes de publicacao. Usar SOMENTE no
  encerramento ou transferencia formal (commits, mudanca estrutural, pedido do
  Tier 0); NAO usar em Q&A, pausas ou edicoes pontuais."
metadata:
  hermes:
    tags: ["session", "handoff", "impact", "closure", "site"]
    category: devops
    related_skills:
      [
        "sota-delegation",
        "sota-engineering-lifecycle",
        "verification-before-completion",
      ]
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

# SOTA Session Closure & Impact

Use no fim real de uma sessão de trabalho no Site ou quando o usuário pedir
handoff formal. Pausa, compactação de contexto ou interlúdio não são
encerramento. Objetivo: fechamento auditável de baixo atrito -- reaproveitar
evidência já coletada, inspecionar só o estado relevante e **nunca fabricar**
conclusão, métrica, feedback, identidade ou memória.

## 0. Throttle guard (quando não carregar)

- **Não** em perguntas curtas, auditorias read-only pontuais ou edição trivial
  de 1 arquivo.
- **Sim** em commits, mudanças estruturais ou pedido explícito do Tier 0.
- A avaliação de impacto é agnóstica ao condutor e mandatória no fechamento
  formal para Tier 3, Tier 2 e Tier 1.

## 1. Reconstruir o sistema antes de escrever

1. Leia o `AGENTS.md` da raiz (ponteiro), o `CLAUDE.md` canônico do Site e o
   `../CLAUDE.md` multiprojeto; leia o Modus Operandi e o contexto de produto
   pertinentes. Siga ponteiros -- snapshot duplicado não é autoridade.
2. Leia o handoff/auditoria mais recente relevante e inspecione
   `git status -sb`, branch/HEAD, diffs staged/unstaged e os arquivos/testes
   tocados. Separe o que é desta sessão do que é trabalho preexistente -- não
   sobrescreva nem stageie o alheio.
3. Reconstrua a dependência: propósito → entry point/consumidor canônico →
   dependências de runtime/dados → superfície de UI/operador → evidência e
   gates. Config, rota registrada, teste ou porta saudável **não provam**
   operação ponta a ponta.
4. Registre modelo, veículo, modo de supervisão, session ID e início da sessão a
   partir da evidência disponível. Não inferir identidade de família de modelo,
   host ou autor.

Seja seletivo: leia a fonte canônica atual e o registro prévio relevante, não
todo relatório histórico. Reaproveite medições da árvore inalterada; re-execute
quando o conteúdo relevante mudar.

## 2. Avaliação factual de impacto da sessão

Fonte única de identidade: `data/agent_identities.json`. Todo condutor executa a
mesma CLI determinística no `.venv` (Python 3.12+):

```powershell
.venv/Scripts/python.exe scripts/ops/avaliar_impacto_sessao.py --pendencias-inicio <N> --horas 12 --markdown
```

Ela fornece o lastro quantitativo, o diagnóstico qualitativo e o resumo escrito
incorporáveis na seção de resultados do `reports/HANDOFF-*.md` ou em relatório
direto ao Tier 0.

### 2.1 Os 11 eixos quantitativos medidos

1. **Entregas Git na janela** (`--horas`, padrão 12h): commits consolidados,
   autores/condutores distintos, arquivos únicos, inserções/deleções, áreas
   (`--numstat`), branch atual e itens `dirty`.
2. **Qualidade Frontend CWV/A11y/CVE/Suite Verde**
   (`reports/cwv/cwv_report_*.md`
   - `.git/sota-suite-verde`): `LCP_MS`, `CLS`, `TBT_MS`, `TTFB_MS`,
     `MAX_HEAP_MB`, `AXE_VIOLATIONS`, `AXE_INCOMPLETE`, CVEs, validade do
     marcador verde no HEAD atual.
3. **Economia de contexto & tool calling S1** (`llm/mcp_tool_interceptor.py`):
   telemetria viva (`data/mcp_tool_telemetry.jsonl`) ou benchmark de regime
   (`--forcar-benchmark`) com warmup descartável (< 500 µs).
4. **Latência de decisão & ingress S1** (`core/arbitrator.py`): triagem O(1) em
   ms e µs.
5. **Passivo de governança & pendências** (`scripts/ops/record_gate.py`):
   abertas/vencidas, variação relativa a `--pendencias-inicio`, IDs e donos.
6. **Ledger de calibração, suficiência (§8.3) & TimesFM**
   (`reports/agent-calibration/`): integridade SHA-256 do ledger append-only e
   snapshot `daily/YYYY-MM-DD.json` de hoje com fallback ao último disponível
   (`data_referencia`), reportando `sessoes_faltantes`,
   `eligible_feedback_count` e status do `timesfm_forecast`.
7. **Fila assíncrona SQLite** (`database/queue_manager.py`,
   `data/task_queue.db`): `completed`, `pending`, `running`, `failed`, taxa de
   resolução.
8. **Saúde da malha** (`scripts/ops/saude_da_malha.py`): sinais de
   observabilidade (graves e informativos de instrumento parado ou portão
   aberto).
9. **Integridade dos pools OpenRouter** (`llm/key_pool.py`): chaves
   totais/ativas, distribuição T1..T4, bloqueios 429, revogações 401/403, score
   médio.
10. **Eficiência econômica, cotas Pro & identidades** (`data/ollama_models.json`
    - `data/agent_identities.json`): primazia de assinaturas Pro Tier 1
      (`Faixa.FLAT_FEE`), frota Ollama local (modelos `:cloud` descontinuados em
      2026-11-10), llama.cpp/Hermes e contagem de identidades Tier 1/Tier 2.
11. **Memória agêntica local & Devin Insights** (`memory/`, `~/.gemini/memoria`,
    API v3): volume de notas Markdown, estado git e cadência de dreaming, mais
    ingestão opcional (`--devin-session`, `--devin-insights <json>`,
    `--devin-generate`).

### 2.2 Diagnóstico qualitativo

Só a partir dos dados acima, `analisar_sinais_qualitativos` classifica a postura
geral (`OTIMO`, `ESTAVEL`, `ATENCAO`, `CRITICO`) e seis eixos (`entrega_git`,
`qualidade_cwv`, `governanca_malha`, `calibracao_timesfm`, `infra_mcp_pools`,
`memoria_dreaming`), separando fortalezas observadas, dificuldades medidas e
próximos passos implicados pelos atritos.

### 2.3 Resumo escrito (`--markdown`)

1. **Painel quantitativo** (tabela dos 11 eixos).
2. **Diagnóstico qualitativo por eixo** (postura + evidências).
3. **Resumo Escrito da Sessão** com `Sintese Executiva`, `Marcos e Entregas`
   (`[Git]` + `--marcos` `[Declarado]`), `Dificuldades e Atritos` (`[Medido]` +
   `--dificuldades` `[Declarado]`) e `Conclusoes e Proximos Passos`
   (`[Medido]` + `--conclusoes` `[Declarado]`).

**Zero alucinação na narrativa:** a prosa sintetiza só fatos medidos nos
artefatos locais (git, CWV, record_gate, ledger, saude_da_malha, SQLite, pools,
memória) combinados ao que o condutor/Tier 0 declarou. `[Declarado]` para campo
explícito; `[Medido]`/`[Git]` para evidência automática.

### 2.4 Opções CLI

```powershell
.venv/Scripts/python.exe scripts/ops/avaliar_impacto_sessao.py `
  --pendencias-inicio 1 --horas 12 `
  --marcos "..." --dificuldades "..." --conclusoes "..." `
  --markdown
```

- `--so-tabela`: só a tabela quantitativa no modo `--markdown`.
- `--json`: payload completo (`atividade_git`, `qualidade_cwv`, `saude_malha`,
  `qualitativo`, `narrativa`).
- `--forcar-benchmark`: capacidade pura do interceptor S1.
- `--devin-session <id>` / `--devin-insights <json>` / `--devin-generate`:
  integra métricas Devin sem bloquear o fluxo local se indisponível.

### 2.5 Camada avançada (`--avancado`, opt-in)

Quatro medições adicionais, todas locais:

1. `fidelidade_commit`: extrai `Assinatura:` do HEAD e confere `sha=` contra
   `git rev-parse HEAD^{tree}`; assinatura sem árvore conferida não é aceita.
2. `handoff`: verifica a seção canônica `Handoff:` do corpo do commit
   (`- Condutor:`, `- Verificado:`, `- Nao verificado:`, `- Proximo condutor:`
   antes de `Assinatura:`) e conta os itens declarados.
3. `amostragem_cwv`: lê o último `cwv_report_*.md` (porta CDP, navegações da
   mediana, se houve fallback).
4. `governanca_ancoras`: conta `revisoes_de_ancora` no último `AUDITORIA-*.md`.

Com `--avancado`, o diagnóstico ganha o eixo `fidelidade_handoff` e o Markdown,
três linhas extras; sem ele, só esse grupo fica ausente -- `impacto_roi`,
`recomendacoes` e `narrativa.conclusao_condensada` saem em todo fechamento.

### 2.6 Camada de fechamento enriquecida (sempre emitida)

1. **Impacto qualitativo antes/depois.** Baseline "antes" =
   `reports/impacto-sessao-*.json` mais recente por mtime, ou
   `--baseline <json>`. Sem baseline, dimensões vazias e ROI neutro -- nunca se
   inventa o "antes"; `baseline_artefato` nunca aponta para o próprio artefato
   gerado. Dimensões (peso): `pendencias_abertas` (3, menor melhor),
   `economia_tokens_pct` (2, maior), `latencia_s1_ms` (2, menor), `ttfb_ms` (2,
   menor), `revisoes_ancora` (1, maior), `taxa_resolucao_pct` (1, maior). Eixos
   qualitativos: `entrega`, `governanca`, `eficiencia`, `qualidade`, cada um com
   `nivel` (`ALTO`/`MEDIO`/`CRITICO`) e `evidencia`.
2. **ROI qualitativo:**
   `ROI = soma(pesos melhorados - piorados) / (1 + linhas/200 + arquivos/10)`,
   classificado `POSITIVO`/`NEGATIVO`/`NEUTRO`. Fórmula pública, não escore
   opaco.
3. **Conclusão condensada:** um parágrafo "Em síntese, ..." costurando branch,
   commits, arquivos, linhas, pendências, CWV, fidelidade de HEAD, âncoras, ROI
   e `--marcos`. Não introduz fato novo.
4. **Recomendações ranqueadas:** cada item com `status`, `escopo`, `acao`,
   `evidencia`, `beneficio`, `custo`, `complexidade`, `tempo`, `balance` e
   `roi_esperado = beneficio / (1 + custo + complexidade + tempo) x 10`. Filtro
   `balance > 0` (exceção: `CRITICO` nunca é filtrado); ordem `CRITICO` → maior
   ROI → hierarquia de status → maior balance. Hierarquia fechada: `CRITICO`,
   `Alta`, `Media` (ASCII de Média), `Aditiva`, `Baixa`, `Informacional`.
   Derivam de atritos medidos e das palavras-chave dos marcos/dificuldades
   declarados.

Markdown ganha `### Impacto Qualitativo e ROI (antes versus depois)`,
`#### Conclusao Condensada` e `### Recomendacoes Ranqueadas`.

## 3. Registros de fechamento distintos (não duplicar prosa)

Contrato de nome/frontmatter em `CLAUDE.md` §9 e `scripts/ops/record_index.py`.
Todo registro oficial novo passa por `scripts/ops/record_gate.py`, com paths de
evidência completos, configuração, claims verificados, não-verificações
explícitas e `revisoes_de_ancora` quando registros vigentes ancoram arquivos
alterados.

- **Handoff oficial (obrigatório no fechamento formal):**
  `reports/HANDOFF-YYYY-MM-DD-<scope>.md` -- estado inicial e propósito; o que
  foi inspecionado/alterado; dependências e consumidores; decisões, marcos e
  desafios; resultados de teste/gate; branch/commit/push; trabalho aberto e
  próximo passo útil. Incorpore a tabela quantitativa do §2 diretamente aqui.
  Ligue relatórios relacionados em vez de copiar o conteúdo deles.
- **Auditoria (quando houve auditoria ou achado sistêmico material):**
  `reports/AUDITORIA-YYYY-MM-DD-<topic>.md` -- separe observação, inferência,
  impacto, confiança e checagens não resolvidas; inspeção estática não é teste
  de runtime e achado só vira defeito com evidência.
- **Aprendizado/calibração (quando há feedback ou lição reutilizável):** use a
  taxonomia oficial e ligue do handoff. Preserve a fala do usuário exatamente
  entre aspas; diferencie sinal de uma sessão de padrão corroborado; sem lição
  apoiada, declare que não houve em vez de inventar.
- **Pools de chaves multi-tier:** inspecione e registre a integridade dos pools
  OpenRouter T1–T4 (`llm.key_pool.KeyPool.telemetry_overview()`) com paridade
  HKCU/HKLM e scores de saúde na tabela de impacto.
- **Percentual de impacto** sem baseline do ecossistema é estimativa/proxy:
  declare critérios e pesos (soma 100%) e nunca o chame de melhoria causal ou
  conclusão do ecossistema.

## 4. Memória e identidade sem fabricar proveniência

- Atualize memória cross-session só quando o usuário pedir ou o workflow mandar;
  um único append/update pequeno, sem editar índice/ledger à mão; inclua
  aprendizado, contexto e correção de notas superadas.
- Resolva autor/condutor em `data/agent_identities.json`: nome, email, modelo,
  veículo e tier exatos. Não se passe pelo usuário Git configurado nem alegue
  modelo que não conduziu o trabalho. Identidade ausente/ambígua → pare antes de
  assinar/publicar e peça a confirmação mínima.
- Feedback de calibração SÓ por
  `scripts/ops/Register-AgentCalibrationFeedback.ps1`: nota decimal `0`–`10`,
  literal, sem arredondar; comentário opcional (omita `-Feedback` se não houve);
  nunca inferir nota de elogio/conclusão/tom; sem resposta do usuário → sem
  evento (marque ausente/pendente, nunca zero). Verifique a cadeia SHA-256 com
  `scripts/ops/Test-AgentCalibrationLedger.ps1` depois de escrever. Nunca
  edite/reordene/sobrescreva o ledger; nota e comentário presos ao mesmo session
  ID (a sessão atravessa compactação e meia-noite).

```powershell
pwsh -NoProfile -NonInteractive -File scripts/ops/Register-AgentCalibrationFeedback.ps1 `
  -Score 8.5 -SessionId '<session-id>' -SessionStartedAt '<ISO-8601-start>' `
  -ConductorModel '<canonical-model>' -ConductorVehicle '<canonical-vehicle>' `
  -SupervisionMode assistida
```

- Três coisas distintas, nunca confundidas: **coleta de feedback**
  (`Register-AgentCalibrationFeedback.ps1`), **auto-calibração mínima** após ≥ 3
  sessões elegíveis (`Record-AgentCalibration.ps1 -AutoMinima`, grava
  `auto_calibration`, não reseta o ciclo) e **calibração presencial do Tier 0**
  (`Record-AgentCalibration.ps1 -Tier0Present`, grava `calibration`, reseta o
  portão). Calibração formal sem presença explícita do Tier 0 é proibida e falha
  fechada; fechamento errado se retrata append-only
  (`-RetractCalibrationId ... -Tier0Present`).

## 5. Portões de publicação e condições de parada

Commit e push são ações externas separadas: autorização anterior para outro
trabalho/sessão não autoriza a publicação deste fechamento. Prossiga só com a
autorização do usuário e o escopo staged claro.

1. Stageie paths explícitos; **nunca** `git add -A` numa árvore suja. Revise
   `git diff --cached --name-status`, `git diff --cached --check` e confirme que
   nada alheio entrou.
2. Antes do commit, rode a suíte canônica (`scripts/ops/suite_verde.py`),
   inspecione skips/falhas e rode `scripts/ops/cwv_gate.ps1`,
   `scripts/ops/record_anchor_gate.ps1` e `scripts/ops/record_gate.py`. O
   `.husky/pre-commit` real é a autoridade e tem de rodar. Reconcile todo achado
   de âncora com evidência, sem suprimi-lo.
3. Nunca contorne hooks (`--no-verify`, `SKIP_CWV_GATE`...). Check falho,
   pulado, indisponível, velho ou cacheado não é medição recém-aprovada. Corrija
   só a causa em escopo e re-rode contra a árvore final staged.
4. Commit com o autor canônico e o corpo com `Assinatura:`. Pré-push é portão
   próprio e roda a suíte contra o conteúdo exato. Push só ao remoto/branch
   pretendido após autorização, e confira HEAD local == branch remoto depois.
   Reporte o CI remoto separadamente: portão local não é CI.
5. Se o escopo é ambíguo, a identidade não se verifica, um gate crítico segue
   vermelho ou falta autorização: deixe sem commit/push, preserve a árvore e
   diga o bloqueio e a próxima ação exata.

## 6. Contrato de handoff tipado claimed-once & deliverables

Para coordenação multi-agente sem perda/sobrescrita silenciosa entre condutores:

1. **Transição não destrutiva:** workstream em `handoff` segue estritamente
   `ready -> claimed -> superseded`, sem sobrescrever decisão ou evidência
   histórica de sessões paralelas.
2. **Bloco estruturado (`deliverables` + standup em 4 baldes):** `Completed`
   (artefatos, hashes, paths), `In Progress` (subtarefas e `next_steps`),
   `Blocked / Failed` (falhas reais medidas, nunca mascaradas), `Key Decisions`
   (decisões ratificadas e `persistence-type-changes`: schemas
   SQLite/DuckDB/Chroma/LanceDB, flags de config, variáveis de ambiente).
3. **Evidência literal (`evidence_CommandOutput`):** toda alegação de sucesso
   carrega o comando executado e seu exit/contagem após a última edição.
4. **Trilogia obrigatória Tier 1** (`Prelúdio → Interlúdio → Handoff`,
   `33/33/33%` + `/compact`; só Tier 1 denso/fronteira + `Hydrogen` em duo --
   exclui Tier 1b Devin/OpenCode/WorkBuddy, Fast Ops `Luna 6`/`3.8 Flash`/
   `3.5 Flash-Lite`/`Haiku 5.5`, `Hydrogen` solo e Tier 1.5/2/3): execute a
   **Análise Recursiva Completa** antes do relatório (pattern recognition
   semântico e por token bruto → reencontro com Checkpoint em disco → retorno
   aos nós iniciais, 1º output e 1º input). Reativa após `/compact`
   (PostCompact) e sob palavras-chave; ver
   `../nucleo/rules_ssot/modules/session-trilogy-protocol.md`.

## 7. Resposta final

Comece pelo status de conclusão. Ligue o handoff oficial e qualquer registro
distinto de auditoria/aprendizado. Resuma só testes, skips, medições e estado de
commit/push que interessam à decisão. Declare exatamente o que ficou não
verificado. Não diga "totalmente verde" com skips ou superfícies não medidas.

## Referências canônicas

- Governança e feedback: `CLAUDE.md` §§1, 8.3, 9, 9.3.
- Identidade: `data/agent_identities.json`.
- Escritor/verificador do feedback:
  `scripts/ops/Register-AgentCalibrationFeedback.ps1`,
  `scripts/ops/Test-AgentCalibrationLedger.ps1`.
- Impacto: `scripts/ops/avaliar_impacto_sessao.py`.
- Pools e roteamento: `CLAUDE.md` §§3, 3.1, 7; `llm/key_pool.py`,
  `scripts/ops/Set-OpenRouterKeyPools.ps1`, prioridade Pro (`Faixa.FLAT_FEE`) no
  Tier 1 e mitigação por Ollama local (modelos `:cloud` descontinuados em
  2026-11-10), llama.cpp (tier natural + sufixo `b`) e Hermes Agent.
- Gates: `scripts/ops/suite_verde.py`, `cwv_gate.ps1`, `record_anchor_gate.ps1`,
  `record_gate.py`, `.husky/pre-commit`, `.husky/pre-push`.
