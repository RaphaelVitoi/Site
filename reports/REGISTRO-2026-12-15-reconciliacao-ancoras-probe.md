---
id: registro-2026-12-15-reconciliacao-ancoras-probe
tipo: registro
escopo: "Site -- probe de runtime de engines, rodada de calibragem pos-transporte e reconciliacao das ancoras nos caminhos tocados"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-15T11:18:40-03:00"
commit: HEAD
classes:
  - interno
  - orca
caminhos: []
verificado:
  - "Probe executado no handler e provado em app real (30 engines, 18/18 rotas backend registradas; frontend_routes_declared separado) e em teste controlado (1 presente/1 ausente/1 frontend, totais exatos)."
  - "Rodada de calibragem propagada: Aeris coverage pos-B2 medida (2/13 seq73+) e recalibracao completa aguardando n>=20; F11/F12 registrados nas memorias dos bots via Virtus."
nao_verificado:
  - "Merito historico dos registros ancorados; revisao de ancora, nao de conteudo."
  - "Badge no painel exige restart do backend :17042 para carregar o handler novo (processo do autor nao reiniciado)."
---

# Registro de reconciliação de âncoras — probe de engines (2026-12-15)

Reconcilia, **no mesmo commit**, as âncoras vigentes tocadas pelo probe de runtime de engines, pela rodada de calibragem pós-B2 e pelas notas de sessão.

- **Âncoras bloqueantes reconciliadas:** 67 (geradas das funções do próprio portão sobre o índice staged).
- **Âncoras não vigentes atingidas (aviso, não bloqueiam):** registros SUSPEITO e ledger append-only — portão cala por desenho.
- **Natureza comum:** adições e correções mecânicas validadas; nenhum registro histórico reescrito. Revisão de âncora, não de mérito.
