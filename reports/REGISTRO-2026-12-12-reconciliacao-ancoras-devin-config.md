---
id: registro-2026-12-12-reconciliacao-ancoras-devin-config
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-12-12T22:50:04-03:00"
atualizado_em: "2026-12-12T22:50:04-03:00"
classes:
  - interno
  - medido
verificado:
  - "diff de .devin/config.json limitado a read_config_from: cursor/windsurf
    false, novos copilot/codex/kiro/opencode/zed false, claude mantido true"
  - "record_gate.py aceita revisoes_de_ancora central cobrindo somente o caminho
    declarado pelo registro alvo"
nao_verificado:
  - "efeito do read_config_from novo no daemon Devin: medicao do proprio Devin
    em curso (threshold de compactacao fora deste repo)"
caminhos:
  - .devin/config.json
revisoes_de_ancora:
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
      - .devin/config.json
    parecer:
      "Padronizacao do read_config_from no .devin/config.json (cursor/windsurf
      false; copilot/codex/kiro/opencode/zed false; claude mantido true)
      revisada contra o diff deste commit; nenhuma outra declaracao do registro
      alterada e o achado historico segue ancorado no mesmo caminho."
---

# Reconciliação de âncora — .devin/config.json

Registro central mínimo, pela via provada nos precedentes do lockfile (#139) e
do requirements (#142): uma entrada `revisoes_de_ancora` cobrindo o único
registro vigente que ancora `.devin/config.json`, sem reescrever o histórico.
