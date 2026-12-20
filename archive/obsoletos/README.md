# Cofre Isolado e Blindado de Obsolescência (`archive/obsoletos/`)

Este diretório armazena artefatos e registros **formalmente encerrados** após a janela de graça de **7 dias** em estado `OBSOLETO` (ou artefatos legados sem frontmatter reclassificados por `scripts/ops/ciclo_obsolescencia.py`).

## Regras de blindagem

1. **Somente leitura / append-only:** nunca editar arquivos dentro de `archive/obsoletos/`; se algo precisar voltar a vigorar, criar um novo registro ativo e referenciar o histórico.
2. **Isolamento:** `record_index.py` e `record_gate.py` não varrem `archive/obsoletos/` como corpus ativo (`DIRETORIOS_DE_REGISTRO = ("docs", "reports")`).
3. **Rastreabilidade de 1 linha:** toda entrada movida para cá possui exatamente uma linha correspondente em `docs/governanca/LAPIDE_OBSOLESCENCIA.md`.
4. **Estrutura:** `archive/obsoletos/YYYY-MM/<caminho-relativo-original>`.
