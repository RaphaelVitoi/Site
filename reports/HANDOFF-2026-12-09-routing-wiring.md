---
id: handoff-2026-12-09-routing-wiring
tipo: handoff
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-09T20:51:39-03:00
commit: bef8fcf1
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-09
verificado:
  - "auditoria completa de routing e wiring executada e aprovada pelo Tier 0 (55
    paginas, 39 APIs virando 37 apos arquivamentos, ~55 endpoints Nexus, 30
    capacidades de engines)"
  - "paridade de rotas verde e fortalecida com prova por mutacao (fantasma
    reprovado, restore byte-exato): node
    frontend/scripts/check-routes-parity.mjs exit 0"
  - "jest frontend integral: 144 suites, 899 testes aprovados, exit 0"
  - "pytest escopado: 169 aprovados nos arquivos tocados; record_index 54/54;
    cwv_gate_truthfulness 28/28"
  - "suite canonica scripts/ops/suite_verde.py exit 0 com skips ambientais
    declarados (perfil CDP Measure ausente, nexus_core_rust e quantum_tensor nao
    compilados)"
  - "tsc --build exit 0; eslint frontend exit 0; knip exit 0 sem achados; ruff
    check e format limpos nos 33 arquivos .py do stage"
  - "gate CWV de 5 fases exit 0 FRAGIL com 1 warning declarado (Fase 1 medida no
    perfil fallback :9223, nao no Measure :9226)"
  - "record_anchor_gate aprovado: ancoras integras nos arquivos em stage"
  - "tools.yaml validado no binario Toolbox real: initialize MCP ok, 1 source, 3
    tools SELECT sobre o Prisma"
  - "chrysalis E2E real: ensure spawnou o binario 1.0.6, health ONLINE degradado
    via /v1/health, validate-plan com revision e undo_id reais"
  - "probes pos-restart: Nexus :17042 UP, Laya :8192 UP, Next :3000 health com
    backend reachable, Chrysalis :8788/v1/health 200 ok true"
nao_verificado:
  - "build de producao Next e comportamento em Cloud Run (probes foram no host
    local do autor)"
  - "contagem real de apps Chrysalis sem CHRYSALIS_API_TOKEN configurado no host"
  - "consumidores MCP fora do repo (gateway :8933, nucleo compartilhado) das
    rotas Python sem proxy Next"
  - "plugins/*.json (consumidor nao medido)"
  - "CI remoto apos o push (gate local nao e CI)"
supersede: null
referencias_nao_resolviveis:
  - scripts/ops/avaliar_impacto_sessao.py
---

# HANDOFF — Auditoria de routing/wiring, correcoes integradas e Chrysalis ligado

**Condutor:** Tinsel Alpha Free `[Tier 1]` — modelo `tinsel-alpha-free`, veículo
`opencode`, supervisão assistida, sessão `ses_da31c10c6ffeG6aDZblVkUKt1Z`  
**Tier 0:** Raphael Vitoi (auditoria pedida, correções aprovadas em duas ordens
expressas nesta sessão: "Recomendações aprovadas…" e "Aprovado. Faça-o útil,
otimizado e adaptado.", seguidas de revisão + handoff + commit + push
condicionados a gate)  
**Base:** `master @ bef8fcf1` (sincronizado com `origin/master` ao abrir a
rodada)  
**Relato completo:** `reports/AUDITORIA-2026-12-09-routing-wiring.md` (§1–§10
achados; §11 correções; §12 Chrysalis)

## Completed

- Auditoria completa de routing/wiring (inventário executável, knip, probes,
  grafo de imports) com relatório §1–§10.
- **Honestidade:** `InsolvencyMatrix` sem dado fabricado (estados vazia/
  calculando); `PredictiveProfilePanel` declara sem-sessão/sem-modelo.
- **Escopo em 4 tiers declarados** no `ROUTES.md` + gate no `proxy.ts` (laya e
  engine-capabilities no tier operador), sitemap sem `/templo*`, Header/Footer
  gateados por sessão, bayesian com fonte única + zod.
- **Arquivamentos com ponteiro** (`archive/auditoria-routing-2026-12-09/` com
  README de restauração): `/api/og`, laya bare, barrel
  `archive/auditoria-routing-2026-12-09/frontend/lib-index.ts`, 12 renames
  `git mv` preservando história; excisões mortas provadas.
- **Integrações:** Toy Games vivo no artigo; Matrix-Free com WASM opt-in;
  DeepStack/Rebel/Claudico na allowlist canonical + Frontier (fallbacks locais
  rotulados); `speculativeSolve` corrigido (2 bugs de contrato) e integrado ao
  Templo Laya; heurística Laya unificada na lib; formulário `validate-plan` no
  painel Chrysalis (+ testes dos 2 painéis sem cobertura).
- **Fontes ligadas:** `Lesson` no loader de aulas; quiz Prisma+fixture fundidos
  (banco offline degrada); `IcmScenario` publicado no Atlas;
  `VitoiPerspectiveMetric` lido no analytics; `PmevBenchmarkStudy` sincronizado
  ao schema Prisma e lido no benchmark; parser preditivo único
  (`frontend/src/lib/server/predictive-profile.ts`).
- **hm2→κ:** `scripts/validation/calibrar_kappa_hm2.py` mediu 60.000 mãos de
  torneio (VPIP 24,43%, agressão 0,4932) → κ=0,8068 em
  `data/kappa_calibration.json` (baseline declarada como premissa), consumido
  pelos toggles de PmLens/Perspective com proveniência na tela.
- **Chrysalis ligado:** lifecycle idempotente no Nexus (kickoff no startup
  - lazy no health, cooldown anti-spam, loopback-only,
    `CHRYSALIS_AUTOSTART=false` desliga) e saúde em duas camadas (`/v1/health`
    público degradado declarado; `/v1/apps` com `CHRYSALIS_API_TOKEN` opcional
    via Bearer). Serviço no ar ao fim da rodada. Fronteira AGPL intacta
    (HTTP-only, zero código copiado).
- **Acessórios:** `tools.yaml` populado e validado no binário real; catálogo de
  scripts regenerado por gerador persistente (18/160 com cobertura honesta);
  selos de status em 17 motores test-only/pesquisa; paridade fortalecida (token
  exato, anti-fantasma, contagens, permanentes) provada por mutação com restore
  byte-exato; subset FontAwesome regenerado (`fa-chart-area`).

## In Progress

- Nenhum pacote aberto. Commit desta rodada (assinatura do condutor) e push
  subsequente executados logo após este registro, sob a ordem "revise, corrija,
  otimize, melhore, envelope, valide" do Tier 0.

## Blocked / Failed

- `suite_verde.py`: verde com skips ambientais declarados (perfil CDP Measure
  `:9226` ausente; `nexus_core_rust`/`quantum_tensor` não compilados) e
  **marcador não gravado** por 1 arquivo untracked de runtime
  (`data/vegaml_gold_memory-rag.jsonl`, 1769 bytes, artefato runtime/teste fora
  do commit por desenho).
- Gate CWV: exit 0 **FRÁGIL** — Fase 1 medida no perfil fallback `:9223` (o gate
  declara não equivaler ao Measure `:9226`); CVE/SRI/higiene PASS integrais.
- Instância Nexus em execução só assume o kickoff Chrysalis no próximo restart
  natural (processo do autor não foi tocado nesta sessão).

## Key Decisions

- Namespace `/api/sota/*` bipartido resolvido por **declaração de tiers** (não
  por trancar a computação pública que o simulador público usa): cálculo puro
  sem estado/segredo é público-computacional; dado de operador é tier operador
  no proxy.
- Barrel `archive/auditoria-routing-2026-12-09/frontend/lib-index.ts` arquivado
  (não "integrado"): zero importadores runtime medidos; mantê-lo como entry do
  knip mascarava exports mortos.
- Quiz funde banco+fixture com **banco primeiro** (nada publicado se perde;
  fixture deduplicada sai) em vez de trocar a fonte e encolher o quiz.
- κ derivado com **baseline declarada como premissa** no JSON: contagens são
  medidas, a derivação é modelo nomeado — nunca misturados.
- Chrysalis: lifecycle gerencia **só o processo**; token de conta só via
  env/registro (`CHRYSALIS_API_TOKEN`), nunca lendo o arquivo de credencial do
  serviço.
- **Persistence-type-changes:** `PmevBenchmarkStudy` adicionado ao
  `schema.prisma` sincronizando tabela já existente no SQLite local (sem
  migração de dados; `prisma validate` + `generate` ok);
  `data/kappa_calibration.json` novo (artefato versionado de medição);
  `tools.yaml` ganha source sqlite read-only; `.gitignore` ganha `queue/`.

## Impacto da sessão (avaliador agnóstico, proxies declarados)

`scripts/ops/avaliar_impacto_sessao.py --markdown` (janela 12h do avaliador, não
só esta sessão — baseline de commits anteriores incluída):

| Dimensão                     |  Antes | Depois | Direção  | Peso |
| :--------------------------- | -----: | -----: | :------- | ---: |
| pendências abertas           |    0.0 |    0.0 | estável  |    3 |
| economia de tokens MCP       | 40.56% | 40.56% | estável  |    2 |
| latência S1 (ms)             | 0.0769 | 0.0693 | melhorou |    2 |
| TTFB (ms, artefato anterior) |  82.01 | 115.98 | piorou   |    2 |
| resolução de tarefas         | 100.0% | 100.0% | estável  |    1 |

Pools OpenRouter (do mesmo avaliador): **32 chaves, 32 ativas, score 80.0** (T1:
5, T2: 10, T3: 5, T4: 12; 0 bloqueadas, 0 revogadas). ROI qualitativo do
avaliador: **0.0 NEUTRO** (fórmula sobre a janela ampla; proxies declarados, não
causais — a entrega desta sessão entra pela próxima janela). CWV do artefato
anterior do avaliador (LCP 416.4ms/CLS 0/axe 0) diverge do gate de hoje (exit 0
FRÁGIL, perfil fallback) — prevalece o gate fresco acima.

## Evidence (comando → saída literal, exit codes reais)

```text
node frontend/scripts/check-routes-parity.mjs
  ✓ Paridade OK: 55 páginas + 37 APIs + 13 redirects + catálogo 29 artigos (28 físicos) + Next ^16.5.0   EXIT 0
npm --workspace frontend run test
  Test Suites: 144 passed, 144 total · Tests: 899 passed, 899 total   EXIT 0
python -m pytest (escopo: cli_nexus, desambiguacao, engines selados, PMev)
  169 passed   EXIT 0
python -m pytest tests/test_record_index.py   → 54 passed   EXIT 0
python -m pytest tests/test_cwv_gate_truthfulness.py → 28 passed   EXIT 0
python scripts/ops/suite_verde.py        → [SUITE] verde ... EXIT 0 (skips declarados)
npm run typecheck                        → tsc --build, EXIT 0
npm --workspace frontend run lint        → eslint ., EXIT 0
npx knip (frontend/)                     → sem achados, EXIT 0
pwsh scripts/ops/cwv_gate.ps1            → Errors 0, Warnings 1 (perfil), EXIT 0
pwsh scripts/ops/record_anchor_gate.ps1  → APROVADO (110 arquivos em stage à época), EXIT 0
curl :8788/v1/health                     → {"ok":true,"version":"1.0.6",...} 200
curl :17042/api/v1/chrysalis/health      → 401 sem token (gate correto); :17042/health 200
toolbox.exe --config=tools.yaml --stdio  → initialize ok, 1 source, 3 tools
```

## Calibração §8.3

Nenhum score fornecido pelo Tier 0 nesta sessão — **sem evento de feedback
criado** (nunca inventar nota). O avaliador registra portão com 3 sessões
elegíveis no lastro (quorum atingido); a calibração formal segue aguardando
arbitragem presencial do Tier 0.

## Próximo passo

1. Commit assinado desta rodada + push (executados em sequência a este registro,
   sob a ordem expressa do Tier 0).
2. Opcional do operador: definir `CHRYSALIS_API_TOKEN` (HKCU) para a contagem
   real de apps Chrysalis no painel.
3. Na próxima janela de manutenção: rodar o gate CWV com o perfil Measure
   `:9226` ativo para certificação em paridade plena.
