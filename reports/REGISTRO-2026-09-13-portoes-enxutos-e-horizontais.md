---
id: registro-2026-09-13-portoes-enxutos-e-horizontais
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: claude@opus-5
criado_em: '2026-09-13T14:54:58-03:00'
atualizado_em: '2026-09-13T14:54:58-03:00'
classes: [interno, medido, portao, governanca, desempenho]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  so: Windows
  python: '3.14.6'
  git: 2.55.0.windows.5
  congelada_em: '2026-09-13'
caminhos:
  - scripts/ops/record_gate.py
  - .husky/commit-msg
  - .husky/pre-push
verificado:
  - record_gate com stage vazio -- 22,3 s antes e 1,5 s depois, mesma lista de 5 pendencias
  - cProfile do record_gate -- 20,6 s de 23,7 s em 368 subprocessos git show, um por arquivo do corpus
  - textos_do_indice le o corpus num unico git cat-file --batch e cai para a arvore so no que falta ao indice
  - cwv_gate cronometrado por fase -- CVE 20,0 s de 25,9 s; SRI 0,3 s; higiene do stage 0,6 s
  - o cwv_gate rodava tres vezes sobre o mesmo conteudo -- pre-commit, pre-push e CI
  - o pre-push deixou de repetir npm run sota:audit; pre-commit e CI seguem executando o portao
  - commit-msg com as mesmas regras e cada rejeicao em ate 3 linhas terminando no comando de correcao
  - testes de hook, suite_verde, leitura do indice, merge e indice de registros -- 103 aprovados
  - Tier 0 mediu o ciclo commit e push em cerca de 15 min com o Claude, variando com volume, ancoras e complexidade
  - Tier 0 mediu erros por ciclo -- Claude Opus 5 3 a 4, GPT Sol e Astra 2 a 3, Gemini cerca de 7
nao_verificado:
  - o efeito da mudanca nos erros por ciclo de cada familia de modelo
  - o custo do cwv_gate fora desta maquina
pendencias:
  - id: pend-2026-09-13-cache-da-fase-cve
    o_que: Cachear a fase 3 do cwv_gate pelo conteudo dos lockfiles, preservando o veredito e os testes de veracidade -- 20 s por commit
    dono: Claude Opus 5
    prazo: 2026-09-20
  - id: pend-2026-09-13-custo-da-revisao-de-ancora
    o_que: Decidir como reduzir o custo do G2 -- esta otimizacao de 30 linhas exigiu revisar 13 registros historicos a mao
    dono: Tier 0
    prazo: 2026-09-20
---

# Portões enxutos e horizontais

Pedido do Tier 0 em 2026-09-13: modelos gastavam tempo em pre-commit, commit,
pre-push e push redundantes, e erravam por mensagens escritas no idioma interno
de um só modelo.

## O que mudou

| Portão | Antes | Depois |
| :--- | ---: | ---: |
| `record_gate`, stage vazio | 22,3 s | 1,5 s |
| `sota:audit` no pre-push | 26-42 s | removido; segue no pre-commit e no CI |
| rejeição do `commit-msg` | até 15 linhas | até 3 linhas, com o comando de correção |

## Próximo corte

A fase de CVE do `cwv_gate` custa 20 s por commit e só muda quando um lockfile
muda. O custo do G2 também ficou medido: esta otimização exigiu revisar 13
registros históricos que apenas citavam o arquivo.
