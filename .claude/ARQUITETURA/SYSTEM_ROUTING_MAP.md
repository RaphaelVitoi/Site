---
title: "Mapa de Roteamento de Tarefas (SOTA)"
type: routing
status: active
owner: site-governance
updated_at: 2026-11-29
---

# Mapa de Roteamento de Tarefas (SOTA)

> **Revisão de 2026-08-29 — este arquivo é escrito à mão.** O texto anterior
> dizia que ele é "gerado dinamicamente pela rotina
> `invoke_routing_map_visualization.ps1`" e que é "um artefato vivo que se
> atualiza conforme a configuração do sistema evolui". Essa rotina **não existe
> no repositório** — nenhum arquivo com esse nome, nenhuma referência a ela fora
> desta frase. Nada regenera este diagrama, e foi por isso que ele passou a
> nomear uma função que a produção não chama. Ao mudar o fluxo, edite aqui.

Este diagrama representa o fluxo de vida de uma tarefa, desde a ignição até a
absorção na memória coletiva.

```mermaid
graph TD
    subgraph "Fase 0: Ignição"
        A["<font size=5>👨‍💻</font><br/>Usuário"] -->|do.ps1 -Desc tarefa| B(do.ps1)
        B -->|HTTP POST| C{"API Server<br/>(task_executor.py)"}
        C -->|INSERT| D[("<font size=5>💾</font><br/>tasks.db")]
    end

    subgraph "Fase 1: Triagem"
        E(Worker) -->|get_tasks + UniversalArbitrator| F{"@dispatcher"}
        F -->|Gera Sub-tarefas| D
    end

    subgraph "Fase 2: Execução Especializada"
        E -->|get_tasks + UniversalArbitrator| G{"@implementor"}
        subgraph "Omnisciência Sistemica"
            direction LR
            H1["<font size=5>🧠</font><br/>RAG<br/>(memory_rag.py)"]
            H2["<font size=5>📜</font><br/>Agent Memory"]
            H3["<font size=5>🌍</font><br/>Global Context"]
        end
        H1 -->|Contexto| G
        H2 -->|Contexto| G
        H3 -->|Contexto| G
        G -->|Pensa| I{"<font size=g>🤖</font><br/>LLM API"}
    end

    subgraph "Fase 3: Materialização (God Mode)"
        I -->|Resposta| J("Orquestrador<br/>task_executor.py")
        J -->|apply_god_mode| K1["/<font size=5>📄</font><br/>Sistema de Arquivos/"]
        J -->|apply_god_mode| K2{"<font size=5>⚙️</font><br/>Shell"}
    end

    subgraph "Fase 4: Homeostase (Sucesso / Falha)"
        J --> L{Resultado}
        L -- Sucesso --> M("Tarefa 'completed'")
        L -- Falha --> N("Tarefa 'failed'")

        subgraph "Caminho da Simetria (Sucesso)"
            M --> M1("Log de Auditoria")
            M --> M2{"Auto-Handoff"}
        end

        subgraph "Caminho da Entropia (Falha)"
            N --> N1("Notificação de Erro")
            N --> N2{{"<font size=5>❤️‍🩹</font><br/>AUTOFIX<br/>(Mesmo Agente)"}}
            N --> N3{{"<font size=5>🧘</font><br/>RESONANCE<br/>(@maverick)"}}
        end
    end

    subgraph "Fase 5: Memória Coletiva"
        O("@skillmaster") -->|skillmaster_config.json job rag-ingest-daily| P("memory_rag.py ingest")
        P --> Q[("<font size=5>🧠</font><br/>ChromaDB")]
    end

    %% Styling
    classDef agent fill:#FFC300,stroke:#333,stroke-width:2px;
    classDef db fill:#DAF7A6,stroke:#333,stroke-width:2px;
    classDef script fill:#C70039,stroke:#FFF,stroke-width:2px,color:#FFF;
    classDef process fill:#581845,stroke:#FFF,stroke-width:2px,color:#FFF;
    classDef user fill:#FFF,stroke:#000,stroke-width:4px;

    class A user;
    class B,P script;
    class C,E,J,L,M2 process;
    class F,G,O,N2,N3 agent;
    class D,Q db;
```
