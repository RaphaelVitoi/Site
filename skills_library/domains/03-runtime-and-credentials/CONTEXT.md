# Domain 03: Runtime Lifecycle & Credentials (`runtime-and-credentials`)

## When to Load

Load this domain ONLY for API key pools (OpenRouter Tiers 1-4, Gemini, Decision, Multimodal, Ollama), Windows HKCU/HKLM registry sync, or server startup/warmup (:17042, :3000, :8933, :8931).

## Canonical Skills (2)

- `key-pool-audit` (`../../../.agents/skills/key-pool-audit/SKILL.md`): Masked audit of API key pools, OpenRouter tiers, Gemini/Decision/Multimodal pools, and HKCU/HKLM/Process synchronization.
- `sota-server-lifecycle-warmup` (`../../../.agents/skills/sota-server-lifecycle-warmup/SKILL.md`): Orchestrate atomic process cleanup, `.env` reload, Turbopack build, and pre-warming of ports 17042, 3000, 8933, 8931.

## Paired Cookbook

- `../../cookbooks/credential-pool-harmonization.yaml`

## Out-of-Scope (Do NOT Load Here)

- Writing secrets in plaintext -> strictly forbidden; always use masked `sha8` + Windows Registry via `Set-EcosystemCredential.ps1`.
- Browser DOM/CWV profiling -> `04-browser-and-ui-design`.
