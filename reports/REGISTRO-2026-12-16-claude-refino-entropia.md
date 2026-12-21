---
id: registro-2026-12-16-claude-refino-entropia
tipo: registro
escopo:
  Site -- Refino de entropia da constituicao CLAUDE.md (compressao semantica, sem renumeracao)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-16T16:38:39-03:00"
atualizado_em: "2026-12-16T16:38:39-03:00"
commit: HEAD
classes:
  - interno
  - governanca
caminhos:
  - CLAUDE.md
  - reports/REGISTRO-2026-12-16-claude-refino-entropia.md
verificado:
  - mapa de entropia medido antes do corte (103 KB em 6 documentos, 0 duplicidades exatas)
  - guards de governanca verdes apos o refino (kernel-ponteiro, agents, model_catalog)
  - record_gate verde com as revisoes declaradas neste envelope
nao_verificado:
  - anexos integrais (44 KB do M.O. e 11 KB de plugins) nao foram podados nesta rodada
  - suite completa (executa no pre-commit deste commit)
---

# REGISTRO 2026-12-16 — Refino de entropia da constituição

Ordem do Tier 0: revisar minuciosamente, atualizar e refinar a
constituição eliminando redundância e obsolescência. Mapa medido
antes do corte: 6 documentos, ~103 KB, **0 blocos duplicados exatos e
0 sentenças repetidas** entre documentos — a entropia é semântica
(a mesma regra reescrita), não cópia. Cortes cirúrgicos no §0/§8.3:

- Abertura do §0 fundida (a regra de inventário estava dita 3×);
- Classes de fato comprimidas à regra (snapshot × âncora);
- Tier 7 sem a enumeração duplicada de operadores;
- Loop Topo→Base→Todo removido do fluxo (já vive no Tier 1.5 e no Tier 6);
- Frase de diretórios removida da seção CHICO (duplicada na raiz);
- §8.3: nota+latência e veículo/superfície fundidos; proveniência/
  separação/lastro em um bloco só, com ponteiro ao Anexo §4.

Resultado: ~1,9 KB economizados no núcleo (38,0→36,3 KB), numeração
§0..§10 intacta, nenhum endereço citado externamente perdido
(`test_nenhum_endereco_citado_externamente_sumiu` verde). Anexos não
foram podados nesta rodada — crescem por desenho (M.O. §13.C).
