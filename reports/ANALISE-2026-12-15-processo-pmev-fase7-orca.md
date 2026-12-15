---
id: analise-2026-12-15-processo-pmev-fase7-orca
tipo: registro
escopo:
  "Site -- analise completa do processo da cadeia L3 Orca PMev Fase 7
  (req_0ca3a3b552f6) e propagacao dos devolutorios/reforcos"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-15T05:22:36-03:00"
atualizado_em: "2026-12-15T05:22:36-03:00"
classes:
  - interno
  - medido
  - orca
  - pmev
caminhos:
  - api/v1/handlers_pmev_frontier.py
  - core/game_theory_schemas.py
  - engine/pmev_mfg_1d.py
  - tests/test_pmev_regime_prior_injection.py
  - tests/test_pmev_regime_prior_e2e.py
  - reports/pmev-regime-prior-2026-12-14/premortem-kw.md
  - reports/pmev-regime-prior-2026-12-14/especificacao-aceite-virtus.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_integracao: a005c5a8
verificado:
  - "Cadeia completa lavrada: envelopes filhos reais (Aeris
    req_c1c6f1d0579a/req_723060e6c58e/req_49f8ac9f665d, Argus req_26181bfe65bd,
    KW req_79dda447395e, Artifex
    req_49b606072213/req_99ace665033e/req_191aa699c581, Sentinela
    req_de94d02ab04b/req_15680b80d78a/req_8c2adb2f46ee, Ars
    req_635ab20d7155/req_3359676a491d/req_733a932df4ad, Virtus v3
    req_0ca3a3b552f6) e telemetria Aeris em benchmarks-2026-12-14.jsonl"
  - "Integracao commit a005c5a8 (9 arquivos, 974+/6-) com
    record_gate/record_anchor_gate APROVADOS, suite verde 70.79%, suite amarela
    verde, CI runs 49425354856+49425354772 SUCCESS"
nao_verificado:
  - "ROI monetario: nenhum dos hops tem custo pago medido (modelos :free + cotas
    flat-fee); ROI aqui e operacional (defeitos capturados pre-producao por
    custo de coordenacao), nao financeiro"
  - "Reincidencia das classes de defeito apos os reforcos: so o longitudinal
    (backtest Aeris) dira; esta analise e o marco zero"
---

# Análise completa do processo — PMev Fase 7 (cadeia L3 Orca, 2026-12-14)

## 1. Resumo executivo

A missão `req_0ca3a3b552f6` injetou os priors empíricos HM2 (`kappa_by_regime`,
`theta_opt`) no consumidor ativo `POST /api/v1/pmev/mfg-1d/solve`, consumindo o
gap nomeado desde a auditoria de 13/12 (bundle 100% HM2 com consumo apenas
expositivo). Parede total despacho→envelope final: **62m28s** (19:14:48→20:49:16
−03:00), em 4 ondas Tier1 (abertura, onda 2 pré-mortem+spec, onda 3 rótulos,
onda 4 potencializadora) + integração Tier1 com 1 bloqueio de hook corrigido.
Resultado: commit `a005c5a8` em `origin/master`, CI verde nos 2 workflows.

O processo funcionou **porque as correções aconteceram dentro da cadeia**, não
apesar dela: 4 defeitos reais foram capturados por camadas distintas (Ars: 2
rótulos; Tier1: envelope contaminado da líder + `ruff format`; hook: formato;
Argus: identidade dual do bundle). Nenhum chegou à produção. O custo foi
coordenação longa; o valor foi cada defeito nomeado com evidência e dono.

## 2. Cronologia medida (ETA × real)

| Hop (executor)               | Timer Aeris (prev [σ−, 2σ]) | Real lavrado                          | Veredito da medição     |
| ---------------------------- | --------------------------- | ------------------------------------- | ----------------------- |
| ETA pré-dispatch (Aeris)     | 113 [57, 225]               | piso 63,5s (mtime)                    | não-verificável preciso |
| Censo (Argus)                | 128 [28, 328]               | 160,2s parcial; parede de sessão 314s | dentro                  |
| Pré-mortem (KW)              | 157 [80, 311]               | 106s escrita (19:22:32→19:24:18)      | dentro                  |
| Especificação (Virtus)       | janela 172 [86, 344]        | artefato staged na onda 2             | dentro (janela)         |
| Impl. inicial (Artifex)      | 109 [28, 271]               | 572,1s (Aeris) / ~617s (peek Tier1)   | **anomalia +301,1s**    |
| Gates (Sentinela)            | 128 [23, 338]               | ~107s (sonda→limpeza)                 | dentro                  |
| Gate (Ars)                   | janela [42, 108]            | 89,9s; re-gate rótulos 56,6s          | dentro (×2)             |
| Onda 4 impl. (Artifex)       | (sub-hop)                   | 272,0s                                | anomalia marginal +1,0s |
| Onda 4 gates (Sentinela/Ars) | —                           | ~93s / janela inclusa                 | dentro                  |

Denominador honesto (Aeris, lavra `req_723060e6c58e` + notas): 1 anomalia
numerada na cadeia-base (Artifex impl.), 1 marginal na onda 4; sub-hops de
rótulos somados aos saltos-mãe nas notas. A divergência 572,1s (carimbos Aeris)
× ~617s (peek Tier1) é de **fronteira de medição** (início no aceite do executor
× no envio da líder), não de fato — mesma classe da fronteira dupla da §11.6.

## 3. Defeitos capturados — causa-raiz e camada que pegou

### 3.1 Envelope da líder contaminado por template (camada: Tier 1)

O envelope final v1 da Virtus reutilizou o gabarito da missão anterior
(`req_9811ed7a4e0e`, evidências de frontend
R-N01..R-N07/HOME-FLAG/Jest/Playwright) misturado às evidências PMev reais, com
`request_id` errado. Os envelopes de Sentinela/Ars também herdaram o id anterior
na 1ª evidência. **Causa:** reutilização de envelope anterior como gabarito sob
pressão de fechamento, sem re-leitura contra a missão atual. **Quem pegou:** o
Tier 1 na conferência de aceite — o Ars gateia o diff, não o envelope da líder
(lacuna estrutural nomeada). **Tratamento:** onda 3 corretiva; envelope
reemitido limpo (v3) com o defeito assumido e declarado, sem reescrever o v1
(append-only).

### 3.2 Dois rótulos de fallback errados (camada: Ars)

Bundle ausente retornava `not_requested` (motivo falso) e kappa inválido caía em
`insufficient_regime_actions` (gate errado) — direção fail-safe correta, letra
do aceite violada em 2 edge cases. **Quem pegou:** Ars em re-leitura
independente do diff (a Sentinela executou testes; o Ars leu o resolver contra a
spec). **Tratamento:** onda 3 (`bundle_unavailable`/`regime_kappa_unavailable` +
testes negativos por valor), re-gate PASS.

### 3.3 `ruff format` fora do padrão (camada: hook de commit)

A Sentinela executou `ruff check` (lint limpo) nos 3 arquivos, mas CI e
pre-commit cobram `ruff format --check`. O portão bloqueou o commit, o delta era
só quebra de linha (4 hunks), e a correção foi feita com **prova de equivalência
AST** + 20 passed re-executados pelo Tier 1. **Causa:** checklist do gate
técnico incompleto (check ≠ format). **Tratamento:** reforço propagado à
Sentinela (ver §5).

### 3.4 Identidade dual do bundle (camada: Virtus → Argus)

O ponteiro do Tier 1 (hash interno `0e647371…`) divergia do hash bruto do
arquivo (`8867c32d…`, depois `1fb80b7d…` pós-regeneração). Argus recomputou e
nomeou a convenção: interno = identidade de conteúdo (reproduzível), bruto =
fingerprint dos bytes. O desenho final carrega **os dois** na proveniência — o
defeito virou contrato.

### 3.5 Fricções de transporte (camadas: bridge/checkpoints)

- `agent wait` devolveu `unproven/receipt_unavailable` em **3/3** `chat-send` do
  Tier 1: a coleta canônica (peek de estado + `agent read`, §11.7) funcionou em
  todos os casos; os waits de 240s consumiram tempo sem retorno estruturado.
- Trava anti-loop `hop 6 ≥ max 6` ao despachar Aeris na onda 3: reenvio com hop
  5 resolveu. Cadeias multi-onda consomem hops mais rápido que o teto pensado
  para hop único.

## 4. O que o processo provou (valor medido)

1. **Segunda camada multi-família funciona onde importa:** o Ars pegou defeitos
   de rótulo invisíveis à execução de testes (testes verdes sobre o
   comportamento errado nos edge cases).
2. **Pré-mortem preditivo virou controle executável:** PM-1..PM-5 da KW viraram
   testes (troca de bundle, matriz de proveniência, grade SPR bit-idêntica com
   controle positivo, gates separados). Sentinela provou o controle negativo com
   bypass divergente — falsificável, não decorativo.
3. **Fail-closed por omissão é desenhável:** a onda 4 trocou "SPR omitido
   injeta" por `river_spr_unknown` com precedência documentada e provada por
   pares sobrepostos.
4. **Fail-fast sem bypass funcionou:** o hook segurou o commit por formato; o
   custo foi 1 ciclo com prova AST, não um CI vermelho de 6 dias (o anti-padrão
   que o próprio portão documenta).
5. **Telemetria honesta com denominadores:** anomalias nomeadas com fronteira
   declarada; nada foi suavizado para fechar a missão.

## 5. Reforços propagados (esta análise)

| #   | Reforço                                                                                                                                                                                                          | Onde propagado                                             |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| F1  | Guarda anti-contaminação de template: reler envelope contra a missão atual (request_id pai + ids filhos + scan de slots da missão anterior) antes de postar; defeito = reemissão supersede append-only declarada | Skill fractal §13; devolutório Virtus (onda de propagação) |
| F2  | Gate técnico inclui `ruff format --check` nos tocados (check ≠ format)                                                                                                                                           | Skill §13; devolutório Sentinela                           |
| F3  | Domínio de parâmetro externo: fonte única citada + espelho nas 2 camadas + fallback nomeado; proveniência carrega os dois hashes quando houver identidade dual, com a convenção junto da regra                   | Skill §13; devolutórios Artifex/Argus                      |
| F4  | Omissão nunca injeta: parâmetro de segurança omitido recusa declarado; precedência de reasons documentada na docstring e provada por pares                                                                       | Skill §13; devolutório Artifex                             |
| F5  | Hipótese preditiva vira medição probe-first com números pinados e margem declarada (nunca fixture saturada como prova)                                                                                           | Skill §13; devolutórios KW/Artifex                         |
| F6  | Fechamento de missão lavra `rl-record` de todos os hops **antes** do envelope final (anomalia n4 do ritual 23:30/14: `req_c1c6…`/`req_7230…`/`req_49f8…` sem evento no ledger)                                   | Skill §13; devolutório Virtus/Aeris                        |
| F7  | Orçamento de hops declarado no despacho multi-onda (anti-loop não estoura na reta final)                                                                                                                         | Skill §13; devolutório Virtus                              |
| F8  | Waits curtos só para ack; coleta por peek+read nos checkpoints (wait longo = tempo morto medido 3/3)                                                                                                             | Skill §13 (reconfirma §11.7); devolutório Tier1            |

## 6. Residuais que permanecem (nomeados, com dono)

- **R3 margem H8:** teto 0,15 pós-hoc sobre fixture única vs tolerância de 1p.p.
  do PM-3 — se o prior for ligado em produção, medir e gatear contra 1p.p.
  (dono: próxima fatia PMev que promova o prior a produção).
- **Theta sem efeito numérico:** contrato agora legível (`theta_effect`); ponto
  numérico só com calibração real numa fatia futura (dono: roadmap PMev).
- **`effective_spr` NaN:** guarda de finitude na próxima emenda (JSON padrão não
  carrega NaN; schema já é `allow_inf_nan=False`) (dono: handler).
- **HTTP via servidor externo** não exercitado (e2e em processo é o padrão do
  repo) (dono: Sentinela, sob demanda).
- **Branch residual** `pmev-regime-prior-2026-12-14` em `eb9c92cb` (delete
  negado pelo scanner) (dono: Tier 0/Tier 1 com comando direto).

## 7. Limitações desta análise

- Tempos de hop dependem de carimbos heterogêneos (aceite do executor × envio da
  líder × mtime de envelope); fronteiras declaradas por hop na tabela §2, sem
  retro-inferência.
- O custo contrafactual "Tier 1 solo" não é medido (n<3 para a mesma fatia); o
  ROI afirmado é só o de defeitos capturados pré-produção.
- A telemetria do item de consolidação da Virtus cita a lavra antiga
  (`req_7cf327530cd5`) ao lado das notas desta missão — imperfeição de prosa já
  declarada; os actuais desta missão são os das lavras
  `req_723060e6c58e`/`req_49f8ac9f665d` da Aeris.

## Errata pós-double-check Fio (2026-12-15, etapa §6.6)

O envelope v3 foi submetido à prova de conceito da curadoria Fio (nova etapa
pré-Tier 1, arbitragem do Tier 0) e **bloqueado como documento** — achados que a
conferência do Tier 1 havia apenas tangenciado:

1. **F9 impossível:** `t_envelope_post=20:13:58` precede `t_last_reply=20:44:25`
   em 1827s (carimbo de montagem pré-onda 4 reciclado: 20:05:18 + 520,1s). Sem
   efeito sobre o código (integrado por diff conferido, não pela prosa).
2. **F1 telemetria costurada:** o item de telemetria do envelope é
   majoritariamente o da missão irmã `req_9811ed7a4e0e` (lavra
   `req_7cf327530cd5`, números 345.5/822/3292s), contradizendo a lavra PMev
   correta `req_723060e6c58e`.
3. **F6:** hop Aeris pré-dispatch `req_c1c6f1d0579a` sem evento no ledger —
   lavrado nesta correção (seq64, `actual` omitido, piso declarado).
4. **Ponteiros:** subconjunto de código do commit = 729+/6− (pós-format `ruff`),
   envelope declarava 728+/6− (pré-format) — delta de integração não nomeado no
   envelope.
5. **Donos dos residuais** nomeados pelo Tier 1 nesta errata: guarda NaN de
   `effective_spr` → próxima emenda ao handler (Tier 1 agenda); medição H8
   contra 1p.p. → fatia que promover o prior a produção; theta numérico →
   roadmap PMev (fatia de calibração); HTTP-server-externo → Sentinela sob
   demanda; branch residual → Tier 0/Tier 1 (comando direto).

Disposição: defeitos são **documentais** (envelope), sem impacto no pacote
integrado `a005c5a8` (código/testes/CI verificados independentemente). A
reemissão supersede do envelope pela Virtus fica dispensada por
proporcionalidade (missão fechada e integrada); esta errata + o veredito Fio
(`req_627409b7e964`) são o registro. Em missões futuras, o bloqueio Fio volta à
Virtus **antes** da integração, como desenhado na §6.6.

## 8. Adendo qualitativo pós-curadoria Fio (2026-12-15)

Refinamento da arbitragem do Tier 0 sobre a etapa §6.6: a Fio **não bloqueia por
padrão** — organiza o substrato para a leitura do Tier 1, esclarece/remenda
defeitos documentais com canal direto a todos os membros e **carimba** o
encerramento quando o processo de fato acabou; o envelope volta então à Virtus
para a subida final (fluxo e limites na skill §6.6 atual; registros: Fio
`req_f9751fd29f05`, Virtus `req_38d9f497d496`). Leitura qualitativa atualizada:

- **Fio sobe de tribuna/verificadora a curadora exercitada:** no retro-teste ela
  detectou 5 classes de defeito documental — incluindo aritmética de carimbos
  impossível e um hop sem RL que o Tier 1 havia aceito como registrado — com
  prova por grep/linha. Mesma família, outra instância: valor real contra erro
  de instância; limite intacto contra ponto cego semântico (escopo dela é
  integridade, nunca mérito — gate de código segue do Ars).
- **Virtus aceita ser curada sem disputa:** registrou o fluxo no item 32 e na
  própria memória, nomeando o único pendente (primeira execução completa).
  Hierarquia invertida por desenho (subordinada revisa a líder) absorvida como
  processo, não como afronta — sinal de maturidade da cadeia.
- **Aeris calibrando por conta própria:** decidiu o descriptor separado do n2
  com prev provisória herdada e n=0 declarado — calibração como ato datado dela,
  não edição retroativa. O gap de completude no fecho (n1/n4) segue o ponto
  fraco.
- **Resto da equipe inalterado nesta rodada:** Argus/KW/Artifex/Sentinela/Ars
  apenas appendaram suas lições; nenhum comportamento novo observado
  pós-correção. Julgamento anterior mantido (Ars o mais confiável; Artifex
  lógica forte e acabamento fraco; Sentinela mede bem com checklist agora
  completo).
- **Risco novo criado pela correção:** carimbo-como-string (A2) pode virar
  rubber-stamp — curadoria sem itens conferidos nomeados. Mitigação: o Tier 1
  confere os itens do carimbo, não o carimbo; reincidência de defeito mecânico
  com carimbo presente rebaixa a etapa a cerimônia (a registrar no backtest).
- **Estágio do processo:** corretivo maduro → **preventivo instrumentado e
  exercitado em retrospectiva**; a prova prospectiva é a primeira missão L2/L3
  completa com remendos contados (meta observável: remendos documentais > 0 com
  zero defeitos chegando ao Tier 1).
