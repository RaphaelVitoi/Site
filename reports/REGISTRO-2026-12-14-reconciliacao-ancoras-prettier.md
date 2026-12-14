---
id: registro-2026-12-14-reconciliacao-ancoras-prettier
tipo: registro
escopo: "Site -- bump do prettier para 3.10.3 (package.json e lock da raiz) e reconciliacao das ancoras"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-14T09:36:51-03:00"
commit: HEAD
classes:
  - interno
  - dependencias
caminhos: []
verificado:
  - "Spec ^3.10.3 no package.json da raiz e entrada node_modules/prettier 3.10.3 no package-lock.json (npm view latest=3.10.3 conferido)."
  - "Binario local substituido pelo 3.10.3 (node_modules/prettier) e prettier --check verde nos arquivos TS tocados na tarefa sonar anterior."
  - "record_gate.py contra o diff staged reconciliado neste registro central."
nao_verificado:
  - "Manifestos aninhados de skills harmonizados localmente fora deste repo (untracked) nao entram no commit."
  - "Merito historico dos registros ancorados; revisao de ancora, nao de conteudo."
revisoes_de_ancora:
  - registro: "relatorio-fusao-cerebro-claude-quality-gate-2026-09-01"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "auditoria-cwv-lighthouse-2026-09-01"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-07-padronizacao-sistemica-markdownlint"
    caminhos: ["package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo"
    caminhos: ["package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci"
    caminhos: ["package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-10-importacao-visivel-hh-hrc"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-10-publicacao-inputs-mtt"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota"
    caminhos: ["package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-27-harmonizacao-dependencias-katex-e-ci"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-09-elevacao-dependencias-e-fork-eigen"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-10-lock-bundle-analyzer-16-4-6"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-11-elevacao-typer-types-knip-harmonizacao"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-12-review-sweeps-endurecimento-sota"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync"
    caminhos: ["package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-17-fase-2-saneamento-estrutural-frontend"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-17-fase-5-evolucao-das-forcas-sota"
    caminhos: ["package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-12-12-lockfile-pr139-reconciliacao-ancoras"
    caminhos: ["package-lock.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras"
    caminhos: ["package-lock.json", "package.json"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca package-lock.json, package.json. Natureza da mudanca: bump dirigido do prettier de ^3.10.2 para ^3.10.3 no package.json da raiz com o package-lock.json regenerado (entrada do prettier atualizada); nenhuma dependencia de aplicacao e removida e nenhuma regra de formato muda alem do patch. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
---

# Reconciliação de âncoras do bump do prettier
