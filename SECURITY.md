# Security Policy

## Supported Scope

This policy applies exclusively to the **`RaphaelVitoi/Site`** repository, including:

- Python orchestration, control plane, Code Mode sandbox, and `PMev` engines (`api/`, `code_mode/`, `control_plane/`, `core/`, `engine/`, `llm/`, `scripts/`).
- Next.js web application and live hand-history auditor (`frontend/`, `wasm-equity/`).
- Repository automation, MCP ACL policies, and CI/CD workflows (`data/mcp_tool_acl.json`, `.github/workflows/`).

External third-party services, upstream dependencies, and systems not owned by `RaphaelVitoi` are out of scope and should be reported directly to their respective maintainers.

## Reporting a Vulnerability

**Do not open a public GitHub issue for security vulnerabilities.**

Report suspected vulnerabilities privately using **GitHub Security Advisories** for this repository:

- <https://github.com/RaphaelVitoi/Site/security/advisories/new>

When reporting, please include:

- Affected file path(s), endpoint, or commit SHA.
- A minimal, safe reproduction or proof of concept (do not include real PII or live credentials).
- Expected impact and any suggested mitigation.

## Triage & Response Targets

| Stage | Target SLA |
| :--- | :--- |
| Initial acknowledgement | Within 48 hours |
| Triage & severity assessment | Within 7 days |
| Remediation or mitigation plan (Critical/High) | Prioritized immediately upon confirmation |

## Disclosure Guidelines

Please allow reasonable time for investigation, patch validation, and coordinated disclosure before publishing technical details.
