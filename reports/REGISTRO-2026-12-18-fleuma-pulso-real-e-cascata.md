---
id: registro-2026-12-18-fleuma-pulso-real-e-cascata
tipo: registro
escopo:
  "Site -- primeiro pulso real da Equipe Fleuma pelo bot Phlegma no Nod:
  hardening da cascata LLM (thinking local e nivel Gemini), allowlist de prova
  no CLI, setup idempotente do bot e elevacao de dependencias"
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-18T06:45:00-03:00"
classes:
  - interno
  - medido
verificado:
  - "39 passed em tests/test_fleuma_pulse.py, tests/test_fleuma_bridge.py,
    tests/test_fleuma_nod_setup.py e tests/test_unified_key_pool_and_client.py;
    ruff check e ruff format --check limpos nos 6 arquivos Python tocados"
  - "pulso real SUCESSO via ponte (CLI allowlist): 28301.5 ms, 1 arquivo, seis
    nos, prova pytest exit 0, rolled_back false"
  - "pulso real SUCESSO via ponte (setup do bot): 21308.2 ms, 1 arquivo, seis
    nos, prova 11 passed, rolled_back false"
  - "bot Phlegma no Nod: ensure_phlegma_bot convergiu ao vivo -- check PENDENTE,
    apply APLICADO, check pos-apply CONVERGIDO"
  - "bot Phlegma executou pulsos reais pelo MCP fleuma-bridge e entregou handoff
    automatico em todos os turnos, escalando sem repetir o pulso quando o
    veredito foi FALHOU"
  - "medido no prompt real de Scintilla (12,5k chars): qwen3.5:4b com think
    desligado 13,7-14,3 s; com o default devolveu content vazio (thinking_len
    227); gemini-3.5-flash-lite 3,5-6,4 s; gemini-3.8-flash rejeita minimal
    (HTTP 400) e estourou 25 s no default e no low"
nao_verificado:
  - "nenhum pulso disparado pelo bot terminou SUCESSO: as tentativas pelo Nod
    falharam por timeout do tier local (15 s), HTTP 503 do Gemini ou truncamento
    de JSON do Cauter; os dois SUCESSO acima rodaram pela mesma ponte via
    condutor"
  - CI remoto apos o push nao foi observado nesta sessao; push sera verificado
    por igualdade HEAD local == origin
  - "suite integral do Site: selada pelo pre-commit (suite_verde.py); a medicao
    focada desta sessao foi 39 passed"
  - avaliacao de impacto de sessao nao foi recalculada (skill arquivada em
    archive/nexus_v8)
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  interpretador: .venv/Scripts/python.exe 3.15.3
  pytest: 9.2.0
  harness: OpenCode
  modelo: tinsel-alpha-free
  suite_medida: Site/tests focados (39 passed)
  medido_em: "2026-12-18T06:45:00-03:00"
---

# Registro -- pulso Fleuma real pelo Nod e hardening da cascata (2026-12-18)

## Objetivo

Fechar o ciclo casa/braco da Equipe Fleuma: o bot lider `Phlegma` no Nod dispara
um pulso real pela ponte MCP, recebe o devolutorio e entrega o handoff
automaticamente ao dono. No caminho, corrigir as causas de falha dos tiers de
LLM e deixar o setup da casa idempotente e testado.

## O que mudou

- `llm/client.py`: tier local passa a enviar `think: false` ao Ollama (o
  `qwen3.5` gastava o teto de tokens em raciocinio e devolvia `content` vazio) e
  ganha teto de 6 s dentro da cascata (`LOCAL_TIER_MAX_S`), para nao consumir o
  no inteiro e impedir a tentativa do Gemini. O Gemini 3.x passa a declarar
  `thinkingLevel: low` (`gemini-3.5-flash-lite` e `gemini-3.8-flash`), unico
  nivel explicito aceito pelos dois modelos.
- `scripts/ops/fleuma_pulse.py`: o CLI passa a validar `--proof-cmd` com
  `engine.fleuma_bridge.validate_proof_argv` usando o `--repo`, tratando
  `BridgePolicyError` como contrato invalido (exit 4). Antes, o CLI aceitava
  `bash -c` enquanto a ponte recusava -- bypass fechado com teste de regressao.
- `scripts/ops/fleuma_nod_setup.py`: nova `ensure_phlegma_bot` com constantes
  `PHLEGMA_JOB`/`PHLEGMA_INSTRUCTIONS`, incluida em `run_setup`; converge o bot
  existente por `PATCH /api/bots/:id` somente com job e instructions, sem tocar
  nome, avatar ou modelo, e reporta `ausente` quando o bot nao existe.
- Dependencias elevadas nesta sessao: `fastapi 0.168.3`, `ruff 0.17.8`,
  `openai 3.73.0`, `@typescript/native` -> `npm:typescript@^7.1.2`, `ws 8.23.3`,
  `markdownlint-cli2 0.25.0`; `tenacity` mantido em `>=9.1.4` porque
  `google-genai` exige `<9.2.0`.
- Memoria do condutor consolidada (`MEMORY.md` 1282 -> 1219 linhas; `NOTEPAD.md`
  382 -> 64 linhas), com backups `*.bak-20261218-pre-poda`.

## Protocolo de handoff do bot Phlegma

Ao final de todo pulso -- sucesso, fragil, falha ou demora -- o bot entrega ao
dono, sem que ele precise pedir:

1. `verdict` Tri-State: `SUCESSO` / `FRAGIL` / `FALHOU`;
2. `mudou`: arquivos efetivamente alterados;
3. `verificado`: o que a prova deterministica cobriu;
4. `nao verificado`: lacunas declaradas (fora do Target Lock, rollback, prova
   nao executada);
5. `resta`: o que segue aberto e para onde escalar;
6. `cinza_fertil`: aprendizado estrutural e arquivo sugerido;
7. `rolled_back`: se a incisao foi revertida.

Em `FRAGIL`/`FALHOU` o bot escala para a Equipe Orca (Azul) ou Tier 1 e nao
dispara um segundo pulso sem ordem.

## Evidencia medida

- Pulsos reais via ponte: `SUCESSO` em 28,3 s (CLI allowlist) e em 21,3 s (setup
  do bot), seis nos em ambos, prova verde e `rolled_back=false`.
- Bot no Nod: pulsos reais executados pelo MCP `fleuma-bridge`; handoff entregue
  em todos os turnos. As tentativas pelo bot retornaram `FALHOU` por
  disponibilidade da cascata (timeout local de 15 s; Gemini 503; JSON truncado
  do Cauter), nunca por violacao de contrato ou de Target Lock.
- Nod ao vivo: `fleuma_nod_setup.py --check` -> PENDENTE; `--apply` -> APLICADO;
  `--check` -> CONVERGIDO para conexao MCP, skill e bot.

## Limites

O caminho bot -> Nod -> gateway -> ponte esta provado ponta a ponta para
ferramenta e handoff; a incisao bem sucedida pelo bot ainda depende da
disponibilidade dos tiers e do modelo do bot (Nemotron free). Enquanto isso, o
condutor usa a mesma ponte com fast-fail local para fechar as incisoes.

## Arquivos

`llm/client.py`, `scripts/ops/fleuma_pulse.py`,
`scripts/ops/fleuma_nod_setup.py`, `tests/test_fleuma_bridge.py`,
`tests/test_fleuma_nod_setup.py`, `tests/test_unified_key_pool_and_client.py`,
`reports/REGISTRO-2026-12-18-fleuma-pulso-real-e-cascata.md`,
`reports/HANDOFF-2026-12-18-fleuma-pulso-real-e-cascata.md`.
