---
name: security-privacy-review
description: Performs a scoped threat and privacy review of a product change, architecture, data flow, or AI-assisted workflow. Use when handling identity, sensitive data, external integrations, user-generated content, secrets, privileged actions, or release risk.
---

# Security and Privacy Review

## Tool routing

At skill activation, call `resolve_skill_tools` with `security-privacy-review` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_product_readiness`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill security-privacy-review --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Workflow

1. Bound the system/change, data, environment, actors, assets, trust boundaries, and human owner. State what evidence is unavailable.
2. Classify data and map collection, use, access, sharing, storage, retention, deletion, and logging. Minimize data and permissions.
3. Enumerate abuse cases and threats: identity/authorization, injection, misuse, disclosure, tampering, availability, supply chain, and third-party boundaries as relevant.
4. Check mitigations and verification evidence: secure defaults, validation, least privilege, secret management, encryption where appropriate, auditability, dependency provenance, and recovery.
   - For client applications, inspect deep-link validation, WebView/rich-text exposure, platform permissions, local persistence, telemetry redaction, and push/notification consent/content minimization where applicable.
5. Select the approved security verification profile and version appropriate to risk; record it. Do not claim compliance from a checklist alone.
6. Report findings with affected asset, scenario, impact, evidence, severity rationale, mitigation, owner, and residual risk.
7. Escalate critical uncertainty or unmet policy to the authorized security/privacy owner; block release recommendation where required controls are unmet.

## Constraints

Do not expose secrets, run destructive security tests, contact third-party systems, or process restricted data without explicit authorization. This skill is a review aid, not legal advice, penetration testing, or formal certification.
