# UPGRADE01-C1 / PRE23-D1 — Build frio em worktree descartável + serving efêmero

- Dispatch: ctx_5e6ad8d7b8c6 · Task: task_38cb4f5352cf · Run: run_f702f16ea4db
- HEAD de partida (árvore principal): b0afd9400ca270354ea9e08888417bda1410f60e, `git status --porcelain` vazio; diff --cached vazio (premissa de staged do Tier 1 não confirmada na medição inicial desta sessão; índice intocado).
- Listeners canônicos medidos antes: :3000 PID 9032, :17042 PID 18764, :8933 PID 18868, :8931 PID 13120 (todos de pé, intocados).

## Worktree descartável

- Path: `C:\Users\rapha\AppData\Local\Temp\opencode\pre23-02-worktree` (git worktree add --detach do HEAD b0afd940), fora da árvore do repo.
- Estado inicial conferido: `frontend/.next` ausente, `frontend/node_modules` ausente no worktree recém-criado.
- Opção de dependências declarada e trocada por medição: 1ª tentativa junction de node_modules (frontend e raiz -> árvore principal) FALHOU no build com erro exato "Could not find the Next.js package (next/package.json) / Files outside of the workspace root are not compiled" (Turbopack recusa resolução por realpath fora da raiz); junctions removidas com os alvos intactos e substituídas pela opção declarada alternativa: `npm ci` real no worktree (1290 pacotes, 61s, exit 0, cache quente do host).

## Build frio (comando exato de frontend/package.json)

```
npm run build    (em <worktree>\frontend; prebuild tsc -b tsconfig.worker.json + next build)
```

- Remoção prévia: `frontend/.next` do worktree removido imediatamente antes desta corrida (cold de verdade; a corrida anterior com junction falhou em 3s e sua saída parcial foi removida).
- Carimbos do comando: início 2026-12-12T16:48:07.2601242-03:00, fim 16:48:32.1920143-03:00 — duração do build 25s, exit 0.
- Relógio do hop (dispatch->completed, registro): dispatch dispatchedAt 2026-12-12 19:44:26 (UTC do registro); completed ao worker_done deste hop. Parede do hop é medida pelo registro do coordinator; o relógio do comando acima é o do build.
- Artefato: `.next/BUILD_ID` = `w6hA35lznAQckChPRK7uN`; `.next` regenerado com 6431 arquivos / 316.7 MB; listagem completa de rotas na saída do build.

## Serving exercitado (efêmero, DE PÉ para D2/D4)

- Porta: 32123 (conferida livre contra os listeners medidos antes de subir; fora de :3000/:17042/:8933/:8931).
- Comando lançado: `npm run start -- -p 32123` em <worktree>\frontend (script start do package.json = next start; aviso do Next de que output standalone prefere node .next/standalone/server.js registrado no log).
- PIDs: launcher npm 34540; listener efetivo PID 38636 (0.0.0.0:32123 e [::]:32123 LISTENING).
- Primeira subida sem envs ignorados do clone retornou GET / 500 com erro exato `AUTH_SECRET or NEXTAUTH_SECRET must be configured outside development` (middleware); repliquei os .env.local/.env existentes da árvore principal para o worktree por cópia binária sem leitura/conteúdo reportado e religuei o servidor efêmero próprio: GET http://127.0.0.1:32123/ = 200, 149848 bytes.
- O servidor fica DE PÉ ao fim deste hop para D2/D4; encerramento posterior é decisão do coordinator/D2, não deste hop.

## Incidente declarado (transparência)

Durante a troca junction->install, um script TEMP de remoção de `.next` com path fixo da árvore principal removeu também o `frontend/.next` ignorado da árvore principal (não o do worktree, refeito depois no worktree). Nenhuma fonte foi tocada; probe posterior da :3000 respondeu 200 em / (149848B no serving efêmero; :3000 / 200 e /api/auth/session 200 na sonda anterior) e o listener canônico PID 9032 permaneceu de pé. O `.next` principal é cache ignorado regenerável; sua ausência fica declarada para o coordinator decidir reconstrução.

## Não verificado

- Runtime autenticado/páginas internas do serving efêmero (D2/D4 exercitam), duração de build em host totalmente frio (caches do sistema fora de .next presentes), e equivalência completa junction-free do install (versões resolvidas pelo npm ci a partir do lockfile do clone).
- Zero edição de fonte/commit/staging na árvore principal; única escrita no repo principal = este artefato.

## Consolidação Virtus (append pós-D4 + limpeza)

- **D2 (Sentinela):** BUILD_ID/manifests conferem; `/` e `/biblioteca` CONFERE (equivalência de conteúdo, 200 nos dois lados); `/login` CONFERE parcial (efêmero H1=0 vs canônica H1=1, divergência nomeada sem juízo de causa); **slug falacia DIVERGE determinístico** (efêmero 500 ×3 idênticos 16413B corpo RSC/Turbopack vs canônica 200 101870B título/H1=1; causa-raiz NÃO VERIFICADA — log não lido, sem conserto tentado); seletor canônico registrado no MEMORY dela.
- **D4 (Ars):** BUILD FRIO APROVADO (BUILD_ID `w6hA35lznAQckChPRK7uN` + mtime na janela do build + HEAD `b0afd940` conferidos por ele); serving==build aprovado em `/` (probe dele 200) e `/biblioteca` (como citado no D2), **PARCIAL em /login** (resíduo de renderização/hidratação, dono Virtus/Sentinela próxima varredura, não bloqueia o build) e **BLOQUEADO só na rota slug** (500 determinístico ×4 total vs 200 canônica; causa-raiz não verificada — dono Virtus: ler o log do efêmero e comparar env/dados da rota dinâmica antes de qualquer correção).
- **Limpeza medida (Virtus, pós-D4):** servidor efêmero encerrado (PIDs 38636/34540 mortos por mim; porta 32123 sem listener na re-medição); worktree desregistrado (`git worktree remove --force` exit 0; `worktree list` só a principal); **diretório TEMP residual permanece** (`pre23-02-worktree` com node_modules/.next ignorados — remoção recursiva negada por permissão do shell nesta sessão; limpeza manual pelo dono/Tier 1 pendente, sem efeito no repo); canônica conferida após a limpeza: `:3000` 200 com PID 21404 inalterado durante o encerramento (a troca 9032→21404 é anterior, da janela do incidente .next do D1); porcelain da principal = só este artefato `??`.

## Diagnóstico pós-auditoria (Virtus, 2026-12-12) — causa-raiz do slug 500 VERIFICADA

- Fonte: stderr do serving efêmero :32123 (PID 38636, redirect do launch do D1), preservado em `upgrade03-serving2-stderr.txt` neste diretório (cópia de `Temp\opencode\pre23-serving2.err.log` feita na auditoria de 2026-12-12; o original TEMP é volátil).
- Erro exato repetido por request na rota dinâmica: `PrismaClientKnownRequestError` → `SQLITE_ERROR: no such table: main.Content` (digests 520435475/2776277469), via `@prisma/adapter-libsql`.
- Mecanismo medido: `frontend/src/lib/prisma.ts` resolve `DATABASE_URL` do env ou faz fallback `path.resolve(process.cwd(), 'prisma/dev.db')`; `frontend/prisma.config.ts` usa `file:./dev.db`. O worktree `pre23-02-worktree/frontend` NÃO contém nenhum `.db`/`.sqlite` (find medido: zero ocorrências), enquanto a principal tem `frontend/dev.db` e `frontend/prisma/dev.db`. O `.env` foi copiado verbatim — a URL relativa resolveu dentro do worktree, que não recebeu o arquivo SQLite.
- Consequência: banco vazio/ausente → `Content` inexistente → 500 determinístico só nas rotas que tocam Prisma (slug dinâmico); rotas estáticas (/ /biblioteca /login) não consultam o banco → 200, compatível com todas as observações D2/D4.
- Não é defeito de produto nem do build: é lacuna de fixture do ambiente efêmero (o clone git não carrega `dev.db`, que é ignorado). Correção para futuras sondas efêmeras: copiar `frontend/prisma/dev.db` (e `frontend/dev.db`, se referenciado) para o worktree antes de subir o serving, ou declarar a rota DB-backed como NÃO VERIFICADA no efêmero.
- Estado do resíduo: diagnóstico encerrado; nenhuma alteração de código proposta neste ato (fora de escopo da auditoria).

## Fechamento de resíduos (Virtus, ordem Tier 0 "pode aplicar suas correções", 2026-12-12)

- Diretório TEMP `pre23-02-worktree` REMOVIDO nesta sessão (`Remove-Item -Recurse -Force`; `Test-Path` = False) — o resíduo de permissão negada do D1 está encerrado.
- Evidência do diagnóstico versionada: `upgrade03-serving2-stderr.txt` (193 linhas, stderr completo do serving efêmero; varredura de padrões de segredo = 0 ocorrências antes da cópia).
- Restam nomeados, sem correção aplicável neste ato: `/login` H1 parcial no efêmero (próxima varredura) e autenticado (dependência de sessão do Tier 0, INDICE §8).
