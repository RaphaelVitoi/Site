# UPGRADE01-C1 — Build de produção limpo independente (Artifex)

- Dispatch: ctx_918757baedfd · Task: task_166c3c6d8271 · Run: run_d931b218058f
- HEAD de partida: 8e21195b1b5e03f8677c4b08b404d73d1f517944 (`feat(equipe-orca): upgrade com blueprint, propagacao verificada e Ars deputado`)
- Status de partida: `git status --porcelain` vazio (limpo) — divergência declarada vs premissa da spec de "2 linhas staged do Tier 1": no início medido não havia staged nem unstaged; nada foi tocado por este hop.
- Versões: node v26.12.1, npm 11.20.0 (ambiente medido).

## Comando exato (lido de frontend/package.json)

```
npm run build    (em C:\Users\rapha\.gemini\Site\frontend; script build = "next build", precedido pelo prebuild tsc -b tsconfig.worker.json do npm)
```

## Build limpo

- Remoção declarada antes do build: `frontend/.next` existente (11028 arquivos) removido por script TEMP (shutil.rmtree); pós-remoção confirmado ausente. `.next` é ignorado pelo git.
- Início: 2026-12-12T14:18:38.8315906-03:00
- Fim: 2026-12-12T14:19:01.5784847-03:00
- Duração por carimbos: 23s (parede do comando, incluindo prebuild)
- Exit code: 0

## Evidência do artefato produzido

- `.next/BUILD_ID` = `eDbCGDwRkDOfYCalOmaW4`
- `frontend/.next` regenerado: 6753 arquivos, 430.4 MB
- Saída do build com a listagem completa de rotas (estáticas ○, SSG ●, dinâmicas ƒ e Proxy/Middleware) capturada em log de trabalho TEMP; nenhuma linha de erro no tail final.
- `git status --porcelain` após o build: vazio (artefatos ignorados; zero fonte tocada).

## Declarado

- Nenhum servidor foi subido ou derrubado neste hop (build não precisa de servidor); listeners canônicos intocados.
- Zero edição de código-fonte, zero commit/push/staging. Única escrita no repo: este artefato.
- Não verificado: runtime servido a partir deste build (conferência é do C2/Sentinela), e duração de build frio sem cache quente do host (os 23s acima são com os caches do sistema presentes fora de `.next`).
