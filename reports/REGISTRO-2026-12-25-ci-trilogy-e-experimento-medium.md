---
id: registro-2026-12-25-ci-trilogy-e-experimento-medium
tipo: registro
escopo: "Correcao do P0 de CI Python em test_trilogy_hooks_wiring.py e encerramento de pend-2026-12-22-medio-experimento com rodada limpa V39 MEDIUM."
ecossistema: nexus-sota
autor: Gemini 4 Helium <noreply@google.com>
criado_em: "2026-12-25T22:22:00-03:00"
atualizado_em: "2026-12-25T22:22:00-03:00"
classes:
  - interno
  - medido
  - registro
caminhos:
  - tests/test_trilogy_hooks_wiring.py
  - reports/experimento-v39-thinking-level-2026-12-25.jsonl
  - reports/REGISTRO-2026-12-25-ci-trilogy-e-experimento-medium.md
verificado:
  - "Causa raiz do CI vermelho em a11e9262/531478bf/98155b3c confirmada via gh run view 51875432624 --log-failed: AssertionError hooks.json ausente em /home/runner/work/Site/config/hooks.json (Python 3.12, 3.13 e 3.15)."
  - "test_trilogy_hooks_wiring.py corrigido com skip condicional em checkout isolado (sem config/hooks.json nem nucleo/) + novo teste deterministico isolado do schema trilogy-tier1; 5/5 passed e ruff limpo."
  - "Rodada limpa do pulso Fleuma V39 em MEDIUM (gemini-3.5-flash-lite, budget 60s): verdict=SUCESSO, A=0.95, 14699.7 ms, 2 http_calls, reparo=0, rolled_back=false, tokens entrada=3488/saida=696/pensamento=1878/cache=0, prova pytest exit 0 (reports/experimento-v39-thinking-level-2026-12-25.jsonl)."
  - "Estado real de data/orca_rl_ledger.jsonl medido via _evaluate_orca_rl_ledger: valid=9/20 despachos reais (null_rate=0.55 vs max=0.20, min=10), lavra_manual=18 excluida, ledger_total=129, ledger_valid=44; zero eventos sinteticos inseridos."
nao_verificado:
  - "A janela HAC de orca_rl_ledger.jsonl depende de >=7 novos despachos reais de bots Orca com selo para cruzar valid>=10 e null_rate<=0.20 organicamente."
  - "A comparacao estatistica multi-rodada (N=10 low vs medium) nao foi executada; esta rodada unica valida operacao limpa de MEDIUM em 14.7s sem truncamento e recomenda manter MEDIUM apenas sob arbitragem Tier 0 ou ampliar N quando houver margem."
pendencias: []
pendencias_resolvidas:
  - pend-2026-12-22-medio-experimento
---

# Registro — 2026-12-25 (Fix CI P0 `trilogy_hooks_wiring` + Experimento V39 `MEDIUM`)

## 1. CI Python (`tests/test_trilogy_hooks_wiring.py`)

- **Falha real confirmada (`gh run view 51875432624 --log-failed`):** nas versões Python `3.12`, `3.13` e `3.15`, `test_antigravity_hooks_json_wires_trilogy_tier1` falhava com `AssertionError: hooks.json ausente em /home/runner/work/Site/config/hooks.json`.
- **Correção:**
  - `if not hooks_path.is_file() and not (RAIZ.parent / "nucleo").is_dir(): pytest.skip(...)` — mantém verificação **fail-closed** no host local (onde `nucleo/` existe) e evita falso vermelho em checkout isolado no Actions.
  - Adicionado `test_antigravity_hooks_json_contract_schema_isolated(tmp_path)` para continuar testando o contrato `trilogy-tier1` no CI mesmo sem a raiz irmã.

## 2. Rodada Limpa V39 `MEDIUM` (`pend-2026-12-22-medio-experimento` — RESOLVIDA)

- **Evidência:** [experimento-v39-thinking-level-2026-12-25.jsonl](experimento-v39-thinking-level-2026-12-25.jsonl)
- **Resultado:** `SUCESSO`, `gemini-3.5-flash-lite` (tier `gemini`), `A=0.95`, `14.70 s` (24,5% do budget de `60 s`), `2` chamadas HTTP, `0` reparos, `0` rollbacks, `tokens = 3488 in / 696 out / 1878 thought`.
- **Recomendação:** o modo `MEDIUM` opera limpo e dentro do orçamento em `gemini-3.5-flash-lite` sem truncamento nem falha de provedor; `pend-2026-12-22-medio-experimento` é encerrada com evidência real medida.

## 3. Estado Real de `data/orca_rl_ledger.jsonl` (sem eventos sintéticos)

- `valid = 9/20` despachos reais (`lavra_manual = 18` já excluída), `null_rate = 0.55` (teto `0.20`, mínimo `10`), `ledger_total = 129`, `ledger_valid = 44`.
- Por bot na janela: `Aeris 2/2`, `Argus 1/1`, `Ars 5/5` (`0.0` null); `Fio 1/2`, `Artifex 0/3`, `Kunstwollen 0/2`, `Sentinela 0/1`, `Virtus 0/4` (nulos legados pré-selo).
- A derivação por selo já está ativa (`seq 127..128` com `actual_s` real). O fechamento do HAC aguarda tráfego real de bots Orca.
