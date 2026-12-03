---
title: "REPOSITORY TAXONOMY"
id: taxonomia-canonica-de-documentacao-e-relatorios
tipo: especificacao
escopo: Site
ecossistema: gemini-antigravity
autor: claude@opus-5
criado_em: 2026-08-31T03:42:00-03:00
atualizado_em: "2026-12-02T12:00:00-03:00"
commit: 6f57d8c5d79f6397372c947a010caa2203b42448
classes: [interno, canonico]
caminhos:
  - CLAUDE.md
  - scripts/ops/record_index.py
  - scripts/ops/record_gate.py
  - reports/
  - docs/
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: 2026-08-31
  diretorios_canonicos: 4
  validacao_portao: record_gate
verificado:
  - taxonomia formalizada e alinhada ao record_index.py (docs e reports)
  - esquemas de frontmatter validados e compatíveis com pre-commit gate
nao_verificado:
  - nenhuma modificacao destrutiva em arquivos legados

supersede: null
revisoes_de_ancora:
  - registro: taxonomia-canonica-de-documentacao-e-relatorios
    caminhos:
      - CLAUDE.md
    parecer: >-
      Alteracoes aditivas e pontuais: registro do condutor Space-Bunny-Alpha em
      4 pontos (SS7 piramide, SS3 pools, Hermes/Orquestracao) e remocao de
      contagem de MCP na SS8.0. Nenhuma regra, tier ou threshold alterado.
      Revisado em 2026-09-29; diff: +290/-259 linhas.
  - registro: taxonomia-canonica-de-documentacao-e-relatorios
    caminhos:
      - reports/
    parecer: >-
      Diretorio: novos registros de 2026-09-29 e consolidacao de
      `revisoes_de_ancora` em 12 registros. Estrutura de diretorios, papeis e
      esquema documental nao mudou; a taxonomia permanece vigente. Revisado em
      2026-09-29; diff: +15/-0 linhas.
  - registro: taxonomia-canonica-de-documentacao-e-relatorios
    caminhos:
      - docs/
    parecer: >-
      Diretorio: `docs/INDEX.md` deixa de apresentar ordem de leitura como ordem
      de autoridade, e o link morto de MCP_ECOSYSTEM_TOPOLOGY foi corrigido.
      Nenhum papel, esquema ou contrato documental mudou. Revisado em
      2026-09-29; diff: +28/-18 linhas.
---

# TAXONOMIA CANÔNICA DE DOCUMENTAÇÃO, RELATÓRIOS E MEMÓRIA

## 1. Estrutura Canônica de Diretórios

Para eliminar qualquer ambiguidade, duplicidade de fontes ou fragmentação de
documentação, o repositório define **4 diretórios canônicos especializados**:

```text
.
├── reports/                  # Registros situados no tempo, auditorias, postulados e handoffs oficiais
├── docs/                     # Documentação canônica permanente, guias, specs e arquitetura viva
│   ├── architecture/         # Topologias, fluxos Mermaid e contratos de infraestrutura
│   ├── specs/                # Especificações funcionais e contratos de interface
│   ├── guides/               # Manuais operacionais, workflows e onboarding
│   └── math/                 # Formalismo de Teoria dos Jogos, PMev e Teoremas de Vitoi
├── .claude/agent-memory/     # Memória episódica e contextual viva dos 19 agentes
└── data/                     # Catálogos estruturados JSON e configurações de sistema
```

---

## 2. Divisão de Responsabilidades e Convenções de Nomenclatura

### 2.1. Diretório `reports/` (Registros e Auditorias Oficiais)

- **Natureza:** Documentos datados e situados no tempo. Registram o que foi
  medido, validado ou planejado em momentos específicos.
- **Padrões de Nomenclatura Obrigatórios:**
  - `AUDITORIA-YYYY-MM-DD-<slug>.md` — Auditorias técnicas e de segurança.
  - `VALIDACAO-YYYY-MM-DD-<slug>.md` — Relatórios empíricos de validação.
  - `POSTULADO-ATENCAO-<slug>.md` — Postulados de teste e integridade.
  - `HANDOFF-YYYY-MM-DD-<slug>.md` — Passagens formais de bastão e sessões.
  - `PLANO-ATENCAO-<slug>.md` — Planos arquiteturais e de curadoria estrutural.
- **Regra de Ouro:** **Obrigatório** conter frontmatter YAML com os **7 campos
  que o portão verifica** — `id`, `tipo`, `escopo`, `autor`, `criado_em`,
  `verificado`, `nao_verificado` (`CAMPOS_OBRIGATORIOS` em
  [`scripts/ops/record_gate.py`](../../scripts/ops/record_gate.py)). `classes`,
  `ecossistema`, `caminhos`, `config_medida`, `atualizado_em`, `commit` e
  `supersede` são contexto recomendado, não condição de aprovação. Medido em
  2026-12-02: 622 de 626 relatórios com frontmatter válido têm os 7 campos;
  nenhum campo de contexto alcança 600.

### 2.2. Diretório `docs/` (Conhecimento Permanente e Arquitetura Viva)

- **Natureza:** Documentação viva e duradoura do repositório. Descreve como o
  sistema opera hoje.
- **Estrutura de Subdiretórios:**
  - `docs/architecture/`: Diagramas de blocos, microsserviços, topologia de
    clusters.
  - `docs/specs/`: Especificações de componentes e interfaces de usuário.
  - `docs/guides/`: Guias práticos, atalhos de CLI e comandos do Dashboard.
  - `docs/math/`: Demonstrações de convexidade, axiomas e equidades de poker.

### 2.3. Diretório `.claude/agent-memory/` (Memória Viva dos Agentes)

- **Natureza:** Armazenamento dinâmico consumido pelo motor RAG e pelo runtime
  de inferência.
- **Arquivos Canônicos:**
  - `.claude/agent-memory/<agente>/MEMORY.md` — Aprendizados curados de cada um
    dos 19 agentes.
  - `.claude/agent-memory/chico/HANDOFF_LATEST.md` — Handoff ativo imediato.

### 2.4. Diretório `data/` (Catálogos Estruturados e Metadados)

- **Natureza:** Arquivos JSON tipados para parametrização do ecossistema.
- **Arquivos Canônicos:** `system_config.json`, `routing_map.json`,
  `agents_manifest.json`, `SYSTEM_OPERATIONS_MANIFEST.json`.
