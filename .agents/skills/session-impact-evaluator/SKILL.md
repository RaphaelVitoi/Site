---
name: session-impact-evaluator
description:
  "Avaliacao objetiva (quantitativa, qualitativa e narrativa) de impacto de
  sessao (Tiers 1-3). Usar SOMENTE no fechamento formal de sessao nao-trivial
  (commits, mudancas estruturais ou pedido explicito do Tier 0). NAO carregar em
  perguntas curtas, auditorias read-only pontuais ou edicoes triviais de 1
  arquivo."
metadata:
  hermes:
    tags: ["session", "impact", "evaluator", "analysis", "handoff"]
    category: devops
    related_skills: ["site-session-handoff"]
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

# SOTA Session Impact Evaluator (Agnóstico Tiers 1-2-3)

Esta skill define o protocolo padrão-ouro para **avaliação factual,
quantitativa, qualitativa e narrativa do impacto produzido ao longo de uma
sessão de trabalho**, aplicável uniformemente a qualquer condutor agêntico dos
**Tiers 1, 2 e 3** (Claude, Gemini, ChatGPT/Codex, Devin, Laya, Gemma/Ollama),
sob a égide do coletivo **CHICO** e a ausência estrita de feudos funcionais (§0
e §7 do `Site/CLAUDE.md`).

> [!IMPORTANT] **Zero alucinação na narrativa:** toda prosa gerada sintetiza
> exclusivamente fatos medidos nos artefatos locais (`git`, CWV, `record_gate`,
> ledger, `saude_da_malha`, SQLite, pools e memória) combinados a observações
> explicitamente declaradas pelo condutor/Tier 0 via `--marcos`,
> `--dificuldades` e `--conclusoes`. Campos explícitos recebem o rótulo
> `[Declarado]`; evidências automáticas recebem `[Medido]` ou `[Git]`.

> [!WARNING] **Nota de estado (2026-12-17):** `scripts/ops/avaliar_impacto_sessao.py`
> foi arquivado em `archive/nexus_v8/scripts/ops/avaliar_impacto_sessao.py` com o
> legado Nexus v8. Os blocos de comando abaixo documentam a interface histórica da
> ferramenta; enquanto o caminho ativo não for reposto, **não execute o arquivado
> para gerar tabela** — medido em 2026-12-17, ele roda com `PYTHONPATH=.` mas
> emite ledger, identidades e memória zerados (dados fabricados). Declare a
> indisponibilidade no `reports/HANDOFF-*.md` em vez de incorporar essa saída.
> Espelha `Site/CLAUDE.md` §9.3; os flags e eixos abaixo permanecem como
> especificação do protocolo para quando o caminho ativo for reposto.

## 1. Princípio Democrático e Universalidade

Nenhum modelo ou fornecedor possui monopólio ou feudo funcional sobre a medição
de integridade do ecossistema. A fonte única da identidade dos condutores ativos
mora em `data/agent_identities.json` (com os Tiers 1, 2 e modelos locais Tier
3).

Todos os condutores executam a mesma ferramenta CLI determinística em Python
3.12+ isolada no `.venv`:

```powershell
.venv/Scripts/python.exe scripts/ops/avaliar_impacto_sessao.py --pendencias-inicio <N> --horas 12 --markdown
```

## 2. Momento de Execução: O Final Anunciado da Sessão (Throttle Guard)

Esta skill deve ser disparada **SOMENTE no encerramento formal anunciado de uma
sessão não-trivial** (commits, mudanças estruturais ou solicitação explícita do
Tier 0). **NÃO carregar** em perguntas curtas, auditorias read-only pontuais ou
edições triviais de 1 arquivo.

- Ela **fornece o lastro quantitativo, o diagnóstico qualitativo e o resumo
  escrito** incorporáveis na Seção de Resultados do `reports/HANDOFF-*.md` ou em
  relatórios diretos ao Tier 0.

## 3. Os 11 Eixos Quantitativos Medidos

A ferramenta afere concretamente, a partir de fontes locais e determinísticas:

1. **Entregas Git na Janela (`--horas`, padrão `12.0h`):** commits consolidados,
   autores/condutores distintos, arquivos únicos tocados, inserções/deleções,
   áreas impactadas (`--numstat`), branch atual e itens `dirty` no working tree.
2. **Qualidade Frontend CWV, A11y, CVE & Suite Verde
   (`reports/cwv/cwv_report_*.md` + `.git/sota-suite-verde`):** `LCP_MS`, `CLS`,
   `TBT_MS`, `TTFB_MS`, `MAX_HEAP_MB`, `AXE_VIOLATIONS`, `AXE_INCOMPLETE`, CVEs
   críticas/altas/Python e validade do marcador verde no `HEAD` atual.
3. **Economia de Contexto & Tool Calling S1 (`llm/mcp_tool_interceptor.py`):**
   telemetria viva da sessão (`data/mcp_tool_telemetry.jsonl`) ou benchmark de
   regime (`--forcar-benchmark`) com warmup descartável (<500 $\mu\text{s}$).
4. **Latência de Decisão & Ingress Fast-Path S1 (`core/arbitrator.py`):**
   latência de triagem $\mathcal{O}(1)$ em ms e $\mu\text{s}$.
5. **Passivo de Governança & Pendências (`scripts/ops/record_gate.py`):**
   pendências abertas/vencidas no corpus, variação percentual relativa a
   `--pendencias-inicio`, e identificação explícita dos IDs e donos abertos.
6. **Ledger de Calibração, Suficiência (§8.3) & TimesFM
   (`reports/agent-calibration/`):** integridade SHA-256 do ledger append-only e
   leitura do snapshot `daily/YYYY-MM-DD.json` de hoje com fallback automático
   ao último snapshot diário disponível (`data_referencia`), evitando falsos
   zeros antes da execução diária das 23:59 e reportando `sessoes_faltantes`,
   `eligible_feedback_count` e status do `timesfm_forecast`.
7. **Fila de Tarefas Assíncronas SQLite (`database/queue_manager.py` /
   `data/task_queue.db`):** contagem de `completed`, `pending`, `running`,
   `failed` e taxa de resolução.
8. **Saúde da Malha (`scripts/ops/saude_da_malha.py`):** coleta todos os sinais
   de observabilidade (alertas graves e notas informativas de instrumentos
   parados ou portão aberto).
9. **Integridade dos Pools OpenRouter (`llm/openrouter_pool.py`):** contagem
   dinâmica de chaves totais/ativas, distribuição T1..T4, bloqueios (429),
   revogações (401/403) e score médio.
10. **Eficiência Econômica, Cotas Pro & Identidades (`data/ollama_models.json` +
    `data/agent_identities.json`):** primazia das assinaturas Pro Tier 1
    (`Faixa.FLAT_FEE`), frota Ollama local quantizada (modelos `:cloud`
    descontinuados em 2026-11-10), llama.cpp/Hermes Agent e contagem real de
    identidades canônicas Tier 1 / Tier 2.
11. **Memória Agêntica Local & Devin Session Insights (`memory/`,
    `~/.gemini/memoria`, API v3):** volume de notas Markdown, estado git e
    cadência de dreaming do repo `~/.gemini/memoria`, além de ingestão opcional
    de Devin Insights (`--devin-session`, `--devin-insights <json>`,
    `--devin-generate`).

## 4. Diagnóstico Qualitativo por Eixo

Com base estrita nos dados medidos acima, `analisar_sinais_qualitativos`
classifica a postura geral (`OTIMO`, `ESTAVEL`, `ATENCAO`, `CRITICO`) e seis
eixos qualitativos (`entrega_git`, `qualidade_cwv`, `governanca_malha`,
`calibracao_timesfm`, `infra_mcp_pools`, `memoria_dreaming`), separando:

- **Fortalezas observadas** (gates verdes, entrega limpa, S1/memória nominais);
- **Dificuldades e atritos detectados** (working tree sujo, pendências com IDs
  abertos, alertas graves na malha, TimesFM `INSUFFICIENT_HISTORY`, falhas na
  fila/pools, repo de memória dirty ou issues altas Devin);
- **Próximos passos factuais** implicados diretamente pelos atritos medidos.

## 5. Resumo Escrito da Sessão (Prosa Estruturada)

Por padrão, `--markdown` (e o painel de console) entrega:

1. **Painel Quantitativo** (tabela com os 11 eixos);
2. **Diagnostico Qualitativo por Eixo** (postura geral + evidências);
3. **Resumo Escrito da Sessao**, contendo quatro subseções prontas para leitura
   ou colagem em Handoff:
   - `Sintese Executiva` (texto corrido unindo entregas git, performance S1/CWV,
     governança, ledger e postura qualitativa);
   - `Marcos e Entregas` (commits da janela `[Git]` + `--marcos` `[Declarado]`);
   - `Dificuldades e Atritos` (atritos automáticos `[Medido]` + `--dificuldades`
     `[Declarado]`);
   - `Conclusoes e Proximos Passos` (ações derivadas `[Medido]` + `--conclusoes`
     `[Declarado]`).

## 6. Como Executar e Opções CLI

```powershell
# Avaliacao completa (quantitativa + qualitativa + narrativa) em Markdown:
.venv/Scripts/python.exe scripts/ops/avaliar_impacto_sessao.py `
  --pendencias-inicio 1 `
  --horas 12 `
  --marcos "Evolucao da skill de impacto de sessao com prosa e matriz qualitativa" `
  --dificuldades "Lastro diario ancora em D-1 antes das 23:59 e TimesFM aguarda 4 pontos" `
  --conclusoes "Validacao verde; pronto para commit e push no master" `
  --markdown
```

Outras flags úteis:

- `--so-tabela`: emite apenas a tabela quantitativa no modo `--markdown`.
- `--json`: imprime o payload estruturado completo (incluindo `atividade_git`,
  `qualidade_cwv`, `saude_malha`, `qualitativo` e `narrativa`).
- `--forcar-benchmark`: mede capacidade pura do interceptor S1 descartando
  telemetria viva.
- `--devin-session <id>` / `--devin-insights <caminho.json>` /
  `--devin-generate`: integra métricas de sessão Devin Cloud sem bloquear o
  fluxo local caso indisponível.

## 7. Upgrade Avancado (modo opt-in)

O flag `--avancado` acrescenta uma camada de fidelidade de fechamento ao payload
padrao. Sao quatro medicoes adicionais, todas derivadas de artefatos locais e do
proprio HEAD:

1. `fidelidade_commit` -- extrai `Assinatura:` do corpo do HEAD e confere o
   campo `sha=` contra `git rev-parse HEAD^{tree}`. Nao aceita assinatura sem
   arvore conferida.
2. `handoff` -- verifica a secao canonica `Handoff:` do corpo do commit (bullets
   `- Condutor:`, `- Verificado:`, `- Nao verificado:` e `- Proximo condutor:`
   antes de `Assinatura:`), contando os itens declarados. Campos soltos sem o
   cabecalho `Handoff:` nao contam -- formato medido em `b77219d4` e no teste
   `test_camada_avancada_conferes_sha_handoff_e_amostragem`.
3. `amostragem_cwv` -- le o ultimo `reports/cwv/cwv_report_*.md`, extrai a porta
   CDP, o numero de navegacoes declaradas na mediana e se houve fallback.
4. `governanca_ancoras` -- conta as entradas de `revisoes_de_ancora` no ultimo
   `reports/AUDITORIA-*.md`.

Quando ativado, o diagnostico qualitativo ganha o eixo `fidelidade_handoff` e o
Markdown ganha tres linhas explicitas na tabela. Sem `--avancado`, apenas esse
grupo `avancado`, o eixo `fidelidade_handoff` e as tres linhas avancadas ficam
ausentes -- `impacto_roi`, `recomendacoes` e `narrativa.conclusao_condensada`
sao emitidos em todo fechamento (Seção 8).

```powershell
.venv/Scripts/python.exe scripts/ops/avaliar_impacto_sessao.py `
  --avancado --json --markdown `
  --pendencias-inicio 1 --horas 12 `
  --marcos "Upgrade avancado da skill com camada de fidelidade de HEAD" `
  --dificuldades "amostragem CDP nao corre sob xdist" `
  --conclusoes "Camada avancada validada; modo padrao preservado"
```

### Fechamento no Git

Após revisar ou incorporar a saída ao `reports/HANDOFF-*.md`, rode o pre-flight
`scripts/ops/record_gate.py` e finalize o commit com a assinatura canônica do
modelo condutor.

## 8. Camada de Fechamento Enriquecida (impacto, ROI, conclusão e recomendações)

Além da camada avançada **opt-in** da Seção 7, todo fechamento passa a emitir
quatro artefatos de síntese, derivados **somente** de medições locais e dos
campos declarados na invocação:

1. **Impacto qualitativo antes/depois.** O baseline "antes" é, por padrão, o
   `reports/impacto-sessao-*.json` mais recente por `mtime`; `--baseline <json>`
   força um artefato específico. Se não houver baseline, as dimensões ficam
   vazias e o ROI é neutro — nunca se inventa o "antes". Preserve o snapshot
   anterior em artefato de nome distinto antes de regenerar sobre o mesmo
   arquivo; `baseline_artefato` nunca deve apontar para o próprio artefato
   gerado.
   - Dimensões comparadas: `pendencias_abertas` (peso 3, menor é melhor),
     `economia_tokens_pct` (2, maior é melhor), `latencia_s1_ms` (2, menor é
     melhor), `ttfb_ms` (2, menor é melhor), `revisoes_ancora` (1, maior é
     melhor) e `taxa_resolucao_pct` (1, maior é melhor).
   - Eixos qualitativos: `entrega`, `governanca`, `eficiencia` e `qualidade`,
     cada um com `nivel` (`ALTO`, `MEDIO` ou `CRITICO`) e `evidencia` explícita.
2. **ROI qualitativo.** Fórmula declarada no próprio payload:
   `ROI = soma(pesos das dimensoes melhoradas - pioradas) / (1 + linhas/200 + arquivos/10)`.
   O denominador é o custo normalizado; a classificação é `POSITIVO`, `NEGATIVO`
   ou `NEUTRO`. A fórmula é pública e auditável — não é um escore opaco.
3. **Conclusão condensada.** Um único parágrafo em registro de conclusão ("Em
   síntese, ...") que costura branch, commits, arquivos, linhas, pendências,
   CWV, fidelidade de HEAD, âncoras, ROI e os marcos declarados via `--marcos`.
   Não introduz fato novo: tudo vem de `[Medido]`, `[Git]` ou `[Declarado]`.
4. **Recomendações ranqueadas.** Cada item traz `status`, `escopo`, `acao`,
   `evidencia`, `beneficio`, `custo`, `complexidade`, `tempo`, `balance` e
   `roi_esperado = beneficio / (1 + custo + complexidade + tempo) x 10`.
   - **Filtro:** `balance > 0`; única exceção é `CRITICO`, que nunca é filtrado.
   - **Ordem rigorosa:** `CRITICO` primeiro, depois maior ROI esperado, depois
     hierarquia de status e, por fim, maior balance.
   - **Hierarquia de importância (fechada):** `CRITICO`, `Alta`, `Media`,
     `Aditiva`, `Baixa`, `Informacional`. `Media` é a grafia ASCII de **Média**,
     exigida pelo padrão "Pure ASCII" do script.
   - **Rastreabilidade:** as recomendações derivam de atritos medidos e das
     palavras-chave dos marcos/dificuldades declarados (por exemplo `wal`,
     `sonar`, `ttfb`, `ancora`, `skill`), de modo que cada linha aponta para o
     escopo realmente tratado na sessão.

A saída Markdown correspondente acrescenta as seções
`### Impacto Qualitativo e ROI (antes versus depois)`,
`#### Conclusao Condensada` e `### Recomendacoes Ranqueadas`. O payload JSON
expõe `impacto_roi`, `recomendacoes` e `narrativa.conclusao_condensada`.

```powershell
.venv/Scripts/python.exe scripts/ops/avaliar_impacto_sessao.py `
  --avancado --baseline reports/impacto-sessao-2026-12-07-avancado.json `
  --pendencias-inicio 1 --horas 12 `
  --marcos "Correcao WAL; estabilizacao TTFB; skill de impacto" `
  --dificuldades "SonarLint e CDP sob xdist" `
  --conclusoes "Validado; pronto para handoff" `
  --markdown --json
```

> [!NOTE] **Contrato preservado:** `--avancado` continua opt-in e não altera o
> payload padrão. Impacto/ROI, conclusão condensada e recomendações são emitidos
> em todo fechamento, inclusive sem `--avancado`; nesse caso os eixos de
> fidelidade de handoff simplesmente não aparecem.
