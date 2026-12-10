# Sprint 5 F5 — Pacote de formalização (Virtus consolida; Ars gateia o texto)

Pedido ao gate: veredito por item sobre **escrever ou não** em charter
(`fractal-delegation` §12 + T20 regra 7 do rascunho v2) o papel do Aeris
estimador-consultor e a vice-liderança do Ars (§2.1 do design v1.4). Escrita
somente com veredito favorável + ordem expressa do Tier 0 (condições dos
critérios F0 da Sentinela). Este pacote é a proposta; nenhum arquivo de
skill/substrato foi editado.

## 1. Evidência viva (F4, pilotos prospectivos F1–F3)

- Tabela vivo: F1 parede 185s com fila 21s/execução 164s via `brief_fetched_at`
  (único hop com fonte de início não-null); F2 parede 98s, F3 parede 1846s,
  ambos fila/exec null declarados `sem-started_at`.
- Métricas da régua viva sobre 3 hops (denominadores explícitos): cobertura
  prevista-antes 3/3, fallback 0/3; viés mediano previsto/real 0,449 (FAIL vs
  [0,80–1,25]); erro absoluto mediano 0,551 (FAIL >0,50); dentro-da-faixa 1/3;
  anomalia 2/3 na base previsto+2σ (F1 e F3), 1/3 na base compromisso+2σ. Por
  célula n≥5: não avaliável (1 hop/célula).
- Leitura honesta: com n=3, as taxas globais reprovam os limiares como
  _estimador calibrado_; o que está provado é o _circuito_ (previsão registrada
  antes → compromisso com motivo → desvio publicado → anomalia nomeada), não a
  precisão pontual.

## 2. Retroativo (Sprint 4) — reprovado por observabilidade, não pelo estimador

Veredito F5-S4 do Ars: dataset aprovado como inventário honesto (86 linhas,
zero-invenção, validador exit0, re-derivação CONFERE), reprovado para sustentar
tabela v0 (recuperabilidade 12,8% parede / 0% três carimbos <70%; células todas
OOD; viés/erro NÃO AVALIÁVEL com literal n=8 e pareamento zero). Errata textual
do v2 executada pelo Tier 1 (direção dispatch/reply em `unknown_motivos.parede`,
75/75 linhas null, sem efeito numérico).

## 3. Destino das lições da Sprint 4 (itemizado)

1. **Divergir só com fator distinto do qualificador embutido** (F2/F5 pioraram
   ao contar o qualificador duas vezes; F3 mediu certo com fator novo) → linha
   proposta na regra do estimador (abaixo).
2. **Estimador nasce global/OOD com faixa larga e popula células ao vivo** —
   retroativo não sustenta mediana inicial por célula → a tabela de abertura é
   insumo, não pré-requisito de estreia.
3. **Recuperabilidade só sobe com pareamento prospectivo** (template R2 ativo;
   `started_at` do runtime é a dependência) → fila de observabilidade (§5).
4. **Failover mecânico provado em drill** (gen1→2→3, marcador, notificações) com
   fricções FR1–FR7 (recibos concisos sem generation/requestId; binding por
   sessão; `coordinator_handle` null; gen4 final não explicado) → regra §2.1 com
   gatilhos/devolução objetivos.
5. **Checkpoints silenciosos funcionam** (0 wakes por checkpoint no piloto S2 e
   nas janelas S3; baseline mailbox 21) → regra de wake (só conclusão/gate/ask).
6. **Dry-run delta-zero antes do primeiro dispatch real de cada cadeia** (4/4
   cadeias sem mutação acidental; única falha foi fence de consumer, recuperada
   por rebind nomeado).
7. **Gate com timeline create→veredito→resolve** (2 gates exercitados, zero
   resolve antecipado; task bloqueada pelo gate no registro).

## 4. Proposta de escrita (texto candidato, não aplicado)

**§12 (acréscimo) — Aeris estimador-consultor:** transversal fora do ciclo
decisório; prevê por classe×executor (mediana/faixa/método/n/OOD declarados)
_antes_ do dispatch, append-only; o compromisso é do coordinator (divergência só
com fator medido distinto do qualificador embutido na previsão, registrada como
`motivo_divergencia`); sem previsão no timer, vale o fallback caseiro registrado
— consultar nunca bloqueia; publica a janela de status
(quem/arquivos/dependências/até quando, TTL = teto da faixa; expirada =
desconhecido); backtest periódico com denominadores explícitos e spot-check do
Ars; retroativo nunca é preenchido por inferência (`started_at` ausente ⇒
fila/execução null declarados). precisao pontual nao e garantida: estreia viva
reprovou vies/erro nos limiares da regua do Ars (n=3 declarado); limiares seguem
como criterio de calibracao continuada no backtest **T20 regra 7 (acréscimo) —
Vice-liderança do Ars:** canal direto líder↔líder para consulta decisória
(registrada como CONSULTA com ids; declarada no gate se o tema voltar, com
re-medição independente) e failover temporário de coordenação sob gatilho medido
(stall além de ETA+2σ com evidência registrada antes da transferência), um
coordenador por vez via vínculo de run, `acting-coordinator: Ars` nas decisões
do período, notificação ao Tier 1 no ato e devolução automática ao recuperar
(reply na thread do run ou `run-use` aceito). Em operação normal, membros
retornam à Virtus. gate sobre decisoes tomadas sob acting-coordinator exige
validacao independente previa + declaracao no cabecalho do veredito listando as
decisoes sob revisao

## 5. Fila de observabilidade do runtime (insumo, não implementado aqui)

Conforme `observability-runtime-asks-2026-12-10.md`: exposição de `started_at`
por hop; `coordinator_handle` preenchido (hoje null — atribuição corre por
geração+sessão); status de run exposto em `run-show`; generator de `answered_at`
de ask consultável por registro. Nenhum item implementado por esta missão.

## 6. Condições e residuais

- Escrita em charter somente com: (a) veredito favorável do Ars por item sobre
  este pacote, (b) ordem expressa do Tier 0. Antes disso, porcelain deve provar
  zero edição em skill/substrato/T20 por esta missão.
- Residuais que ficam para o veredito considerar: precisão pontual não provada
  em n=3 (viés/erro globais FAIL); `started_at` dependente do runtime; gen4 do
  drill sem causa verificada nos records (impacto nulo); consumidores/runtime
  fora do escopo dos hops medidos.
- Sem commit/push nesta missão; diffs seguem o trâmite da ordem do Tier 0 já
  executada em 2026-12-09 (HEAD 558a1829 ao tempo da medição do design) e dos
  artefatos desta sprint conforme ordem vigente.
