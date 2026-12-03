---
title: "🏛️ NEXUS ORCHESTRATOR — SISTEMA SOTA v8.0 GOLD"
type: technical
status: active
owner: site-governance
updated_at: 2026-12-02
---

# 🏛️ NEXUS ORCHESTRATOR — SISTEMA SOTA v8.0 GOLD

> "A excelência não é um ato, mas um hábito. O Estado da Arte é a Cosmovisão
> executada no seu ápice."

**Governança:** Raphael Vitoi (Tier 0 — Liderança / CEO) **Orquestração &
Execução:** Chico (Tier 1 — Avatar do Sistema / Coletivo de Fronteira) **Data da
Versão:** 2026-12-02 | **Release:** SOTA v8.0 GOLD Hardened

---

## 1. Topologia Estrutural do Repositório

```text
C:\Users\rapha\.gemini\Site\
├── .claude/                  ← Membrana de inteligência holográfica, memórias de agentes e córtex
│   ├── agent-memory/         ← Memórias individuais dos agentes especializados
│   ├── agents/               ← Definições e personas do esquadrão cognitivo
│   ├── ARQUITETURA/          ← Protocolos de roteamento, invariantes e arquitetura híbrida
│   ├── GOVERNANCA/           ← Diretrizes soberanas, liderança e manifesto de coerência
│   └── MATEMATICA/           ← Paradigma Vitoi, bíblia técnica e frameworks matemáticos
├── api/                      ← Endpoints e contratos de comunicação backend (FastAPI)
├── core/                     ← Núcleo executivo, schemas isomórficos e guardiões de runtime
├── engine/                   ← Motores analíticos (PySpark, Vitoi Perspective Engine, Math SOTA)
├── frontend/                 ← Interface de alta performance (Next.js 16, React 19, Tailwind 4)
│   └── src/app/              ← Roteamento geométrico por grupos: (public), (lab), (auth), (user)
├── governance/               ← Kernel constitucional, autonomia e matriz de decisão
├── llm/                      ← Roteamento dinâmico, política de modelos, fallback nativo e budgets
├── reports/                  ← Relatórios de auditoria, cobertura de testes e Core Web Vitals
├── scripts/                  ← Utilitários operacionais, rotinas de saneamento e automações
└── tests/                    ← Suíte de testes unitários e de integração
```

---

## 2. Mapa Operacional e Executivo

### A. Relação de Governança

- **Raphael Vitoi:** Define a estratégia, arquitetura de sistemas, visão de
  produto e teoria de decisão (+EV / PMev).
- **Chico:** Analisa requisitos com rigor matemático, pondera trade-offs
  técnicos e executa as implementações sem atrito (Zero-Entropy).

### B. Motores e Cálculos Centrais

- **Equação da Perspectiva Matemática (PMev):**
  $$PM = [(Equity \times R) \times Valuation] - [EV_{fold}(t, d_{pj}, pos) + RIO_{mw}]$$
- **Validação Automatizada:** `tests/test_vitoi_perspective_engine.py`;
  cobertura medida via `pytest --cov` na superfície de runtime declarada em
  `pyproject.toml` (`[tool.coverage.run]`), com piso `fail_under=60` aplicado
  pelo portão local (`suite_verde.py`), pelo CI (`sota-ci.yml`) e pelo deploy
  (`cloudbuild.backend.yaml`).
- **Processamento Distribuído:** Apache Spark (>=4.3) + Apache Arrow (>=26);
  throughput de 54.7k registros/segundo é medição histórica do checkpoint
  [`reports/CHECKPOINT-2026-06-14-infrastructure-hardening.md`](reports/CHECKPOINT-2026-06-14-infrastructure-hardening.md),
  não spec vigente — benchmark reproduzível em
  `~/.gemini/spark_equilibrium_engine.py` (fora do repositório).

### C. Comandos de Operação Rápida (CLI)

```powershell
# Inicializar dependências externas nas revisões fixadas pelo repositório
git submodule update --init --recursive
git submodule status --recursive

# Executar suíte completa de testes
pytest tests/ -q

# Executar quality gate de Core Web Vitals & Acessibilidade
powershell -ExecutionPolicy Bypass -File "scripts/ops/cwv_gate.ps1"

# Compilar frontend em modo de produção
$env:PATH = "C:\Users\rapha\.fnm\aliases\default;" + $env:PATH; npm --prefix frontend run build

# Executar benchmark do motor Spark Pareto (script externo ao repo, em ~/.gemini/)
python "$HOME/.gemini/spark_equilibrium_engine.py"  # Linux/macOS
# Windows: python "C:\Users\rapha\.gemini\spark_equilibrium_engine.py"
```

---

## 3. Matriz de Documentos Canônicos

| Categoria               | Documento Principal                                  | Propósito                                                                                 |
| :---------------------- | :--------------------------------------------------- | :---------------------------------------------------------------------------------------- |
| **Governança Canônica** | [`CLAUDE.md`](CLAUDE.md)                             | Regras constitucionais, soberania piramidal, Tiers e qualidade.                           |
| **Rotas do Frontend**   | [`ROUTES.md`](ROUTES.md)                             | Mapeamento das 49 páginas estáticas/dinâmicas e laboratórios interativos.                 |
| **Córtex & Memória**    | [`.claude/`](.claude/)                               | Portal de navegação do córtex cognitivo, memórias e manifestos matemáticos.               |
| **Roteamento IA**       | [`data/system_config.json`](data/system_config.json) | Config viva de roteamento; `data/routing_map.json` é fallback sombreado (`CLAUDE.md` §3). |

---

## 4. Navegação de Engenharia

- [Índice canônico de documentação](docs/INDEX.md)
- [Mapa sistêmico e fronteiras de módulos](docs/architecture/SYSTEM_MAP.md)
- [Matriz de roteamento de mudanças](docs/architecture/ROUTING_MATRIX.md)
- [Índice de dependências e submódulos](docs/architecture/DEPENDENCY_BOUNDARY_INDEX.md)
- [Fronteira de integrações de host](docs/security/HOST_INTEGRATION_BOUNDARY.md)
- [Regras mestras do repositório](governance/REPOSITORY_RULES.md)

---

_Nexus Orchestrator SOTA v8.0 GOLD — governança executável, portões de qualidade
em CI e deploy._
