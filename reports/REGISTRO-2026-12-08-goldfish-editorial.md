---
id: registro-2026-12-08-goldfish-editorial
tipo: registro
escopo:
  Site -- correcoes editoriais evidentes nos artigos da Biblioteca (conforme
  restricao do Tier 0; voz e tese preservadas)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T18:47:45-03:00"
atualizado_em: "2026-12-08T18:47:45-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/app/(public)/biblioteca/falacia-equilibrio-pedagogia/page.tsx
  - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
  - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
  - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
  - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
  - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
  - frontend/src/app/(public)/biblioteca/manifesto-sota-axiomas/page.tsx
  - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
  - frontend/src/app/(public)/biblioteca/nos-de-calibragem/layout.tsx
  - frontend/src/lib/editorial-catalog.ts
  - frontend/src/lib/encyclopedia-catalog.ts
  - reports/reviews/goldfish_review_20261208.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - expansao factual corrigida -- GTO volta a Game Theory Optimal em Falacia do
    Equilibrio
  - contradicao H8 alinhada ao ledger -- Downward Drift deixa de afirmar
    bootstrap que comprovou e passa a declarar analise em validacao com
    remissiva ao estado no ledger de Teoria da Perspectiva
  - absolutos calibrados onde nao havia medida -- eficiencia de 100%, Edge
    Infinita/Nula e custo estatisticamente infinito viram linguagem condicional
    proporcional ao spot
  - simbolos indefinidos resolvidos -- formula exponencial $x^{2+f}$ removida
    por frase nao-linear declarada, sinal do Coeficiente de Insolvencia definido
    com unidades, e raio espectral 0,45 qualificado como estimativa interna sem
    amostra publica
  - duplicacao literal eliminada -- paragrafo repetido do Manifesto virou
    remissiva linkada a Insolvencia das Pot Odds, mantendo o artigo canonico
    unico
  - erros numericos e de titulo corrigidos -- seis operadores para cinco (a
    lista f1-f5), segunda secao 4 renumerada para 5, Negal vira Negacao, TG da
    Parte II renumerados TG5-TG7 sem colisao, frase do Teto alinhada a definicao
    gradual, 93 nos alinhado aos 97 nos dos ledgers em docs/research (nenhuma
    ocorrencia de 93 nos docs), e sintese do Vol I de 10 para 11 volumes
  - LaTeX de verdade onde era blockquote de texto plano -- as duas equacoes do
    Manifesto viraram blocos $$ com escape correto para template literal, e o
    $EV literal em JSX deixou de renderizar cifroes
  - vazamento interno removido -- handle (@gemma) fora do texto publico e
    condicao de preco explicita na conclusao do call obrigatorio
  - descricoes de capa reescritas a partir do corpo real nos tres casos de
    promessa sem entrega (Geometria do Risco, Estado da Arte, Insolvencia)
  - restricao do Tier 0 respeitada -- nenhuma tese, voz ou conclusao alterada;
    so o evidentemente errado, contraditorio, ausente ou alucinado, mais revisao
    textual e LaTeX; originais preservados no historico git para backup
nao_verificado:
  - parametros divergentes do experimento Toy Game entre artigos (21%/80% vs
    24%/76,9%) -- sem fonte primaria no repo para arbitrar qual prevalece; fica
    como pendencia editorial nomeada
  - demais descricoes de capa nao amostradas pelos reviewers
  - Fatia 3 (molde ArticleShell) e Fatia 4 (indice unico e criterio
    estatico/dinamico) a seguir
revisoes_de_ancora:
  - registro: auditoria-2026-08-31-integridade-e-integracao-antigravity
    caminhos:
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    parecer: "Correcoes editoriais evidentes nos artigos da Biblioteca (2026-12-08, restricao do Tier 0); voz e teses preservadas, nenhuma declaracao anterior invalidada alem dos trechos corrigidos."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    parecer: "Correcoes editoriais evidentes nos artigos da Biblioteca (2026-12-08, restricao do Tier 0); voz e teses preservadas, nenhuma declaracao anterior invalidada alem dos trechos corrigidos."
  - registro: registro-2026-09-14-saneamento-linters-pmev-e-engines
    caminhos:
    - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
    parecer: "Correcoes editoriais evidentes nos artigos da Biblioteca (2026-12-08, restricao do Tier 0); voz e teses preservadas, nenhuma declaracao anterior invalidada alem dos trechos corrigidos."
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
    - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    parecer: "Correcoes editoriais evidentes nos artigos da Biblioteca (2026-12-08, restricao do Tier 0); voz e teses preservadas, nenhuma declaracao anterior invalidada alem dos trechos corrigidos."
  - registro: registro-2026-09-18-integracao-referencial-aula12-e-downward-drift
    caminhos:
    - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    parecer: "Correcoes editoriais evidentes nos artigos da Biblioteca (2026-12-08, restricao do Tier 0); voz e teses preservadas, nenhuma declaracao anterior invalidada alem dos trechos corrigidos."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    parecer: "Correcoes editoriais evidentes nos artigos da Biblioteca (2026-12-08, restricao do Tier 0); voz e teses preservadas, nenhuma declaracao anterior invalidada alem dos trechos corrigidos."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
    - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
    - frontend/src/app/(public)/biblioteca/falacia-equilibrio-pedagogia/page.tsx
    - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
    - frontend/src/app/(public)/biblioteca/manifesto-sota-axiomas/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/layout.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
    - frontend/src/lib/encyclopedia-catalog.ts
    parecer: "Correcoes editoriais evidentes nos artigos da Biblioteca (2026-12-08, restricao do Tier 0); voz e teses preservadas, nenhuma declaracao anterior invalidada alem dos trechos corrigidos."
  - registro: registro-2026-12-08-goldfish-fatia1
    caminhos:
    - frontend/src/lib/editorial-catalog.ts
    parecer: "Correcoes editoriais evidentes nos artigos da Biblioteca (2026-12-08, restricao do Tier 0); voz e teses preservadas, nenhuma declaracao anterior invalidada alem dos trechos corrigidos."
  - registro: registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
    - frontend/src/lib/editorial-catalog.ts
    parecer: "Correcoes editoriais evidentes nos artigos da Biblioteca (2026-12-08, restricao do Tier 0); voz e teses preservadas, nenhuma declaracao anterior invalidada alem dos trechos corrigidos."
---

# REGISTRO 2026-12-08 — Correções editoriais evidentes na Biblioteca

Sob a restricao do Tier 0 (so o evidentemente errado, contraditorio, faltante ou
alucinado, mais revisao textual e LaTeX; voz e teses preservadas), os artigos
tocados receberam apenas correcoes cirurgicas: expansao factual errada,
contradicao H8 alinhada ao ledger, absolutos sem medida calibrados, simbolos
indefinidos definidos ou removidos, paragrafo duplicado virado remissiva,
numeracao e titulo corrigidos, 97 nos restaurados pela fonte em docs/research,
equacoes em blockquote promovidas a KaTeX real e descricoes de capa reescritas a
partir do corpo. O parametro divergente do Toy Game entre artigos nao foi
arbitrado sem fonte primaria e segue nomeado como pendencia.
