---
name: computer-use-local
description: "Computer Use local (CDP :9222, Playwright :8931, pyautogui, mss) para GUIs desktop e fluxos visuais sem nuvem."
argument-hint: "[app/janela alvo ou acao de UI a executar]"
allowed-tools:
  - read
  - grep
  - glob
  - exec
triggers:
  - user
  - model
metadata:
  hermes:
    tags: ["computer-use", "desktop", "gui", "automation", "cdp", "screenshot"]
    category: automation
    related_skills: ["debug-live", "chrome-devtools-agent-sota"]
---

# Computer Use Local — Automação Desktop & CDP

Interpretador obrigatório: `Site/.venv/Scripts/python.exe`.

## 1. Decisor de Camada

| Alvo | Camada |
| :--- | :--- |
| App web / login / SPA (sessão real) | **CDP `:9222`** (`connect_over_cdp`) ou `mcpbrowser` |
| Fluxo visual / captura E2E | Playwright `:8931` ou `chrome-devtools-agent-sota` |
| GUI nativa em background sem roubar foco | `orca-computer-use` (acessibilidade/clicks via `orca computer`) |
| App desktop nativo (tela cheia) | `pyautogui` + `mss` |
| Bug de runtime | `debug-live` primeiro (causa > sintoma) |

## 2. Loop Determinístico (Observe → Aja → Observe)

1. Capturar estado real (`mss` / `pyautogui.screenshot()`).
2. Localizar elemento (browser: `data-testid`/`role` > coordenada).
3. Agir (`pyautogui.click/type` ou `page.click/fill` via CDP).
4. Novo screenshot para confirmar; após 2 falhas no mesmo ponto → parar e reportar.

## 3. CDP `:9222` (Chrome Real Logado)

```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp("http://localhost:9222")
    page = b.contexts[0].pages[0]
    page.goto("http://localhost:5173")
    page.screenshot(path="reports/e2e/prova.png")
```

- Subir Chrome SOTA com `Launch-ChromeSOTA.ps1` (`:9222`/`:9223`). Health check: `curl http://127.0.0.1:9222/json/version`.

## 4. `pyautogui` (Windows)

- Sempre ativar `pyautogui.FAILSAFE = True`.
- Preferir `locateOnScreen` / `locateCenterOnScreen` a coordenadas fixas.
- `pywinauto`/`uiautomation` não estão instalados — não instalar sem ordem explícita.

## 5. Proibições

- Nunca ampliar `--remote-allow-origins` nem expor CDP para `*`.
- Nunca clicar em diálogos destrutivos (UAC, desinstalar, formatar) — escalar ao Tier 0.
- Screenshots locais vão para `reports/` (nunca repo público).
