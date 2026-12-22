---
id: spec-2026-12-22-bridge-conjunta-multimodelo
tipo: spec
escopo: Site e raiz multiprojeto
ecossistema: nexus-sota
autor: Tinsel Alpha Free <noreply@opencode.ai>
criado_em: "2026-12-22T11:55:00-03:00"
atualizado_em: "2026-12-22T11:55:00-03:00"
classes: [interno, spec, governanca]
caminhos:
  - docs/designs/SPEC_BRIDGE_CONJUNTA_MULTIMODELO.md
verificado:
  - "Medido 2026-12-22: o Orca opera 8 bots + subagentes com modelos distintos
    ao mesmo tempo; session_v2 registra por sessao filha (ex.:
    hy4-flash-free#high no subagente do Virtus) e cada bot tem launch proprio."
  - "Medido 2026-12-22: o gateway MCP :8933 serve 7 servidores / 95 tools e o
    Freehand consumiu o icm-skills-router por ele (15 tools validadas)."
  - "Medido 2026-12-22: llm/key_pool.py monta openrouter_t1=5, t2=10, t3=5,
    t4=12, dedicadas=3, gemini_flash_lite=9 chaves, com acquire adaptativo por
    saude."
  - "Pesquisado 2026-12-22: DeepSeek Harness
    (github.com/deepseek-ai/deepseek-harness) e MIT/TypeScript, arquitetura
    'everything is a plugin' sobre Cordis, developer preview com mudancas
    incompativeis, Web UI em :3080."
nao_verificado:
  - "Nenhuma fase implementada: este documento e plano, nao contrato executado."
  - "dsh nao foi instalado nem exercitado localmente; a permissividade
    plugin-first vem do README oficial."
  - "Roteamento de modelo por turno dentro de uma sessao nao existe hoje no
    ecossistema."
---

# Bridge Conjunta Multimodelo (BCM) — Spec de Planejamento

> Spec de planejamento sob o padrão SOTA de especificação
> (`~/.agents/egm/standards/sota-spec-standard.md`). Nenhuma linha de código é
> autorizada por este documento: cada fase exige spec própria detalhada antes de
> implementar (regra de `CLAUDE.md` §4).

## 1. Problema e Motivação

Cada harness do ecossistema fixa **um modelo por sessão**. Multimodelo hoje só
existe por multi-sessão: o Orca mantém 8 bots e subagentes simultâneos, cada um
com seu modelo, mas nenhuma conversa troca de modelo conforme o passo. Além
disso, cada harness (OpenCode, Orca, Freehand, Devin, DeepSeek Harness) tem seu
próprio canal de credencial e de ferramenta, o que duplica configuração e
telemetria.

A motivação é ter, no futuro, **todos os modelos ativos ao mesmo tempo na mesma
instância**, num harness permissível, sob uma política de roteamento e uma
governança únicas.

## 2. Goals & Non-Goals

**Goals**

- G1: um único substrato de credenciais (pool unificado) servindo qualquer
  harness.
- G2: ferramentas compartilhadas por todos (gateway MCP).
- G3: política de roteamento por papel/turno (camada **B**).
- G4: federação de runtime com vários modelos vivos na mesma instância (camada
  **A**).
- G5: rastro por execução (selos de despacho, ledger RL, HAC).

**Non-Goals**

- Substituir o Orca ou qualquer harness existente.
- Compartilhar contexto entre modelos distintos: o isolamento é invariante.
- Escrita concorrente na mesma malha (a regra monocrática continua).
- Implementar agora: este documento é planejamento.

## 3. Arquitetura Proposta

### 3.1 Componentes

| Camada          | Papel                                                   | Artefato existente                                                                      |
| :-------------- | :------------------------------------------------------ | :-------------------------------------------------------------------------------------- |
| 0 — Credenciais | uma chave saudável por provedor e por execução          | `llm/key_pool.py`, `freehand-sota.ps1`                                                  |
| 1 — Ferramentas | MCP compartilhado por todos os harnesses                | Gateway `:8933`, `nucleo/nucleo_compartilhado.json`                                     |
| 2 — Execução    | harnesses como nós (OpenCode, bots Orca, Freehand, dsh) | `~/.orca/bots/*`, `opencode.json`, `~/.freehand/config.json`                            |
| 3 — Política    | roteador de modelo por papel/turno (B)                  | `data/model_catalog.json`, `llm/routing_policy.py`                                      |
| 4 — Governança  | contrato, gate, rastro, memória                         | `schemas/orca_handoff_contract.schema.json`, `data/orca_rl_ledger.jsonl`, HAC, gate Ars |

A distinção **A × B** é de camada, não de alternativa: A é o substrato (camada 2
federada), B é a política (camada 3) que só existe se A fornecer o encanamento.

### 3.2 Fluxos de Dados (ida e volta)

1. Despacho → selo (`request_id`, `t`, `eta_s`) em
   `data/hm2/orca_dispatch_stamps.jsonl`.
2. Nó executa e responde no contrato `handoffResponse`.
3. `rl-record` herda `eta_s` do selo e deriva `actual_s`.
4. HAC avalia a janela de despachos por bot → promoção de memória/política ou
   bloqueio.
5. O aprendizado sobe comprimido (devolutório) e volta como política calibrada.

Contexto nunca cruza modelos: cruzam envelope, artefato e ledger.

### 3.3 Integração com Serviços e Gates Existentes

- Orca: já é a instância multimodelo (A parcial).
- ICM skills router: uma política de capacidade por domínio.
- Gate Ars e `fractal-delegation`: quem decide se uma fase sobe.
- `suite_verde`, `record_gate`, portão de âncora: exigência de qualquer fase.

## 4. Alternativas Consideradas

| Alternativa                           | Por que foi rejeitada (ou aceita)                                                                                 |
| :------------------------------------ | :---------------------------------------------------------------------------------------------------------------- |
| Só A (federar harnesses sem política) | Não otimiza custo por turno; muitos nós, mesma falta de roteamento.                                               |
| Só B (roteador num harness único)     | Cada harness reinventaria credencial e ferramenta; sem substrato comum.                                           |
| Harness monolítico único              | Colide com o feudo do condutor e com a compatibilidade por família de modelo.                                     |
| dsh como hospedeiro experimental      | **Aceita como fase 3**: plugin-first é o lugar natural para fundir A e B, mas está em preview e exige isolamento. |

## 5. Riscos, Limites & Mitigações

- **Vazamento de contexto entre modelos** → envelopes tipados; nunca transcript
  cruzado.
- **Concorrência de escrita** → lease de worktree, worktrees disjuntas e regra
  monocrática.
- **Custo descontrolado** → orçamento por modelo (medidor do Freehand, HAC),
  teto por papel.
- **Dialetos de protocolo** (responses/chat/anthropic) → adapter por provedor;
  nunca inventar campo.
- **Harness em preview** (dsh quebra compatibilidade) → pin de versão e worktree
  isolado.
- **Segredo** → só Windows Registry, nunca argv ou disco.

## 6. Target Scope & File Boundary

| Fase            | Alvos permitidos                                                                            | Fora de escopo                       |
| :-------------- | :------------------------------------------------------------------------------------------ | :----------------------------------- |
| F1 (B mínimo)   | `scripts/ops/autopoietic_daily_cycle.py`, `scripts/ops/orca_bridge.py`, manifesto de papéis | frontend, PMev                       |
| F2 (A federado) | `llm/key_pool.py`, config do gateway, lançadores                                            | bots de outro condutor               |
| F3 (dsh)        | worktree experimental próprio                                                               | repo canônico até haver spec própria |

## 7. Plano de Implementação por Fases

- **F0** — esta spec aprovada (Tier 0).
- **F1** — política por papel medida sobre o RL ledger existente; aceite:
  `por_bot` + `null_rate` com rastro por execução.
- **F2** — federação de estado entre 2 harnesses no mesmo hop; aceite: `recon/1`
  com endereço durável nos dois.
- **F3** — experimento `dsh` plugin-first em worktree isolado; aceite: plugin
  que expõe o gateway MCP e roteia 1 turno.

Cada fase só começa com spec própria detalhada.

## 8. Plano de Verificação (gates, testes, métricas)

- Por fase: testes herméticos, `suite_verde`, `record_gate` e portão de âncora
  aprovados, HAC medido.
- Métricas: `valid`/`null_rate` por bot; custo por turno; hops com endereço
  durável; tempo de reparo do gateway.
- Proibido: escrita concorrente na mesma malha; promoção de fato medido a
  estrutura.

## 9. Decisões Tomadas e Pendentes

**Tomadas**

- A e B são camadas: o investimento começa por B (política) e segue para A
  (substrato federado).
- `dsh` entra como hospedeiro **experimental** na fase 3, nunca como dependência
  canônica antes de spec própria.
- Segredo só no Registry; um escritor por camada.

**Pendentes (Tier 0)**

- Orçamento por modelo e por turno (teto em $ e tokens).
- Se o experimento `dsh` vira projeto versionado ou descartável.
- Prioridade relativa a PMev e às frentes P2 já abertas.
