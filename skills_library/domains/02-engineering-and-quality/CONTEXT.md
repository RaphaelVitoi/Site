# Domain 02: Engineering & Quality Gates (`engineering-and-quality`)

## When to Load

Load this domain ONLY for pre-commit/release 5-phase SOTA quality gates or static audits.

## Canonical Skills (1)

- `sota-quality-gate` (`../../../.agents/skills/sota-quality-gate/SKILL.md`): Execute and interpret the 5-phase SOTA quality gate before commit, release, or audit, separating measured metrics from static baselines.

## Paired Cookbook

- `../../cookbooks/sota-release-quality-gate.yaml`

## Out-of-Scope (Do NOT Load Here)

- Registry key/pool hygiene or server startup -> `03-runtime-and-credentials`.
- Chrome CDP DOM/CSS debugging or Stitch UI design -> `04-browser-and-ui-design`.
- Formal session handoff & impact scorecard -> `07-governance-and-handoff`.
