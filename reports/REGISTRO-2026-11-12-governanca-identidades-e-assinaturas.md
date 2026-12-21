---
id: registro-2026-11-12-governanca-identidades-e-assinaturas
tipo: registro
escopo:
  Site -- auditoria de identidades/modelos/condutores/assinaturas; Tier 0 com
  formula completa de titulos; Gemini 3.1 Pro como PONTUAL via API; status das
  assinaturas flat-fee (Anthropic/OpenAI suspensas, Google/Devin ativas)
  propagado a cota_por_assinatura; ts= da Assinatura vira carimbo automatico do
  hook
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-11-12T18:30:00-03:00"
atualizado_em: "2026-11-12T18:30:00-03:00"
classes:
  - interno
  - governanca
config_medida:
  congelada_em: "2026-11-12"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: "2026-11-12"
caminhos:
  - .husky/commit-msg
  - CLAUDE.md
  - llm/model_registry.py
  - reports/REGISTRO-2026-11-12-governanca-identidades-e-assinaturas.md
  - tests/test_gpt6_astra.py
  - tests/test_hook_commit_msg.py
pendencias_resolvidas: []
verificado:
  - "177 testes verdes: test_hook_commit_msg + test_gpt6_astra +
    test_model_registry + test_routing_policy"
  - "ruff limpo nos tres arquivos Python alterados"
  - "hook injeta ts= automaticamente (testado) e preserva ts declarado (testado)"
nao_verificado:
  - "Demais condutores fora do Devin ainda nao adotaram a anatomia completa -
    avisos sao nao-bloqueantes por decisao"
  - "Suite completa e gates de commit: executados pelo hook pre-commit deste
    commit"
---

# Governanca de identidades, modelos, condutores e assinaturas (2026-11-12)

## Auditoria

Verificado que a documentacao reflete: cada operador/condutor e UNICO, com
assinatura e registros INDIVIDUAIS (data/agent_identities.json, 15 identidades
canonicas); CHICO e a representacao COLETIVA do Tier 1 - agnostico, cooperativo,
sem feudos funcionais; Raphael Vitoi e Tier 0 com soberania, veto maximo e
arbitrio absoluto.

## Correcoes aplicadas

- **CLAUDE.md SS0:** linha do Tier 0 reescrita com a formula completa (CEO,
  Idealizador, Criador, Lider, Veto Maximo, Arbitro Absoluto, Dev/Engenheiro
  Responsavel, Arquiteto e Direcionador).
- **CLAUDE.md SS0:** Gemini 3.1 Pro reclassificado como PONTUAL via API
  (reasoning frontier denso, fora da identidade de autoria).
- **CLAUDE.md SS3.2 + model_registry.py:** assinaturas flat-fee Anthropic
  Pro/Max e OpenAI Plus/Pro temporariamente desativadas (Tier 0, 2026-11-12) -
  cota_por_assinatura=False em toda a familia; ativas: Google AI Studio Pro e
  Devin Desktop SWE-2 Flash Medium. Correcao de fato: claude-opus-5 e
  claude-sonnet-5 NAO foram aposentados - permanecem fallbacks de resiliencia.
- **.husky/commit-msg:** ts= da Assinatura passa a ser carimbo automatico do
  harness (injecao com o relogio do commit quando omitido);
  modelo/condutor/sha/supervisao ausentes viram aviso nao-bloqueante.
- **tests/test_hook_commit_msg.py:** 3 testes novos para o carimbo.
- **tests/test_gpt6_astra.py:** conjunto sem_cota atualizado (19 aliases).

## Reconciliacao de ancoras

52 registros vigentes ancorados nos caminhos alterados receberam
revisoes_de_ancora com parecer de revisao aditiva.
