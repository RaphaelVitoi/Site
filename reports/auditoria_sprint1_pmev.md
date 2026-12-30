---
id: auditoria-sprint1-pmev
tipo: auditoria
escopo: Site -- Sprint Cientifico 1 (100% local, zero Colab/GPU)
autor: Gemini 4 Helium
criado_em: '2026-12-30'
atualizado_em: '2026-12-30'
caminhos:
- scripts/validation/auditar_sprint1_pmev.py
- reports/auditoria_sprint1_pmev.json
- reports/auditoria_sprint1_pmev.md
- data/pmev_evidence_bundle.v1.json
- data/pmev_benchmark_icm_chipev.v1.json
verificado:
- 'valid=True / verdict=GO com semente fixa 20261213'
- 'FGS fast vs exact: 240 cenarios, max_abs_err=2.842e-14'
- 'WASM matrix vs Python: 100 cenarios, max_abs_err=9.437e-16'
- 'WASM multiway oraculo River: 32 cenarios, max_abs_err=3.886e-16, aborted=0'
- 'WASM multiway oraculo Turn: 22 cenarios, max_abs_err=0.0039, hero_bias=-0.0002'
- 'TS ICM vs Python: 100 cenarios, max_abs_err=2.842e-14'
- '48 amostras publicas: max_icm_err=0.000e+00, max_chip_err=0.000e+00'
nao_verificado:
- 'benchmark cego multi-modelo em Colab A100 (agendado para o Patch 03)'
- 'coleta de campo com 5-10 jogadores/coaches externos (protocolo versionado)'
- 'reproducao externa dos 7 pares H8 em solvers comerciais (0/7 permanece honesto)'
---

# Auditoria Sprint Científico 1 (Local) — Veredito: **GO**

- **Semente determinística:** `20261213` | **Rede/GPU:** zero | **valid:** `True`

| Bloco | Cenários | Erro máximo medido | Tolerância | Status |
| :--- | ---: | ---: | ---: | :--- |
| FGS fast vs exact | 240 | `2.842e-14` | `<= 1e-8` | `PASS` |
| FGS conservação pool | 240 | `2.842e-14` | `<= 1e-9` | `PASS` |
| WASM Matrix-Free vs Python | 100 | `9.437e-16` | `<= 1e-6` | `PASS` |
| WASM Multiway Simplex | 24 | `2.220e-16` | `<= 1e-9` | `PASS` |
| WASM Multiway Oráculo River (exato) | 32 | `3.886e-16` | `<= 1e-12` | `PASS` |
| WASM Multiway Oráculo Turn (exato vs 20k MC) | 22 | `0.0039` (bias `-0.0002`) | `<= 0.015` / `\|bias\| <= 0.005` | `PASS` |
| TS ICM vs Python | 100 | `2.842e-14` | `<= 1e-6` | `PASS` |
| 48 amostras públicas (ICM) | 48 | `0.000e+00` | `<= 1e-9` | `PASS` |
| 48 amostras públicas (ChipEV) | 48 | `0.000e+00` | `<= 1e-9` | `PASS` |
| Fronteiras H4 / H7 / H9 / H12 | 4 | controles +/- OK | estrito | `PASS` |
| `bundle_sha256` canônico | 1 | match=`True` | exato | `PASS` |
| Bootstrap por torneio | AST + 6×3 | `True` | `True` | `PASS` |
| Fronteira honesta H8 | 7 | `0/7` | `0/7` | `HONEST` |
