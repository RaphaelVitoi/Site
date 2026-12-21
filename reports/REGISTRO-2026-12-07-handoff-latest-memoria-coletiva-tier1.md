---
id: registro-2026-12-07-handoff-latest-memoria-coletiva-tier1
tipo: registro
escopo:
  Site -- evolucao do HANDOFF_LATEST de copia congelada do M.O. para memoria
  coletiva enxuta do Tier 1 (incluidos 1b/1x), por ordem do Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T14:18:04-03:00"
atualizado_em: "2026-12-07T14:18:04-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - .claude/agent-memory/chico/HANDOFF_LATEST.md
  - reports/REGISTRO-2026-12-07-handoff-latest-memoria-coletiva-tier1.md
verificado:
  - medicao do arquivo anterior em 3240 linhas (copia congelada do M.O. de
    2026-10-30) antes da reescrita
  - reescrita enxuta como memoria coletiva do Tier 1 com ponteiros em vez de
    copias (handoff mais recente, fila viva e fatos duraveis)
nao_verificado:
  - suite completa e portoes reais de pre-commit (executam no commit desta
    operacao)
---

# REGISTRO 2026-12-07 — HANDOFF_LATEST vira memória coletiva enxuta do Tier 1

Ordem do Tier 0: o `HANDOFF_LATEST` deve ser a memória de Chico — ou seja, do
Tier 1 inteiro, incluídos os 1b/1x —, portanto coletiva; e bem menos registros
devem ir para lá. Evolução executada nesta sessão, para avaliação do Tier 0 no
retorno do break.

## Antes → depois

| antes (até 2026-12-07)                                                                                         | depois                                                                                                                             |
| :------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------- |
| 3.240 linhas: cópia integral e congelada do M.O. de 2026-10-30, com um bloco de handoff recente colado no topo | ~50 linhas: cabeçalho de papel, handoff mais recente (ponteiro ao envelope oficial), fila viva e conjunto mínimo de fatos duráveis |
| Divergia em silêncio do M.O. vivo a cada edição na raiz                                                        | Zero cópia: cada seção aponta para a fonte viva (M.O. da raiz, `reports/HANDOFF-*.md`, `CLAUDE.md`)                                |
| Todo handoff virava candidato a colar no arquivo                                                               | Curadoria severa por desenho: só o mais recente e o durável; o resto é ponteiro                                                    |

Nenhum envelope oficial foi tocado — os `reports/HANDOFF-*.md` seguem sendo o
arquivo dos envelopes; este arquivo volta a ser apenas o dedo apontando para o
último e para o que o coletivo precisa reter sem reler tudo. A cópia removida
era duplicação morta: o M.O. canônico sempre esteve na raiz multiprojeto.
