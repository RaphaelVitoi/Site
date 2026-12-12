---
id: registro-2026-12-11-laya-gpu-sidecar
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T18:37:26-03:00
commit: fda889a1
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "sidecar dedicado .venv-laya-gpu (CPython 3.12.16 + torch 2.6.0+cu124 + laya[serve]==0.6.0): cuda disponivel na GTX 1060 (capability 6.1), matmul OK, predict treinado device=cuda weights_loaded=True"
  - "servico :8192 migrado sem trocar implementacao: Start-LayaService atualizou a tarefa para o interpretador CUDA e o health voltou HEALTHY com cuda_available=true e pesos prontos; envs de usuario CHICO_LAYA_SERVICE_URL + timeout 30000 declaradas"
  - "bridge opt-in provado de ponta a ponta: smoke via laya_predict com env explicita retornou device=cuda (1a chamada 8.4s com carga de heads; morna 1.4-2.5s vs ~6.4s CPU) e scores identicos ao in-process CPU"
  - "regressao inicial isolada e corrigida na raiz: 3 testes legados falhavam no combinado completo porque a cadeia orchestrator carrega o .env (LAYA_SERVICE_URL) via load_dotenv no import; fixture autouse no conftest isola as chaves por teste — combinado 63 passed"
  - "venv principal intocado (torch continua +cpu; nenhum pin do pyproject alterado nesta rodada)"
nao_verificado:
  - "processos ja em execucao (ex.: Nexus iniciado antes das envs) so adotam o opt-in apos reinicio natural; consumidores remotos/failover ja usam o servico GPU via URL default"
  - "telemetria de VRAM do health (allocated 0.0 nesta versao) nao usada como evidencia — device=cuda vem do provenia do predict"
  - "achado latente fora de escopo: compute_jev_confidence chama laya.jev_confidence com lista, mas a 0.6.0 espera dict de resposta — cai no fallback Shannon desde o bump; corrigir muda semantica de thresholds e exige rodada propria"
revisoes_de_ancora:
  - registro: "auditoria-2026-09-24-laya-multilingual-s1"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "handoff-2026-09-22-integracao-system1-llm-dashboard"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "handoff-2026-09-24-laya-gpu-homologacao-e-solver-bridge"
    caminhos:
      - "llm/laya_bridge.py"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior. sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "handoff-2026-09-24-laya-multilingual-s1-integracao"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "handoff-2026-09-24-laya-pesos-carregados-e-microservico"
    caminhos:
      - "scripts/ops/Start-LayaService.ps1"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install. Start-LayaService prefere .venv-laya-gpu quando presente, atualiza a acao da tarefa agendada para esse interpretador e declara CHICO_LAYA_SERVICE_URL + timeout 30s no ambiente do usuario; sem o venv CUDA, o comportamento anterior esta intacto."
  - registro: "handoff-2026-11-10-boot-persistente-mesh-mcp-e-cockpit"
    caminhos:
      - "scripts/ops/Start-LayaService.ps1"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install. Start-LayaService prefere .venv-laya-gpu quando presente, atualiza a acao da tarefa agendada para esse interpretador e declara CHICO_LAYA_SERVICE_URL + timeout 30s no ambiente do usuario; sem o venv CUDA, o comportamento anterior esta intacto."
  - registro: "handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras"
    caminhos:
      - "llm/laya_bridge.py"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior. sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      - "llm/laya_bridge.py"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior. sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "registro-2026-09-01-cobertura-nao-executada-declarada"
    caminhos:
      - "tests/conftest.py"
    parecer: "Fixture autouse no conftest isola as envs do servico Laya por teste: a cadeia do orquestrador carrega o .env (LAYA_SERVICE_URL) via load_dotenv na importacao, o que ligava o ramo opt-in nos testes historicos in-process/fallback."
  - registro: "registro-2026-09-04-lighthouse-certificado-e-o-certificado-que-nao-viajava"
    caminhos:
      - ".gitignore"
    parecer: ".venv-laya-gpu/ ignorado (venv dedicado do sidecar GPU, nao versionavel)."
  - registro: "registro-2026-09-14-benchmark-icm-chipev-em-hand-history-e-next-env"
    caminhos:
      - ".gitignore"
    parecer: ".venv-laya-gpu/ ignorado (venv dedicado do sidecar GPU, nao versionavel)."
  - registro: "registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar"
    caminhos:
      - "tests/conftest.py"
    parecer: "Fixture autouse no conftest isola as envs do servico Laya por teste: a cadeia do orquestrador carrega o .env (LAYA_SERVICE_URL) via load_dotenv na importacao, o que ligava o ramo opt-in nos testes historicos in-process/fallback."
  - registro: "2026-09-22-auditoria-frontend-4-itens"
    caminhos:
      - ".gitignore"
    parecer: ".venv-laya-gpu/ ignorado (venv dedicado do sidecar GPU, nao versionavel)."
  - registro: "registro-2026-09-23-evolucao-pendencias-laya-e-tarefas"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts"
    caminhos:
      - "llm/laya_bridge.py"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior. sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "registro-2026-09-24-laya-gpu-homologacao-e-solver-bridge"
    caminhos:
      - "llm/laya_bridge.py"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior. sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "registro-2026-09-24-laya-multilingual-s1-integracao"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "registro-2026-09-24-laya-pesos-carregados-e-microservico"
    caminhos:
      - "scripts/ops/Start-LayaService.ps1"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install. Start-LayaService prefere .venv-laya-gpu quando presente, atualiza a acao da tarefa agendada para esse interpretador e declara CHICO_LAYA_SERVICE_URL + timeout 30s no ambiente do usuario; sem o venv CUDA, o comportamento anterior esta intacto."
  - registro: "registro-2026-09-24-retificacao-hardware-gpu-amd-vulkan"
    caminhos:
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "registro-2026-09-25-laya-warmup-persistencia-e-timeout-s1"
    caminhos:
      - "scripts/ops/Start-LayaService.ps1"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install. Start-LayaService prefere .venv-laya-gpu quando presente, atualiza a acao da tarefa agendada para esse interpretador e declara CHICO_LAYA_SERVICE_URL + timeout 30s no ambiente do usuario; sem o venv CUDA, o comportamento anterior esta intacto."
  - registro: "registro-2026-09-29-saneamento-lint-e-calibracao"
    caminhos:
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime"
    caminhos:
      - ".gitignore"
    parecer: ".venv-laya-gpu/ ignorado (venv dedicado do sidecar GPU, nao versionavel)."
  - registro: "registro-2026-11-01-saneamento-ascii-e-higiene-testes-timesfm"
    caminhos:
      - "tests/conftest.py"
    parecer: "Fixture autouse no conftest isola as envs do servico Laya por teste: a cadeia do orquestrador carrega o .env (LAYA_SERVICE_URL) via load_dotenv na importacao, o que ligava o ramo opt-in nos testes historicos in-process/fallback."
  - registro: "registro-2026-11-09-idempotencia-socket-laya-gpu-serve"
    caminhos:
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "registro-2026-11-12-gitignore-claude-symlinks"
    caminhos:
      - ".gitignore"
    parecer: ".venv-laya-gpu/ ignorado (venv dedicado do sidecar GPU, nao versionavel)."
  - registro: "registro-2026-11-12-gitignore-history-e-extensions"
    caminhos:
      - ".gitignore"
    parecer: ".venv-laya-gpu/ ignorado (venv dedicado do sidecar GPU, nao versionavel)."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "registro-2026-11-14-refino-laya-tracker-e-furb110"
    caminhos:
      - "llm/laya_bridge.py"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior. sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "registro-2026-11-14-stitch-skills-tsconfig-e-refatoracoes-sonar"
    caminhos:
      - "llm/laya_bridge.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior."
  - registro: "registro-2026-11-15-harmonizacao-sota-champions-seguranca"
    caminhos:
      - ".gitignore"
    parecer: ".venv-laya-gpu/ ignorado (venv dedicado do sidecar GPU, nao versionavel)."
  - registro: "registro-2026-11-15-laya-0432-failover-arquitetura-s1"
    caminhos:
      - "llm/laya_bridge.py"
      - "scripts/ops/homologar_laya_gpu.py"
    parecer: "laya_predict ganha tentativa remota opt-in (so com CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declaradas; midia nunca remota; falha cai para o in-process historico) e laya_predict_remote aceita model_override repassado ao body; sem a env o comportamento e byte-identico ao anterior. sys.path.insert da raiz do Site no topo do homologar: os imports lazy de llm.* resolvem em qualquer venv hospedeiro, inclusive o dedicado de GPU sem editable install."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos:
      - ".gitignore"
    parecer: ".venv-laya-gpu/ ignorado (venv dedicado do sidecar GPU, nao versionavel)."
  - registro: "registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush"
    caminhos:
      - "tests/conftest.py"
    parecer: "Fixture autouse no conftest isola as envs do servico Laya por teste: a cadeia do orquestrador carrega o .env (LAYA_SERVICE_URL) via load_dotenv na importacao, o que ligava o ramo opt-in nos testes historicos in-process/fallback."
---

# REGISTRO — Laya em GPU via sidecar dedicado, sem regressao no venv principal

O predict treinado do Laya rodava em CPU porque o venv principal (CPython
3.15) resolve torch build `+cpu`, enquanto a maquina tem GTX 1060. Em vez
de trocar o torch do ecossistema inteiro, a otimizacao cria um **venv
dedicado** (`.venv-laya-gpu`, CPython 3.12 + torch 2.6.0+cu124 +
`laya[serve]==0.6.0`, gitignored) e faz o **servico existente** `:8192`
(`homologar_laya_gpu.py --serve`, tarefa agendada `SOTA_Laya_Multilingual_S1`)
rodar nele: o `Start-LayaService.ps1` prefere esse interpretador quando
presente, atualiza a acao da tarefa e declara `CHICO_LAYA_SERVICE_URL` +
timeout de 30s no ambiente do usuario. O `homologar` insere a raiz do Site
no `sys.path` para os imports lazy de `llm.*` resolverem no venv novo.

No bridge, `laya_predict` ganha **uma** tentativa remota opt-in (somente
com a env de servico declarada; midia nunca remota; qualquer falha cai
para o caminho in-process historico via circuito existente). Sem a env,
comportamento byte-identico. A primeira combinacao completa de testes
expos uma interacao real: a cadeia do orquestrador carrega o `.env` via
`load_dotenv` na importacao, ligando o opt-in dentro dos testes historicos
— corrigido com fixture autouse no `conftest.py` isolando as chaves por
teste (producao intocada: o `.env` continua declarando a URL).

Evidência (comandos literais desta rodada):

```text
sidecar python: torch 2.6.0+cu124, cuda True, GTX 1060 (6,1), matmul OK
sidecar predict: device=cuda weights=True fallback=False (14.5s cold)
Start-LayaService.ps1 (restart)    -> tarefa atualizada p/ .venv-laya-gpu; HEALTHY cuda_available=true
smoke remoto via bridge (opt-in)   -> call1 8.4s device=cuda; call2 2.55s quente; scores == CPU
pytest combinado laya (5 arquivos) -> 63 passed (apos isolamento de env no conftest)
pyright llm/laya_bridge.py         -> apenas os 2 erros pre-existentes de jev/shortlist (lazy re-export)
```
