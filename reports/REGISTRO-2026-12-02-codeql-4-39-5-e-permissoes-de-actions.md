---
id: registro-2026-12-02-codeql-4-39-5-e-permissoes-de-actions
tipo: registro
escopo: "Site -- bump do codeql-action de 4.39.4 para 4.39.5 (PR #137 do Dependabot aplicado localmente, sem merge de bot) e endurecimento das permissoes padrao de GitHub Actions do repositorio (write -> read, sem aprovacao de PR por workflow)"
autor: "DeepSeek V4.1 Flash Free <noreply@deepseek.com>"
criado_em: "2026-12-02T09:32:00-03:00"
commit: HEAD
classes:
  - interno
  - engenharia
  - seguranca
caminhos:
  - .github/workflows/codeql.yml
verificado:
  - "Diff restrito a .github/workflows/codeql.yml: init e analyze passam de 1bd86f2f (v4.39.4) para 915412ff (v4.39.5). Nenhuma outra linha mudou."
  - "O PR #137 do Dependabot tocava exatamente esses dois SHAs; o branch estava parado em 30/11 e reprovava em TS6307, erro que o master ja corrigiu."
  - "Permissoes de Actions do Site lidas pela API antes e depois: default_workflow_permissions write -> read; can_approve_pull_request_reviews true -> false."
  - "Os tres workflows do Site declaram permissions proprios (contents: read; o job do CodeQL declara security-events: write), entao o padrao read nao os restringe."
nao_verificado:
  - "Corrida do CodeQL e do SOTA CI com a versao nova: disparam depois do push; o resultado remoto nao existe no momento em que este texto e escrito."
  - "Branch protection do Site: continua desabilitada. Exige decisao de Tier 0 sobre checks obrigatorios e revisao, porque o fluxo atual publica direto no master."
revisoes_de_ancora:
  - registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
    caminhos:
      - .github/workflows/codeql.yml
    parecer: "Ancora reconferida em 2026-12-02. O registro de 2026-11-24 declarava .github/workflows/codeql.yml; este commit muda apenas os dois SHAs das actions, de v4.39.4 para v4.39.5, preservando linguagens, build-mode, config-file e a matriz. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
---

## O que mudou

O Dependabot abriu o PR #137 em 30/11 com duas atualizacoes agrupadas. Apenas
uma sobreviveu ao tempo: `github/codeql-action` de `v4.39.4` para `v4.39.5` nos
passos `init` e `analyze`. O branch nao acompanhou o `master` e reprovava em
`TS6307` (`s1-question-packs.json` fora do `tsconfig.test.json`), falha que o
`master` ja nao tem.

Mesclar o PR criaria um commit sem `Assinatura:` e sem `sha` de arvore. A
governanca exige os dois, e branch de bot entra na malha por merge local
revisado. Por isso o bump foi aplicado aqui, com o mesmo conteudo do PR, e o
PR sera fechado como supersedido por este commit.

## Permissoes de Actions

O repositorio estava com `default_workflow_permissions: write` e
`can_approve_pull_request_reviews: true`. Nenhum dos tres workflows depende
disso: todos declaram `permissions` explicitos. O padrao passou a `read` e a
aprovacao de PR por workflow foi desligada. E reducao de superficie, nao
mudanca de comportamento esperado.

## Limites

Branch protection segue desabilitada no `Site`. Ligar exigiria escolher checks
obrigatorios e revisao minima, o que muda o fluxo de publicacao direta no
`master`; fica como decisao de Tier 0, nao como efeito colateral deste commit.
