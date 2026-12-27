---
id: registro-2026-12-27-orca-rl-hardening-e-residuais
tipo: registro
escopo:
  Hardening do ledger RL Orca (6 defeitos do VERDICT CHANGES_REQUESTED),
  mitigacao dos residuais declarados (gate HAC, EEXIST, digest Aeris, 401
  Chrysalis, lease de chat) e sincronizacao da frota de modelos
ecossistema: orca
autor: Tinsel Alpha Free <noreply@opencode.ai>
criado_em: "2026-12-27T13:03:00-03:00"
atualizado_em: "2026-12-27T13:03:00-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - governanca
caminhos:
  - scripts/ops/orca_rl.py
  - scripts/ops/orca_bridge.py
  - scripts/ops/autopoietic_daily_cycle.py
  - scripts/ops/compactar_revisoes_historicas.py
  - scripts/ops/record_gate.py
  - engine/chrysalis_bridge.py
  - tests/test_orca_rl.py
  - tests/test_autopoietic_hac.py
  - tests/test_chrysalis_bridge.py
  - tests/test_chrysalis_lifecycle.py
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - reports/REGISTRO-2026-12-27-orca-rl-hardening-e-residuais.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 1db27762
  session_id: ses-opencode-muse-site-1227-oij4zi
  condutor: Tinsel Alpha Free <noreply@opencode.ai>
  modelo: muse-ember-1.1-free
  veiculo: opencode
  tier: "1"
  supervisao: assistida
  data_das_medicoes: "2026-12-27"
verificado:
  - "Ledger real: 129 linhas seq0-128 contiguos e unicos; pesos e rewards com 0
    divergencias; 0 duplicatas (bot, request_id); 2 request_ids legitimos
    compartilhados entre bots."
  - "Automacoes heartbeat 449f875b (runs 155-159) e supervisor 1a44462c (runs
    8-12) em dispatch_failed por modelo inexistente
    opencode/subq-savant-1.4-free no bot Fio; apos reapontar o bot e fixar o
    modelo na automacao: heartbeat runs 160 e 161 completed, supervisor run 13
    completed."
  - "Automacao Aeris 2095febe runs 17-20 dispatch_failed com os mesmos dois
    erros literais; apos bot set para o perfil fleet: run 21 completed (coleta
    diaria executada e gravada na casa do Aeris)."
  - "Frota sincronizada pelo perfil optimized (apply-fleet-models): 8/8 bots com
    modelo e effort aplicados e validados pelo host Orca."
  - "Suite Python integral verde (suite_verde, arvore registrada) e HAC real
    (autopoietic_daily_cycle.evaluate_admissibility_gates, tests_ok=True da
    suite verde) com passed=True e reasons vazios; criterio RL: valid=19/20,
    null_rate=0.05, legado pre-B2=49 visivel, pre_b2_ate_seq=86."
  - "Chrysalis: token ausente em ambiente e registro (len 0); get_health ONLINE
    degradado via /v1/health ao vivo, sem traceback; log dev-backend continha
    1716 ocorrencias de Erro HTTP 401."
nao_verificado:
  - "EEXIST mkdir do OpenCode 2 (retryableStartFailure em rajadas de catch-up):
    nao reproduziu nos runs manuais 160, 161, 13 e 21; mitigado (grace do
    heartbeat 720->120 min e modelo fixado por automacao), nao eliminado na
    origem upstream -- monitorar runs agendados."
  - "Lacunas do digest Aeris de 12-23 a 12-26: irreversiveis sem fabricacao
    retroativa (o prompt da coleta veda reescrita retroativa); causa era a mesma
    do modelo, resolvida para os proximos runs."
  - "CHRYSALIS_API_TOKEN ausente: contagem real de apps segue indisponivel ate o
    Tier 0 provisionar o token no registro do Windows; o servico segue ONLINE
    degradado declarado, sem spam de log."
pendencias: []
pendencias_resolvidas: []
---

# Registro — 2026-12-27 (Hardening orca_rl, residuais e sincronia da frota)

## Contexto

Tres reports convergiram: (1) heartbeat/supervisor do Fio em `dispatch_failed`
sem conseguir emitir alerta; (2) snapshot de telemetria com inbox congelada e
ledger parado desde 12-22; (3) `VERDICT: CHANGES_REQUESTED` sobre o ledger RL
com 6 defeitos e 3 minors. Este registro cobre a correcao dos defeitos e a
mitigacao dos residuais que a primeira passada declarou abertos.

## Defeitos do VERDICT — correcao

1. **Race de sequence**: `record_rl_event` aloca sequence, checa idempotencia e
   anexa na mesma secao critica (lock por handle); `recorded_at` grava o
   instante do append (o `timestamp` do chamador era identico em seq120-125).
2. **Codura de `actual_s`**: `chat_send_to_bot` e `chat_fanout` (origem dos 18
   `stamp_unavailable` recentes) agora selam no envio e lavram no reply com
   duracao medida, como o `dispatch_to_bot`; eta invalido e recusado antes de
   qualquer efeito tambem nesse caminho.
3. **Leitor quebra com linha corrompida**: leitura JSONL tolerante unica
   (`parse_jsonl_text`), `strict=True` para diagnostico,
   `quarantine_corrupt_lines()` extrai o bruto para `.corrupt.jsonl` sem
   reescrever o ledger, e o append fecha linha rasgada antes de anexar.
   `rl-status` expoe `corrupt_lines`.
4. **`--not-verified-declared` no-op**: `BooleanOptionalAction`;
   `--no-not-verified-declared` existe e rebaixa `evidence_rigor` (0.7->0.4
   medido em teste).
5. **Rotacao sem lock**: rotacao in-place dos selos sob o mesmo lock do append;
   `os.replace` eliminado (sharing violation no Windows).
6. **Sem idempotencia**: guarda por `(bot, request_id)` na lavra; repeticao
   devolve a linha existente sem anexar nem duplicar contagens. Mesmo
   `request_id` em bots diferentes segue hop legitimo.
7. **Minors**: `--origin` default da CLI -> `opencode` (defaults de biblioteca
   inalterados; chamador programatico declara o condutor); `locked_append`
   publico substitui o import privado em `compactar_revisoes_historicas.py` e
   `record_gate.py`.

## Residuais mitigados

- **Gate `orca_rl_incomplete`**: a janela de 20 agora mede a era B2. Linhas
  `actual_s` nulo sem motivo anteriores a primeira linha que declara
  `actual_unknown_reason` (seq86 no ledger real) sao legado pre-B2 — o campo nem
  existia quando foram lavradas e o recorder atual as rejeita. Elas saem do
  denominador mas seguem visiveis (`legado_sem_motivo=49`); linha pos-B2 sem
  motivo continua bloqueando (teste dedicado). Sem backfill: nenhuma duracao foi
  inventada. HAC real: `passed=True`.
- **EEXIST**: grace do heartbeat 720->120 min (catch-up velho nao executa mais
  em rajada) e modelo fixado por automacao (heartbeat/supervisor:
  `opencode/muse-ember-1.1-free`; coleta Aeris:
  `opencode/deepseek-v4.1-flash-free`). Runs manuais apos as mudancas: 161, 21
  completed. A corrida de startup do OpenCode 2 permanece upstream; fica o
  monitoramento pelos runs agendados.
- **Digest Aeris 12-23..26**: mesma causa raiz (modelo do bot); runs 17-20
  falharam com os mesmos literais. Bot sincronizado e run 21 completed. As
  quatro lacunas passadas nao foram reescritas.
- **Lease do chat**: `chat_send_to_bot` devolve o lease no fecho sincrono e na
  excecao de transporte; com `wait=0` o lease fica com quem fecha (`chat_fanout`
  devolve apos a espera e a lavra).
- **401 Chrysalis**: sem token, `get_health` sonda direto `/v1/health` (online
  degradado) e so tenta o ensure se a sonda publica falhar; `401` em
  `api_request` vira `warning` sem traceback. O token segue ausente de
  ambiente/registro — provisionamento e do Tier 0, nunca por chat.

## Validacao

- `tests/test_orca_rl.py`, `tests/test_autopoietic_hac.py`,
  `tests/test_chrysalis_bridge.py`, `tests/test_chrysalis_lifecycle.py`,
  `tests/test_chrysalis_fastapi.py`, `tests/test_sprint4_ledger_and_hac.py` e
  `tests/test_orca_watch_child.py` verdes; suite integral (`suite_verde.py`)
  verde e registrada para a arvore.
- Smoke CLI: `rl-status` real = 129 eventos, 0 linhas corrompidas; `rl-record`
  duplicado em ledger temporario = 1 linha.
- Ruff check/format limpos nos arquivos tocados.

## Nao verificado / residual honesto

- Proximos runs agendados sao a prova continua do EEXIST; ate la, mitigado e
  monitorado, nao eliminado.
- Token Chrysalis: sem ele nao ha contagem real de apps.
- `chat_fanout` em caminho de excecao durante a espera externa segue com o lease
  ate o TTL (comportamento preexistente, fora do VERDICT).
