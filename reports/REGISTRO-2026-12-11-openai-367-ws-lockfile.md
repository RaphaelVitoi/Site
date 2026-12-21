---
id: registro-2026-12-11-openai-367-ws-lockfile
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T17:55:21-03:00
commit: 56539300
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "ws harmonizado nos manifests: varredura de 16 package.json no disco (fora node_modules) acha so raiz e frontend, ambos ^8.23.2; lock resolve ws 8.23.2; unico ^8.23.1 restante e o range transitivo do puppeteer-core@26.1.0 registrado no package-lock.json — diagnostico lê o lock, nao os manifests"
  - "openai 3.66.0 -> 3.67.0: pyproject (extras llm-sdks+all), uv.lock regenerado, venv via uv pip; test_requirements_sync 4 passed; zero imports de openai no codigo"
  - "tenacity re-verificado: google-genai 3.9.0 Requires-Dist tenacity<9.2.0; dry-runs sem mudancas — piso mantido de proposito"
  - "pos-reboot (boot 16:55:52): sessao IDE 17:12 com Python.log contendo apenas 'Active interpreter [global] .venv' — sem activation failed e sem 'Test provider in adapter is not pytest'"
  - "instancias pos-reboot medidas: Nexus :17042 health 200 (19 agentes), Chrysalis :8788 health 200 v1.0.6, dev :3000 LISTEN, CDP :9223 LISTEN; :9226 livre (perfil Measure efemero nao relancado)"
nao_verificado:
  - "diagnostico ws na IDE ate a extensao de outdated re-escanear (fonte externa ao repo; manifests e lock medidos harmonizados)"
  - "calibracao 8.3: nenhum score fornecido nesta sessao — portao segue aguardando arbitragem do Tier 0, sem evento criado"
  - "CI pos-push deste commit"
---

# REGISTRO — openai 3.67.0, ws no lockfile, pós-reboot harmonizado

Duas pontas soltas pós-reboot:

1. **`ws ^8.23.1 >> att 8.23.2` persistente na IDE** — os dois manifests
   versionados já estavam em `^8.23.2` (commit `56539300`, conferido em
   disco por varredura completa: 16 `package.json`, só raiz+frontend
   declaram `ws`). O range `^8.23.1` restante vive **dentro do
   `package-lock.json`**, como range declarado pelo `puppeteer-core@26.1.0`
   (transitiva) — o resolvido é 8.23.2. A extensão de outdated lê o lock;
   não há nada editável da nossa parte sem override indevido de transitiva.
2. **`openai>=3.66.0 >> att 3.67.0`** — bump aplicado nos dois extras que
   declaram o pacote (`llm-sdks`, `all`), lock regenerado, venv atualizado.
   Zero imports no código (runtime usa REST direto); o extra é SDK opcional.

Pós-reboot, a cadeia da IDE fecha limpa: `Python.log` da sessão 17:12 tem
só a resolução do `.venv` (sem activation failed, sem test-provider), e as
instâncias voltaram sozinhas (Nexus/Chrysalis/dev saudáveis).

Evidência (comandos literais desta rodada):

```text
find_ws_manifests.py                 -> 16 package.json; 2 com ws, ambos ^8.23.2
find_ws_lock_context.py              -> puppeteer-core [dependencies] ws=^8.23.1; resolvido 8.23.2
uv lock                              -> Updated openai v3.66.0 -> v3.67.0 (280 pacotes)
uv pip install openai>=3.67.0 (venv) -> - openai==3.66.0 + openai==3.67.0
pytest test_requirements_sync        -> 4 passed
Python.log 20261211T171241           -> somente 'Active interpreter [global] .venv' (17:13:37)
health :17042 / :8788 / :3000        -> 200 / 200 / LISTEN (pos-reboot)
```
