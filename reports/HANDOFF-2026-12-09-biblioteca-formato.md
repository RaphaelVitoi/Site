---
id: handoff-2026-12-09-biblioteca-formato
tipo: handoff
escopo:
  Site -- Biblioteca e paginas de conteudo no formato dimensional da
  /aulas/leitura-icm (rail 1600, painel cheio lg:p-16, secao cerimonial), lote
  SonarLint/Tailwind um por um e atualizacao de dependencias
  (fastapi/regex/hypothesis/schemathesis/knip/PowerShell 7.7.1)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-09T15:14:31-03:00"
atualizado_em: "2026-12-09T15:14:31-03:00"
commit: HEAD
classes:
  - interno
caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  - DESIGN.md
  - frontend/src/app/(public)/aulas/[slug]/page.tsx
  - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
  - frontend/src/app/(public)/biblioteca/axioma-ev-fold-dinamico/page.tsx
  - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
  - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
  - frontend/src/app/(public)/biblioteca/entendendo-o-icm-e-suas-heuristicas/page.tsx
  - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
  - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
  - frontend/src/app/(public)/biblioteca/exegese-da-decisao/page.tsx
  - frontend/src/app/(public)/biblioteca/falacia-equilibrio-pedagogia/page.tsx
  - frontend/src/app/(public)/biblioteca/fator-psi-maluquice-humana/page.tsx
  - frontend/src/app/(public)/biblioteca/genealogia-dos-solvers-claudico-a-pluribus/page.tsx
  - frontend/src/app/(public)/biblioteca/geometria-do-risco/page.tsx
  - frontend/src/app/(public)/biblioteca/hermeneutica-blefe/page.tsx
  - frontend/src/app/(public)/biblioteca/heuristica-icm-pos-flop-aula/page.tsx
  - frontend/src/app/(public)/biblioteca/hierarquia-da-decisao/page.tsx
  - frontend/src/app/(public)/biblioteca/icm-contra-a-mesa-real/page.tsx
  - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
  - frontend/src/app/(public)/biblioteca/laboratorio-chipev-vs-icmev/page.tsx
  - frontend/src/app/(public)/biblioteca/manifesto-sota-axiomas/page.tsx
  - frontend/src/app/(public)/biblioteca/motor-diluicao/page.tsx
  - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
  - frontend/src/app/(public)/biblioteca/page.tsx
  - frontend/src/app/(public)/biblioteca/paradoxo-valuation/page.tsx
  - frontend/src/app/(public)/biblioteca/psicologia-high-stakes/page.tsx
  - frontend/src/app/(public)/biblioteca/risco-de-ressurreicao/page.tsx
  - frontend/src/app/(public)/biblioteca/smart-sniper/page.tsx
  - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
  - frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
  - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
  - frontend/src/app/(public)/biblioteca/validacao-smart-sniper/page.tsx
  - frontend/src/app/(public)/biblioteca/voce-aprende-poker-errado/page.tsx
  - frontend/src/app/globals.css
  - frontend/src/components/files/viewer/MarkdownAndReaderViewers.tsx
  - frontend/src/components/pmev/benchmark/benchmark.module.css
  - frontend/src/components/simulator/panels/PerspectivePanel.tsx
  - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
  - frontend/src/components/simulator/ui/PerspectiveChart.tsx
  - frontend/src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
  - frontend/src/components/simulator/ui/SelectBtn.tsx
  - frontend/src/components/ui/layout/ArticleShell.tsx
  - frontend/src/components/ui/layout/SotaMarkdown.tsx
  - frontend/src/components/ui/layout/TableOfContents.tsx
  - frontend/src/lib/editorial-catalog.ts
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - scripts/ops/avaliar_impacto_sessao.py
  - uv.lock
verificado:
  - tsc -p tsconfig.audit.json exit 0 (apos restauracao do id opcional no
    SotaMarkdown, TS2322 medido e revertido)
  - jest 6 suites / 43 testes verdes (sotaMarkdownMermaid, sotaMarkdownImg,
    navigation-and-sitemap, page, masterTableAndSpatialControls,
    UniversalDocumentViewer)
  - pytest tests/test_sota_deps_roi_2026_11.py 16/16 e
    tests/test_session_impact_evaluator.py 17/17 exit 0
  - eslint 0 erros sobre os 44 arquivos alterados; prettier limpo nos tocados (2
    warns pre-existentes no HEAD medidos por git show)
  - next build exit 0 nos tres lotes; CSS compilado conferido (--measure-wide,
    clamp do h2, left-10.25, ausencia de sota-article-rail/sota-panel-reading)
  - knip 6.55.0 -- achados identicos ao baseline 6.53 (1 arquivo, 4 tipos, 2
    hints, exit 1); VirtualAlloc inicial = flake, rerun limpo
  - uv lock/sync -- fastapi 0.166.0, regex 2026.12.8, hypothesis 6.170.35,
    schemathesis 4.35.3 instalados; extras restaurados com --all-extras
  - saude_da_malha.py exit 0 (1 sinal info -- portao de calibracao aberto, nao
    bloqueia)
  - winget -- PowerShell 7.7.1.0 instalado; host da sessao segue 7.7.0 ate
    reiniciar
nao_verificado:
  - inspecao visual em navegador das pages reformuladas (dev server :3000 e do
    autor; nao tocado)
  - SonarLint em si (sem CLI no ambiente) -- S6845 mantido de proposito
    (tabIndex em regiao rolavel e requisito de teclado); S6853 mitigado com
    aria-label, pode persistir como falso positivo
  - CI remoto apos push (gate local nao e CI)
  - calibracao formal -- nenhum score fornecido pelo usuario nesta sessao;
    evento nao criado, portao aberto com 3 sessoes (pendente de arbitragem do
    Tier 0)
---

# HANDOFF 2026-12-09 — Biblioteca no formato dimensional, SonarLint e deps

**Condutor:** Tinsel Alpha Free [Tier 1] — `opencode`, modelo
`tinsel-alpha-free` (registro `data/agent_identities.json`,
ses_da42b4b1bffeqin5Tn9L9kxVNF, supervisão assistida). **Estado inicial:**
branch `master` em `b4831fe5`, lote Orca unstaged de 31 arquivos (índice medido
vazio — premissa "staged" corrigida em voo) sobreposto a este trabalho.

## Completed

- **Formato dimensional das pages de conteúdo** (padrão `/aulas/leitura-icm`):
  auditoria page-by-page por script (rail/padding/medida/seção/aside nas 40
  pages); `ArticleShell` volta ao rail 1600 com índice inline recolhível (sem
  aside e sem vazio central), painéis principais normalizados para
  `p-8 sm:p-12 lg:p-16`, `h2` do `SotaMarkdown` em quebra de seção centrada na
  escala `sota-page-title`, prosa limitada a `--measure-wide` (1168px) —
  otimização didática sobre os ~1344px do modelo. `DESIGN.md` §Layout reescrito
  como referência canônica. Bespoke da Biblioteca alinhados (painéis cheios,
  prosa em medida-wide); `aulas/[slug]` no trilho do sistema;
  `icm-contra-a-mesa-real` com `wide` em 73rem.
- **Auditoria do lote Orca:** 23 remoções de `width=` conferidas arquivo a
  arquivo (todas com TOC, inertes sob a precedência do shell — zero regressão);
  prop `width` morta aposentada do `ArticleShell`; guarda `hasToc` na rota
  dinâmica e na Enciclopédia; 15 `max-w-[50.25rem]` tokenizados e depois
  absorvidos pela `--measure-wide`.
- **Texto (hub + SSOT):** revisão sóbria das descrições do
  `editorial-catalog.ts` (26) e dos textos do índice da Biblioteca; sistema
  editorial do Markdown (KaTeX emoldurado em escala nativa 1.21em, citação em
  serifa, separador de três pontos, filetes) em `globals.css`.
- **Lote SonarLint/Tailwind um por um:** S6772 (7), S6535 via `String.raw` no
  manifesto (bug real de render do LaTeX), S7924 (contraste da seleção), S6853
  mitigado com `aria-label`, S6819 (`<section>` em vez de `role=region`), S6551
  (guarda de tipo no `labelFormatter`), S3358 (ternário do TOC), S4782 (prop
  pública resolvida na raiz; handlers com `// NOSONAR` justificado), S3776
  (`_candidato_cdp` extraído), classes canônicas do Tailwind v4 em lote.
- **Dependências:** `pyproject.toml`/`uv.lock` — fastapi 0.166.0, regex
  2026.12.8, hypothesis 6.170.35, schemathesis 4.35.3 (lock sem churn
  transitivo); `uv sync --all-extras` restaurando o conjunto do venv após a poda
  de extras; knip `^6.53.0`→`^6.55.0` na raiz com achados idênticos ao baseline;
  PowerShell 7.7.1.0 instalado via winget (host atual segue 7.7.0 até
  reiniciar).

## In Progress

- Conferência visual fina pelo autor (capturas do topo de
  `/biblioteca/estruturas-de-torneio` e de uma bespoke lado a lado com a
  `leitura-icm`) — próximo passo determinístico do Tier 0/Tier 1 seguinte.
- Calibração formal: portão aberto com 3 sessões com feedback (medido em
  2026-12-08); nenhum score fornecido nesta sessão — evento não criado, pendente
  de arbitragem do Tier 0.

## Blocked / Failed

- Nada bloqueado. Falhas medidas e resolvidas no caminho: TS2322 ao tipar `id`
  como obrigatório nos handlers (revertido com NOSONAR justificado), quebra do
  teste de contratos por poda de extras no `uv sync` seco (restaurado com
  `--all-extras`), flake `VirtualAlloc` do knip sob carga (rerun limpo).

## Key Decisions

- `--measure-wide` (1168px) como teto único de prosa: replica o formato do
  modelo sem importar as linhas de ~140 caracteres dele.
- Índice inline recolhível substitui o aside com TOC: o vazio central era o
  defeito visual dominante nas capturas do Tier 0.
- S6845 mantido: `tabIndex` em região rolável é requisito de teclado; trocar
  `div[role=region]` por `<section aria-label>` resolve o S6819 sem perder isso.
- `String.raw` no manifesto em vez de remover escapes: remover quebraria o
  LaTeX; o raw preserva o significado e é o precedente das demais pages.
- Commit único do material da sessão (Orca + este trabalho + deps + sonar), por
  sobreposição de arquivos entre os lotes; stage por caminhos explícitos.

## Dependências e consumidores

`ArticleShell`/`SotaMarkdown`/`ContentPageHeader`/`TableOfContents` são a base
das 23 pages de shell da Biblioteca, da rota dinâmica `[slug]`, da Enciclopédia
e da rota dinâmica de aulas; `SotaMarkdown` também serve ao viewer de arquivos e
aos painéis do simulador (teto `--measure-wide` inócuo em containers estreitos,
verificado por construção + suítes). Nenhum contrato público removido além da
prop morta `width` (zero chamadores, medido) e das classes CSS sem uso
(`.sota-article-rail`, `.sota-panel-reading`, `.reading-col`, grep final
zerado).

## Avaliação de impacto da sessão (medida pré-commit, dirty = lote inteiro)

### Painel de Avaliacao de Impacto da Sessao (Agnostico Tier 1-2-3)

| Metrica de Impacto               | Valor Medido                              | Status / Observacao                                                              |
| :------------------------------- | :---------------------------------------- | :------------------------------------------------------------------------------- |
| **Entregas Git (12.0h)**         | **0 commits / 0 arq.**                    | +0/-0 linhas, branch `master`, dirty=51                                          |
| **CWV, A11y & Seguranca**        | **LCP 294.9ms / CLS 0.0002**              | TBT 32.5ms, axe=0, CVE crit/high=0, suite HEAD=False                             |
| **Economia de Tokens MCP (S1)**  | **-40.56%**                               | Capacidade S1 em regime (warmup descartado, 32 ferramentas) (overhead: 403.0 us) |
| **Ingress Fast-Path S1**         | **0.0826 ms** (82.6 us)                   | Triagem O(1) de tarefas sem compilar grafo                                       |
| **Passivo de Pendencias**        | **0 abertas** (0 vencidas, reducao: 0.0%) | Resolucao formal via M.O. 13.F                                                   |
| **Integridade do Ledger**        | **112 registros** (tail: `2e8bb234`)      | Portao: 3 sessoes (faltam 0, ref 2026-12-08, TimesFM: PROJECTION_ACTIVE)         |
| **Resolucao de Tarefas SQLite**  | **100.0%** (0/0)                          | pending=0 / failed=0                                                             |
| **Saude da Malha**               | **INFO** (0 alertas graves)               | 1 sinal(is) observado(s) via saude_da_malha.py                                   |
| **Pools OpenRouter Multi-Tier**  | **32 chaves** (32 ativas, score: 80.0)    | T1: 5 \| T2: 10 \| T3: 5 \| T4: 12 (0 bloq / 0 rev)                              |
| **Eficiencia Economica & Infra** | **21 locais / 23 identidades**            | Tier 1=22, Tier 2=1; Cotas Pro Tier 1 (Faixa.FLAT_FEE) prioritarias              |
| **Memoria Agentica Local**       | **63 notas** (site: 53)                   | repo ~/.gemini/memoria: 3 dirty, ultimo commit 2026-12-08                        |

Telemetria dos pools (`get_telemetry_summary`, agregada sem segredos): 32
chaves, score médio 80.0, T1=5/T2=10/T3=5/T4=12, 0 bloqueadas, 0 revogadas;
contadores da sessão zerados (attempts=0 em todas — nenhuma chamada de
inferência nesta sessão).

## Publicação

Este registro viaja no commit de fechamento da sessão (stage por caminhos
explícitos dos 52 arquivos acima + este handoff; hooks e gates da árvore no ato
do commit/push). Push autorizado pelo Tier 0 na ordem desta sessão; CI remoto é
verificado à parte após o push.
