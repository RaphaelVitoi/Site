---
id: registro-2026-12-08-sonar-a11y-deps
tipo: registro
escopo:
  Site -- correcao dos achados SonarLint S6819 e S6847, harmonizacao Tailwind
  min-h-11, bump pypdf 7.3.1 e hypothesis 6.170.34 e latentes do HomeVideo
  expostos pela suite completa
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T15:06:02-03:00"
atualizado_em: "2026-12-08T15:06:02-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
  - frontend/src/components/simulator/MasterSimulator.tsx
  - frontend/src/components/simulator/SotaHubNavbar.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/components/ui/layout/SotaButton.tsx
  - frontend/src/components/home/HomeVideo.tsx
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - frontend/src/tests/simulator/simulatorNavigation.test.tsx
  - frontend/src/tests/app/headerDesktopNav.test.tsx
  - frontend/src/tests/app/page.test.tsx
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - S6819 corrigido com fieldset nomeado por aria-label e resets m-0 border-0
    p-0 (padrao da casa); teste estrutural FIELDSET vermelho para verde; layout
    da fileira conferido em navegador real em /simulador com captura full-page,
    grupos proporcionais intactos
  - S6847 corrigido movendo mouse, foco, blur e teclado do li estrutural para o
    trigger e os itens do submenu (elementos interativos); fonte unica de
    visibilidade em estado React preservada conforme navegando-disclosure M15; 5
    testes novos de contrato incluindo li nao abrindo e Escape devolvendo foco
    ao trigger
  - Tailwind harmonizado de min-h-[44px] para min-h-11 nos pontos de src
    (SimulatorNavigation, Header desktop e mobile, SotaButton, SotaHubNavbar,
    MasterSimulator); zero ocorrencias restantes em src fora da assercao
    negativa do teste
  - deps com pisos atualizados (pypdf 7.3.1 e hypothesis 6.170.34 nos pontos do
    pyproject e no requirements) e uv.lock relocado somente nesses dois pacotes;
    sync completo --all-groups --all-extras; versoes instaladas conferidas por
    metadados e imports; consumidores verdes com 19 testes passed
    (test_file_slicing e test_sota_deps_roi_2026_11)
  - adjacente descoberto pela suite completa e corrigido na raiz -- HomeVideo
    sem feature-detection (matchMedia nao-funcao e play() nao-promise quebravam
    page.test no jsdom) guardado no padrao de SotaBackground; assercao stale de
    cor arbitraria atualizada para o token text-light-text-muted vigente
  - validacao integral pos-mudancas -- jest 814/814 em 125 suites, typecheck
    exit 0, eslint exit 0 nos arquivos tocados, gate CWV APPROVED SOTA GOLD no
    perfil 9226 sem fallback (artefato 150447, axe 0, 0 erros e 0 warnings)
nao_verificado:
  - painel SonarLint do IDE reexecutado apos o commit (a conformidade estatica
    esta provada pelos testes estruturais e pelo eslint; o diagnostico do editor
    nao foi reaberto por este condutor)
  - saida lateral pela ponte pt-4 do painel do Header sem passar por trigger ou
    itens pode manter o painel aberto ate a proxima interacao com a navegacao
    (residuo de borda do desenho por elementos interativos; caminhos de foco e
    teclado sem residuo)
  - primeira execucao do ritual das 23:30 e arbitragem do portao 8.3 pelo Tier 0
---

# REGISTRO 2026-12-08 — Sonar a11y, Tailwind canônico e deps sincronizadas

Por ordem do Tier 0, os dois achados SonarLint de acessibilidade, a sugestão
Tailwind e os dois bumps de dependência foram tratados na raiz e harmonizados. O
`role=group` improvisado virou `fieldset` nomeado no padrão que a casa já usa;
os handlers do menu migraram do `<li>` estrutural para os elementos interativos,
sem tocar na fonte única de visibilidade em estado React que o M15 fixou; e os
pisos de pypdf e hypothesis subiram com lock, sync e consumidores verdes. A
suíte completa ainda expôs dois latentes do `HomeVideo` (feature-detection
ausente) e uma asserção stale de cor — ambos corrigidos no ponto certo, com a
validação integral verde e o gate CWV aprovado sobre o resultado.
