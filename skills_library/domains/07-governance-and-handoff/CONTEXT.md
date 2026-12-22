# Domain 07: Governance, Impact Evaluation & Session Handoff (`governance-and-handoff`)

## When to Load

Load this domain ONLY when closing or transferring a non-trivial session, computing quantitative/qualitative session impact metrics, running pre-commit record/anchor gates, or writing `HANDOFF-*.md` / `REGISTRO-*.md` and memory updates.

## Canonical Skills (2)

- `sota-session-closure` (`../../../.agents/skills/sota-session-closure/SKILL.md`): Evidence-based session closure -- measured impact (`avaliar_impacto_sessao.py`: 11 axes, qualitative diagnosis, ROI narrative), distinct `HANDOFF-*.md`/`AUDITORIA-*.md`/learning records, memory and calibration provenance, and publication gates (`record_gate.py`, anchors, suite).

## Paired Cookbook

- `../../cookbooks/session-closure-handoff.yaml`

## Out-of-Scope (Do NOT Load Here)

- 5-phase code quality gate -> `02-engineering-and-quality`.
