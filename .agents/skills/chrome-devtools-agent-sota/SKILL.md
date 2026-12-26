---
name: chrome-devtools-agent-sota
description: "Runbook Chrome DevTools via CDP (:9222/:9223) e MCP (:8933): DOM/CSS, rede, console, snapshots e CWV."
metadata:
  hermes:
    tags: ['chrome', 'devtools', 'agent', 'sota', 'browser']
    category: web-development
    related_skills: ['google-stitch-design', 'computer-use-local']
---

# Chrome DevTools para Agentes (SOTA)

Fontes: [developer.chrome.com/docs/devtools/agents](https://developer.chrome.com/docs/devtools/agents?hl=pt-br) · [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp).

## 1. Topologia de Portas e Flags Ativas (`nucleo_compartilhado.json`)

- **`:8933` (Gateway MCP SSE):** `http://127.0.0.1:8933/servers/chrome-devtools/mcp` (`chrome-devtools-mcp@1.12.0+`).
- **`:9223` (Admin / Automação):** `--browserUrl=http://127.0.0.1:9223`.
- **`:9222` (Dev / Usuário):** `--autoConnect` (Chrome 144+ com `chrome://inspect/#remote-debugging`) ou `--browserUrl=http://127.0.0.1:9222`.
- **Flags:** `--categoryPerformance=true`, `--categoryNetwork=true`, `--categoryEmulation=true`, `--categoryMemory=true`, `--memoryDebugging=true`, `--screenshotFormat=webp`, `--screenshotQuality=80`, `--screenshotMaxWidth=1280`, `--redactNetworkHeaders=true`, `--no-usage-statistics`, `--no-performance-crux`, `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS=1`, `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS=1`.
- **`--slim`:** reservado para modo ultraleve (navegação, JS, screenshot).

## 2. Grounding Semântico (`pageId` & `uid`)

1. `list_pages` / `new_page` → obter `pageId` explícito (`--pageIdRouting`).
2. `take_snapshot` → árvore de acessibilidade com `uid`; em `click`/`fill`/`hover`/`drag`, manter `includeSnapshot: false` salvo mutação necessária.
3. `get_css_styles(pageId, uid)` (paginado `pageSize`/`pageIdx`) para cascata e `--color-*`.
4. `take_screenshot` por `uid` ou `filePath` (evitar inflar contexto).

## 3. Roteamento para as 7 Skills Oficiais (`chrome-devtools-plugin`)

Não duplique runbooks; carregue a skill específica:

| Tarefa | Skill oficial |
| :--- | :--- |
| Uso geral MCP, rede, emulação, trace | `chrome-devtools` |
| LCP (`<= 2.5s`), TTFB, render-blocking | `debug-optimize-lcp` |
| Heap snapshots, retained DOM/handlers | `memory-leak-debugging` |
| WCAG, foco, teclado, tap targets, contraste | `a11y-debugging` |
| Cookies `HttpOnly`, SameSite, CHIPS, `isolatedContext` | `cookie-debugging` |
| Conectar à UI DevTools / comentários do usuário | `inspect-in-devtools` |
| Falhas de conexão / `list_pages` / inicialização | `troubleshooting` |

## 4. CLI Standalone

```powershell
node "C:\Users\rapha\.gemini\tools\mcp-runtime\node_modules\chrome-devtools-mcp\build\src\bin\chrome-devtools.js" list_pages
node "C:\Users\rapha\.gemini\tools\mcp-runtime\node_modules\chrome-devtools-mcp\build\src\bin\chrome-devtools.js" take_snapshot 1
node "C:\Users\rapha\.gemini\tools\mcp-runtime\node_modules\chrome-devtools-mcp\build\src\bin\chrome-devtools.js" lighthouse_audit 1 --mode navigation --output-format=json
```

## 5. Subagentes e Config (`~/.gemini/settings.json`)

- `browser_agent` (`agents.browser`): `sessionMode: "existing"`, `headless: false`, `maxActionsPerTask: 120`.
- `codebase_investigator`: `maxTurns: 25`, `maxTimeMinutes: 5`.
- Customizados: `~/.gemini/agents/*.md` (`name`, `description`, `kind: local`, `tools`, `max_turns`, `timeout_mins`).

## 6. Critérios de Aceite CWV & Troubleshooting

- **Aceite:** `0` erros console (`types: ["error"]`), `0` requests `4xx`/`5xx`, `LCP <= 2.5s`, `CLS <= 0.1`, `INP <= 200ms`, `TTFB <= 800ms`.
- **`Could not find DevToolsActivePort`:** ocorre em `--autoConnect` sem `chrome://inspect/#remote-debugging`; no núcleo usar `--browserUrl=http://127.0.0.1:9223` via `sota-server-lifecycle-warmup`.
- **Ferramentas reduzidas:** cliente em *Plan Mode* filtra `readOnlyHint: false`; alternar para modo de execução.
