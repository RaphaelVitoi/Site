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
