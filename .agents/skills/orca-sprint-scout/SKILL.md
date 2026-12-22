---
name: orca-sprint-scout
description:
  Reconhecimento exploratório read-only em sprints da Equipe Orca — fan-out de
  até 4 subagentes `explore` em paralelo (Hy4 Flash Free, reasoning alto),
  consolidação com evidência endereçada e handoff para o gate Ars. Use quando a
  sprint tem incógnitas antes do plano de execução.
metadata:
  hermes:
    tags: ["orca", "subagentes", "reconhecimento", "read-only", "sprint"]
    category: governance
    related_skills:
      [
        "fractal-dispatch",
        "fractal-delegation",
        "marionetista",
        "sota-quality-gate",
      ]
triggers:
  - user
---

# Orca Sprint Scout SOTA — Reconhecimento Exploratório Read-Only

## Princípio

Nenhum plano de execução nasce de suposição. O scout abre **contextos frescos e
isolados** para mapear o desconhecido antes de qualquer escrita: quem consome o
quê, onde o fato mora, o que quebra se algo sair. O coordenador não compartilha
o próprio contexto com os exploradores — ele recebe **evidência endereçada** e
consolida.

O scout é **read-only por contrato**: subagentes `explore` não escrevem e o pai
não escreve durante a fase de reconhecimento. Achado que pede correção vira
proposta, nunca edição no meio da varredura.

## Quando usar

- Sprint com incógnitas antes do plano: "onde está X", "quem consome Y", "o que
  quebra se Z sair".
- Auditoria rápida de um perímetro: links mortos, ponteiros órfãos, drift entre
  documento e código.
- Levantamento de consumidores antes de remover/mover algo (medir antes de
  agir).
- Segunda opinião sobre um caminho de código que o coordenador não quer ler
  inteiro no próprio contexto.

## Quando NÃO usar

- A tarefa exige **escrita** (código, config, commit) → fluxo normal da sprint.
- A decisão é de arquitetura, gate ou governança → `fractal-delegation` / `Ars`.
- O trabalho é longo e dependente de build/teste real → worker supervisionado,
  não scout.
- Envolve segredo: subagente não recebe credencial nem lê `.env`.

## Delegação (dispatch table)

| Harness                                   | Ferramenta        | Perfil                              |
| :---------------------------------------- | :---------------- | :---------------------------------- |
| OpenCode / Orca (`opencode`, `opencode2`) | `subagent`        | agente `explore` — read-only nativo |
| Claude Code                               | `Agent`           | subagente read-only                 |
| Codex CLI                                 | `spawn_agent`     | agente efêmero                      |
| Antigravity / agy                         | `invoke_subagent` | subagente                           |
| Hermes Agent                              | task queue        | task Tier 2/3 read-only             |

**Regra dura:** se o harness não puder criar contexto fresco isolado e
read-only, **PARE** e declare. Nunca substitua por auto-exploração no mesmo
contexto do coordenador.

## Teto e orçamento

| Regra                         | Valor                                    | Fonte                                           |
| :---------------------------- | :--------------------------------------- | :---------------------------------------------- |
| Subagentes por bot por rodada | **≤ 4**                                  | `fractal-delegation` §6.3                       |
| Profundidade                  | **1** (`pai -> filhos folha`, sem netos) | `experimental.subagent_depth`                   |
| Modelo do subagente           | `opencode/hy4-flash-free#high`           | `opencode.json` (arbitragem Tier 0, 2026-12-22) |
| Steps por `explore`           | 12                                       | `agents.explore.steps`                          |

Uma pergunta por subagente. Sondas **ortogonais**: escopos que se sobrepõem são
duas medições da mesma coisa pagando duas vezes.

## Protocolo em 5 passos

1. **Enquadrar** a pergunta da sprint em uma frase e listar o que seria
   evidência suficiente para respondê-la.
2. **Fatiar** em até 4 sondas ortogonais, cada uma com escopo nominal:
   diretório, padrão de busca, exclusões e o formato da resposta.
3. **Despachar** em paralelo (`subagent`, agente `explore`) com o template
   abaixo. Cada sonda declara o que NÃO deve fazer.
4. **Consolidar**: tabela sonda → pergunta → evidência (`arquivo:linha` ou
   comando+saída) → veredito. O que não foi medido entra em `NAO_VERIFICADO`.
5. **Devolver** ao fluxo: se a sprint for `L3`, o consolidado vai ao gate `Ars`
   com `devolutorio`; o RL é lavrado por `rl-record` (com `--eta-s` quando o
   despacho declarou estimate).

## Template de prompt por sonda

```text
Reconhecimento read-only, sem escrita em repo.
Escopo: <diretório(s) ou componente>.
Pergunta única: <a pergunta desta sonda>.
Como buscar: <rg/git grep/leitura de arquivos; padrões e exclusões: .venv, node_modules, .git>.
Responda no formato: EVIDENCIA: <arquivo:linha ou comando+saída curta> | CONCLUSAO: <1 linha> | NAO_VERIFICADO: <o que não deu para medir>.
Não invoque outros subagentes. Não escreva arquivos. Não acesse segredos (.env, tokens).
```

## Contrato de saída

- Uma linha por sonda: `sonda N | pergunta | evidência | veredito`.
- Tabela consolidada e, no fim: `INVOCADOS: <n>` e `NAO_VERIFICADO: <lista>`.
- Nunca colar segredo; caminhos relativos ao repo.
- Se um subagente falhar ou estourar o teto, declare
  `sonda N: FALHOU (<motivo>)` e siga com as demais.

## Guardrails

- **Read-only:** subagentes não escrevem; o pai não escreve durante o scout.
- Sem `merge`/`push`, sem polling de PR/CI no scout (isso é do gate).
- Sem subagente de subagente (profundidade 1).
- Achado no território de outro condutor → registrar em `pendencias/<condutor>/`
  (§8.7), nunca corrigir por fora.
- Falso-verde é o pior resultado: verificação não executada se declara.

## Lastro medido (2026-12-22)

- **Virtus** (instância do bot, L1): 4 subagentes `explore` em paralelo,
  `hy4-flash-free#high`, 49,7 s; consolidado
  `reports: 1313 · docs: 151 · tests: 1 · scripts: 3`, conferido
  independentemente no disco (contagem idêntica).
- **Tinsel** (condutor): 1 `explore`, mesmo modelo, resposta em ~1 min.

## Handoff com a equipe

- Protocolo de delegação e pirâmide: `fractal-delegation`.
- Sprints longas e destrave por registro: `marionetista`.
- Gate de qualidade do consolidado: `sota-quality-gate`; gate bloqueante: `Ars`.
