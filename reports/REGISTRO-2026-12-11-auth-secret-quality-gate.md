---
id: registro-2026-12-11-auth-secret-quality-gate
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T15:45:47-03:00
commit: 829a9631
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "causa da falha do step WCAG no CI (run 48504783173, commit 558a1829):
    webServer do Playwright em loop 'AUTH_SECRET or NEXTAUTH_SECRET must be
    configured' ate o timeout de 120s"
  - "boot local do servidor de producao (:3100) sem secret: Ready + Error
    AUTH_SECRET + HTTP 500; com o dummy exato do config: Ready + HTTP 200"
  - "eslint e prettier limpos no config; playwright --list carrega 16 testes (8
    x 2 projetos) com AUTH_SECRET ausente do shell"
  - "precedencia: env real (secret de CI ou .env) vence o fallback via cadeia
    ||; fallback e segredo descartavel de harness localhost-only"
nao_verificado:
  - "suite WCAG completa em build fresco: prova definitiva e a run de CI
    pos-push deste commit (em acompanhamento)"
  - "job Security Headers & Architecture Quality Gate: skipped na run
    48504783173 (needs nao satisfeito pela falha do frontend) - fora do escopo
    desta correcao"
revisoes_de_ancora:
  - registro: "registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system"
    caminhos:
      - "frontend/playwright.quality.config.ts"
    parecer:
      "Bloco env.webServer adicionado com AUTH_SECRET descartavel de harness
      (fallback apos o env real) para o next start de producao do gate de
      qualidade bootar no CI sem .env/secret; testDir, projetos, timeouts e
      demais declaracoes do registro preservados."
---

# REGISTRO — AUTH_SECRET descartável no harness do gate WCAG

A run `48504783173` (commit `558a1829`, verificada pós-reboot via `gh`) falhou
no step `Run WCAG 2.2 AA and responsive simulator checks` por causa de ambiente,
não de conteúdo: o webServer do `playwright.quality.config.ts` sobe `next start`
(produção, `:3100`) e o guard `resolveAuthSecret()`
(`frontend/src/lib/server/auth-secret.ts`) lança erro fora de development/build
quando `AUTH_SECRET`/`NEXTAUTH_SECRET` estão ausentes — o CI não tem `.env` nem
secret configurado, então o servidor nunca ficou pronto e o Playwright estourou
o timeout de 120s. Correção no harness: bloco `env.webServer` com precedência
para o ambiente real (`AUTH_SECRET || NEXTAUTH_SECRET || dummy`), onde o dummy é
um segredo descartável rotulado, válido apenas para o servidor localhost de
checks de acessibilidade (sem sessões nem dados reais). O `next start` real fora
do harness continua fail-closed pelo guard.

Evidência (comandos literais desta rodada):

```text
gh run view 48504783173 (jobs/steps)      -> WCAG failure; build/typecheck/Jest/Python/CodeQL success
log do job frontend                       -> loop 'AUTH_SECRET or NEXTAUTH_SECRET must be configured' + 'Timed out waiting 120000ms from config.webServer'
boot :3100 sem secret (env vazia)        -> Ready + Error AUTH_SECRET + HTTP 500
boot :3100 com dummy exato do config     -> Ready + HTTP 200
playwright test --config=playwright.quality.config.ts --list (sem AUTH_SECRET no shell)
                                           -> Total: 16 tests in 1 file
eslint playwright.quality.config.ts      -> EXIT 0
prettier --check playwright.quality.config.ts -> EXIT 0
```
