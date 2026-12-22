---
id: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
tipo: registro
escopo: Site -- harmonizacao de identidades, roteamento Tier 1 e substituicao local do Gemini 3.7 Flash pelo Gemini 3.8 Flash
ecossistema: nexus-sota
autor: ChatGPT Luna 6.0
criado_em: '2026-10-20T11:19:00-03:00'
atualizado_em: '2026-10-20T12:01:00-03:00'
commit: "a17c2d5b"
classes: [interno, governanca, registro, llm, roteamento, validacao]
caminhos:
  - .husky/pre-commit
  - .husky/pre-push
  - CLAUDE.md
  - README.md
  - cli/commands.py
  - core/agent_clustering.py
  - data/agent_identities.json
  - data/agents_manifest.json
  - data/routing_map.json
  - data/system_config.json
  - do.ps1
  - docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md
  - engine/clippy_clipboard.py
  - engine/llm_api.py
  - engine/sota_web_browse.py
  - frontend/src/app/api/v1/rag/route.ts
  - llm/adapters.py
  - llm/free_router.py
  - llm/model_registry.py
  - llm/routing.py
  - llm/routing_policy.py
  - reports/HANDOFF-2026-10-20-elevacao-tier1-argon-haiku55-e-reconciliacao.md
  - reports/agent-calibration/feedback-ledger.jsonl
  - scripts/ops/autopoietic_daily_cycle.py
  - scripts/ops/suite_verde.py
  - scripts/routines/audit_monthly_modus_operandi_and_routing.py
  - tests/test_adapters_gemini_http.py
  - tests/test_architectural_stress_and_failover.py
  - tests/test_backend_hardening.py
  - tests/test_free_router_concurrency.py
  - tests/test_gpt6_astra.py
  - tests/test_laya_s1_routing.py
  - tests/test_llm_layer_sota.py
  - tests/test_model_registry.py
  - tests/test_roteamento_especialidade.py
  - tests/test_routing_policy.py
  - tests/test_suite_verde.py
  - tests/test_task_routing.py
  - tools/hybrid_router/README.md
  - tools/hybrid_router/app.py
  - tools/hybrid_router/compose.yaml
  - tools/tools.yaml
verificado:
  - 'Gemini 3.7 Flash bloqueado como modelo nao autorizado e removido dos caminhos de execucao vigentes; Gemini 3.8 Flash assume as rotas ativas correspondentes.'
  - 'CLI, API RAG, roteador economico, roteamento por especialidade, configuracao e documentacao ativa foram reconciliados para 3.8.'
  - 'A camada de adaptadores rejeita modelos marcados como nao autorizados antes da chamada ao provedor.'
  - 'Bateria focada de registro, cotas e roteamento: 37 aprovados em seis workers, sem erros ou avisos.'
  - 'Suite integral via suite_verde.py executada com seis workers: guard SOTA verde, zero erros e zero avisos; dois testes condicionais foram declarados como pulados.'
  - 'record_gate.py aprovou os 43 arquivos em stage após as revisoes_de_ancora; git diff --cached --check sem ocorrencias.'
  - 'Seis revisoes independentes cobriram catalogo, consumidores Gemini, runtime, proveniencia, release e validacao.'
  - 'CHICO e descrito como coletivo Tier 1, preservando assinatura individual por condutor; Argon e Astra ficam para escalonamento excepcional.'
  - 'A rota operacional mantém Gemini 3.5 Flash-Lite como primario, GPT-6 Luna como fallback e Claude Haiku 5.5 como escalonamento.'
  - 'Pre-commit e pre-push invocam suite_verde.py sob o mesmo padrao de seis workers e cache por conteudo.'
nao_verificado:
  - 'Chamada de inferencia remota ao Gemini 3.8 Flash nesta execucao.'
  - 'Desligamento da API do Gemini 3.7 pelo Google; a aposentadoria aqui e politica local determinada pelo Tier 0.'
  - 'Inferencia remota de producao, cotas reais de conta e disponibilidade de endpoints nao foram medidas.'
fontes:
  - titulo: Google Gemini 3.8 Flash API
    url: https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash
    consultado_em: '2026-10-20'
  - titulo: OpenAI GPT-6 Luna API
    url: https://developers.openai.com/api/docs/models/gpt-6-luna
    consultado_em: '2026-10-20'
  - titulo: Anthropic Models Overview
    url: https://docs.anthropic.com/en/docs/about-claude/models/overview
    consultado_em: '2026-10-20'

revisoes_de_ancora:
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos: [README.md]
    parecer: "README.md reescrito como vitrine externa em 2026-12-21 (docs(vitrine)); sem mudanca de regra, tier ou threshold; ancora reavaliada; rev. 2: contagem 17 da Enciclopedia restaurada no README (medida em docs/research/pmev/)."
  - registros:
      - handoff-2026-10-20-harmonizacao-tier1-gemini-38
      - registro-2026-11-08-saneamento-ancoras-historicas-e-congelamento-medicoes
    caminhos:
      - reports/REGISTRO-2026-10-20-elevacao-tier1-gemini-argon-claude-5-5-e-gpt-6-0.md
    parecer: "Lote: o caminho ancorado ganhou apenas o campo revisoes_de_ancora; conteudo dos registros alvo inalterado."

---

# Registro de harmonizacao e substituicao do Gemini Flash

## Decisao

Gemini 3.7 Flash (`gemini-3.7-flash`) foi retirado das rotas vigentes por decisao do Tier 0 em 2026-10-20. Gemini 3.8 Flash (`gemini-3.8-flash`) e o substituto nas rotas ativas. O registro antigo permanece somente como referencia historica, com `autorizado=False`; a decisao local nao afirma que o Google encerrou a API do 3.7.

## Alteracoes relevantes

- CLI, rota de geracao RAG, roteadores, configuracoes, exemplos operacionais e documentacao ativa agora apontam para 3.8.
- A pontuacao de especialidade trata 3.8 como modelo ativo de raciocinio. A pontuacao historica do 3.7 nao pode faze-lo vencer o roteamento atual.
- Os adaptadores de provedor agora rejeitam entradas marcadas como nao autorizadas. Os modelos continuam catalogados para rastreabilidade e testes de bloqueio.
- Gemini 4 Argon foi removido de fallbacks genericos e listas de workers. Permanece como escalonamento pontual declarado nas rotas que o autorizam.
- Os IDs de API externos e os aliases internos foram separados no registro. O Haiku 4.5 consta como retirado das rotas do projeto, sem alegar encerramento pelo provedor.
- Referencias em registros datados, medições e testes de rejeicao foram preservadas como historico.

## Harmonizacao Tier 1 e correcoes de catalogo

- CHICO e o coletivo dos condutores Tier 1; a identidade de autor e a assinatura continuam individuais. Argon e Astra têm paridade de ápice e ficam para escalonamento pontual, não para primários rotineiros.
- Haiku 5.5 integra Fast Operations, com alias local `claude-haiku-5.5` resolvendo para o ID de API `claude-haiku-5-5`. Haiku 4.5 foi retirado das rotas locais. A API 4.5 continua ativa segundo a documentação consultada; esta distinção evita atribuir aposentadoria do projeto ao fornecedor.
- Os registros corrigem os IDs de API da família GPT-6 e os valores de custo. A tabela informada no pedido para GPT-6 Luna ($0.20/$1.20) não coincide com a documentação atual consultada ($0.10/$0.50). Haiku 5.5 custa $0.10/$0.50 até 100k tokens e $0.50/$2.50 acima desse contexto. Argon registra contexto de 1,048,576 tokens, saída sincronizada de 65,536 e preço de $2/$10 até 30/11/2026, depois $4/$20.
- Gemini 3.8 Flash permanece como faixa paga/promocional segundo a tabela atual ($0.75/$3.75 até 31/12/2026, depois $1.50/$7.50) e tem cota declarada separadamente. Gemini 3.5 Flash-Lite fica no caminho gratuito de Fast Operations. A classificação gratuita não é inferida do preço por token.
- O roteamento operacional mantém `gemini-3.5-flash-lite` como primário, `gpt-6.0-luna` como fallback e `claude-haiku-5.5` como escalonamento. `gemini-3.8-flash` ocupa as rotas atuais anteriormente associadas ao 3.7.
- O pre-commit agora executa a suíte via `scripts/ops/suite_verde.py`, como já fazia o pre-push. Ambos exportam `SOTA_SUITE_WORKERS=6` por padrão e compartilham o marcador da árvore de conteúdo para não repetir uma execução verde inalterada.

## Validacao

Em 2026-10-20, a bateria focada de registro, cotas e roteamento executou **37 testes em seis workers, todos aprovados**, com guard SOTA sem erros ou avisos. A suite integral `scripts/ops/suite_verde.py` tambem concluiu com seis workers: guard verde, zero erros e zero avisos. Dois testes condicionais foram declarados pulados: uma medicao de headings sem frontend ativo e a exclusao de arvore superseded quando nenhuma foi declarada.

O `record_gate.py` aprovou os 43 arquivos em stage depois da reconciliacao de âncoras. `git diff --cached --check` nao reportou problemas. Nao houve chamada remota para comprovar inferencia em producao. O estado “autorizado” e os testes locais demonstram politica e payload construido, nao disponibilidade real de endpoint ou cota de conta.

## Rastreabilidade

O feedback `9.5` do Tier 0 foi mantido no ledger de calibracao do projeto. O painel local `avaliar_impacto_sessao.py --markdown` reportou 91 registros e cauda `bfb33070`; essas metricas sao telemetria do harness, nao evidência de desempenho do modelo.

Assinatura declarada neste registro: ChatGPT Luna 6.0 <noreply@openai.com> [Tier 1], validada pelo Tier 0 em 2026-10-20. O override efemero de autor e committer foi aplicado neste commit; a configuracao local residual nao altera a autoria declarada. A cosmovisao compartilhada em `../COSMOVISAO_MALHA_SOTA_v8_GOLD.md` tambem teve as rotas ativas atualizadas.
