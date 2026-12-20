---
id: reports-residuais-harmonizacao-2026-12-14-baseline-cwv-2026-12-14
tipo: registro
escopo: Registro reclassificado automaticamente (baseline-cwv-2026-12-14.md)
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

# Baseline CWV por rota — residuos harmonizacao (missao L3 req_9811ed7a4e0e)

Artefato de coordenacao Virtus a partir da medicao da Sentinela (fatia 6 final, envelope req_291dc79eab03).
Baseline MEDIDO para antes/depois futuro — NAO e gate por rota integrado (nenhuma integracao ao cwv_gate foi feita nem declarada).

- Metodo: connectOverCDP http://127.0.0.1:9223 (fallback declarado: :9226 sem listener medido); servidor efemero loopback proprio da Sentinela (base http://127.0.0.1:54938); N por combo = 5 rodadas; settle 2.8s (declarado no envelope da Sentinela); PerformanceObserver LCP/CLS + navigation responseStart p/ TTFB.
- Ambiente: bancada local (servidor efemero sobre o build do worktree), NAO producao/campo. INP nao medido (sem instrumento real declarado) — nao fabricado por proxy.
- Fonte primaria: TEMP/opencode/sentinela-fatia6final-req291-20261214T123329/results-cwv.json (runs integrais por combo).
- finishedAt registrado no artefato fonte: 2026-12-14T15:46:17.851Z

| Rota | Viewport | TTFB mediana (min-max) ms | LCP mediana (min-max) s | CLS mediana (min-max) | status |
|---|---|---|---|---|---|
| / | 390 | 10 (6-19) | 0.325 (0.312-0.377) | 0 (0-0) | [200] |
| / | 1280 | 7 (6-8) | 0.278 (0.27-0.332) | 0.007 (0.007-0.007) | [200] |
| /quem-sou | 390 | 9 (5-11) | 0.285 (0.26-0.308) | 0 (0-0) | [200] |
| /quem-sou | 1280 | 7 (6-9) | 0.311 (0.274-0.376) | 0.007 (0.007-0.007) | [200] |
| /aulas | 390 | 7 (6-10) | 0.297 (0.275-0.334) | 0 (0-0) | [200] |
| /aulas | 1280 | 6 (4-8) | 0.295 (0.269-0.317) | 0.007 (0.007-0.007) | [200] |
| /biblioteca | 390 | 7 (6-9) | 0.439 (0.393-0.452) | 0 (0-0) | [200] |
| /biblioteca | 1280 | 7 (6-9) | 0.42 (0.386-0.439) | 0.007 (0.007-0.007) | [200] |
| /benchmark-pmev | 390 | 7 (6-9) | 0.437 (0.35-0.495) | 0 (0-0) | [200] |
| /benchmark-pmev | 1280 | 8 (5-9) | 0.477 (0.473-0.543) | 0.007 (0.007-0.007) | [200] |

Leitura: baseline local pre-integracao pos-missao de residuos; comparacoes futuras devem reusar o mesmo perfil CDP declarado e reportar o metodo junto dos numeros.
Residuais conhecidos no momento da medicao: perfil Measure :9226 sem listener (fallback :9223 declarado); dev.db do worktree 0B (rotas medidas responderam 200 sem fixture).
