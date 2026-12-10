# Sprint 6 F5 — Pacote de calibração do ecossistema (Virtus consolida; Ars gateia)

Pedido ao gate: veredito por item sobre (a) a síntese de calibração abaixo e (b)
qualquer escrita adicional em charter além do já formalizado na Sprint 5 (texto
§12 + regra 7 aprovados COM condições no F5-S5). Escrita nova somente com
veredito favorável + ordem expressa do Tier 0. Nenhum arquivo de
skill/substrato/T20 editado por esta missão.

## 1. O que está provado (circuito, não precisão)

- **Circuito completo exercido** em 9 hops vivos concluídos (S5: F1-F5; S6:
  F1-F4) + este F5 em gate: previsão do Aeris registrada antes de cada dispatch,
  compromisso da Virtus (com divergência motivada em 3/9), desvio publicado por
  hop, anomalias nomeadas no cruzamento (S5-F1/F3, S6-F1 prev+2σ).
- **Gate com timeline íntegra** em 3 gates (T11 S2, escopo S3.1, formalização
  S5): create→veredito por mail→resolve espelhando escopo, tasks bloqueadas no
  registro enquanto pendentes.
- **Dry-run delta-zero** antes de todo primeiro dispatch de cadeia (6/6 cadeias;
  única falha foi fence de consumer recuperado por rebind nomeado).
- **Checkpoints silenciosos**: 0 wakes por checkpoint nas janelas medidas
  (S2/S3/S5/S6) vs baseline mailbox de 21 na Biblioteca; notas passivas
  registradas sem acordar.
- **Worker supervisionado**: new-child + setup do orca.yaml aplicados em runtime
  (hookFound/wait-for-setup), retorno `worker_done` estruturado liquidando tasks
  em todos os nós despachados dos pilotos.

## 2. O que segue NÃO provado (precisão)

- **Estimador pontual não calibrado:** backtest vivo S6 sobre 3 hops — viés
  mediano prev/real 0,503 FAIL [0,80–1,25], erro absoluto mediano 0,497 PASS
  (≤0,50, com errata aplicada), dentro-da-faixa 1/3 FAIL, anomalia 1/3 (base
  previsto+2σ e compromisso+2σ) FAIL >15%. Denominadores mínimos declarados; por
  célula n≥5: não avaliável (1 hop/célula). A Sprint 5 já reprovou a precisão
  nos mesmos limiares (viés 0,449 / erro 0,551 pré-errata de escopo).
- **Fila×execução prospectiva:** só 1/5 hops S5 com fonte de início; na S6,
  fonte não-null (`brief_fetched_at`) em 3/4 hops despachados até o F4
  (F1/F2/F4; F3 null) — `started_at` segue ausente do runtime.
- **Atribuição de ask:** `answered_at` não recuperável por registro (drill S3.2
  dropped); `coordinator_handle` null (atribuição por geração+sessão).

## 3. Destino das lições S4+S5 (itemizado)

1. Divergência só com fator distinto do qualificador embutido → **regra
   aplicada** nas S5/S6 (F3-S5 modelo; F2/F5-S4 contraexemplos registrados; S6:
   divergi 1× para cima com fator dual-executor medido (F1) e aceitei nos demais
   — circuito julgável em todos).
2. Estimador nasce global/OOD e popula células ao vivo → **confirmado nos dois
   pilotos** (S6: F3/F4 OOD→células gate/consolidação n≥5 formadas ao vivo).
3. Recuperabilidade retrospectiva não sobe por inferência → **errata S4
   executada** (direção unknown_motivos corrigida 75/75 pelo Tier 1) e
   pareamento futuro = coletor prospectivo S6-F2 (executado; cobertura viva 2/3
   hops com fila/exec no F4-S6).
4. Failover mecânico provado em drill (S4-F6) → **condições de texto da S5
   incorporadas** (validação independente prévia + declaração no cabeçalho do
   veredito sob acting-coordinator).
5. Checkpoints silenciosos → **mantidos** (0 wakes medidos S5/S6).
6. Dry-run delta-zero → **mantido** (6/6 cadeias).
7. Timeline de gate → **mantida** (3/3 gates sem resolve antecipado).

## 4. Fila R-OBS repriorizada pelo censo F1-S6

1. **`started_at` por hop** (impacto maior: destrava fila/execução em 100% dos
   hops em vez de 1/5–2/6; hoje a fonte-2 `brief_fetched_at` cobre subconjunto
   não determinístico).
2. **`answered_at` consultável do ask** (fecha a atribuição T12/S3.2 sem
   workaround por janela de carimbos).
3. **`coordinator_handle` preenchido** (auditoria de transferência por campo,
   não só geração+notificações).
4. **Status de run exposto** em `run-show` (estado terminal legível para o
   critério T5 de RUN). Nenhum item implementado por esta missão — insumo para o
   backlog do runtime.

## 5. Recomendação sobre revisitar a alegação de precisão

**Não revisitar ainda.** O circuito está provado; a precisão pontual segue
reprovada nos limiares com denominadores que sustentem (S5: n=3 FAIL; S6: n=3
FAIL viés/anomalia, PASS erro corrigido). A alegação revisável reabre quando o
backtest vivo acumular denominadores que sustentem julgamento por célula (regua:
célula n≥5; total prospectivo ≥10 hops com previsão prévia) — até lá, toda
publicação do estimador carrega a frase-condição aprovada na S5 ("precisao
pontual nao e garantida…") e o papel formalizado permanece **processo/papéis**,
não garantia de acurácia. Qualquer escrita adicional em charter além do já
aprovado na S5 fica condicionada a esse limiar de evidência + ordem expressa do
Tier 0.

## 6. Residuais

- Setup: elapsed só-setup não exposto além da janela do comando (~92s na S3.3;
  install frio não medido no clone limpo da S6-F3).
- Divergência registro-importado (scripts vazios/start-immediately) vs runtime
  (hooks do orca.yaml aplicados) — vai para a fila R-OBS/T19, não bloqueia o
  provado.
- Commit/integração: artefatos desta sprint aguardam ordem; escrita em charter
  não executada por esta missão.

## Errata pós-veredito F5 (append-only, 2026-12-10)

§1 supraconta gates: os decision_gates com timeline create→veredito→resolve
medidos são **2** (gate_f92 run_36f6d6ef80dd e gate_e10 run_a1d74d387766); a
formalização da Sprint 5 foi veredito por mail sobre pacote (gate-list do
run_0807ed12c04b = 0 gates, medido pelo Ars no veredito F5-S6). A frase §1 fica
como histórico; vale esta contagem corrigida. Demais aprovações por item do
veredito F5-S6: §2 precisao nao provada aprovado (leitura honesta confirmada,
fila/exec 3/4 com fonte), §3 licoes 7/7 aprovado, §5 (numeracao do veredito)
recomendacao nao-revisitar aprovado e e o veredito dele — escrita adicional alem
do ja formalizado na S5 (commit ef51d80b, frases-condicao conferidas presentes)
REPROVADA por ora, reabrindo so com backtest vivo n>=5/celula alegada + total
prospectivo >=10 dentro dos limiares da regua msg_409e26f8a587 + ordem expressa
do Tier 0.
