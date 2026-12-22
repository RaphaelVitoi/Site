# Nexus PMev

Plataforma de pesquisa e simulação em ICM pós-flop e Perspectiva Matemática (PMev): teoria, laboratórios interativos e benchmark público num só lugar.

O que você encontra:

- **Simulador ICM/PMev (WASM)** — laboratório de mesa final com execução WASM no navegador: escolha um cenário do Atlas, ajuste stacks e prêmios e compare equidade, pressão e frequências entre ChipEV e ICMev. (`/simulador`)
- **Biblioteca** — artigos teóricos, mecânicos e laboratórios documentados, com busca instantânea e categorias como Enciclopédia e Tratados. (`/biblioteca`)
- **Enciclopédia PMev** — 17 obras de pesquisa reunindo a teoria da Perspectiva Matemática, dos fundamentos axiomáticos aos modelos formais. (`docs/research/pmev/`)
- **Benchmark PMev** — paper vivo e falsificável: 15.459 estados reais ICM × ChipEV, matriz de sensibilidade PMev vs ICMev, ledger de hipóteses H1–H12 e exportação JSON/CSV. (`/benchmark-pmev`)

## Quickstart

Pré-requisitos: Node.js + npm; Python 3.12+ com uv.

```powershell
npm install          # workspace + dependências do frontend
npm run deps:sync    # ambiente Python
npm run dev          # http://localhost:3000
```

Verificação:

```powershell
npm run python:test  # pytest (tests/)
npm run test         # jest (frontend)
npm run build        # build de produção
npm run wasm:build   # regenera o WASM (requer Rust + wasm-pack)
```

## Pesquisa e governança

A engenharia e a governança do repositório estão em `CLAUDE.md` (índice da documentação em `docs/INDEX.md`). As obras de pesquisa vivem em `docs/research/pmev/`.

Autor da Perspectiva Matemática: Raphael Vitoi.
