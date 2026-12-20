# Cofre Isolado e Blindado de Obsolescência (`archive/obsoletos/`)

Este diretório armazena artefatos e registros **formalmente encerrados** após a janela de graça de **7 dias** em estado `OBSOLETO` (ou artefatos legados sem frontmatter reclassificados por `scripts/ops/ciclo_obsolescencia.py`).

## Regras de blindagem

1. **Somente leitura / append-only:** nunca editar arquivos dentro de `archive/obsoletos/`; se algo precisar voltar a vigorar, criar um novo registro ativo e referenciar o histórico.
2. **Isolamento:** `record_index.py` e `record_gate.py` não varrem `archive/obsoletos/` como corpus ativo (`DIRETORIOS_DE_REGISTRO = ("docs", "reports")`).
3. **Rastreabilidade de 1 linha:** toda entrada movida para cá possui exatamente uma linha correspondente em `docs/governanca/LAPIDE_OBSOLESCENCIA.md`.
4. **Estrutura:** `archive/obsoletos/YYYY-MM/<caminho-relativo-original>`.

## Política de retenção e compactação de `reports/`

1. **`OBSOLETO` (versionado → arquivado):** permanece em `reports/` por **7 dias** a partir da data de obsolescência (`supersede` ou data do documento); após `>= 7d`, `scripts/ops/ciclo_obsolescencia.py --aplicar` move via `git mv` para `archive/obsoletos/YYYY-MM/` e registra 1 linha idempotente em `docs/governanca/LAPIDE_OBSOLESCENCIA.md`.
2. **Relatórios históricos sem âncora (`> 90d`):** elegíveis à revisão trimestral de compactação/arquivamento via `ciclo_obsolescencia.py --triar-s1`, mantendo em `reports/` apenas artefatos ativos (`VIGENTE`), manifestos declarados (`docs/document_manifest.json`) e evidências em janela de retenção (`reports/agent-calibration/daily/`).
3. **Auto-rotação de memórias de agente (`HAC`):** `.claude/agent-memory/*/MEMORY.md` acima de `75%` do teto (`15.000` de `20.000` chars) rotaciona seções `### YYYY-MM-DD` com `>= 7d` para `archive/obsoletos/agent-memory/<agente>/MEMORY-<YYYY-MM>.md`. Monitorar organicamente o próximo disparo em `tinsel-alpha` (`14.201` chars, `71,0%`) e `architect` (`14.458` chars LF, `72,3%`).
