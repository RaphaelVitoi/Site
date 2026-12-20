---
id: reports-pmev-regime-prior-2026-12-14-premortem-kw
tipo: registro
escopo: Registro reclassificado automaticamente (premortem-kw.md)
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-14T00:00:00-03:00'
atualizado_em: '2026-12-20T14:56:46-03:00'
classes:
- interno
- reclassificado
verificado:
- Reclassificado com frontmatter canonico por scripts/ops/ciclo_obsolescencia.py
nao_verificado:
- Revisao semantica integral do corpo historico
---

# Pre-mortem preditivo — injecao regime-aware kappa_by_regime/theta_opt no solver MFG-1D

- Missao: req_0ca3a3b552f6 PMev Fase 7 (injecao de prior regime-aware no solver ativo solve_pmev_mfg_1d), fatia pre-mortem L1 req_79dda447395e, lideranca Virtus. Insumo pre-gate, NUNCA veredito — o gate e do Ars.
- Data das hipoteses: 2026-12-14. Escritor unico deste path; zero edicao em engine/, api/, tests/, frontend/ por mim; sem commit/push; sem tocar :3000/:17042; sem npm ci (markdown apenas).
- Carimbos: inicio 2026-12-14T19:22:32-03:00 (primeiro comando); fim 2026-12-14T19:24:18-03:00 (medido na escrita; envio do envelope em seguida).
- Base lida declarada: bundle data/pmev_evidence_bundle.v1.json (funnel/buckets_summary ll.1-60; kappa_by_regime ll.406-479 amostra; offline_kkt_oos theta_opt ll.1271-1282; bundle_sha256 interno l.1844) — fatos do censo Argus req_1737ab143382 aceitos como ponteiros spot-conferidos (hash interno 0e647371... reproduzido por ele com sort_keys excluindo bundle_sha256+generated_at+runtime_seconds; hash bruto 8867c32d... e so fingerprint); engine/pmev_mfg_1d.py terminal_payoff ll.192-200, HJB ll.231 e :249-250, assinatura solve_pmev_mfg_1d :313-316, Provenance ll.380-385; core/game_theory_schemas.py Mfg1DRequest ll.300-321; api/v1/handlers_pmev_frontier.py solve ll.124-169 (leitura por-request nao existe no solve hoje: handler monta Mfg1DConfig campo a campo :129-147 e chama solve_pmev_mfg_1d(cfg) :148) e GET evidence ll.346-379 (bundle lido do disco a cada request :364, sem cache). Classes abaixo seguem o formato das minhas H-KW: afirmacao testavel -> mecanismo (2a ordem) -> cascata (3a ordem) -> medicao/controle negativo com numero (quem mede) -> severidade candidata rotulada.

## PM-1 — Bundle stale/cache e proveniencia por hash errado

- Afirmacao testavel (H-KW19): se a injecao cachear o bundle parseado em nivel de modulo (em vez de ler por-request como o GET evidence :364) sem chave de invalidacao pelo hash INTERNO recomputado, entao uma troca do arquivo em voo faz a segunda requisicao identica responder com o prior do bundle antigo; e se a proveniencia registrar o hash BRUTO do arquivo, toda regeneracao com generated_at/runtime_seconds novos acende falso stale mesmo com conteudo interno identico.
- Mecanismo (2a ordem): cache de processo + troca de arquivo entre requests; ou log/dashboard comparando hash bruto (8867c32d...) contra o interno (0e647371...) como se fossem a mesma grandeza.
- Cascata (3a ordem): backtest H1 mistura dois priors na mesma celula sem saber; o gate do Ars aprova proveniencia que nao reproduz (bundle_sha256 do response != recomputo do arquivo) e a hipotese fica nao-falsificavel retrospectivamente.
- Medicao/controle (Argus+Sentinela): sequencia A/B/A com bundles fixture diferindo so no kappa de um regime (ex.: hyper_turbo|pko_bounty 0.8496 -> fixture 0.5): confirma se qualquer resposta seguir o arquivo anterior apos a troca OU se bundle_sha256 retornado divergir do recomputo interno (sort_keys excl. bundle_sha256+generated_at+runtime_seconds) do arquivo no instante; refuta emvaps os dois se cada resposta segue o arquivo corrente e a proveniencia bate no recomputo. Sub-teste barato: regenerar fixture com generated_at novo e conteudo igual -> raw muda, interno nao (esperado; se o sistema alarmar stale ai, o canal de proveniencia esta errado).
- Severidade candidata: ALTA (integridade de proveniencia); o sub-caso raw-vs-interno isolado e MEDIA (falso alarme operacional).

## PM-2 — Regime sem massa (kappa fragil; theta global disfarçado de por-regime)

- Afirmacao testavel (H-KW20): (a) regimes com <1000 acoes somadas (raises+calls+folds no bundle: hyper_turbo|don_fifty50 = 38+30+228 = 296; turbo|don_fifty50 = 629 — ll.407-462) tem kappa com IC95 (bootstrap por acao) de meia-largura > 0,05, suficiente para mover a superficie do solver alem do efeito que o prior pretende medir; (b) aplicar o theta_opt global 2d [-2.2907, -0.2177] (offline_kkt_oos, bundle:1275-1278; sem top-level, sem por-regime) como se fosse por-regime produz deslocamento de saida em regimes cujo by_regime_oos diverge da media global (ex.: hyper_turbo|pko_bounty kl_aqre 0.0035 / nash_value -0.1673, ll.1283-1289) sem nenhum ganho de regime.
- Mecanismo (2a ordem): prior injeta ruido amostral como se fosse sinal de regime em (a); em (b), rotulo de proveniencia diz regime mas o valor e global — regime-awareness so no nome.
- Cascata (3a ordem): celulas don/satellite (377+... torneios pequenos) ganham veredito de solver com precisao falsa; (b) contamina o backtest por regime atribuindo ao regime um efeito que e do theta unico, e o gate aprova "regime-aware" que nao e.
- Medicao/controle (Argus): bootstrap do kappa por regime a partir das contagens do bundle (sem dado novo): confirma (a) se >=1 dos 4 regimes <1000 acoes tiver meia-largura de IC95 > 0,05; refuta se todos < 0,02. Para (b), Argus/Sentinela: solver com theta global vs theta=None por regime-alvo — confirma disfarce se o delta de saida for > tolerancia de paridade (1e-9, padrao Fase 0) em regime onde o codigo declarar theta por-regime na proveniencia sem ler nenhum campo por-regime do bundle.
- Severidade candidata: MEDIA-ALTA nos regimes frageis / localizada por regime (massa concentrada nos regimes robustos); ALTA para a afirmacao de proveniencia em (b).

## PM-3 — Prior vazando em regime travado (H4 via rp_stack20; H8 sizing late/FT)

- Afirmacao testavel (H-KW21): se o prior mover a superficie do solver (terminal payoff ll.192-200 acopla mu_terminal; HJB ll.231/:249-250) sem um gate explicito excluindo os nos river SPR<=1.5, entao o canal bridge rp_stack20 -> delta_rp (deriva do solver, bridge:788-798 pelo censo) realimenta a defesa de river na zona onde H4 esta falsificada 7/7 — o prior PMev re-entra pela porta dos fundos exatamente onde foi refutado. Clausula H8: em nos livres de aposta late/FT, o prior altera a frequencia de apostas >=50% do pote para alem da tolerancia de 1 p.p. (o limiar estrito ja refutou H8 a 50,4% no recorte Aula 1.2 — qualquer deslocamento nessa escala e decisorio).
- Mecanismo (2a ordem): prior -> superficie u/alpha muda -> rp_stack20 muda -> delta_rp muda -> MDF recomendado muda em SPR movel <=1.5; no late game, o acoplamento terminal (ll.192-200) propaga o prior para sizings tardios.
- Cascata (3a ordem): hipotese falsificada (H4) e hipotese refutada-no-recorte (H8) voltam como comportamento do solver ativo sem nunca terem sido re-testadas; o gate aprova contaminacao rotulando como calibracao nova.
- Medicao/controle (Sentinela, grade deterministica): grade river SPR<=1.5 (S_eff/P varrendo [0,1.5], pot/bet/delta_rp de entrada fixos) com prior ON (todos os regimes) vs OFF: confirma vazamento se QUALQUER defesa divergir > 1e-4 (limiar is_decoupled de pmev_falsification.py:80) na zona travada; refuta se bit-identico (delta exatamente 0). H8: frequencia de aposta >=50% em nos livres late/FT prior ON vs OFF; confirma contaminacao se |delta| > 1 p.p.
- Severidade candidata: ALTA (reativacao de hipotese falsificada em producao via canal lateral).

## PM-4 — Fallback silencioso indistinguivel de prior aplicado

- Afirmacao testavel (H-KW22): se os campos novos forem opcionais default None/no-op (Mfg1DConfig/Mfg1DRequest, schemas:300-321) SEM proveniencia obrigatoria no response (prior_applied/regime/bundle_sha256 aditivos), entao tres estados semanticamente distintos — prior aplicado, prior=None pedido pelo caller, e fallback por massa insuficiente (celula <30 torneios ou regime <1000 acoes) — sao indistinguiveis na resposta.
- Mecanismo (2a ordem): ausencia de campo explicito vira sucesso silencioso; o handler atual devolve SUCCESS generico (handlers:149-161) sem campo de prior.
- Cascata (3a ordem): o backtest conta hops de fallback como dados prior-on (denominadores H1 contaminados) e o gate aprova cobertura de regime que nunca esteve ativa — o pior falso-positivo e o que parece telemetria limpa.
- Medicao/controle (Sentinela): matriz de probes — regime forte (turbo|pko_bounty, kappa ~1,8M acoes), celula de 1 torneio (bundle cells total_tourneys=1, ex. hyper_turbo|don_fifty50|sng_11_45p ll.38-42), e chave de regime inexistente no bundle; confirma se qualquer um dos dois ultimos retornar sem prior_applied=false explicito + motivo (massa_insuficiente/regime_ausente) ou, pior, com prior_applied=true via fallback global; refuta se os 3 estados sao distinguiveis campo a campo em toda resposta.
- Severidade candidata: ALTA (integridade de evidencia/backtest), mesmo que o solver esteja numericamente certo.

## PM-5 — Mismatch de regimes: massa speed|format|field x kappa speed|format

- Afirmacao testavel (H-KW23): as duas dimensoes de massa discordam em celulas decisorias — celula forte por torneios (>=30, propoe Argus manter 26/46 celulas = 98,2% dos 9313) pode morar num regime kappa fraco (<1000 acoes), e regime kappa forte pode abrigar celulas field fracas (<30 torneios; bundle cells min1/mediana39/max2339); se a injecao der gate por UMA dimensao so, ela aplica prior nao-confiavel exatamente onde a outra dimensao parece forte.
- Mecanismo (2a ordem): join speed|format entre kappa (17 regimes) e massa (46 celulas) esconde o desencontro; a leitura "celula com 2339 torneios" nao implica regime kappa com massa de acoes correspondente na mesma chave.
- Cascata (3a ordem): confiança falsa proporcional a massa da dimensao errada; celulas don/satellite pequenas recebem prior de regime fragil com carimbo de celula forte, e o veredito por regime sai com denominador trocado.
- Medicao/controle (Argus, deterministica, sem solver): cross-tab das 46 celulas x 17 regimes do bundle com os dois gates (celula >=30 E regime >=1000 acoes): confirma risco se >=5 celulas discordarem entre os gates (passa num, falha no outro); refuta se <=1 discordar. Todo o calculo cabe nos campos ja presentes (total_tourneys por celula; raises+calls+folds por regime).
- Severidade candidata: MEDIA-ALTA (errada atribuicao de confianca por dimensao; conteudo numerico sozinho nao quebra, a decisao de aplicacao quebra).

## O que recomendo a Virtus NAO deixar o Artifex fazer nesta fatia

1. Nao aplicar prior em nenhum no river SPR<=1.5 — o gate de exclusao tem de estar no codigo (comparacao explicita do canal), nao na convencao de quem monta o request.
2. Nao tratar theta_opt global como por-regime: ou le campo por-regime do bundle (hoje inexistente) ou declara regime_read=global_only na proveniencia; leitura de chave top-level ausente deve falhar alto, nunca cair em default silencioso.
3. Nao cachear o bundle parseado sem chave pelo hash interno recomputado (sort_keys excl. bundle_sha256+generated_at+runtime_seconds); registrar na proveniencia SEMPRE o hash interno, nunca o bruto.
4. Nao fundir os dois gates de massa num booleano so: massa_suficiente (celula >=30) e kappa_suficiente (regime >=1000 acoes) sao campos separados do response, com motivo explicito quando falham.
5. Nao omitir prior_applied/regime/bundle_sha256 em nenhum caminho (None, fallback ou aplicado): resposta sem esses campos e reprovada por construcao, nao por interpretacao.
6. Nao gatear a injecao pela dimensao da massa (speed|format|field) usando a chave da outra (speed|format) sem o cross-tab do PM-5 lavrado.

## Controle negativo unico exigido antes do gate do Ars

PRIOR-OFF RIVER-LOCKED BIT-IDENTICO: grade deterministica de requests river com S_eff/P em [0,1.5] (a grade do criterio H4), rodada com prior ON em todos os regimes e com prior OFF (None), medindo a defesa/MDF recomendada via canal bridge (rp_stack20 -> delta_rp) — exigencia: delta exatamente 0 (bit-identico) em toda a grade travada, medido pela Sentinela e conferido pelo Ars. Qualquer delta != 0 na zona travada bloqueia o gate independentemente de qualquer ganho agregado em H1: prior que nao sabe ficar fora da zona falsificada nao pode calibrar o solver ativo.

## Fechamento desta fatia

- Modo consultivo-preditivo: este arquivo e a unica escrita; zero edicao em engine/, api/, tests/, frontend/; sem commit/push; listeners intocados (nenhum servidor iniciado/tocado — leituras de arquivo apenas).
- Nao-verificado: bundle lido por trechos (funnel/buckets kappa amostra ll.406-479, theta ll.1271-1289, sha l.1844) — contagens integrais de celulas/regimes aceitas do censo Argus req_1737ab143382 como ponteiros spot-conferidos, nao rederivadas; bridge:788-798 e MIN_TOURNEYS_CELL citados via censo (nao relidos linha a linha neste hop); nenhum solver/handlers executado; nenhum request HTTP feito.
