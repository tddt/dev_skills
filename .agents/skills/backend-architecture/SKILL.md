---
name: backend-architecture
description: Designs and reviews backend system boundaries, application layers, language profiles, APIs, messaging, performance targets, and operational behavior. Use when planning backend services, selecting language/framework patterns, reviewing module boundaries, or setting backend engineering standards.
---

# Backend Architecture

## Tool routing

At skill activation, call `resolve_skill_tools` with `backend-architecture` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_requirement_traceability`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill backend-architecture --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Quick start

Read `docs/backend-architecture.md` and the repository's `AGENTS.md`, existing ADRs, code, deployment manifests, and tests. Treat the standard as proposed unless project owners have accepted it. Do not assume a language, framework, database, broker, cache, workload, or SLO that the project has not approved.

## Workflow

1. Restate outcome, scope, owners, constraints, acceptance, and material unknowns; ask one focused question if an unresolved choice changes safety, data, architecture, or user behavior.
2. Map business/service boundaries, trust/data flows, deployment units, owners, external dependencies, failure modes, and measurable workload/NFRs.
3. Inspect repository conventions and compare the smallest viable designs; keep language-independent requirements separate from Java, Python, .NET, Go, Rust, or other-language implementation profiles.
4. Specify module responsibilities, dependency direction, API/event/data contracts, persistence/cache/message semantics, security, performance budgets, observability, migrations, and recovery.
5. Record consequential technology or compatibility choices as ADRs with alternatives, evidence, owners, approval, and review triggers. Do not mark proposals as approved.
6. Map each acceptance criterion and risk to implementation and verification evidence; report passed, failed, blocked, flaky, and not-run items honestly.

## Deliverable

Provide architecture views or textual models, contracts and data ownership, language/framework decision matrix, NFR/SLO scenarios, alternatives, risks, migration/recovery/testing plan, unknowns, and human approvers. For detailed policy, use [backend-architecture.md](../../../docs/backend-architecture.md).

## Quality check

- Boundaries and dependencies are explicit and acyclic; no technology choice is inferred from examples.
- Database, cache, messaging, error, and API behavior is idempotent/compatible where required and resource-bounded.
- Performance targets are measurable and tied to a stated workload; no unverified numbers are presented as requirements.
- Security, privacy, operations, tests, ownership, and human approval are included.
