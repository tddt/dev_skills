---
name: fullstack-engineering
description: Implements and verifies end-to-end product changes across frontend, backend, and data layers with security, accessibility, and maintainability controls. Use when changing application code, APIs, UI behavior, persistence, or integrations.
---

# Full-Stack Engineering

## Tool routing

At skill activation, call `resolve_skill_tools` with `fullstack-engineering` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `audit_requirement_traceability`, `audit_product_readiness`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill fullstack-engineering --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Workflow

1. Inspect repository instructions, relevant files, tests, current APIs/data, and user changes. Establish the smallest vertical slice that satisfies accepted criteria.
2. State assumptions and a bounded plan. Ask before changing public contracts, data semantics, infrastructure, dependencies, or scope.
3. Follow local conventions and pinned versions. Consult official documentation for unfamiliar or version-sensitive libraries/APIs; do not guess.
   - For frontend changes, follow `frontend-architecture` and `docs/frontend-architecture.md`. Use the approved UI layer, typed navigation and repository/HttpClient path; do not call platform networking or notification APIs directly from features.
   - For backend changes, follow `backend-architecture` and `docs/backend-architecture.md`; load `database-engineering` for schema, migration, query, transaction, or cache work. Follow the service ADR and its language toolchain.
4. Implement complete UI and service states, accessible semantics, validation, authorization, safe error handling, and observability appropriate to the change.
5. Add/update tests at suitable levels, including negative/boundary/permission/regression behavior. Avoid brittle tests and production secrets/data.
6. Review the diff for unintended changes, injection/unsafe rendering, sensitive logging, dependency/licensing concerns, migrations, and rollback needs.
7. Run targeted checks, then broader relevant checks when feasible. Report exact commands, environment, outcomes, and checks not run.
8. Record which web, Mini Program, and native targets were actually built and exercised; do not infer platform parity from one target or simulator.

## Completion

Trace changed behavior to acceptance criteria; update docs/contracts. Request peer, design, architecture, or security review where risk warrants. Do not self-approve, deploy, claim unrun checks, or hide residual risks.

## Visual prototype requests

For standalone mockups, follow `docs/design-system.md`: one self-contained HTML file, inline SVG/CSS, complete `:root` tokens, accessible working interactions, and responsive mobile/tablet/desktop presentation. For production feature work, use the repository's real application architecture rather than replacing it with a prototype artifact.
