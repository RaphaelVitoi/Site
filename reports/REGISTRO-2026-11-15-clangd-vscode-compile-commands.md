---
id: registro-2026-11-15-clangd-vscode-compile-commands
tipo: registro
escopo: Site -- alinhamento de CompilationDatabase e flags clangd em .clangd, .vscode/settings.json e core/tensor_engine/.clangd
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-15T05:57:00-03:00'
atualizado_em: '2026-11-15T05:57:00-03:00'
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
- .clangd
- .vscode/settings.json
- core/tensor_engine/.clangd
- reports/REGISTRO-2026-11-15-clangd-vscode-compile-commands.md
verificado:
  - Inspecao completa de git diff em .clangd, .vscode/settings.json e core/tensor_engine/.clangd
  - Validacao dos portoes de ancora e registro (record_anchor_gate.ps1 e record_gate.py --check)
nao_verificado:
  - Compilacao C++ completa via clangd neste commit (mudanca restrita a caminhos de CompilationDatabase e headers Eigen/nanobind pre-existentes na arvore de trabalho)
---

# Registro de Alinhamento de `clangd` e Configuracao do Workspace

Consolida no repositorio as alteracoes pre-existentes de configuracao do C++ language server (`clangd`):
- `.clangd`: aponta `CompilationDatabase` para `core/tensor_engine`, remove prefixo nao expandido `${workspaceFolder}/` nos includes de `Eigen`, `nanobind` e `.venv`, e adiciona regra `-x c++-header` para `.*vendor/eigen/.*\.h$`.
- `.vscode/settings.json`: atualiza `--compile-commands-dir=${workspaceFolder}/core/tensor_engine` em `clangd.arguments`.
- `core/tensor_engine/.clangd`: ajusta `CompilationDatabase` para `.`.
