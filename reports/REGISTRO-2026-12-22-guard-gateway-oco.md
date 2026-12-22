---
id: registro-2026-12-22-guard-gateway-oco
tipo: registro
escopo:
  Guard que detecta e repara a instancia oca do gateway MCP compartilhado
  (:8933)
ecossistema: site
autor: Tinsel Alpha Free <noreply@opencode.ai>
criado_em: "2026-12-22T09:58:00-03:00"
atualizado_em: "2026-12-22T09:58:00-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - governanca
caminhos:
  - scripts/ops/guard_gateway_oco.py
  - tests/test_guard_gateway_oco.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 994a6a18
  session_id: ses_d62c41f48ffejmm5HilfW641bu
  condutor: Tinsel Alpha Free <noreply@opencode.ai>
  modelo: tinsel-alpha-free
  veiculo: opencode
  tier: "1"
  supervisao: assistida
  data_das_medicoes: "2026-12-22"
verificado:
  - "Medicao de 2026-12-22: o gateway servia icm-skills-router como configured
    no /status mas com tools/list vazio e tools/call isError vazio; o canario
    marcou quarentena_auto e degradou roteamento_skills_icm."
  - "Mesmo script e venv iniciados limpos por stdio (14-15 tools) e sob ambiente
    minimo; o defeito era da instancia filha do gateway, nao do codigo."
  - "Reparo manual: Stop-Process do PID da porta 8933 + Start-ScheduledTask
    SOTA_Shared_MCP_Gateway; apos o restart o gateway serviu 15 tools e
    icm_skills_index respondeu."
  - "guard_gateway_oco.py read-only executado: 7 servidores, 95 tools, 0 ocos, 0
    inacessiveis (exit 0)."
  - "pytest tests/test_guard_gateway_oco.py: 11 passed (SSE multi-evento, capability
    ausente nao e oco, sem resposta a tools/list e inacessivel, recusa sem gateway
    vivo, ordem /End->/Run, rastro JSONL); tests/test_orca_rl.py 36 passed (inclui
    recusa de eta_s invalido no dispatch e no mailbox antes de trava/lease);
    ruff check/format e pyright limpos."
nao_verificado:
  - "Caminho de reparo real (--reparar com servidor oco) nao exercitado
    end-to-end: o gateway esta saudavel desde o restart; a logica pura e coberta
    por teste."
  - "Causa raiz da instancia oca nao provada; o log do boot 2026-12-22 06:48
    mostra duas tentativas concorrentes de subir o gateway, mas a tarefa
    SOTA_Ecosystem_AutoStart terminou com LastTaskResult 0."
pendencias: []
pendencias_resolvidas: []
---

# Guard da instância oca do gateway MCP (:8933) — 2026-12-22

## O que motivou

Em 2026-12-22 o gateway respondia `/status` com `icm-skills-router: configured`,
mas a instância filha devolvia `tools/list` vazio e todo `tools/call` voltava
`isError` sem texto. O canário MCP classificou como falha, entrou em
`quarentena_auto` e a capacidade `roteamento_skills_icm` ficou degradada. O
`Repair-SharedMcpGateway.ps1` não via nada, porque conta servidores
**presentes** no `/status`, não servidores que **respondem**.

## O que o guard faz

`scripts/ops/guard_gateway_oco.py` sonda cada servidor do gateway (`initialize`
→ `notifications/initialized` → `tools/list` → `DELETE` da sessão) e classifica
`ok`, `oco` (declara a capability `tools` e nao lista nenhuma) ou `inacessivel`
-- servidor de resources/prompts apenas e `ok`. O parser SSE casa a resposta
pelo `id` pedido e ignora keep-alive. Com `--reparar` ele reinicia a tarefa
`SOTA_Shared_MCP_Gateway` pelo proprio agendador (`/End` -> espera a porta
fechar -> `/Run` -> aquecimento de 8 s) **apenas** quando:

- há servidor oco, e
- o gateway responde ao `/status` e nenhum servidor está inacessível, e
- passou mais de 1 hora desde a última TENTATIVA de reparo
  (`data/hm2/orca_gateway_guard.json`) -- falha de reparo também resfria, para
  não virar loop de reinício.

Servidores em quarentena declarada pelo núcleo são ignorados. Estado e resumo
ficam em `data/hm2/` (ignorado pelo git); o relatório por servidor sai em stdout
ou `--json`.

Toda execução deixa rastro explícito em `data/hm2/orca_gateway_guard.jsonl` (uma
linha JSONL com ts, servidores, tools, ocos, inacessíveis, decisão/motivo/resultado
do reparo e exit) e no stdout: arbitragem do Tier 0 de 2026-12-22 de que nenhuma
automação opera em silêncio. O mesmo rastro foi imposto aos prompts das automações
Orca do Fio (heartbeat, dead-man) e da Aeris (coleta diária).

## Supressores

Os `# noqa: S310` cobrem `urllib` sobre URLs montadas a partir do núcleo
(loopback `127.0.0.1:8933`, esquema fixo `http://`); o `# noqa: S603,S607` cobre
o `schtasks /Run` com argumentos em lista explícita, sem `shell=True`.
