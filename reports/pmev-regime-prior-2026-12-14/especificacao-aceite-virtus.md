---
id: reports-pmev-regime-prior-2026-12-14-especificacao-aceite-virtus
tipo: registro
escopo: Registro reclassificado automaticamente (especificacao-aceite-virtus.md)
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

# Especificacao vinculante do aceite — PMev Fase 7 (req_0ca3a3b552f6)

Virtus (lider Tier 1.5), 2026-12-14. Fontes: censo Argus req_1737ab143382, pre-mortem KW req_79dda447395e (PM-1..PM-5/H-KW19..23),
ETA Aeris req_c1c6f1d0579a. Entrega da cadeia: diff STAGED em worktree filho, sem commit/push.

## Identidade do bundle (proveniencia)
- bundle_sha256 (canonico, INTERNO): 0e64737125d343163fe08e2deccb1a694baf67e2ca13a98e8091d14e2bdd3d22
  (recomputo sort_keys excluindo bundle_sha256+generated_at+runtime_seconds, reproduzido pelo Argus).
- Fingerprint bruto do arquivo: 8867c32d2b74e3cdf44b2fed23b3c348562cbe87e18bb4805b08efe6eaaa4328 (53859 bytes) — declarado como fingerprint, NUNCA como bundle_sha256.
- Leitura POR REQUEST no handler (mesmo padrao do GET evidence, sem cache de modulo): bundle stale so entra se o arquivo mudar entre requests, e cada response carrega os dois hashes da leitura vigente.

## Mapeamento kappa/theta -> solver (solve_pmev_mfg_1d, engine/pmev_mfg_1d.py)
- kappa_by_regime (chave speed|format, 17 regimes) entra SOMENTE em: terminal concavity_beta (:192-200) e HJB alpha (:231) / survival_reward (:249-250), via parametro opcional novo de config/request com default None.
- theta_opt e GLOBAL 2d (H6 offline_kkt_oos=[-2.2907,-0.2177]) — NAO existe theta por regime no bundle. So entra se o chamador passar theta explicitamente; proveniencia theta_source="global_h6_offline_kkt_oos". Proibido rotular theta global como por-regime (PM-2b).
- Campos novos em Mfg1DConfig/Mfg1DRequest (core/game_theory_schemas.py:300-321) opcionais default None; prior=None => caminho bit-identico ao atual em todos os outputs numericos.
- Provenance do solver (:380-385) e response do handler ganham campos ADITIVOS obrigatorios em TODO caminho: prior_applied (bool), prior_reason (applied|not_requested|insufficient_cell_mass|insufficient_regime_actions|river_spr_locked_h4), regime (speed|format resolvido ou null), cell (speed|format|field ou null), mass_tourneys, regime_actions, bundle_sha256 (interno), bundle_fingerprint_raw, theta_source (null|global_h6_offline_kkt_oos).
- Dois gates SEPARADOS com campos separados (PM-5): gate_celula (massa speed|format|field >= 30 torneios, reusando MIN_TOURNEYS_CELL existente — Artifex le a constante real, nao duplica numero) E gate_regime (acoes do regime kappa >= 1000). Falha de qualquer um => fallback declarado com o motivo do gate que falhou; nunca booleano fundido.

## Travas (controles negativos obrigatorios)
- H4: com SPR river efetivo <= 1.5 (calculado dos inputs pre-prior, deterministicamente), o prior e RECUSADO por inteiro nesse solve (prior_applied=false, prior_reason=river_spr_locked_h4) — o canal rp_stack20->delta_rp do bridge fica bit-identico ON vs OFF por construcao, nao por coincidencia numerica.
- H8: nenhum campo de sizing e tocado pelo prior; teste novo asserta invariancia de sizing late/FT >=50% ON vs OFF na fixture.
- Teste novo hermetico tests/test_pmev_regime_prior_injection.py cobre: (a) regime forte (turbo|pko, massa/acoes altas na fixture) aplica kappa + proveniencia completa; (b) celula <30 torneios => fallback declarado; (c) regime <1000 acoes => fallback declarado; (d) river SPR<=1.5 prior ON == OFF bit-identico (numerico e delta_rp); (e) prior=None bit-identico ao baseline; (f) theta global so com proveniencia global_h6 explicita. Fixtures sinteticas pequenas (bundle dict/tmp file com hash interno recomputado no teste), sem rede/DB.

## Aceite (a)-(e) do despacho, operacionalizado
(a) massa>=limiar NAS DUAS dimensoes injeta kappa e declara proveniencia completa; (b) massa insuficiente OU regime fragil => fallback declarado com prior_reason, nunca silencioso (inclusive prior=None pedido); (c) river SPR<=1.5 recusa prior (d); (d) testes focados verdes + fronteira PMev relacionada sem regressao; (e) veredito Ars por item contra SHA interno, massas, travas H4/H8 e controle negativo (b).

## Fora desta fatia
Refazer H1/H3, anomalia hyper_turbo, UI/redesign, PRs dependabot, qualquer escrita fora de engine/pmev_mfg_1d.py + api/v1/handlers_pmev_frontier.py + core/game_theory_schemas.py (somente se o campo opcional exigir) + teste novo.
