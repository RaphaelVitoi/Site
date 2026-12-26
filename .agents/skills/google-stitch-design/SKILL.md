---
name: google-stitch-design
description: "Runbook Stitch Design (stitch_StitchMCP, canvas 2D, Obsidian Analytics, bridge Python). MCP antigo obsoleto."
metadata:
  hermes:
    tags: ['google', 'stitch', 'design', 'ui']
    category: creative
    related_skills: ['chrome-devtools-agent-sota', 'frontend-design']
---

# Stitch Design — Canvas 2D & Obsidian Analytics

- **Superfície canônica:** `stitch_StitchMCP` (plugin oficial: `project_preview`, `project_open`, `canvas_*`, `file_*`, `comment_*`, `conversation_*`) · [stitch.withgoogle.com](https://stitch.withgoogle.com/).
- **Obsoleto (2026-12-21):** MCP remoto `https://stitch.googleapis.com/mcp` (desabilitado) e `google-jules`.
- **Projeto:** `projects/18242753218562483944` (*Nexus PMev & Poker Racional UI*).
- **Design System:** `Obsidian Analytics` (`assets/6f9c8c6e7114422393d45b0c4ca02808`).
- **Ponte Python / CLI:** [`engine/stitch_bridge.py`](../../../engine/stitch_bridge.py) · [`scripts/ops/run_stitch_agent.py`](../../../scripts/ops/run_stitch_agent.py) · [`scripts/ops/sync_stitch_report.py`](../../../scripts/ops/sync_stitch_report.py) → `reports/integrations/STITCH_REPORT.md`.

## 1. Roteamento de Skills do Plugin Oficial (`stitch` — 7 Ativas)

| Necessidade | Skill oficial |
| :--- | :--- |
| Entrada geral, preview inline, `.stitch` / `@stitch:` | `stitch-plugin` |
| Novas telas, variantes ou fluxos | `explore-designs` |
| Ajuste pontual em tela existente | `edit-design` |
| Extrair/aplicar `DESIGN.md` | `design-md` |
| Capturar app/HTML local para o canvas | `code-to-design` |
| Implementar tela Stitch no código local | `design-to-code` |
| Revisão UX/a11y/visual | `design-critique` |

**Fluxo E2E no `Site`:** `code-to-design` ↔ `design-md` (`Obsidian Analytics`) ↔ `explore-designs` / `edit-design` → `design-critique` → `design-to-code` (Next.js 16 / Tailwind 4) → `scripts/ops/cwv_gate.ps1`. *(Sub-skills `visual-boards` e `slide-decks` arquivadas em 2026-12-25.)*

## 2. Tiers de Modelo

- `BALANCED` (`GEMINI_3_8_FLASH`, padrão): fidelidade a tokens, glassmorphism e hierarquia tipográfica.
- `SPEED` (`GEMINI_3_5_FLASH_LITE`): baixa latência para variantes e prototipagem rápida.
- Aceitos em `StitchClient(..., model_tier=...)` e `--model-tier`.

## 3. Tokens `Obsidian Analytics`

Fonte: [frontend/src/app/globals.css](../../../frontend/src/app/globals.css).

- **Superfícies:** `Canvas Deep` `#030610` · `Space Base` `#0F1729` · `Panel Surface` `#344154` (`backdrop-blur: 20px`) · borda 1px `rgba(242, 183, 43, 0.15)`.
- **Semântica PMev:** Gold `#f2b72b` (primárias/SOTA) · Emerald `#54dea2` (+EV/seguro) · Rose `#EE445E` (risco/leak) · Math Indigo `#6467F2` (KaTeX/Nash).
- **Tipografia:** `Geist` (UI) · `JetBrains Mono` (tabular, EV, stacks).

## 4. Playbook CLI / Bridge

```powershell
# CLI (offline enhance | generate | variants | list | sync report)
python scripts/ops/run_stitch_agent.py enhance "Painel de Nash com radar de equidade"
python scripts/ops/run_stitch_agent.py generate "Painel de Nash" --enhance --model-tier BALANCED --sync
python scripts/ops/run_stitch_agent.py variants "Maior densidade tabular" --screens 3260535219730569926 --count 3 --model-tier SPEED
python scripts/ops/run_stitch_agent.py list --project 18242753218562483944
python scripts/ops/sync_stitch_report.py --write
```

```python
from engine.stitch_bridge import StitchClient

client = StitchClient()
screen = client.generate_screen_from_text(
    project_id="18242753218562483944",
    prompt="Painel de Nash com radar glassmorphism e realce dourado",
    model_tier="BALANCED",
    device_type="DESKTOP",
    design_system="assets/6f9c8c6e7114422393d45b0c4ca02808",
    auto_enhance=True,
)
screens = client.list_screens("18242753218562483944")
```

Homologação pós-`design-to-code`: executar `scripts/ops/cwv_gate.ps1` (Lighthouse + CWV).

## 5. Upload Local de Assets (Bypass Base64 MCP)

1. Ler `X-Goog-Api-Key` do servidor `stitch` na config MCP ativa (`.gemini/antigravity/mcp_config.json` ou `~/.gemini/settings.json`).
2. **Checkpoint obrigatório:** listar caminho, tamanho e tipo ao usuário e aguardar confirmação explícita antes de enviar.
3. Executar:

```powershell
.venv/Scripts/python.exe .agents/skills/google-stitch-design/scripts/upload_to_stitch.py `
  --project-id <PROJECT_ID> --file-path <PATH_TO_FILE> --api-key <API_KEY> `
  [--title "/rota-ou-tela"] [--generated-by "Antigravity"]
```
