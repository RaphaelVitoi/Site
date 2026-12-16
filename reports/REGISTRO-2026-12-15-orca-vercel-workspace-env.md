---
id: registro-2026-12-15-orca-vercel-workspace-env
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Tinsel Alpha Free
criado_em: "2026-12-15T15:00:00-03:00"
atualizado_em: "2026-12-16T00:18:31-03:00"
classes:
  - codigo
  - interno
  - medido
verificado:
  - "bash -n nos 9 scripts (6 locais + 3 remotos) em scripts/orca-vm -- sintaxe
    OK"
  - "py_compile + ruff check + ruff format --check em
    scripts/ops/orca_worktree_bootstrap.py -- exit 0"
  - "orca_worktree_bootstrap.py --check --json no checkout principal -- ok=true,
    dev_db_has_content=true, core_bare=false"
  - "orca vm recipe doctor vercel-sandbox-site --json (modo estatico, sem
    provisionar) -- ok=true, 6 de 6 checks pass, nenhum warn"
  - "sonda em sandbox Vercel real (nome descartavel, removido pelo trap): Ubuntu
    26.04, sudo sem senha, node 24, uv, gh, python3 e opencode pre-instalados na
    imagem universal; 64 GB de disco; exec apos stop revive a sessao; docker,
    fly e modal ausentes no desktop"
  - "primeira tentativa do build base falhou de forma instrutiva: o MSYS2 do Git
    Bash converteu o env ORCA_PROJECT_ROOT=/vercel/site em caminho Windows ao
    spawnar o vercel.cmd, e o clone nasceu sob um path com dois-pontos e espaco,
    quebrando a resolucao de scripts do npm; correcao na sequencia
    (MSYS_NO_PATHCONV=1 nos scripts locais + guarda de path absoluto nos
    remotos); nenhum sandbox vazou (o trap removeu)"
  - "segunda tentativa expos o outro lado da conversao: sob MSYS_NO_PATHCONV=1 o
    node.exe local nao abria o path MSYS do vercel-state.json e os sha256 liam
    vazios; correcao (cygpath -w explicito nas chamadas locais ao node) provada
    fora do sandbox: scope, sha256 x64 e porta lidos corretamente do state"
  - "terceira tentativa: clone, npm ci (38s) e uv sync verdes no sandbox; restou
    o ramo de criacao do dev.db -- DATABASE_URL=file:./dev.db resolvia para
    frontend/dev.db (0 bytes; o config resolve relativo ao frontend/) e o npm
    run seed esta morto no repo inteiro (ts-node 10 contra o TypeScript atual;
    Prisma 7 exige driver adapter que o seed.ts nao passa; as funcoes de seed
    sao no-op). Reproduzido localmente em DB descartavel (118784 bytes, tabela
    Content presente apos db push com file:./prisma/dev.db); correcao: db push
    no path canonico, sem invocar o seed morto, com o porquê documentado no
    codigo"
  - "snapshot base construido no Vercel Sandbox (commit 44a29a72, opencode
    1.19.6 da imagem universal, orca-server 1.4.311 sha256-conferido); id
    gravado em scripts/orca-vm/vercel-state.json; nenhum sandbox temporario
    vazou nos traps"
  - "snapshot de auth construido apos login interativo do Tier 0 (opencode
    1.19.6, provedor OpenCode, chave inserida no wizard); id autenticado gravado
    no state; sandbox de auth removido"
  - "ciclo de vida exercitado em instancia manual: create (boot do autenticado +
    serve --recipe-json), suspend (stop + auto-snapshot), resume (revive +
    pairing novo emitido) e destroy, todos exit 0"
  - "orca vm env doctor --run-setup dentro do ambiente: ok=true, exit 0;
    setup.run pass; git.push pass apos credential helper global que le GH_TOKEN
    do ambiente (token efemero via --env, nunca em arquivo); unicos warns sao
    agent.claude e agent.codex -- a imagem universal vendor pre-instala os dois
    sem login, e o agente escolhido (OpenCode) esta autenticado; warns aceitos e
    explicados, nao removidos da imagem"
  - "orca vm recipe doctor --provision oficial: ok=true, 9 de 9 checks pass,
    create+destroy executados pelo doctor. Tres causas de falha intermediarias,
    todas corrigidas: cmd.exe rejeita path com barras (comandos da receita usam
    backslash); captura via $() do create substituida por log (EOF de pipe
    segurado por helper); e o passEnv precisou liberar VERCEL_TOKEN -- sem ela o
    CLI travava em device-auth por 20 min (provado com env minimo: so a variavel
    restaura a sessao)"
  - "quota Hobby de Snapshots Storage (402) destravada apagando o snapshot base
    (7,9 GB) por decisao do Tier 0; o autenticado permanece. Refazer auth
    exigira reconstruir a base (scripts/orca-vm/vercel-base-snapshot.cmd)"
nao_verificado:
  - "workspace real via picker apos o merge na master (a receita so aparece como
    opcao Run on com o orca.yaml no checkout primario; o doctor ja roda em
    qualquer branch)"
  - "primeiro create pos-merge: o checkout remoto sai do commit da branch para a
    master e o ensure-repo reinstala deps uma vez (marcador .orca-env-built
    difere), comportamento esperado e limitado a uma vez"
  - "terminais de agente no workspace herdam GH_TOKEN do processo serve para o
    credential helper (o env doctor manual passou o token via --env do exec; a
    propagacao para terminais lancados pelo runtime nao foi exercitada sem o
    teste de workspace do picker)"
caminhos:
  - orca.yaml
  - .gitignore
  - scripts/ops/orca_worktree_bootstrap.py
  - scripts/orca-vm/vercel-state.json
  - scripts/orca-vm/vercel-create.sh
  - scripts/orca-vm/vercel-resume.sh
  - scripts/orca-vm/remote/base-build.sh
  - scripts/orca-vm/remote/ensure-repo.sh
  - scripts/orca-vm/remote/start-serve.sh
revisoes_de_ancora:
  - registro: registro-2026-09-14-benchmark-icm-chipev-em-hand-history-e-next-env
    caminhos:
      - .gitignore
    parecer:
      "Mantido vigente: a mudanca no .gitignore adiciona apenas a entrada
      .orca-env-built (marcador que vive so no sandbox efemero); nenhum padrao
      ancorado por este registro foi alterado ou removido."
  - registro: 2026-09-22-auditoria-frontend-4-itens
    caminhos:
      - .gitignore
    parecer:
      "Mantido vigente: idem -- so entra .orca-env-built; as ancoras de
      next-env.d.ts e demais arquivos desta auditoria permanecem intactas."
  - registro: registro-2026-11-12-gitignore-claude-symlinks
    caminhos:
      - .gitignore
    parecer:
      "Mantido vigente: nenhuma regra de symlink ou excecao existente foi
      tocada; a entrada nova cobre somente o marcador do ambiente Orca/Vercel."
  - registro: registro-2026-11-12-gitignore-history-e-extensions
    caminhos:
      - .gitignore
    parecer:
      "Mantido vigente: idem -- acréscimo aditivo de uma entrada ignorada, sem
      remover nem estreitar os ignores ancorados."
  - registro: registro-2026-11-15-harmonizacao-sota-champions-seguranca
    caminhos:
      - .gitignore
    parecer:
      "Mantido vigente: a harmonizacao ancorada segue valendo; o .gitignore so
      ganha a linha do marcador .orca-env-built."
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
      - orca.yaml
    parecer:
      "Mantido vigente: scripts.setup, setupAgentStartupPolicy=wait-for-setup e
      a politica de segredos via .worktreeinclude nao mudaram; o bloco
      environmentRecipes e aditivo e nao altera a skill ancorada."
  - registro: registro-2026-12-13-upgrade-equipe-orca-5-pontos
    caminhos:
      - orca.yaml
      - scripts/ops/orca_worktree_bootstrap.py
    parecer:
      "Mantido vigente: o bootstrap continua clonando o dev.db do checkout
      principal quando ele existe (caminho local intacto, --check ok=true
      medido); o ramo novo so dispara em missing_source, caso dos clones
      remotos, e apenas adiciona prisma db push no path canonico apos npm ci (o
      seed do repo esta morto — ts-node incompatível e Prisma 7 sem adapter — e
      e no-op de log; nao invocado). O item nao_verificado daquele registro (npm
      ci + uv sync em worktree novo via orca.yaml) foi exercitado no sandbox via
      orca vm env doctor --run-setup, mas segue formalmente pendente no registro
      original ate o workspace via picker apos o merge."
---

# Registro 2026-12-15 — ambiente efemero por workspace (Vercel Sandbox)

## O que este commit faz

- Adiciona a receita `vercel-sandbox-site` em `orca.yaml` (create, suspend,
  resume, destroy), com `passEnv` minimo para o token Git efemero.
- Cria os scripts de ciclo de vida em `scripts/orca-vm/`: no desktop Windows,
  launchers `.cmd` executam o `.sh` irmao sob Git Bash; o estado nao-secreto
  (snapshotId, scope, project, porta, repo, versao e sha256 do servidor Orca)
  fica em `scripts/orca-vm/vercel-state.json`.
- Repara `scripts/setup` para clone remoto: o bootstrap passa a criar o
  `frontend/prisma/dev.db` via `prisma db push` no path canonico quando nao ha
  checkout principal de origem — o dev.db e gitignored e nao existe num clone
  limpo (o `npm run seed` morto do repo nao e invocado; ver docstring de
  `_seed_dev_db` em `scripts/ops/orca_worktree_bootstrap.py`).

## Decisoes medidas na sessao

- Provider: Vercel Sandbox (unico CLI autenticado no desktop; plano Hobby,
  sessao maxima de 45 min — limitacao registrada, nao contornada).
- Modo: Orca-server. O `orca-ide serve` roda dentro do sandbox a partir do
  tarball oficial de release (versao 1.4.311, sha256 conferido no build).
- Agente no ambiente: OpenCode (escolhido pelo Tier 0 e autenticado no snapshot;
  a imagem universal da Vercel tambem traz Claude, Codex e Pi, que geram dois
  warns explicados no env doctor — nao foram removidos).
- Git: repositorio publico (clone sem token); push usa GH_TOKEN efemero via
  GIT_ASKPASS dentro do sandbox, nunca escrito em arquivo.
- Scripts remotos sobem com `sandbox write` (bytes exatos), evitando o mangling
  de aspas do wrapper `.cmd` do CLI Vercel sob MSYS2.

## Estado ao fim da sessao de construcao

Snapshot base construido e depois **apagado por decisao do Tier 0** para
destravar a quota Hobby de Snapshots Storage (402); o snapshot autenticado
permanece em `vercel-state.json` e e a fonte de todos os creates. Login
interativo do OpenCode executado pelo Tier 0, snapshot de auth construido, ciclo
create/suspend/resume/destroy exercitado, `env doctor --run-setup` dentro do
ambiente verde (`ok=true`, dois warns explicados de agentes da imagem universal)
e `recipe doctor --provision` oficial verde (9/9).

Limites vivos: sessao de sandbox no plano Hobby limitada a 45 min; cada suspend
grava um snapshot de ~7,9 GB (a quota volta a apertar com poucos workspaces
dormentes — apagar snapshots de suspend antigos ou subir de plano); o workspace
via picker so aparece apos o merge deste `orca.yaml` na master, e o primeiro
create pos-merge reinstala deps uma vez no remoto.
