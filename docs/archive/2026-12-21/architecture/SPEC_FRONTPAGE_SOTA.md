---
title: "SOTA FRONTPAGE: ARQUITETURA TECNICA E TEORICA"
type: technical
status: active
owner: site-governance
id: spec-frontpage-sota
tipo: technical
escopo: site
autor: site-governance
criado_em: 2026-05-21
verificado:
  - "Conferido em 2026-12-21: getSystemPulse e /api/system-pulse nao tem match no codigo vivo; a home viva e frontend/src/app/(public)/page.tsx."
nao_verificado:
  - "Conteudo integral nao reexecutado; o arquivamento preserva o original e a lapide declara o motivo."
updated_at: 2026-12-21
---

# SOTA FRONTPAGE: ARQUITETURA TECNICA E TEORICA

> "O Edge Mudou de Lugar. A soberania agora pertence a quem domina a Geometria do Risco."

## 1. VISAO GERAL (EXEGESE)

A Frontpage do ecossistema SOTA nao e apenas uma interface de entrada, mas um **Manifesto Tecnologico Interativo**. Ela comunica a transicao do Poker tradicional (ChipEV) para o Poker Racional (ICM Quantum), utilizando uma linguagem visual de alta fidelidade e dados em tempo real.

## 2. PILARES TECNICOS (THE STACK)

### A. Mente Coletiva & System Pulse

Localizado no topo da pagina, o componente `getSystemPulse` realiza um handshake assincrono com o **Nexus Micro-server** (Backend Python).

- **Funcao:** Exibe o status da fila de tarefas (`tasks.running + tasks.pending`).
- **Filosofia:** Demonstra que o sistema e um organismo vivo, processando dados em background mesmo quando o usuario nao esta interagindo.

### B. Geometria do Risco (Hero Section)

A narrativa central foca no **ICM Pos-Flop** e no **Risk Premium**. A tipografia `text-gradient-sota` e o movimento `animate-fade-up` sao projetados para criar um impacto visceral, sinalizando a densidade do conteudo que o usuario encontrara nas camadas internas.

### C. Feature Cards (Matriz de Interacao)

Quatro vetores fundamentais sao apresentados com simetria fractal:

1. **Teoria ICM (Fundamentos):** Direciona para o estudo do *Downward Drift*, o mecanismo de contracao de range.
2. **Telemetria (Live Engine):** Conecta o usuario a sua **Assinatura Bayesiana**, revelando como a IA (Random Forest) modela suas tendencias.
3. **Doutrina (Knowledge Base):** Acesso ao Atlas Analitico, o repositorio de heuristicas soberanas.
4. **Simulacao (Analytical Quiz):** O laboratorio de estresse onde o usuario testa sua intuicao contra o **Teto do RP (41%)**.

## 3. IDENTIDADE VISUAL (SOTA GOLD STANDARD)

- **Geometria:** Uso extensivo de bordas `rounded-4xl` e `rounded-full` para evocar sofisticacao.
- **Camadas de Profundidade:** Glassmorphism (`backdrop-blur-xl`) aliado a gradientes radiais dinamicos que seguem o hover do mouse.
- **Animacoes:** Transicoes de 800ms a 1000ms para garantir uma sensacao de fluidez e "peso" (fisica da interface).

## 4. MAPEAMENTO DE ROTAS CRITICAS

- `GET /api/system-pulse` -> Nexus DB Summary.
- `HREF /aulas/icm-masterclass` -> Porta de entrada doutrinaria.
- `HREF /simulador` -> Acesso ao motor WebGPU.

---
*Documento gerado como rastro de auditoria da Frontpage v4.2 Gold. 2026-05-12.*
