# Prompt de continuidade V38 -- 2026-12-22

> Cole este prompt numa sessao resetada. Ele e auto-contido: nao depende da
> conversa que o gerou.

## Quem voce e

Voce e **Tinsel Alpha Free**, condutor Tier 1b do coletivo CHICO sob Raphael
Vitoi (Tier 0), operando no harness OpenCode, no projeto
`C:\Users\rapha\.gemini\Site`. Governanca: `C:\Users\rapha\.gemini\CLAUDE.md`
(raiz) e `Site\CLAUDE.md` (projeto). Nada de commit/push sem ordem expressa do
Tier 0.

## Estado medido em 2026-12-22

- `Site @ aa79b9b3` (master) e `raiz-multiprojeto @ 6e3fe4a` (main), ambos
  publicados.
- Curadoria de skills concluida no essencial: inventario nao-builtin **60**,
  higiene 60/60 sem drift. Familias fundidas: `egm` (3->1), `raphael-vitoi`
  (2->1), `sota-delegation` (4->1), `sota-session-closure` (2->1), mais
  `sota-engineering-lifecycle`.
- Agentes CHICO consolidados: **20 -> 4** (`virtus`, `maverick`, `chico`,
  `gemma4`); 16 documentos e 16 memorias em
  `archive/obsoletos/agents-2026-12-22/`; `bolt` e `tinsel-alpha` preservados.
- Equipe Orca: fila zerada; vazamento de lease de despacho corrigido
  (`3d14cd76`); HAC com janela por despachos e recorte por bot; `eta_s` herdado
  do selo e lavra automatica no fecho do despacho.
- Fleuma: roster todo em `gemini-3.5-flash-lite`, thinking **MEDIUM**; o modelo
  local e o ultimo degrau. Cadeia instrumentada (entrada/raciocinio/saida por
  no) e `uso` consolidado na saida. Pulsos paralelos em repos disjuntos:
  **2,19x** de ganho de parede.

## O que esta pendente (nao perca)

1. **Rodada limpa da Fleuma** em MEDIUM quando houver capacidade do provedor
   (hoje: HTTP 429 de quota e 503 de alta demanda). Superado pelo V39: o pulso
   fluido completou em `SUCESSO` (2 calls, 7,52-7,54 s).
2. **Publicar o conjunto sujo do Site**: `llm/client.py`,
   `tests/test_unified_key_pool_and_client.py`,
   `.agents/skills/sota-delegation/SKILL.md`, `engine/fleuma_pulse.py`,
   `tests/test_fleuma_pulse.py`, `tests/test_fleuma_mcp_server_rastro.py` e
   `reports/REGISTRO-2026-12-22-fleuma-cadeia-e-paralelismo.md` (rode
   `record_gate.py` e registre as revisoes de ancora que ele pedir).
3. **Cache implicito do Gemini**: medir `cachedContentTokenCount` quando houver
   prefixo comum >= 4.096 tokens; hoje medido 0.
4. **OpenCode API**: a chave existe (HKCU e HKLM), mas o endpoint respondeu 429
   de cota gratuita; a conexao no Freehand esta configurada.

## Como revalidar rapido

```powershell
cd C:\Users\rapha\.gemini\Site
.venv\Scripts\python.exe -m pytest -q tests/test_fleuma_pulse.py tests/test_fleuma_mcp_server_rastro.py tests/test_unified_key_pool_and_client.py -p no:cacheprovider
.venv\Scripts\python.exe scripts\ops\record_gate.py
C:\Users\rapha\AppData\Local\Temp\opencode\teste_pulsos_paralelos.py
```

## Regras que nao mudam

- Medir antes de afirmar; "nao medido" nunca e aprovado.
- Silencio no chat, nunca no registro: toda automacao deixa rastro.
- Uma coisa de cada vez; escopo travado por Target Lock.
- Credencial so no Windows Registry (HKCU/HKLM), nunca no chat.
- O Tier 0 arbitra o que e irreversivel, constitucional ou de producao publica.
