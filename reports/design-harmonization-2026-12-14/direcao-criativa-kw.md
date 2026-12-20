---
id: reports-design-harmonization-2026-12-14-direcao-criativa-kw
tipo: registro
escopo: Registro reclassificado automaticamente (direcao-criativa-kw.md)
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
referencias_nao_resolviveis:
- aulas/page.tsx
---

# Direcao criativa aplicada — harmonizacao estetica frontend (KW-N01..KW-N11)

- Missao: req_a1fed47df0a2 (fatia KW-CRIATIVA, modo criador/escritor), pos-d5644a08 (KW-02..07/KW-10 integrados, CI verde).
- Base declarada: DESIGN.md (Cockpit Analitico SOTA GOLD, 341 linhas) + frontend/src/app/globals.css lidos nos hops req_f5d74ef6f63e/req_519471dbeaff; censo Argus req_98b39bc81f15 (residuais R/C1-C12 em TEMP argus-census2-a1fed47d); emendas Fio req_71bdf52cb547 (twins light/dark e desktop/drawer, desenho motion-safe, HOME-FLAG) conforme sintetizadas na ordem desta fatia. Em divergencia DESIGN.md x globals.css vale o CSS ate reconciliar (Freeze O1, DESIGN.md ll.142-148).
- Carimbos: inicio 2026-12-14T11:01:46-03:00 (primeiro comando desta fatia); fim 2026-12-14T11:04:12-03:00 (medido na escrita; stage+envio em seguida). Escritor unico deste arquivo; zero edicao em frontend/src nesta fatia; sem npm ci (markdown apenas); sem commit/push (stage somente deste arquivo).
- Regra transversal (twin Fio): todo par gemeo de tema/superficie (light/dark, desktop/drawer, JSON/CSV, PT/EN) recebe o MESMO utilitario na MESMA mudanca — nunca um irmao de 44px e o outro nao.
- Regua de aceite geral: harmonizado = o elemento existente ganha o piso/anel/thumb sem mudar cor, fundo, borda ou papel; apenas maior = fundo/borda/sombra novos ou proporcao de botao solido onde havia link-texto. Esse contraste e o criterio por item abaixo.

## KW-N01 — Footer nav min-h (10 links h=15.6px em todas as superficies x 390/768/1280)
- Escolha: nos links de Footer.tsx:194-197 (nav text-[0.65rem] tracking-[0.3em] uppercase :190), aplicar min-h-11 + inline-flex items-center (token ja em uso no sistema: SotaButton sm globals/SotaButton.tsx:50, hamburguer Header h-11). Nao usar py-* novo: altura vem do min-h, tipografia e gap-y-6 da fileira ficam. Harmonico porque: o Footer e navegacao-utilitaria, nao CTA — faixa tocavel invisivel na composicao, exatamente o papel do min-h (DESIGN.md ll.249-250 alvo >=44).
- Delta esperado: @390-1600 os 10 atalhos viram linhas de 44px centradas; bloco do footer cresce em altura, nada muda em cor (twins lightClass/darkClass por link :197 intocados), sociais h-14 ja conformes intocados.
- Quietude ao redor: logo, legal e sociais nao ganham fundo/borda; a fileira continua texto, nao vira toolbar de chips.
- Aceite Sentinela: bounding boxes >=44 dos 10 links nas superficies amostradas x 3 viewports; screenshot: fileira respira verticalmente mas continua fileira de texto — se os links virarem botoes solidos com fundo, esta apenas maior (reprova).

## KW-N02 — Header ENTRAR/CTA
- Escolha: ENTRAR (HeaderAuthAction.tsx:17-19, hidden sm:inline text-[0.65rem], 56.2x15.6 @768/1280) -> inline-flex items-center min-h-11 (manter hidden ate sm, cor/tipografia intocadas). CTA Simulador Mestre (Header.tsx:792-794 hidden sm:flex px-4 py-2.5 xl:py-3, span :821; medido 36.9px @768, 42.8px @1280) -> +min-h-11 (ja flex; nao aumentar px/py horizontais — largura do cluster direito :816 e o recurso escasso). Harmonico: min-h e o token de piso do sistema (DESIGN.md ll.295-296 alvo minimo em todos os tamanhos, inclusive sm); twins light/dark das classes :793/:794 recebem o mesmo min-h.
- Delta: @768 ENTRAR 15.6->44 (faixa invisivel, texto continua texto-link) e CTA 36.9->44; @1280 CTA 42.8->44 imperceptivel; @390 ambos ocultos como hoje (drawer e KW-N05). Altura comporta: --header-height 93px intocado.
- Quietude: marca (KW-03 de ontem, ja 44px medido), nav desktop h44, hamburguer 44x44 nao mudam; nenhum paddinghorizontal novo.
- Aceite: bbox >=44 de ENTRAR e CTA @768/@1280 nos temas light forcado e dark; visualmente ENTRAR nao pode ganhar borda/fundo de botao — se parecer botao solido, so aumentou.

## KW-N03 — Biblioteca filtros + ATLAS
- Escolha: 8 botoes-filtro (px-4 py-2 text-xs, h=34 medidos) +min-h-11 mantendo px-4 py-2 (nao inflar py: o crescimento e de area, nao de respiro interno duplicado); ABRIR ATLAS DA ENCICLOPEDIA (link border-accent-indigo/40 bg-accent-indigo-surface, h=33.6) +min-h-11 inline-flex items-center justify-center, cores/borda accent-surface intocadas (DESIGN Surface Contrast ll.190-192: *-surface com white, medido 4.66 no censo C9). Harmonico: chip de filtro continua chip (DESIGN Shapes: control 12px de raio p/ familias/chips ll.280-281); o piso e de toque, nao de hierarquia.
- Delta: @390-1280 fileira de filtros +10px de altura de area (wrap pode ganhar uma linha @390 — aceitavel e esperado, nao compensar encolhendo fonte); ATLAS idem.
- Quietude: busca (input ja ~48-50px medido), cards, estado vazio explicito (item 27 do censo anterior) intocados.
- Aceite: 9 alvos >=44 nos 3 viewports; fileira continua chips textuais sem fundo solido novo — toolbar solida indigo = reprova (so maior).

## KW-N04 — Benchmark controles + twin CSV
- Escolha: regua unica min-h-11 para PT-BR/EN (px-3 py-1, h=24), pills TODAS/COM MODULO/APENAS ENUNCIADAS (px-3.5 py-1.5, h=30.5), select (py-1.5, h=32) e o par de exportacao EXPORTAR JSON / EXPORTAR CSV (BenchmarkPmevContent.tsx strings :17-18 PT, :70 EN; medido h=34 no JSON do censo). EN tambem recebe min-w-11 (largura medida 38.4 <44; PT ja 60). Harmonico: controles de instrumento do cockpit usam a fonte mono de dados (DESIGN Instrument Readability ll.224-226) e o piso de 44 como os demais; twins JSON/CSV recebem exatamente o mesmo min-h (regra twin Fio).
- Delta: @390-1280 a fileira de controles cresce verticalmente; rotulos mono e ordem dos controles nao mudam.
- Quietude: tabelas, graficos, matriz de sensibilidade e ledger H1-H12 intocados; nenhum card novo ao redor dos controles.
- Aceite: todos os controles >=44 de altura (EN >=44 nas duas dimensoes) e o par JSON/CSV visualmente gemeo (mesma altura/peso); um exportar maior que o outro = twin quebrado, reprova.

## KW-N05 — Drawer Autor/ENTRAR + Sair twin
- Escolha: linhas residuais do drawer (Autor 266.5x28 py-1; ENTRAR drawer 266.5x16 — Header.tsx:756-758) -> min-h-11 (largura full ja existe; so a altura falta), alinhando com as secoes do drawer ja em 44px (min-h-11 :603 medido) e o fechar 44x44. Twin: o botao Sair desktop (HeaderAuthAction.tsx:23, mesmo padrao sem min-h) recebe o mesmo min-h-11 — acoes de auth tem uma regua so, drawer e desktop.
- Delta: @390 drawer aberto vira fileira continua de linhas de 44px (secoes, Autor, ENTRAR na mesma cadencia); @768/@1280 so o Sair muda de altura.
- Quietude: hamburguer, fechar, secoes e a animacao do drawer intocados; nenhuma cor/fundo novo nas linhas Autor/ENTRAR.
- Aceite: screenshot drawer @390 com todas as linhas tocaveis de 44px e bbox do Sair desktop >=44; se Autor/ENTRAR ganharem fundo distinto das secoes, e so maior — reprova.

## KW-N06 — Home chips/CTAs standalone (HOME-FLAG)
- Escolha: SOMENTE os standalone: chips (px-5.5 py-2.5, h=38) e os 2 CTAs (h=42, border / bg-light-text-main) -> +min-h-11 mantendo paddings/cores/raio atuais. Links inline de prosa (h=16-18: Geometria do Risco, O que e ICM? Glossario, links mono h16) NAO sao alvos de botao: ficam como texto sublinhado no paragrafo (HOME-FLAG Fio: inline nao vira pill sob nenhuma hipotese). Input slider opacity-0 absoluto (h=4) fora do item (area de widget ambigua no censo, nao nomeada como alvo simples).
- Delta: @390-1280 chips/CTAs +2-6px; prosa, H1 clamp e serifada intocados.
- Quietude: sociais da home ja >=44 nesta medicao; ritmo p-8-only do card :428 e text-[] sao itens de censo separados (nao absorver neste item).
- Aceite: bbox dos chips/CTAs standalone >=44; links inline continuam inline no texto — se qualquer link de prosa virar pill/botao, reprova por erro de categoria, mesmo medindo 44px.

## KW-N07 — focus-visible x2 (sem ring)
- Escolha: remover o override focus:outline-none dos 2 unicos casos medidos (aulas/page.tsx:73 Link group; Footer.tsx:153 logo) deixando agir o :focus-visible global ring-accent-indigo ring-2 ring-offset-2 (globals.css:330-332); no Footer (twin light/dark) conferir a variante .light-page :focus-visible (:773) como o anel do tema claro. Nao criar classe nova de foco.
- Delta: zero em repouso/hover/mouse; anel aparece so na modalidade teclado.
- Quietude: outline de mouse continua none (nao percebido); nenhum outro elemento ganha ring novo.
- Aceite: screenshots de Tab parados exatamente nesses 2 elementos com anel >=2px visivel nos temas aplicaveis; repouso pixel-identico ao pre — se o anel aparecer em clique de mouse, a correcao esta errada.

## KW-N08 — glass misuse (hover em leitura + sombra colorida)
- Escolha: nos 11 GlassPanel de leitura sem onClick (hover:border-l-accent-* + shadow-2xl estatico — lista no censo C3: axioma-ev-fold-dinamico:71, estruturas-de-torneio:96, fator-psi-maluquice-humana:63, hermeneutica-blefe:60, laboratorio-chipev-vs-icmev:67, nos-de-calibragem:101, paradoxo-valuation:64, risco-de-ressurreicao:67, teto-equidade-river-icm:66, toy-games:90, voce-aprende-poker-errado:70), remover hover:border-l-accent-* e o shadow-2xl estatico, mantendo .glass-panel estrutural e a sombra token --shadow-sota-glass (globals:198; composicao duas camadas DESIGN ll.270-273). quem-sou:309 (cursor-default com hover:shadow arbitraria) -> remover o hover:shadow (leitura nao levanta). aulas/[slug]:61 (shadow-2xl shadow-emerald-500/10) -> remover o glow colorido, ficar com a sombra glass existente do painel. Harmonico: GlassPanel so marca data-interactive com onClick (GlassPanel.tsx:46) e o translateY ja e gated (globals:798-800) — leitura quieta e a regra escrita, nao gosto novo. smart-sniper:236 (hover:-translate-y-1) so entra se o ancestral for clicavel confirmado no patch; senao fica fora.
- Delta: hover sobre card de leitura fica sem filete/glow/levantamento; base achata para a elevacao unica do token.
- Quietude: paineis interativos (data-interactive=true) mantem hover globals:789-795; botoes SotaButton hover:shadow (:31/33/39/43) sao padrao excluido pelo censo — nao tocar.
- Aceite: screenshot hover em painel de leitura sem filete accent nem glow; base sem sombra emerald. Se o painel ficar flat sem a profundidade glass das duas camadas, passou do ponto — reprova nos dois sentidos.

## KW-N09 — scrollers internos x4 (sem .sota-scroll-inner, com overflow real)
- Escolha: adicionar a classe existente .sota-scroll-inner (globals:1401-1438; valores copiados do .files-hub, sem tocar a supressao global) aos 4 wrappers medidos com overflow efetivo @390: estado-da-arte/page.tsx:127 (sw389/cw276), validacao-smart-sniper/page.tsx:134 (sw398/cw276), BenchmarkPmevContent.tsx:440 (sw586/cw300) e :768 (sw429/cw340). Nenhum token novo; a classe ja e o padrao d5644a08 p/ drawer/codigo/tabela/mermaid.
- Delta: @390 thumbs finos (10px, rgba(148,163,184,.35)) aparecem so onde ha overflow real; @768+ so onde continuar havendo.
- Quietude: wrappers ja com a classe (SotaMarkdown mermaid/code/tabela) intocados; PmLensPanel scrollbar-hide com sw=cw (sem overflow efetivo) intocado; supressao global de scrollbar nao muda.
- Aceite: screenshots @390 nos 4 com thumb visivel exatamente nos wrappers com overflow; documento continua overflow 0; thumb aparecendo fora dos 4 = escopo errado.

## KW-N10 — motion reduced (pulse/spin fora dos blocos)
- Escolha (desenho motion-safe Fio): incluir as animacoes nomeadas nos blocos prefers-reduced-motion EXISTENTES (globals:672,:954,:1330) alterando so o comportamento sob reduce: quem-sou:406 animate-[spin_14s_linear_infinite] e :436 animate-[pulse_2.5s] -> animation:none sob reduce; animate-pulse (Header.tsx:347 dot online, Footer.tsx:222, ArticleVoiceNarration.tsx:74) -> animation:none sob reduce (o ponto continua visivel pela cor, nao pelo pulso); SotaButton.tsx:91 loading spin -> sob reduce, rotacao para mas o estado de carregamento segue nomeado por opacidade/aria (nunca some). Nenhuma animacao nova e criada; zero mudanca fora do media query.
- Delta: sem prefers-reduced-motion, nada muda; com reduce, home/quem-sou ficam quietos e informativos.
- Quietude: sliders (.sota-range-slider) e .glass-panel transitions ja cobertos (:672-695) nao sao reescritos.
- Aceite: emulacao reduce emulada (contexto do censo C8) com screenshots home/quem: nada girando/pulsando, loading ainda distinguivel; spinner invisivel sob reduce = reprova.

## KW-N11 — remocao CSS morto (.mobile-nav*)
- Escolha: remover o bloco .mobile-nav/.open/.mobile-nav-close/.mobile-nav-section-title/.mobile-nav a/i (globals.css:612-632) — grep no src inteiro confirma zero className (o drawer vivo usa ids/classes proprias do Header novo). Nenhuma substituicao: o drawer atual nao depende desse bloco.
- Delta visual esperado: zero (morto nao renderiza); qualquer diferenca em screenshot e sinal de consumidor escondido, nao efeito colateral aceitavel.
- Quietude: todo o resto do globals.css intocado; .sota-scroll-inner e blocos reduce permanecem.
- Aceite: grep pos-patch zero .mobile-nav em frontend/src + screenshots drawer/home identicos ao pre; diff visual qualquer = rollback do item isolado (o item e separavel dos demais).

## Elemento memoravel unico (direcao documentada — sem codigo nesta fatia)
A quebra cerimonial de secao do .sota-markdown-content — filete de acento + hairline no h2 (padrao SectionHeader, DESIGN.md ll.241-244), 1x por secao, SOMENTE nas superficies de leitura longa (/biblioteca/[slug], /aulas). E a assinatura autoral ja codificada no sistema; marca o ritmo cerimonial da leitura sem competir com dados do cockpit. KW-N01..KW-N11 NAO incluem este elemento como mudanca de codigo nesta fatia: ele e direcao registrada para o gate futuro decidir se a superficie de leitura o recebe/amplia; se o patch de leitura ja o contiver vindo do sistema, nao expandir alem do .sota-markdown-content existente.

## Regras de quietude por superficie
- Cockpit dark (biblioteca lista, benchmark, simulador): tonal puro, acento so como estado (DESIGN Accent-Is-Not-a-Surface ll.187-188); sem cerimonial, sem serifada fora do miolo, sem glow novo.
- Editorial light (home, quem-sou): serifada e o gesto; header/footer apenas ganham piso tatico (KW-N01/N02), nunca fundo ou borda nova em link-texto.
- Leitura longa (biblioteca/[slug], aulas): o filete do h2 e o unico acento permitido alem da moldura KaTeX existente; paineis sem hover-glow (KW-N08).
- Header/drawer/footer/erro404: utilitarios quietos — min-h e anel de foco, nunca superficie nova.
- Lab/simulator/templo/dashboard (fora desta fatia): intocados, sem cerimonial editorial importado.

## Recusas anti-template (nenhum item deve virar)
- Gradiente generico como fundo de secao ou card (acento puro so decora/texto/borda/glow, DESIGN ll.187-188).
- Card SaaS padrao com a mesma sombra em tudo e raio unico (Shapes por papel DESIGN ll.280-285; cards de dados sem elevacao ampla ll.302-303).
- Shadow-soma repetida fora de --shadow-sota-glass/glass-panel duas camadas (DESIGN ll.270-273; globals:198,782-795) e glow empilhado em cada card (Glass Structural Rule ll.275-276).
- Eyebrow ALL-CAPS novo sobre cada secao, entrada animada em toda secao e numero-hero sem sujeito (North Star = cockpit de metricas comparaveis, DESIGN ll.124-158; animacao nunca necessaria p/ compreender estado, ll.339).
- Restaurar scrollbar globalmente, remover guardas overflow globalmente ou criar breakpoint/token novo sem DESIGN.md no mesmo patch (Freeze O1 ll.136-148; unica excecao nomeada: promocao @theme font-display/font-serif, Onda O2 ll.207-212 — fora desta fatia).

## Criterio de rejeicao pre-gate herdado (regua Bolt)
Nao vira item sem medicao nova (bounding box renderizado, computed style, screenshot pareado, foco renderizado, contraste por estado): impacto medido / raio de alteracao decide. Fora por raio: seletor global em globals.css, remocao global de guardas, scrollbar global. Fora por categoria: decorativo nao-interativo <44, link inline de prosa como botao (KW-N06), widget ambiguo (slider opacity-0). Fora por falta de medicao ate o censo novo: CTA sm @768 como classe derivada (so bbox), p-8-only nao enumerados, SotaMarkdown:239 sem overflow medido na rota.

## Fechamento desta fatia
- Modo criador/escritor: este arquivo e a unica escrita; zero edicao em frontend/src; sem npm ci (markdown apenas); sem commit/push; stage somente deste arquivo.
- Linhas-base relidas no worktree: DESIGN.md ll.1-341 (completa nos hops req_f5d74ef6f63e; worktree base 8727937c confere com o HEAD lido) e globals.css trechos :198,:285-332,:589-592,:612-638,:668-697,:782-800,:1365-1438.
- Nao-verificado: nenhum screenshot novo gerado/inspecionado nesta fatia (uso os do censo2 em TEMP, lidos por descricao/bounding boxes do Argus); drawer @768/@1280 e error runtime seguem por codigo; twins CSV/JSON localizados por grep (BenchmarkPmevContent.tsx:17-18,:70), botoes renderizados nao re-medidos por mim.
