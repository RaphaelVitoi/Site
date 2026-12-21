---
id: "2026-11-11-elevacao-loguru-080-harmonizacao-frontend-cargo"
tipo: registro
escopo: site
autor: "Devin (SWE-2 Flash) [Tier 1]"
criado_em: "2026-11-11"
verificado:
  - "loguru>=0.7.3 -> >=0.8.0 em pyproject.toml e requirements.txt; uv.lock regenerado com exatamente 1 update (loguru 0.7.3->0.8.0, 269 pacotes); import + smoke logger OK; unico consumidor scripts/cli/nexus.py usa API estavel (add/remove/warning/exception/info)."
  - "frontend/package.json: next->16.4.6 (lock), eslint-config-next 16.4.5->16.4.6, tailwindcss e @tailwindcss/postcss 4.3.4->4.3.5, framer-motion 14.9.1->14.12.0; override mermaid alinhado 12.2.0->12.3.0 no root e no frontend (estava forcando mermaid 11.16.1/12.2.0 contra dep 12.3.0)."
  - "frontend/src/components/simulator/panels/Cargo.toml+lock: wasm-bindgen 0.2.84->0.2.130, js-sys 0.3.61->0.3.107 (harmonizacao com wasm-equity; crate nao e buildado por scripts/build-wasm.mjs que so cobre wasm-equity)."
  - "npm run typecheck (tsc -p tsconfig.audit.json) limpo apos bumps."
  - "Auditoria 'No version found' do IDE: uvicorn 0.54.0, pyarrow 26.0.1, python-docx 1.2.0, tqdm 4.70.1, python-dateutil 4.0.0, pyright 1.1.414, pytest-asyncio 1.4.1.post1, ninja 1.13.2, torchvision 0.29.2 — todos ja sao latest reais no PyPI (indice uv-pypi stale, mesmo falso positivo de sessoes anteriores)."
nao_verificado:
  - "loguru 0.8.0 publicado em 2026-11-11 (hoje) — janela supply-chain <7 dias, aplicado por pedido explicito do Tier 0 com referencia ao repo oficial."
  - "next 16.4.6, tailwindcss 4.3.5, framer-motion 14.12.0, eslint-config-next 16.4.6 — releases recentes; typecheck verde mas suite e2e nao reexecutada nesta sessao."
  - "Cargo.lock do crate panels regenerado por sed+versao; cargo check nao executado (crate fora do build script oficial)."
  - "getrandom 0.2 (optional, feature wasm) em nexus-core-rust mantido — latest e 0.4.3 mas ha quebra de API 0.2->0.3/0.4 e nenhum uso direto no codigo; reavaliar com migracao dedicada."
  - "npm audit raiz: 5 CVEs low (cadeia jest/deepmerge) com fixAvailable=jest 25.1.0 (downgrade major quebrador) — nao aplicado, mesmo criterio dos submodulos."
  - "next-auth 5.0.0-beta.32 e prisma 7.10.1 mantidos — latest npm marca 4.24.15/8.0.0-rc.33 que sao downgrade/RC nao aplicaveis."
  - "Portoes SOTA completos (CWV/suite) serao executados pelo hook de pre-commit deste commit."
---

# Elevação loguru 0.8.0 + harmonização frontend e Cargo

- Python: `loguru>=0.8.0` (PyPI latest, release de hoje).
- Frontend: next 16.4.6, eslint-config-next 16.4.6, tailwindcss/@tailwindcss/postcss
  4.3.5, framer-motion 14.12.0; override `mermaid` alinhado para 12.3.0 (raiz
  estava em 12.2.0 e frontend em 11.16.1, ambos defasados vs dep 12.3.0).
- Cargo: crate `panels` harmonizado (wasm-bindgen 0.2.130, js-sys 0.3.107).
- Falsos positivos do IDE documentados: 9 pacotes Python já estão no latest.
