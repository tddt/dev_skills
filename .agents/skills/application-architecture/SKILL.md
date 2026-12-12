---
name: application-architecture
description: Defines maintainable application modules, dependencies, contracts, data/state ownership, and migration paths. Use when structuring an application, reviewing codebase architecture, choosing patterns, or planning a technical migration.
---

# Application Architecture

## Tool routing

At skill activation, call `resolve_skill_tools` with `application-architecture` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_requirement_traceability`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill application-architecture --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Inputs

System design and contracts, existing repository and runtime, approved product behavior, team skills, security constraints, and operational/test practices.

## Workflow

1. Inspect the actual codebase and deployment model; map current boundaries, dependencies, pain points, and ownership.
2. Translate requirements into module responsibilities, dependency rules, public contracts, data/state ownership, and error semantics.
3. Compare the smallest viable designs against maintainability, testability, performance, security, operability, team skills, and migration cost.
4. Specify validation/authentication/authorization boundaries, transaction/concurrency behavior, configuration/secrets, observability, and failure/recovery behavior.
5. Plan API/data compatibility, migrations, deprecation, rollback, and incremental adoption.
6. Review with system architecture, implementation, test, security, and operations owners; record consequential decisions.
7. For frontend work, apply `frontend-architecture` and `docs/frontend-architecture.md` to framework/toolchain selection, UI contracts, state/routing, network boundaries, feedback, and target-specific verification.
8. For backend work, apply `backend-architecture` and `docs/backend-architecture.md`; add `database-engineering` when persistence/cache changes are in scope. Keep service ownership, dependency direction, API/event/data contracts, measurable NFRs, migration, and recovery explicit.

## Deliverable

Provide a component/dependency view, contract/data notes, rationale and alternatives, security/operations considerations, migration/testing plan, and open questions.

## Quality check

- Recommendations fit repository and deployment evidence; no speculative rewrite by default.
- Boundaries and contracts are testable and have owners.
- Each significant decision records trade-offs and approval owner.
