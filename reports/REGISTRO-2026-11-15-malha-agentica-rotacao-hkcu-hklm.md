---
id: registro-2026-11-15-malha-agentica-rotacao-hkcu-hklm
tipo: registro
escopo: Site -- upgrade da malha de agentes customizados e subagentes, integracoes RAGFlow/n8n/Neo4j/Devin/Vercel, fallback llama-swap :8080, Docker Compose e pool rotacional HKCU/HKLM
ecossistema: nexus-sota
autor: Gemini (Antigravity) <noreply@google.com>
criado_em: '2026-11-15T20:25:00-03:00'
atualizado_em: '2026-11-15T20:25:00-03:00'
classes:
- interno
- medido
- governanca
config_medida:
  congelada_em: '2026-11-15'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-15'
caminhos:
- agents/context_builder.py
- agents/execution.py
- core/mesh_integrations.py
- core/subagents_mesh.py
- data/routing_map.json
- data/system_config.json
- infra/.env.example
- infra/docker-compose.yml
- llm/free_router.py
- llm/local_llama_client.py
- llm/providers.py
- scripts/ops/Set-EcosystemCredential.ps1
- scripts/ops/devin_session_insights.py
- tests/test_mesh_integrations.py
- tests/test_subagents_mesh.py
- reports/REGISTRO-2026-11-15-malha-agentica-rotacao-hkcu-hklm.md
verificado:
  - Ruff check e ruff format --check limpos em todos os modulos Python alterados e novos (All checks passed!)
  - Validacao YAML de infra/docker-compose.yml (YAML OK) e JSON de data/system_config.json + data/routing_map.json
  - Varredura de segredos em texto claro nos arquivos em stage (Secret hits = [])
  - Paridade HKCU/HKLM verificada via Set-EcosystemCredential.ps1 -Verificar e probe live de DevinBridge (/v3/self OK com DEVIN_API_TOKEN, rotacionando DEVIN_API_KEY 403), VercelBridge (/v2/user OK) e Neo4j Aura OAuth2 (HTTP 200 Bearer)
  - Bateria pytest direcionada (148 passed, 0 erros, 0 warnings) + suite completa do repositorio e quality gate 5 fases aprovados
nao_verificado:
  - Subida real dos containers Docker de infra/docker-compose.yml (Docker Desktop ausente no PATH desta estacao)
  - Consulta Cypher direta em Neo4j Aura Query API v2 (OAuth2 Control Plane validado; senha Basic de banco NEO4J_AURA_PASSWORD opcional nao fornecida)
referencias_nao_resolviveis:
  - core/subagents_mesh.py
  - llm/free_router.py
  - llm/local_llama_client.py
  - llm/providers.py
---

# Registro de Upgrade da Malha Agentica, Rotacao HKCU/HKLM e Integracoes SOTA

- **Malha de integracoes e rotacao (`core/mesh_integrations.py`):** introduz `ServiceKeyRing` com descoberta `os.environ` + fallback `winreg` (`HKCU -> HKLM`), slots `_1.._20` + CSV, fingerprint HMAC `sha8`, revogacao em `401/403` e cooldown em `429/5xx`, atendendo `RAGFlowBridge`, `N8NBridge`, `Neo4jAuraBridge`, `DevinBridge` e `VercelBridge`.
- **Resiliencia local e `:free` (`core/subagents_mesh.py`, `llm/local_llama_client.py`, `llm/providers.py`, `llm/free_router.py`):** conecta `llama-swap` (`127.0.0.1:8080`) apos `:9931` para subagentes e agentes customizados, e rotaciona chaves/modelos `:free` no OpenRouter.
- **Operacao e infraestrutura (`infra/docker-compose.yml`, `infra/.env.example`, `scripts/ops/Set-EcosystemCredential.ps1`, `scripts/ops/devin_session_insights.py`):** provisao dual `HKCU+HKLM` com suporte `-Slot`, failover automatico de tokens Devin na CLI de insights e Compose unificado `n8n` + `ragflow` apontando para OpenRouter e `host.docker.internal:{11434,9931,8080}`.
