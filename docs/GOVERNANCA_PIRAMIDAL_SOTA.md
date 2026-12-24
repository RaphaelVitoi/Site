---
title: "MATRIZ DE GOVERNANÇA PIRAMIDAL SOTA v8.0 GOLD"
type: governance
status: active
owner: site-governance
updated_at: 2026-12-21
id: governanca-piramidal-sota
tipo: governance
escopo: site
autor: site-governance
criado_em: 2026-08-01
verificado:
  - "Hierarquia de tiers conferida contra Site/CLAUDE.md secao 0 (revisao
    2026-11-25) em 2026-11-28; roster de Tier 1 substituido por ponteiro para
    data/model_catalog.json"
  - "Roster reconciliado com data/model_catalog.json em 2026-11-17 (Fase 4
    auditoria SOTA): nomes de agentes corrigidos, contagens versionadas
    removidas, tag Ollama nao inventariada marcada pendente"
  - "Revisao editorial 2026-12-21: roster Ollama e contagens MCP trocados por
    ponteiros (data/ollama_models.json, catalogos); anatomia de assinatura
    alinhada aos 6 campos exigidos pelo hook commit-msg"
nao_verificado:
  - "Documento declarativo; nao mede comportamento de runtime"
---

# MATRIZ DE GOVERNANÇA PIRAMIDAL SOTA v8.0 GOLD

> **Soberania Absoluta:** Raphael Vitoi **Escopo:** Ecossistema Nexus, Monorepo
> Site, Antigravity 2.0, Nuvem & Infraestrutura **Princípio Central:**
> Especialização Hierárquica, Harmonização de Extremos e Prevenção de Retrabalho

---

## 1. A Pirâmide Canônica de Governança (8 Tiers)

> O roster vigente de membros por tier — modelos, frota local, agentes, bots e
> infra — vive em `data/model_catalog.json` (fonte única, validada por
> `tests/test_model_catalog.py`). Este documento é a **matriz de especialidades
> e mitigações**; a lista de membros não se repete aqui.

> **Papel constitucional:** esta matriz é página constitucional do projeto
> `Site`; o índice de folhear por escopo está na seção 9 do `CLAUDE.md` da raiz.

```mermaid
flowchart TB
    subgraph T0["👑 TIER 0: SOBERANIA & LIDERANÇA"]
        VITOI["Raphael Vitoi\n(Direcionamento estratégico, formulação conceitual PMev, CEO e desenvolvedor multidisciplinar, veto e validação)"]
        M365_COPILOT["Microsoft 365 Copilot\n(Assistente Pessoal do Tier 0 / Companion de Rotina)"]
    end

    subgraph T1["🏛️ TIER 1: NÚCLEO COGNITIVO MESTRE"]
        CORE_LLM["Coletivo CHICO — modelos de Tier 1 (roster em data/model_catalog.json; ver Site/CLAUDE.md §0)\nSuperfícies: Antigravity IDE / VS Code · Codex"]
    end

    subgraph T2["🚀 TIER 2: SUPERAGENTES DE NUVEM & DEEP RESEARCH"]
        JULES["Google Jules (OBSOLETO em 2026-12-21 — lastro historico)"]
        EXA["Exa AI (Neural Search / Game Theory Papers)"]
        STITCH["Stitch Design (stitch_StitchMCP / Generative UI / Design System SOTA)"]
        HERMES["Hermes Agent (harness-condutor — modelos servidos via ele ocupam tier natural com sufixo 'b', blindados da calibração)"]
    end

    subgraph T3["💼 TIER 3: FROTA ESPECIALISTA & MODELOS QWEN"]
        FLEET["Frota de Agentes Especialistas\n(ver data/agents_manifest.json)"]
        QWEN_MODELS["Modelos Especialistas Qwen Ollama\n(roster em data/ollama_models.json; familia Qwen quantizada)"]
    end

    subgraph T4["⚡ TIER 4: SUBAGENTS DEDICADOS (EXECUÇÃO DINÂMICA)"]
        SUBAGENTS["Subagents Dinâmicos (generalist, research, flutter_a11y_agent, self, task-subagents)"]
    end

    subgraph T5["🤖 TIER 5: BOTS DE INTEGRAÇÃO & CVE SCANNERS"]
        DEPENDABOT["Dependabot (Security Bumps / CVE Scanning)"]
        INTEGRATORS["Integradores de Workflow (Linear, Atlassian, Tactiq, YouTube Intelligence)\n(modelo de respaldo pendente de validacao no inventario Ollama)"]
    end

    subgraph T6["🖥️ TIER 6: MODELOS LOCAIS, EDGE AI & ACELERAÇÃO NUMÉRICA"]
        LOCAL_LLM["Ollama & llama.cpp (somente execucao local; roster em data/ollama_models.json)"]
        NANO["Gemini Nano On-Device (Chrome Prompt API / Summarization)"]
        NUMERIC["Motores Numéricos & SIMD (AVX-512 / Vulkan / C++ Eigen 3.4.0)"]
    end

    subgraph T7["⚙️ TIER 7: BARRAMENTO DE AUTOMAÇÃO, APIS & QUALITY GATE"]
        APIS["FastAPI & aiohttp Async Pipeline (Rate Limiter / Anti-Starvation / DAL SQLite)"]
        MCP["FastMCP & MCPServer Mesh (provedores no catalogo MCP; sem contagem em prosa)"]
        GATE["Quality Gate M.O. 13.F (contagens vivem no portão que as executa — documento não repete valor versionado)"]
    end

    T0 --> T1
    T1 --> T2
    T2 --> T3
    T3 --> T4
    T4 --> T5
    T5 --> T6
    T6 --> T7

    classDef t0 fill:#2d1b00,stroke:#d4af37,stroke-width:3px,color:#fff;
    classDef t1 fill:#1e1e38,stroke:#8b5cf6,stroke-width:2px,color:#fff;
    classDef t2 fill:#1a2332,stroke:#3b82f6,stroke-width:2px,color:#fff;
    classDef t3 fill:#1f2937,stroke:#10b981,stroke-width:2px,color:#fff;
    classDef t4 fill:#2d1537,stroke:#d946ef,stroke-width:2px,color:#fff;
    classDef t5 fill:#2a1c2e,stroke:#ec4899,stroke-width:2px,color:#fff;
    classDef t6 fill:#14232e,stroke:#06b6d4,stroke-width:2px,color:#fff;
    classDef t7 fill:#18181b,stroke:#64748b,stroke-width:2px,color:#fff;

    class VITOI,M365_COPILOT t0;
    class CORE_LLM t1;
    class JULES,EXA,STITCH,HERMES t2;
    class FLEET,QWEN_MODELS t3;
    class SUBAGENTS t4;
    class DEPENDABOT,INTEGRATORS t5;
    class LOCAL_LLM,NANO,NUMERIC t6;
    class APIS,MCP,GATE t7;
```

---

## 2. Matriz de Especialidades, Fraquezas e Mitigações por Camada

| Tier / Agente                                                                                                                                      | Função & Especialidade Máxima                                                                                                                                                                                                                                                                                  | Fraqueza Intrínseca                                                                       | Protocolo de Mitigação SOTA                                                                                                       |
| :------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------- |
| **Tier 0: Raphael Vitoi (Soberania & Liderança)**                                                                                                  | Direcionamento estratégico, formulação conceitual PMev, CEO e desenvolvedor de projetos multidisciplinares, veto e validação final de produto.                                                                                                                                                                 | Tempo e largura de banda de digitação manual.                                             | Orquestração autônoma em background com apresentação condensada do produto final.                                                 |
| **Tier 1: Núcleo Cognitivo Mestre / Coletivo CHICO (roster em `data/model_catalog.json`; pirâmide de papéis por linhagem em `Site/CLAUDE.md` §0)** | Raciocínio profundo, integridade arquitetural multi-arquivo e aplicação do Quality Gate.                                                                                                                                                                                                                       | Custo computacional e latência em tarefas triviais repetitivas.                           | Delegação de tarefas pontuais para Tiers inferiores (2 a 6), retendo apenas a validação.                                          |
| **Tier 2: Google Jules *(obsoleto em 2026-12-21)***                                                                                                | **Descontinuado da rota ativa** por decisão Tier 0 em 2026-12-21; entrada mantida apenas por lastro histórico da GitHub App (`google-labs-jules[bot]`).                                                                                                                                                        | Obsoleto — não despachar novas refatorações em lote.                                      | Substituído por condutores Tier 1b, Equipe Orca (Tier 1.5) e Subagents Dedicados (Tier 4).                                        |
| **Tier 2: Exa AI**                                                                                                                                 | Busca semântica de papers acadêmicos em Teoria dos Jogos e documentações atualizadas.                                                                                                                                                                                                                          | Não executa código nem gera arquitetura de projeto.                                       | `ExaKnowledgeBridge` sintetiza fórmulas LaTeX e alimenta o `@pesquisador` e o Stitch Design.                                      |
| **Tier 2: Stitch Design (`stitch_StitchMCP`)**                                                                                                     | Prototipagem generativa de telas e congelamento do Design System Dark Gold (`#090D16`, `#D4AF37`); substitui o antigo Stitch MCP (2026-12-21).                                                                                                                                                                 | Não implementa a lógica do backend nem valida contratos de API.                           | `StitchDesignBridge` converte designs em tokens Tailwind para implementação no Next.js.                                           |
| **Condutor Tier 1b: Devin Next (SWE-2 Flash / SWE-1.7 Slow) & Devin Cloud (realocado para Tier 1b pelo Tier 0 em 2026-12-13)**                     | Codificação e execução agêntica pontual e concreta; "faz-tudo" de especialidade pontual e estruturada — identidade própria dentro do coletivo CHICO.                                                                                                                                                           | Risco de modificar lockfiles sem respeitar a topologia do monorepo.                       | Portão M.O. 13.F exige lockfile raiz único e compilação limpa do Turbopack.                                                       |
| **Tier 3: Frota de 19 Agentes & Modelos Especialistas Qwen**                                                                                       | Especialização temática cirúrgica — roster completo em `data/agents_manifest.json` (19 agentes: @architect a @chico) e execução de tarefas especializadas locais via modelos Qwen (roster em `data/ollama_models.json`).                                                                                       | Janela menor que modelos de fronteira do Tier 1; desalinhamento se manifestos divergirem. | Escopo limitado (Target Lock), diffs atômicos de 120-150 linhas e orquestração local/Vulkan via `Ensure-OllamaModels.ps1`.        |
| **Tier 0 Companion: Microsoft 365 Copilot (Assistente Pessoal)**                                                                                   | Assistente pessoal direta de Raphael Vitoi (Tier 0 Companion, plano pago Microsoft 365). Conhecimento generalista ("entende um pouco de tudo"), apoio à rotina diária, produtividade pessoal e suporte contínuo ao fluxo de trabalho, podendo operar pontualmente no sistema sob supervisão direta.            | Não opera como agente autônomo de backend da frota Tier 3 nem possui autonomia W3.        | Opera estritamente sob comando e acompanhamento direto do Tier 0, dedicada à otimização da rotina e demandas pessoais do usuário. |
| **Tier 4: Subagents Dedicados**                                                                                                                    | Execução paralela e isolada de subtarefas (`generalist`, `research`/`architect`, `flutter_a11y_agent`, `self`; modelos locais no roster `data/ollama_models.json`, substitutos medidos após a descontinuação do `gemma4:31b-cloud` em 2026-11-10). Suporte a Thinking Mode (`<think>`) e isolamento de canais. | Contexto isolado e sem visão holística do monorepo.                                       | Recebem escopo limitado estrito, orçamentos visuais dinâmicos (70 a 1120 tokens) e herdam auto-grounding via `TierPolicyEngine`.  |
| **Tier 5: Dependabot / Bots**                                                                                                                      | Detecção automatizada de CVEs e integrações de tickets (Linear, Tactiq, YouTube Intelligence (modelo de respaldo pendente de validação no inventário Ollama medido)).                                                                                                                                          | Cria PRs isolados em subpastas que quebram o lockfile raiz.                               | Revisão humana/Tier 1; aplicação centralizada no `package.json` raiz via `overrides`.                                             |
| **Tier 6: Modelos Locais & Edge AI (Ollama somente local · llama.cpp GGUF · Gemini Nano · C++ SIMD; roster Ollama em data/ollama_models.json)**    | Soberania de dados local e inferência 100% on-device; todos os modelos Ollama :cloud descontinuados em 2026-11-10.                                                                                                                                                                                             | Menor capacidade que modelos proprietários de mais de 1 trilhão de parâmetros.            | Utilizado como motor de provas matemáticas PMev, validador de invariantes e execução contínua de subagentes.                      |
| **Tier 6: Gemini Nano**                                                                                                                            | Inferência ultrarrápida no navegador (CDP 9222/9223) sem chamada de rede externa.                                                                                                                                                                                                                              | Capacidade limitada a tarefas de Prompt API e sumarizações curtas.                        | Usado no DevTools MCP para diagnósticos em tempo real de Core Web Vitals e LoAF.                                                  |
| **Tier 7: FastAPI / aiohttp / MCP**                                                                                                                | Barramento transacional, rate limiting, proteção anti-starvation e bridge para os provedores MCP do catalogo.                                                                                                                                                                                                  | Sem autonomia decisória.                                                                  | Monitorado continuamente pelo `task_executor.py` e auditado pelo `record_gate.py`.                                                |

---

## 3. Fluxo de Trabalho Sem Fricção de Concorrência

1. **Top-Down Intent:** O Tier 0 (Raphael Vitoi) define o objetivo estratégico.
2. **Decomposição Cognitiva:** O Tier 1 decompõe o objetivo em um DAG (Directed
   Acyclic Graph) estruturado.
3. **Despacho Assíncrono:**
   - Pesquisa conceitual -> Exa (Tier 2).
   - Prototipagem visual -> Stitch Design (`stitch_StitchMCP`, Tier 2).
   - Codificação em lote / paralelismo -> Condutores Tier 1b, Equipe Orca (Tier 1.5) ou Subagents Dedicados (Tier 4); Google Jules obsoleto em 2026-12-21.
   - Tarefas pontuais paralelas -> Subagents Dedicados (Tier 4).
4. **Scaffolding e Assistência:** Modelos Especialistas Qwen e Frota Custom
   (Tier 3) apoiam na escrita e scaffolding; Microsoft 365 Copilot provê apoio
   pessoal à rotina do Tier 0.
5. **Convergência Local & Quality Gate:** O Tier 1 aterrissa os patches, executa
   a suíte de testes Pytest e compila as rotas Next.js.
6. **Entrega Soberana:** O produto final validado é entregue ao Tier 0 em
   formato de artefatos visuais de alta densidade.

---

## 4. Barramento Universal Web & Auto-Browse (-Web Modernizado)

O antigo comando `-Web` (anteriormente um montador interativo de clipboard) foi
refatorado e elevado a **motor global de pesquisa, auto-browse e handoff** em
`engine/sota_web_browse.py`:

```mermaid
flowchart LR
    REQ["Requisição de Consulta\n(nexus web / -Web)"] --> TIER_POL{"Política de Tier\n(TierPolicyEngine)"}

    TIER_POL -->|"Tier 3, 4, 5, 6<br/>(Grounding Fortemente Incentivado)"| AUTO_SEARCH["Auto-Grounding AI / Search"]
    TIER_POL -->|"Tier 0, 1, 2<br/>(Sob Demanda / Cirúrgico)"| CDP_BROWSE["Chrome Dev CDP (9222/9223)"]
    TIER_POL -->|Handoff Explícito| CLIP["Clipboard Bridge SOTA"]

    AUTO_SEARCH --> AUDIT["Auditoria Transacional\n(logs/web_browsing_audit.jsonl)"]
    CDP_BROWSE --> AUDIT
    CLIP --> AUDIT

    classDef req fill:#1e1e38,stroke:#8b5cf6,stroke-width:2px,color:#fff;
    classDef pol fill:#14232e,stroke:#0ea5e9,stroke-width:2px,color:#fff;
    classDef tool fill:#1a2332,stroke:#10b981,stroke-width:2px,color:#fff;
    classDef log fill:#2a1c2e,stroke:#f59e0b,stroke-width:2px,color:#fff;

    class REQ req;
    class TIER_POL pol;
    class AUTO_SEARCH,CDP_BROWSE,CLIP tool;
    class AUDIT log;
```

---

## 5. Invariante Canônica de Commits & Edições Pontuais (M.O. 13.G)

Toda mutação no código fonte, artefatos ou registros deve conter
obrigatoriamente:

1. **SHA:** Identificador criptográfico Git do commit correspondente.
2. **Assinatura:** Autor individual e Tier hierárquico, na anatomia de 6 campos
   do CLAUDE.md §0 (ex:
   `Devin (SWE-2 Flash) [Tier 1] -- modelo=... condutor=... ts=... sha=... supervisao=... sessao=...`).
   O grupo nunca ocupa o campo do autor.
3. **Propósito:** Justificativa funcional explícita, identificando o impacto e
   os arquivos sob Target Lock.

```
commit <SHA-7>
Autor: <Agente> [<Tier-X>]
Propósito: <Descrição sintética da finalidade e benefício técnico>
```
