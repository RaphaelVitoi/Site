---
id: registro-2026-12-12-reconciliacao-arquitetura-predicao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T13:05:00-03:00
commit: 8c6f60d2
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - ".agents/skills/timesfm-forecasting/SKILL.md"
  - ".agents/skills/montecarlo-integrado/SKILL.md"
  - ".agents/skills/fractal-delegation/SKILL.md"
  - "skills_library/index.json"
  - "skills_library/cookbooks/data-timeseries-forecast.yaml"
verificado:
  - "arquitetura de predicao refeita em camadas: L1 timesfm-forecasting
    (contrato temporal do engine, caminho neural 2.5 primario verificado
    pos-correcao da fatia [-horizon:], invariante de saida spread>0 e
    q10<=media<=q90, related_skills preenchido, fronteira L2 declarada no §8);
    L2 montecarlo-integrado (composicao sobre buckets, referencia o contrato L1
    sem duplicar); L3 fractal §§12-13 com ponteiros de uma linha para a L2 nas
    subsecoes Aeris e Kunstwollen"
  - "roteamento harmonizado: cookbook data-timeseries-forecast ganha
    montecarlo-integrado (skills + triggers monte carlo/telemetria/buckets) e a
    entrada da skill no indice referencia o cookbook; stats refreshed via
    sync_skills_library --write (censo 17, dominios 6, cookbooks 6)"
  - "testes verdes: governanca de skills + paridade/roteamento ICM + engine
    TimesFM = 57 passed"
nao_verificado:
  - "commit/push do envelope aguardando sinal do Tier 0 (ordem expressa 'sem
    commit ate eu assinalar', 2026-12-12); conteudo staged e verificado
    localmente"
---

# Reconciliacao de ancoras — arquitetura de predicao em camadas (2026-12-12)

Registro central exigido pelo portao (`record_gate.py`): a refeitura da
arquitetura das skills de predicao (L1 `timesfm-forecasting` com TimesFM 2.5
corrigido como caminho primario, L2 `montecarlo-integrado` harmonizada por
referencia, L3 `fractal-delegation` §§12–13 com ponteiros, cookbook
`data-timeseries-forecast` e indice) toca 14 registros historicos ancorados
nesses caminhos. Nenhuma declaracao anterior e invalidada — mudancas sao de
contrato documentado, referencias cruzadas e roteamento. Envelope staged
aguardando sinal de commit do Tier 0.
