> Referência sob demanda de `sota-session-closure` — seções 3–7 e Referências canônicas integrais.

# Registros, Calibração, Portões e Contrato Tipado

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
