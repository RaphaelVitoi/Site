---
id: reports-residuais-harmonizacao-2026-12-14-direcao-tipografica-kw
tipo: registro
escopo: Registro reclassificado automaticamente (direcao-tipografica-kw.md)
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

# Direcao tipografica aplicada — residuais pos-f792de08 (R-N01..R-N07)

- Missao: req_9811ed7a4e0e fatia KW-CRIATIVA (modo criador/escritor), ordem Tier0 via Tier1b (emendas RACI req_5320ff6b391f + req_0941eb857649). Recorte aprovado lavrado no item 30 (Virtus, pos-Fio req_a390776fb420): R-N01 chips ModuleExplorer:154 min-h-11; R-N02 links-tool page.tsx:443 min-h-11; R-N03 CTAs page.tsx:537/650 min-h-11; R-N04 slider DownwardDriftWidget wrapper h-11 com progress h-1 re-centrado top-1/2; R-N05 Footer nav min-w-11 uniforme centrada; R-N06 promover @theme font-display/font-serif com DESIGN.md no mesmo patch; R-N07 ritmo 24 segmentos -> px-6 py-8 sm:p-12 lg:p-16. HOME-FLAG: page.tsx tocado por R-N02/R-N03/R-N07-home exige re-baseline axe da home (Sentinela) + re-gate Ars antes/depois do patch.
- Worktree: site-residuais-harmonizacao-2026-12-14, branch residuais-harmonizacao-2026-12-14, base 99422e96 (f792de08 harmonizacao KW-N01..N11 abaixo). Escritor unico deste arquivo; zero edicao em frontend/src e em DESIGN.md por mim (fatia do Artifex, paralela e disjunta); git add somente deste .md; sem commit/push; sem npm ci (markdown apenas).
- Carimbos: inicio 2026-12-14T11:01:46-03:00 (primeiro comando desta fatia); fim 2026-12-14T12:25:33-03:00 (medido na escrita; stage+envio em seguida).
- Base relida declarada: DESIGN.md ll.1-341 (Freeze O1 ll.142-148; tipografia ll.198-226 esp. ll.207-212 Onda O2; layout/formato ll.230-266; elevation ll.268-276; shapes ll.278-285; componentes ll.287-319; Donts ll.334-341); globals.css no worktree @theme ll.200-202 (so --font-body/--font-heading/--font-mono), .light-page ll.710-734 (container Garamond :719, headings Playfair :727-734), focus :330-332/:753-755, reduced-motion :672/:954/:1330, .sota-scroll-inner :1401-1438; censo Argus req_1737ab143382 (envelope.json C1-C12/R1-R3 assentado pos-f792, TEMP argus-census3-9811ed7a); meu pre-mortem req_f5d74ef6f63e. Em divergencia DESIGN.md x globals.css vale o CSS ate reconciliar (Freeze ll.142-148).

## 1) Promocao tipografica — R-N06 em profundidade (decisao Fio: promover)

Estado medido (censo3 R2): @theme nao tem --font-display/--font-serif (globals:200-202 so body/heading/mono); font-display e clamp inerte hoje — quem entrega Playfair sao as regras .light-page h1-h4 (:727-734), e os nao-headings com a classe herdam Garamond do container (:719): mesma classe, duas familias conforme o elemento (home 19 usos: 14 headings Playfair + 5 nao-headings Garamond; quem-sou 12: 4 + 8). font-serif entrega a stack default ui-serif/Georgia (24/24 computados na home), nao a Garamond editorial. Usos dark/lab/user/auth/biblioteca/aulas = ZERO (enumeracao integral do censo; 32 linhas = 29 usos + 3 descritores @font-face nao-classe).

Escolha (o que o patch Artifex deve lavrar, com DESIGN.md no mesmo patch — Freeze ll.136-148):
- Adicionar ao @theme, no mesmo padrao das linhas 200-202: --font-display: var(--font-playfair), Georgia, serif; e --font-serif: var(--font-garamond), Georgia, serif; (variaveis next/font do grupo (public) ja carregadas — censo anterior item 19). Nenhuma fonte nova carregada; nenhum token de cor/espaco tocado junto.
- Espelhar no DESIGN.md no mesmo patch: frontmatter typography ganha display/serif nomeados e o paragrafo ll.207-212 sai do estado "nao existem tokens" para "promovidos na Onda O2" com a data — token sem espelho e a excecao que a propria regra proibe; com espelho, e a excecao nomeada cumprida.

Mudanca intencional por superficie/elemento:
- Headings light ja Playfair via .light-page h* (:727-734): INALTERADOS por construcao — a promocao nao pode mudar o computed deles (familia Playfair Display segue; so o caminho da classe passa a ser entrega real em vez de coincidencia de regra). Se um heading computar diferente de Playfair apos o patch, regressao.
- Nao-headings com font-display sinalizados pelo autor como display (numerais, drop-cap, metricas em destaque, rotulos de numero): e a ENTREGA DEVIDA da promocao — passam de Garamond-herdado para Playfair declarado. Sao a populacao-alvo declarada do item (home 5 + quem-sou 8 nao-headings computados no censo, mais os home-only DownwardDriftWidget:151 e ModuleExplorer:129); o patch deve enumerar elemento a elemento quais sao estes.
- Usos font-serif (home 7 sitios + ModuleExplorer:138): ui-serif default -> Garamond editorial. E harmonizacao, nao regressao: o container .light-page ja e Garamond (:719); os pontos font-serif eram ilhas ui-serif inconsistentes dentro da superficie editorial.
- Corpo longo nao-heading com font-display: REGRESSAO A ABORTAR NO ELEMENTO. Se um paragrafo de prosa (>=3 linhas) ganhar Playfair por causa da promocao, o patch remove a classe font-display daquele elemento (volta a herdar Garamond do container) em vez de trocar a familia do bloco inteiro — a promocao entrega display onde o autor sinalizou display, nao serifada de titulo sobre corpo.

O que NAO pode mudar:
- Controle dark /biblioteca: ZERO usos das classes (censo) — computed h1 Montserrat inalterado; adicionar tokens ao @theme sozinho nao toca nenhuma superficie sem a classe. Qualquer elemento dark passando a computar Playfair/Garamond indica classe vazada, nao efeito da promocao.
- Regras .light-page (:710-734) nao sao refatoradas nesta fatia: container Garamond e headings Playfair continuam como estao; a promocao e aditiva (tokens), nao uma reescrita do bloco editorial.
- Corpo cockpit Inter (--font-body) e dados mono (--font-mono): intocados; promocao nao e sweep dos 185 text-[ (censo R2: nenhum token unico seguro provado — sweep continua fora).

Aceite tipografico (Sentinela, por elemento enumerado):
- Home/quem-sou @390 assentado: headings computam Playfair Display igual ao pre (delta familiar zero); lista fechada dos nao-headings display com delta declarado (Playfair) vs abortados (classe removida, Garamond herdado mantido); font-serif computa Garamond nos 8 sitios; /biblioteca h1 continua Montserrat. Screenshot pareado: delta tipografico visivel SO nos elementos enumerados como display intencional — prosa longa em Playfair e regressao e reprova o item no elemento.

## 2) Itens R-N01..R-N05 e R-N07 — escolha, delta, quietude, aceite

### R-N01 chips ModuleExplorer (h=38 -> 44)
Escolha: +min-h-11 nos 3 chips do painel ativo (ModuleExplorer.tsx:151-154, classe com px-5.5 existente :154), mantendo px-5.5/py-2.5/raio/borda atuais (nao normalizar px-5.5->px-5 nesta fatia: o token de altura e o item, a largura nao e o defeito). Harmonico: chip standalone tocavel real (censo R1, assentado h=38 nas 3 viewports); o min-h alinha o chip ao piso do sistema sem redesenha-lo.
Delta @390/768/1280: chips 38->44px de altura; modulo nao-ativo repete o template (mesma altura quando aberto). Quietude: tabs do ModuleExplorer ja >=44 assentadas (pre-scroll 36 era artefato deferred, censo) e painel contorno intocados.
Aceite: bbox assentado (pos-scrollIntoView, licão KW-N06 do censo3) >=44 nos 3 chips; visual: chips continuam chips mono uppercase com borda, so mais altos — se virarem botoes solidos, reprova.

### R-N02 links-tool dos cards (h=16/32 -> 44)
Escolha: +min-h-11 nos links do rodape do card (page.tsx:443-445, inline-flex items-center gap-2 font-mono text-xs existente), mantendo voz mono uppercase e cor light-text-main. Harmonico: sao standalone tocaveis reais (card e div nao-clicavel :426-428, o link e o alvo — censo R1), nao links inline de prosa.
Delta: @390/@1280 16->44 (faixa de toque invisivel no card); @768 32->44 (ja quebrava 2 linhas; a faixa cobre as 2). Quietude: icone decorativo dentro do card e o card-div intocados; nenhum fundo/borda nova no link.
Aceite: bbox assentado >=44 @390/@768/@1280 nos 3 links-tool; visual: continua rotulo mono de rodape de card — pill/botao solido reprova.

### R-N03 CTAs home (h=42 -> 44)
Escolha: +min-h-11 nos dois standalone nomeados — Explorar Toda a Biblioteca (page.tsx:537-539, 42 em todas as viewports) e Ver a Trilha Completa (:650-652, 42 @390) — mantendo px-8 py-3 / px-7 py-3.25, raios e superficies atuais (border-light/light-surface e bg-light-text-main). Harmonico: sao os CTAs standalone da home (categoria distinta dos links inline :140/:147 isentos WCAG, que NAO sao tocados).
Delta: +2px de altura efetiva onde faltava; @768/@1280 Ver a Trilha ja era >=44 e nao muda. Quietude: hero CTAs :154/:160/:166 ja >=44 intocados; H1 clamp e serifada intocados.
Aceite: bbox >=44 nos 2 CTAs (@390 critico p/ Ver a Trilha); visual quase identico ao pre — delta maior que o piso denuncia utilitario errado.

### R-N04 slider Risk Premium (wrapper h-11, trilha h-1 re-centada)
Escolha (forma lavrada no item 30): wrapper relative passa a h-11; o <progress> h-1 vai para top-1/2 -translate-y-1/2 (centrado na faixa de 44); o <input type=range> absolute inset-0 opacity-0 (DownwardDriftWidget.tsx:127-135) passa a cobrir os 44px de altura mantendo largura de trilha (260 @390 / 606 @768 / 412.5 @1280 medidos). Harmonico: a trilha visual h-1 e a assinatura do widget (medidor fino do cockpit) — nao se engrossa a trilha, amplia-se a zona de toque invisivel ao redor dela.
Delta: visual identico (linha h-1 na mesma posicao optica, agora centrada na faixa); comportamento: arrasto/pega em qualquer ponto dos 44px verticais. Quietude: rotulo Risk Premium, valor numerico e escala do widget intocados.
Aceite: bbox do input h=44 com progress computado h=4px (h-1) centrado (topo do progress = centro do wrapper); screenshot: trilha nem 1px mais grossa — trilha engrossada reprova (virou outro widget).

### R-N05 Footer nav min-w-11 uniforme centrada
Escolha (forma lavrada): min-w-11 uniforme + items-center/justify-center nos 10 links (Footer.tsx:194-197), mantendo text-[0.65rem] tracking/uppercase e as cores twin light/dark por link. Harmonico: o unico <44 restante do footer e o QUIZ em largura (38.4px; altura ja 44 via KW-N01 ontem) — min-w-11 uniforme trata a classe do defeito (largura de rotulo curto) sem excecao nominal por link.
Delta: so o QUIZ alarga 38.4->44 (centrado na sua caixa); demais links ja >44 de largura e nao mudam de caixa visivel. Quietude: fileira continua fileira de texto (gap-x-10 :190), sociais h-14 e legal intocados.
Aceite: 10 links >=44x44 nas superficies amostradas x 3 viewports; visual: NW do QUIZ imperceptivel alem da caixa — se a fileira virar botoes ou espaçar irregular, reprova.

### R-N07 ritmo 24 segmentos (px-6 py-8 sm:p-12 lg:p-16)
Escolha (formula lavrada no item 30): nos 24 segmentos p-8-only confirmados inalterados pelo censo3 R3 (aulas/conceitos-icm:64/:126/:165/:235; aulas/icm-masterclass:136/:173/:212/:252/:290/:329/:401; aulas/icm-pos-flop:115/:148; aulas/leitura-icm:72/:150; biblioteca/entendendo-o-icm-e-suas-heuristicas:429; biblioteca/estado-da-arte:78; biblioteca/genealogia-dos-solvers-claudico-a-pluribus:127; biblioteca/smart-sniper:236; biblioteca/validacao-smart-sniper:105/:170/:189/:226; (public)/page.tsx:428 [HOME-FLAG]), trocar p-8 por px-6 py-8 sm:p-12 lg:p-16. Harmonico: e o degrau de painel ja declarado no DESIGN (formato dimensional ll.234-239: painel p-8 sm:p-12 lg:p-16) com o lateral @<sm alinhado ao gutter do container (24px, DESIGN ll.232-233) em vez da soma 24+32=56px/lado medida no censo3 (@390 util ~278px em todos os 24).
Delta: @390 respiro lateral total 56->48px/lado (miolo +16px de largura util, ~278->~294px); @768+ os segmentos ganham sm:p-12 (48px) onde tinham p-8 (32px) — respiro maior declarado, nao regressao; miolo/max-w de cada pagina intocado (a formula troca padding do segmento, nunca a medida da prosa). Quietude: secoes ja escalonadas (aulas/[slug]:61 sm:p-12 lg:p-16, biblioteca/[slug], ModuleExplorer painel) fora da lista e intocadas.
Aceite: screenshots @390 dos 24 com respiro lateral uniforme de 48px/lado e @768 com degrau sm:p-12 visivel; se o miolo de prosa alargar alem do seu max-w atual ou a pagina ganhar vazamento horizontal, reprova (padding nao pode vazar p/ medida).

## 3) Elemento memoravel unico — direcao sem codigo nesta fatia
Filete cerimonial de secao do .sota-markdown-content (filete de acento + hairline no h2 padrao SectionHeader, DESIGN.md ll.241-244), 1x por secao, somente nas superficies de leitura longa (/biblioteca/[slug], /aulas). Ja e a assinatura autoral codificada no sistema; e a direcao para o gate futuro decidir qualquer ampliacao. NENHUM item R-N01..R-N07 pede codigo dele nesta fatia, e nenhum item deve competir com ele: nos miolos de leitura, tudo o mais (glass, sombras, chips) fica quieto para o filete ser o unico gesto.

## 4) Quietude transversal + recusas anti-template
- Cockpit dark (biblioteca lista, benchmark, simulador): tonal puro; acento so como estado (Accent-Is-Not-a-Surface DESIGN ll.187-188); sem filete cerimonial, sem serifada de titulo fora do miolo editorial.
- Editorial light (home, quem-sou): a serifada e o gesto; R-N01..R-N03 so dao piso tatico — nunca fundo/borda nova em link-texto, nunca pill onde havia inline.
- Leitura longa: filete do h2 como unico gesto; paineis sem hover-glow novo (regra data-interactive ja existente), KaTeX com moldura existente mantida.
- Header/drawer/footer/erro404: quietos por definicao (navegacao e utilitaria); min-h/min-w e anel de foco bastam.
- Recusas (nenhum item vira): gradiente generico como fundo de secao/card; card SaaS padrao com sombra unica repetida fora de --shadow-sota-glass (DESIGN ll.270-276); glass empilhado (blur+glow+elevacao por card); eyebrow ALL-CAPS novo por secao; animacao de entrada por secao; raio unico em tudo (Shapes por papel ll.280-285); hero de numero grande sem sujeito; scrollbar global restaurada ou guardas de overflow removidas globalmente; token novo sem DESIGN.md no mesmo patch (unica excecao nomeada: a propria promocao R-N06 com espelho no DESIGN.md).

## 5) Fechamento desta fatia
- Modo criador/escritor: este arquivo e a unica escrita minha; zero edicao em frontend/src e em DESIGN.md (fatia do Artifex); sem npm ci (markdown apenas); sem commit/push; stage somente deste arquivo.
- Nao-verificado: nenhum screenshot novo gerado/inspecionado (uso as medicoes assentadas do censo3); drawer @768/@1280 e error runtime seguem por codigo; patch do Artifex em paralelo nao lido por mim — divergencia patch x direcao e materia do gate da Sentinela contra os criterios acima.
