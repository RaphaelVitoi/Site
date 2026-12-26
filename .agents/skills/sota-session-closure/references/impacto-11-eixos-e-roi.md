> Referência sob demanda de `sota-session-closure` — seções 2.1–2.6 integrais.

# Avaliação de Impacto: 11 Eixos, Camada Avançada & ROI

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
