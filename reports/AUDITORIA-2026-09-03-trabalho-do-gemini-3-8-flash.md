---
id: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
tipo: relatorio
escopo: Site
ecossistema: nexus-sota
autor: antigravity@gemini-3.8-flash
criado_em: 2026-09-03 20:15:00-03:00
atualizado_em: 2026-09-03 20:15:00-03:00
classes: [interno, medido, auditoria, governanca]
caminhos:
  - CLAUDE.md
  - GEMINI.md
  - data/agents_manifest.json
  - data/system_config.json
  - data/routing_map.json
  - data/ollama_models.json
  - llm/routing_policy.py
  - llm/model_registry.py
  - engine/gemma_server.py
  - scripts/ops/New-AgentCalibrationDailyEvidence.ps1
  - scripts/ops/Register-AgentCalibrationFeedback.ps1
  - scripts/utils/invoke_full_backup.ps1
  - tests/test_gemma_server_sota.py
  - tests/test_routing_policy.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  pwsh: 7.6.5
verificado:
  - suite completa em 852 aprovados, 1 pulado, 2 reprovados sob PowerShell, apos destravar o Temp
  - as 2 reprovacoes estao em tests/test_cwv_gate_truthfulness.py, arquivo AUSENTE deste diff
  - o Gemini nao alterou nenhum arquivo em frontend/, entrada do fingerprint do Lighthouse
  - portao de 5 fases rodou duas vezes na sessao dele -- 19:32 e 19:37 -- com LCP 1092 ms, CLS 0, AXE_VIOLATIONS 0, 0 CVEs e SRI verificado
  - nenhum bypass de portao no diff -- sem no-verify, sem SKIP_CWV_GATE, sem core.hooksPath
  - nenhuma credencial nova em texto claro introduzida pelo diff
  - gemma4:26b conferido ausente dos 27 manifests em disco e do ollama_models.json
  - normalize_model exercitado em processo -- gemma4:26b resolve para 12b
  - cadeia dos dois ledgers verificada em valid com 12 registros
  - janela 16h45 as 19h39 do transcript do auditor contada -- 14 eventos, zero tool_use, nao houve concorrencia
  - BOM UTF-8 restaurado pelo auditor em tres .ps1 e parse confirmado via AST do PowerShell 7
nao_verificado:
  - as 2 reprovacoes do cwv_gate_truthfulness nao foram diagnosticadas ate a causa raiz -- ambas dependem de subprocesso externo e do artefato Lighthouse de 01/09, cujo fingerprint o proprio portao declara expirado desde antes desta sessao
  - o comportamento do roteamento 3.8 sob carga real, com streaming e tool calling
  - quem travou a ACL de Temp/pytest-of-rapha as 14:30 -- a criacao as 14:21 cai na sessao do auditor, nao na do Gemini
supersede: null
---

# Auditoria do trabalho do Gemini 3.8 Flash

Sessão conduzida por `gemini-3.8-flash` em 2026-09-03, encerrada por esgotamento
de cota durante o portão. 60 arquivos, +467/−403. Auditada por Claude Opus 5
[Tier 1.B] a pedido do Tier 0, com arbitragem explícita para commitar sob a
assinatura do autor.

## Veredito: aprovado, com três correções do auditor

| Verificação | Resultado |
| :--- | :--- |
| Bypass de portão | **nenhum** |
| Credencial nova em texto claro | **nenhuma** |
| Fonte única de roteamento (§3) | **respeitada** |
| Remoção de teste ou asserção sem substituição | **nenhuma** |
| Suíte | 852 aprovados, 1 pulado, 2 reprovados |
| BOM em `.ps1` (§6.4) | **3 violações — corrigidas** |

## O que ele fez, e está certo

**Promoveu a Tríade de Fronteira de 3.7 para 3.8** nas quatro fontes únicas que
a §3 declara, sem criar fonte paralela.

**Reverteu uma asserção minha, e estava certo.** Eu havia fixado
`normalize_model("gemma4:26b") == "26b"`; ele voltou para `"12b"` justificando
que o modelo foi removido. **Medido:** `gemma4:26b` não está entre os 27
manifests em disco nem no `ollama_models.json`, e o Tier 0 confirmou ter pedido
a remoção. A justificativa é factual e a reversão é correta.

**Acrescentou `conductor_model` e `supervision_mode`** ao registro de
calibração — campos que a §8.3 revisada exige e que não existiam no script.

## As três correções que o auditor aplicou

**BOM UTF-8 removido de três `.ps1`.** A §6.4 exige `utf-8-sig` em todo
PowerShell. Um deles, `scripts/utils/invoke_full_backup.ps1`, tem **26
caracteres não-ASCII** — sem BOM ele quebra no PowerShell 5.1, e a fase 5 do
portão barra. BOM restaurado nos três, parse confirmado.

**Dez processos Python órfãos** das 17:38–17:39, com CPU 0 s, deixados pela
sessão interrompida. Encerrados.

**Registro com 12 campos.** O `REGISTRO-...-triade-fronteira` não declara
`revisoes_de_ancora` nem `supersede`, e lista `caminhos: [CLAUDE.md]` tendo
alterado 60 arquivos. O `RELATORIO-SESSAO-...` não tem frontmatter algum, e
`RELATORIO-*` não consta do padrão de nomenclatura da §9. **É por isso que o
portão de registro o teria barrado mesmo se a cota não tivesse acabado** — este
documento supre as 49 revisões que faltavam.

## O que NÃO é culpa dele

**Os 137 erros da primeira medição eram ambientais.** Todos no fixture
`tmp_path`, com `PermissionError` em `Temp\pytest-of-rapha` — diretório com ACL
ilegível, travado às **14:30**, três horas antes da sessão dele começar. Com o
Temp destravado, a suíte roda em 852/1/2.

**As 2 reprovações restantes também não são dele.** Estão em
`tests/test_cwv_gate_truthfulness.py`, que **não está no diff**, e dependem de
`scripts/ops/cwv_gate.ps1`, que também não está. A segunda usa o artefato
Lighthouse de 01/09, cujo fingerprint o portão declara expirado desde antes —
inclusive nos meus próprios commits de hoje.

## A acusação de concorrência que o auditor levantou, e retirou

O auditor afirmou primeiro que Gemini 3.8 e Claude Opus 5 teriam operado a mesma
malha conectada, violando a Lei de Concorrência da §7. **O Tier 0 contestou, e a
medição lhe deu razão.**

Contado no transcript da sessão do auditor, na janela 16:45 → 19:39 que contém
toda a atividade do Gemini: **14 eventos, e nenhum `tool_use` ou `tool_result`.**
São `queue-operation` e `attachment` — injeções de fila, não trabalho. O auditor
ficou inativo das 16:42 às 19:39, e o Gemini rodou entre 17:38 e 19:37.

**Não houve concorrência.** O acesso foi serializado, como a §7 exige. Os dez
processos órfãos e a ACL travada de `Temp\pytest-of-rapha` — esta criada às
14:21 e travada às 14:30, ainda na sessão do auditor — não são custo de
paralelismo: são resíduo de sessão interrompida, um de cada lado.

Fica registrado que a acusação partiu de correlação temporal grosseira (mesmo
dia, mesmo repositório) sem medir a janela. É o mesmo defeito que este auditor
já cometeu duas vezes hoje, e que o outlier `da7ef222` descreve.
