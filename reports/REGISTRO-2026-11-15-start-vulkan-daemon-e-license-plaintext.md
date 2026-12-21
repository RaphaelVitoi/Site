---
id: registro-2026-11-15-start-vulkan-daemon-e-license-plaintext
tipo: registro
escopo: Site -- tipagem booleana de RouterMode em engine/llama_cpp/start_vulkan_daemon.ps1 e associacao plaintext de LICENSE* em .vscode/settings.json
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-15T06:30:00-03:00'
atualizado_em: '2026-11-15T06:30:00-03:00'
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
- .vscode/settings.json
- engine/llama_cpp/start_vulkan_daemon.ps1
- reports/REGISTRO-2026-11-15-start-vulkan-daemon-e-license-plaintext.md
verificado:
  - Validacao JSON de .vscode/settings.json (JSON_OK)
  - Validacao de sintaxe PowerShell AST de engine/llama_cpp/start_vulkan_daemon.ps1 (PS_PARSE_OK)
  - Validacao do portao de registro (scripts/ops/record_gate.py)
nao_verificado:
  - Execucao completa da suite de testes do repositorio (skip solicitado pelo Tier 0; testados apenas os dois arquivos alterados)
---

# Registro de Saneamento de `start_vulkan_daemon.ps1` e Associacao `LICENSE*`

- `engine/llama_cpp/start_vulkan_daemon.ps1`: substitui `[switch]$RouterMode = $true` por `[bool]$RouterMode = $true` para eliminar `PSAvoidDefaultValueSwitchParameter` mantendo compatibilidade com `daemon_watchdog.ps1`.
- `.vscode/settings.json`: adiciona `"**/LICENSE*": "plaintext"` e `"LICENSE*": "plaintext"` em `files.associations` para evitar falsos positivos de `markdownlint` em licencas de terceiros.
