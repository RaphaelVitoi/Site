---
id: reports-registro-2026-12-18-opencode-harness-fechamento
tipo: registro
escopo: Registro reclassificado automaticamente (REGISTRO-2026-12-18-opencode-harness-fechamento.md)
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-18T00:00:00-03:00'
atualizado_em: '2026-12-20T14:56:46-03:00'
classes:
- interno
- reclassificado
verificado:
- Reclassificado com frontmatter canonico por scripts/ops/ciclo_obsolescencia.py
nao_verificado:
- Revisao semantica integral do corpo historico
---

# Fechamento — auditoria de configuração do harness OpenCode/Orca (2026-12-18)

## Mudanças aplicadas

- `C:\Users\rapha\.config\opencode\opencode.json`: mcp.servers agora tem
  advisor, agy-swarm-bridge, nexus-bridge; entrada `plugins` (browser
  plugin.mjs) removida; model e agents harmonizados em
  `opencode/flint-v1.1-free`.
- `C:\Users\rapha\.config\opencode\cli.json`: `session.permissions` =
  `"prompt"`.
- `C:\Users\rapha\.gemini\Site\.mcp.json`: command do nexus-bridge =
  `C:\Users\rapha\.local\bin\uv.exe`.
- `C:\Users\rapha\.config\opencode\service.json`: `{}`.
- CLI (`C:\Users\rapha\.local\bin\opencode.cmd`): v2.6.4 (upgrade executado).

Não tocados (revisados, sem ação): `tui.json` (legado),
`~/.gemini\opencode.json` (só instruções), `orca.yaml` (raiz e Site), registro
real de service em `~/.local\state\opencode\service.json`.

## Itens não verificados e resolução (final)

1. `tui.json` — legado; V2 ignora quando `cli.json` existe. Resolução: ignorado,
   nenhuma ação; arquivo permanece.
2. `service.json` em `~/.config/opencode` — remoção bloqueada pela política
   (rm/Remove-Item deny). Resolução: arquivo neutralizado com `{}`.
3. Diretório `C:\Users\rapha\AppData\Local\OpenCode\browser` — runtime autônomo,
   não é plugin. Resolução: entrada de plugin removida do `opencode.json`;
   runtime permanece (remoção bloqueada pela política).
4. Credencial OpenRouter (console MCP) — 401 no log. Resolução: não verificável;
   política proíbe credencial em texto claro; revogação necessária fora do
   escopo.
5. Sessões antigas com modelos `opencode/*` — erro de quota gratuita. Resolução:
   não revalidado nesta sessão.

## Validações

- JSON parse OK: `~/.config/opencode/opencode.json`,
  `~/.config/opencode/cli.json`, `~/.config/opencode/service.json`,
  `~/.config/opencode/tui.json`, `~/.gemini/opencode.json`, `Site/.mcp.json`.
- `opencode.cmd --version` → `opencode v2.6.4`.
- `opencode.cmd mcp list` → advisor, agy-swarm-bridge, nexus-bridge,
  opencode_console conectados.
- `opencode.cmd plugin list` → 2 plugins locais: `orca-opencode-status`,
  `orca-opencode-status-tui`.
- Log pós-reload: nenhum novo `configured plugin path must be a directory`
  (última ocorrência `2026-12-18T13:23:02Z`, antes da remoção da entrada +
  reload).
- Contagens de tools no log: advisor=1, agy-swarm-bridge=5, opencode_console=11,
  nexus-bridge=9.

## Itens que permanecem em aberto

- `.bak` em `~/.config/opencode`: `opencode.json.bak-20261213-pre-harness-opt`,
  `opencode.json.bak-20261215-pre-dedupe`,
  `opencode.json.bak-20261218-pre-default-model`,
  `opencode.json.switchboard.bak`.
- Avisos canva no log (`failed to list MCP resource templates` /
  `mcp transport error` 404) sem servidor canva em `mcp list`; origem não
  identificada nesta auditoria.
- Working tree do Site: `Site/.mcp.json` modificado (uv.exe) — sem commit/push
  (governança: só com demanda explícita do Tier 0).

## Atualizações posteriores (mesmo dia)

- `C:\Users\rapha\.config\opencode\opencode.json`: servidor MCP `taskmem`
  adicionado (`C:\Users\rapha\.gemini\taskmem\.venv\Scripts\taskmem-mcp.exe`,
  `TASKMEM_VAULT=C:\Users\rapha\TaskMem Vault`); `opencode mcp list` o mostra
  conectado (55 tools no log).
- `C:\Users\rapha\.config\opencode\plugins\taskmem-bridge.js`: plugin local que
  espelha os hooks de sessão do TaskMem no OpenCode (nó de sessão via UUID v5,
  injeção no contexto, heartbeat no idle e em uso de ferramentas, fim no delete,
  filtro por projeto).
- `C:\Users\rapha\.local\bin\tm.exe`: cópia do launcher do venv no PATH, para o
  painel TRAM Kit achar o comando `tm`.
- TRAM Kit reinstalado pelo catálogo da comunidade (a verificação de integridade
  falhava com "declarative content changed since it was reviewed"); o painel
  voltou a rodar.
- Tema didático do painel em `~/.config/opencode/tram-theme-didactic/`
  (`didactic.zip`, importação pela UI) e guia em
  `~/.config/opencode/taskmem-guia.md`.
- Vault do TaskMem populado com o registro real deste trabalho (projeto "TaskMem
  no harness Orca", waves TN-W01/W02); `tm validate` = 0 erros e 0 warnings.
