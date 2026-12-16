---
id: registro-2026-12-15-orca-vercel-workspace-env
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Tinsel Alpha Free
criado_em: "2026-12-15T15:00:00-03:00"
atualizado_em: "2026-12-15T21:47:34-03:00"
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
nao_verificado:
  - "snapshot de auth do OpenCode (login interativo do Tier 0 no sandbox, depois
    snapshot; base ja construida)"
  - "orca vm recipe doctor --provision ponta a ponta (create + validacao do JSON
    + destroy)"
  - "orca vm env doctor --run-setup dentro do ambiente, apos o provisionamento"
  - "suspend e resume em workspace real via picker (doctor estatico cobre apenas
    a existencia dos comandos)"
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
      remotos, e apenas adiciona prisma db push + seed apos npm ci. O item
      nao_verificado daquele registro (npm ci + uv sync em worktree novo via
      orca.yaml) segue pendente e nao e encerrado aqui."
---

# Registro 2026-12-15 — ambiente efemero por workspace (Vercel Sandbox)

## O que este commit faz

- Adiciona a receita `vercel-sandbox-site` em `orca.yaml` (create, suspend,
  resume, destroy), com `passEnv` minimo para o token Git efemero.
- Cria os scripts de ciclo de vida em `scripts/orca-vm/`: no desktop Windows,
  launchers `.cmd` executam o `.sh` irmao sob Git Bash; o estado nao-secreto
  (snapshotId, scope, project, porta, repo, versao e sha256 do servidor Orca)
  fica em `scripts/orca-vm/vercel-state.json`.
- Repara `scripts/setup` para clone remoto: o bootstrap passa a semear o
  `frontend/prisma/dev.db` (prisma db push + seed) quando nao ha checkout
  principal de origem — o dev.db e gitignored e nao existe num clone limpo.

## Decisoes medidas na sessao

- Provider: Vercel Sandbox (unico CLI autenticado no desktop; plano Hobby,
  sessao maxima de 45 min — limitacao registrada, nao contornada).
- Modo: Orca-server. O `orca-ide serve` roda dentro do sandbox a partir do
  tarball oficial de release (versao 1.4.311, sha256 conferido no build).
- Agente no ambiente: OpenCode (unico CLI instalado no snapshot; assim o env
  doctor nao acumula warns de outros agentes nao autenticados).
- Git: repositorio publico (clone sem token); push usa GH_TOKEN efemero via
  GIT_ASKPASS dentro do sandbox, nunca escrito em arquivo.
- Scripts remotos sobem com `sandbox write` (bytes exatos), evitando o mangling
  de aspas do wrapper `.cmd` do CLI Vercel sob MSYS2.

## Pendente apos este commit

Build do snapshot base, login interativo do OpenCode (snapshot de auth), loop
`--provision` e `env doctor --run-setup` dentro do ambiente. Os ids dos
snapshots entram em `vercel-state.json` em commit seguinte desta branch.
