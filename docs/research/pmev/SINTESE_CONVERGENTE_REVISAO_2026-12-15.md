---
title:
  "SINTESE CONVERGENTE — Revisao Sistematica PMev/MTT validada contra o
  ecossistema"
id: research-pmev-sintese-convergente-revisao-2026-12-15
tipo: sintese
escopo: Site
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: 2026-12-15T14:55-03:00
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-15
caminhos:
  - engine/canonical_poker_theory.py
  - engine/pmev_hypothesis_solver_bridge.py
  - scripts/validation/executar_evidencia_pmev.py
  - data/pmev_hypotheses.json
  - data/pmev_evidence_bundle.v1.json
  - frontend/src/lib/canonical-solvers.ts
verificado:
  - "formulas AKQ e Clairvoyance rederivadas e verificadas por best-response
    exato (Fraction) e LP (HiGHS) com convergencia de discretizacao"
  - "claims do review conferidos contra o bundle de evidencias regenerado e
    contra spot-check bibliografico (Argus) e revisao independente (Ars/Virtus)"
  - "correcoes aplicadas com testes RED->GREEN em Python e TypeScript (suites
    alvo verdes; contagens no corpo)"
nao_verificado:
  - "derivacao atribuida a Chen & Ankenman Cap. 11/13/15 conferida por derivacao
    independente, nao pela pagina do livro"
  - "FGS, operador recursivo rho_t e convergencia MFG->N finito seguem
    especificados, nao implementados"
  - "OmniKernel 1.2 SSOT: repositorio privado inacessivel (HTTP 404) —
    invariantes nao verificaveis"
---

# Sintese Convergente — Revisao Sistematica PMev/MTT

## 1. Veredicto executivo

A revisao sistematica recebida (`literature_review_pmev_mtt_game_theory.md`,
auditando `Site @ 2f29ef2015`) esta **estruturalmente correta** na tese central
— ICM estatico quebra sob dinamica multiway, garantias de Nash colapsam para
N≥3, consistencia temporal exige recursao, ruina absorvente redefine aversao —
mas contem **quatro defeitos materiais** que esta sintese corrige, alem de
inflacoes de escopo bibliografico. Do lado do ecossistema, dois bugs alegados
(AKQ/Clairvoyance) estavam **vivos no HEAD** e foram corrigidos com derivacao
verificada; o limiar assimétrico de H10 foi simetrizado e o bundle **remedido**
sob o criterio novo; o veredito de H12 estava certo e o review o leu invertido
(o defeito real era o texto do critério no registro). O formato convergente
resultante: este documento + `data/pmev_hypotheses.json` como fonte unica de
estados, com notas geradas duravelmente pelo validador.

## 2. Matriz de validacao (claim → veredicto)

| Claim do review                                             | Veredicto                                        | Evidencia                                                                                                                                                                                                             |
| :---------------------------------------------------------- | :----------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ICM ≡ Plackett-Luce (Diaconis-Ethier)                       | **Confirmado com escopo**                        | DOI existe (Argus); prova e de ruina 3-jogadores — extrapolacao p/ n jogadores e modelo, nao teorema citado                                                                                                           |
| Residuos de Kim (large +, small −)                          | **Confirmado com caveats**                       | arXiv:2506.00180 v2; unidades normalizadas (~0,5pp), p-values otimistas por dependencia (Argus)                                                                                                                       |
| πSCO: MAE US$ 9.036; jam BTN 32,42%                         | **Confirmado com escopo**                        | arXiv:2608.09586; 32,42% e so BTN (media 14,08%); dominio 3p jam/fold, pool US$1M, benchmark interno aos autores                                                                                                      |
| Gilbert: propriedades de aposta justa quebram p/ N≥3        | **Confirmado**                                   | estrutura do resultado preservada no repo (literatura)                                                                                                                                                                |
| CFR/ReBeL/SoG: convergencia so 2p soma-zero                 | **Confirmado**                                   | consenso multipessoa (Gibson/Ganzfried) + multiplicidade de equilíbrios                                                                                                                                               |
| Risco dinamico recursivo (1-passo)                          | **Confirmado como fundamento**                   | arXiv:1411.2675 e teoria pura — nenhum numero MTT atribuivel (Argus)                                                                                                                                                  |
| Nao-ergodicidade + ruina eleva aversao ~10×                 | **Parcial**                                      | Kendiukhov tem lastro textual, mas razao invertida no texto-fonte e simulacao toy (Peters) — analogia, nao medicao em poker                                                                                           |
| Epstein-Zin: existencia falha c/ EIS≤1 sob framing estreito | **Confirmado como caveat**                       | Guo & He — limite de aplicacao, nao suporte                                                                                                                                                                           |
| MFG absorcao/parada otima; Nutz: MFG ⊄ limite N-finito      | **Confirmado como ressalva**                     | o abstract de Nutz et al. diz o oposto de convergencia geral — citacao como suporte inverte a conclusao (Argus)                                                                                                       |
| PKO/Mystery/Satelites sem literatura formal                 | **Confirmado**                                   | lacuna real; bundle do projeto ja contem celulas pko_bounty (dados, sem formalismo)                                                                                                                                   |
| AKQ: call_king errado + sem regime P≤B                      | **Confirmado no HEAD**                           | `canonical_poker_theory.py:207` usava `P/(P+B)`; derivacao na secao 4                                                                                                                                                 |
| Clairvoyance: valor B²/(2(P+B)) errado                      | **Confirmado; correcao do review tambem errada** | valor de equilibrio exato = `PB/(2(P+2B))` (LP + forma fechada, secao 4); `PB/(2(P+B))` e valor sob defensor de limiar puro, nao o equilibrio                                                                         |
| H4 refutada 7/7 (defesa 0,71–0,79 vs MDF 0,6579)            | **Confirmado**                                   | bundle H4: 7 regimes falsificada (ex.: 0.789 vs 0.6579)                                                                                                                                                               |
| H8 refutada (duplo canal)                                   | **Confirmado**                                   | bundle H8 falsificada nos dois canais                                                                                                                                                                                 |
| H1 mista, FGS ausente                                       | **Confirmado**                                   | ΔBrier canônico −0,047287 non-WTA; FGS `NOT_IMPLEMENTED` em `pmev_baselines.py`                                                                                                                                       |
| H10 mascarada por limiar assimétrico                        | **Confirmado no codigo**                         | bridge: corrobora com `diff<0` sem piso; falsifica so com `diff>0.02` — corrigido e remediado                                                                                                                         |
| H12 "corroborada, rotulo invertido"                         | **Refutado**                                     | `delta_bic=bic_f−bic_d≈−39` (bundle regenerado; jitter de feeder ±1 entre reruns) ⇒ BIC_F < BIC_D ⇒ F favorecido ⇒ enunciado (D favorecido) falsificado. Defeito real: texto de `criterio_falsificacao`, ja corrigido |
| H3 inverte em hyper_turbo                                   | **Nao reproduzido**                              | bundle regenerado: hyper_turbo corroborada (diff +0.0153, z=3.768); divergencia de estimando registrada, bundle prevalece                                                                                             |
| Ledger RL dry_run / actual_s=52,1% null                     | **Confirmado no Site (`orca_rl_ledger.jsonl`)**  | `data/orca_rl_ledger.jsonl`, `scripts/ops/orca_rl.py` e `autopoietic_daily_cycle.py` vivem no `Site`; guarda B2 (`a19f790`) zerou nulos silenciosos, mas 10/13 pos-B2 seguem sem `actual_s` (`stamp_unavailable`)     |
| OmniKernel 1.2 SSOT inacessivel (404)                       | **Nao verificavel**                              | repo privado; 47 ocorrencias `OMNIKERNEL v1.1-EVOLVED` visiveis no Site nao substituem a fonte                                                                                                                        |

## 3. Correcoes aplicadas ao ecossistema (esta sessao)

| Arquivo                                            | Correcao                                                                                                                                                                                                                                                            |
| :------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `engine/canonical_poker_theory.py`                 | AKQ dois regimes: `c=(P−B)/(P+B)`, `α=B/(P+B)`, `V=B(P−B)/(6(P+B))` (P>B); `α=c=V=0` (P≤B). Clairvoyance: `V=PB/(2(P+2B))` + docstring de equilibrio. Simbolico: `bluff_ratio` alinhado a `α=B/(P+B)` (era `B/P`, inconsistente)                                    |
| `engine/pmev_hypothesis_solver_bridge.py`          | H10 simetrico por sinal + Bonferroni (spec S1-2 refinada): corrobora `diff<0`, falsifica `diff>0`, ambos com p<0.005 (familia de 10 regimes); bundle remediado expoe 2 celulas falsificadas robustas, estavel em 3 regeneracoes                                     |
| `scripts/validation/executar_evidencia_pmev.py`    | Notas H1/H3/H12 duraveis no gerador (decisional FGS/πSCO prospectivo; divergencia H3; convencao de sinal BIC)                                                                                                                                                       |
| `data/pmev_hypotheses.json` + bundle + ARQUITETURA | Regenerados (feeder deterministico `42e090f` + Bonferroni `p<0.005`): `H10` veredito global `falsificada` (`vanilla_regular\|pko_bounty` +0.0091 z=4.553 e `vanilla_regular\|vanilla_freezeout` +0.0046 z=4.903 falsificadas robustas; `unknown_speed\|pko_bounty` z=−2.084 inconclusiva); criterio H12 corrigido; ΔBIC deterministico −38.5671 |
| `frontend/src/lib/canonical-solvers.ts` (+ teste)  | Mirror corrigido nas duas formulas                                                                                                                                                                                                                                  |
| Testes                                             | RED antes (9 falhas sobre valores errados), GREEN depois: py 49 alvos, ts 28 alvos                                                                                                                                                                                  |

## 4. Anexo de derivacao (exigencia Virtus — item b)

### AKQ

Dado Hero Q blefando, Vilao tem A/K equiprovaveis. Indiferenca do blefe:
`1/2[(1−c)P − cB] + 1/2[−B] = 0 ⇒ c=(P−B)/(P+B)`. Indiferenca do K do vilao
sobre o posterior (A:Q = 1:α) da `α=B/(P+B)`. Verificacao exata em `Fraction`:
desvios de best-response = 0 nos dois infosets em grade (P,B) incluindo
fronteiras; valor fecha em `B(P−B)/(6(P+B))` (P>B) e 0 (P≤B). A divergencia
pontual do Ars (α=B/P por contabilidade simplificada) nao satisfaz best-response
— resolvida pela verificacao exata.

### Clairvoyance

(X onisciente sobre y). Seja q(y) a prob. de call do defensor. X blefa (x<y) sse
`q ≤ P/(P+B)`; X aposta valor (x>y) sempre. O defensor minimiza coluna a coluna:
inclinação `(1−y)B − y(P+B)` ⇒ `q*=0` para `y<B/(P+2B)` e `q*=P/(P+B)` acima.
Valor de equilibrio (integral da secao): `V = PB/(2(P+2B))` — confirmado por LP
exato (HiGHS, grade n=80; erro de discretizacao ~P/2n) e por integracao
simbolica (SymPy). Os cutoffs do solver (`B/(P+2B)`) ja coincidiam
algebricamente com o limiar `t*`; `defense_frequency =P/(P+B)` e o cap de call.
O valor `PB/(2(P+B))` do review e o valor sob defensor de limiar puro — superior
ao de equilibrio, logo nao e o valor do jogo.

## 5. Estado reconciliado das hipoteses

| H   | Enunciado curto               | Estado (bundle regenerado)                                        | Mudanca desta sessao                          |
| :-- | :---------------------------- | :---------------------------------------------------------------- | :-------------------------------------------- |
| H1  | Superioridade preditiva OOS   | parcial_por_regime (ΔBrier −0.047287 non-WTA; FGS ausente)        | nota decisional FGS/πSCO (prospectivo)        |
| H2  | Mediacao do residuo de Kim    | sem_evidencia                                                     | —                                             |
| H3  | Erosao temporal t−3           | parcial_por_regime (3 corroboradas, 1 inconclusiva)               | divergencia do review registrada              |
| H4  | Subversao de MDF no river     | **falsificada** (7/7) — quarentena (gate `river_spr_locked_h4`)   | nenhuma (ja sã)                               |
| H5  | Amortizacao de edge por stack | corroborada (8/8)                                                 | —                                             |
| H6  | Exploitabilidade via AQRE     | corroborada                                                       | —                                             |
| H7  | Opcionalidade do SPR Ω(s)     | corroborada (7/8)                                                 | —                                             |
| H8  | Downward drift de sizings     | **falsificada** (duplo canal)                                     | nenhuma (ja sã)                               |
| H9  | Conservacao em late reg       | corroborada (Z3 + T$)                                             | —                                             |
| H10 | Pacto silencioso FT           | **falsificada** (2 robustas, 0 corr., 8 inconcl. sob Bonferroni)  | limiar por sinal p<0.005 + bundle remediado   |
| H11 | Insolvencia de pot odds       | sem_evidencia                                                     | —                                             |
| H12 | Parcimonia parametrica BIC    | **falsificada** (F favorecido, ΔBIC ≈ −39 regenerado)             | texto do criterio corrigido; veredito mantido |

## 6. Roadmap convergente otimizado (por ROI)

1. **FGS decisional (desbloqueia H1-cheia)**: implementar FGS 1–3 órbitas em
   `engine/pmev_baselines.py` (substituir `NOT_IMPLEMENTED`) + harness de EV
   decisional de políticas induzidas vs πSCO-lite em domínios 3–4 jogadores.
   Critério de promoção de H1 exige os dois níveis (Brier + EV), não só Brier.
2. **Operador ρt recursivo**: formalizar risco dinâmico 1-passo sobre o MFG 1D
   existente e validar OOS por regime de velocidade (H3 ja mede erosão; falta o
   operador).
3. **MFG → N finito perto da FT**: teste de convergência decrescente N=9→2
   contra continuações computadas; sem isso, claim de campo médio fica restrito
   a field grande.
4. **PKO/Mystery/Satélites**: dados já existem no bundle (células `pko_bounty`);
   formalizar termo de bounty dependente de cobertura e testar — vetor de
   publicação original (lacuna confirmada).
5. **Governanca de malha (`Site` + `raiz-multiprojeto`)**: instrumentar `actual_s` real
   em `scripts/ops/orca_bridge.py` antes de sair do `dry_run` de `autopoietic_daily_cycle.py`,
   calibrar ρ(θ) performativo sob contração κ<1.
   OmniKernel <10KB: não verificável enquanto privado — tratar como dependência
   externa declarada, nunca como invariante citada.

## 8. Adendo de remediação S0–S1 (spec Co-Scientist, mesmo dia)

Aplicação da especificação `demarcacao_wiring_e_remediacao_s0_s1` sobre o HEAD
pós-correções da seção 3, com adjudicações explícitas onde a spec divergia da
evidência medida:

| Item                        | Disposição                                                                                                 | Evidência                                                                                                                                                                                                  |
| :-------------------------- | :--------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| S0-1 AuthZ `/api/sota/s1/*` | **Aplicado verbatim** (proxy operator-route + matcher)                                                     | `frontend/src/proxy.ts`; 401 ao vivo provado em dev (probe 20:15Z com cache-control no-store; rota inexistente 404); 403 operador-only estático (requer sessão não-operador)                                                                        |
| S0-2 Docker monorepo        | **Aplicado adaptado** (contexto `.`, workspace-root build, CMD `frontend/server.js`)                       | premissas confirmadas (lockfile só na raiz, workspaces); simulação do stage deps pegou o `postinstall` da raiz (`prisma generate` sem schema no stage) — corrigido com `--ignore-scripts` no deps + `prisma generate` no builder e reprovado (exit 0, manifests-only, 1340 pacotes do cache); `docker build` integral segue pendente do Cloud Build (docker indisponível nesta máquina; aceite dinâmico declarado                                         |
| S0-3 Backend yaml           | **Aplicado verbatim** (extras uv, `--update-env-vars`, pin=1 com comentário)                               | `cloudbuild.backend.yaml`                                                                                                                                                                                  |
| S1-1 AKQ                    | **Já aplicado idêntico** na seção 3                                                                        | paridade com a spec nos dois regimes                                                                                                                                                                       |
| S1-1 Clairvoyance           | **DIVERGÊNCIA ADJUDICADA — spec não aplicada**                                                             | spec propõe `PB/(2(P+B))` = valor sob defensor de limiar puro; o equilíbrio LP/simbólico é `PB/(2(P+2B))` (seção 4). Mantido o valor de equilíbrio                                                         |
| S1-2 H10                    | **Aplicado com refinamento de multiplicidade** (sinal simétrico + Bonferroni p<0.005)                      | enunciado é direcional; critério exato: sinal + p<0.005 (família de 10 regimes), spec datada de 2026-12-15 aplicada antes da regeneração; bundle remediado expõe as 2 reversões robustas (`vanilla_regular | pko`+0.0091 z=4.553,`vanilla_freezeout` +0.0046 z=4.903) como falsificadas; células turbo de borda (z≈2.0–2.2) inconclusivas pelo Bonferroni; estável em 3 regenerações (ΔBIC idêntico), conforme §4.4 da spec |
| S1-2 H12                    | **DIVERGÊNCIA ADJUDICADA — redefinição rejeitada**                                                         | spec trocava o enunciado pós-evidência (enunciado = critério) e invertia o veredito; mantidos enunciado original, `falsificada` e critério textual corrigido (Virtus e Ars concordam)                      |
| S1-3 MDF_ICM                | **Aplicado adaptado** (Arco 01 verbatim; PERSPECTIVA e Enciclopédia nos formatos locais)                   | `E*_ICM(BF_def)` / `MDF_ICM(BF_bet)=P/(P+B·BF_bet)` consistentes entre si                                                                                                                                  |
| Q: PENDENTE                 | **Restaurado** (2 ocorrências reais: `ENTENDENDO…:331`, `validacao…:109` → "todo")                         | demais hits eram "independente" legítimo                                                                                                                                                                   |
| Q: RP no prova_matematica   | **Corrigido** para a grandeza canônica (`a=0.5 ⇒ (BF−1)/(BF+1)` = 24,13%)                                  | texto anterior conflacionava grandezas                                                                                                                                                                     |
| Q: legados                  | **Marcados `@deprecated`** com destino (`DynamicFoldEngine`, `GrowingTreeCFRSolver`)                       | consumidores atuais só testes; remoção/isolamento em `legacy/` fica como onda futura com auditoria de consumidores                                                                                         |
| Q: nashSolver duplicado     | **Registrado, sem unificação nesta onda**                                                                  | dois consumidores ativos (lib→MatrixProfiler/worker; components→hooks/Dashboard); unificar exige corpus de paridade próprio (S2)                                                                           |
| Q: modelos/prompts          | **Medido**: `prompts.py` 13 KB, manifest 2,5 KB — números da spec (157 KB) já saneados em ondas anteriores | DNA mínimo permanece no roadmap, sem ação nesta onda                                                                                                                                                       |

## 7. Bibliografia — status de verificacao

Spot-check integral (Argus, 2026-12-15): 6/6 DOIs/arXiv centrais existem com
titulo/autor corretos; inflações de escopo corrigidas na matriz (secao 2).
Demais referencias do review foram aceitas como citadas, sem spot-check
individual — nao usar numeros delas externamente sem re-verificacao.
