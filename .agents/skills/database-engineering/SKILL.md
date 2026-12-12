---
name: database-engineering
description: Designs and reviews database schemas, migrations, transactions, query access, caching, and data lifecycle for backend applications. Use when changing persistence models, SQL/ORM access, schema migrations, cache policy, or data consistency behavior.
---

# Database Engineering

## Tool routing

At skill activation, call `resolve_skill_tools` with `database-engineering` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_requirement_traceability`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill database-engineering --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Quick start

Inspect the service's data ownership, current schema, migration history, access patterns, authorization/tenant model, and operational constraints. Follow `docs/backend-architecture.md` sections 5–6; never assume a database, ORM, cache, or consistency level that lacks project approval.

## Workflow

1. Identify the owning service, invariant, canonical source of truth, data classification, retention/deletion rules, consumers, and expected read/write workload.
2. Model keys, constraints, nullability, tenant isolation, indexes, units/time semantics, transaction boundaries, consistency, and query limits.
3. Review query/ORM behavior for parameter binding, N+1, lock duration, isolation, connection pool bounds, and explain-plan/performance evidence.
4. Design versioned, restartable migrations and expand/migrate/contract compatibility; state supported prior versions and rollback/forward-fix limits.
5. Treat caches as disposable derived data: document key/value schema, TTL, invalidation, sensitivity, stale behavior, stampede control, and outage fallback.
6. Test boundaries and failure modes with deterministic unit tests plus isolated integration tests against the selected database/cache where semantics matter.
7. Record migration, performance, security/privacy, and recovery evidence; escalate destructive, production, or irreversible data changes for explicit human approval.

## Deliverable

Provide an entity/schema or query model, data ownership and lifecycle, migration plan, transaction/cache consistency notes, test evidence, risks, and human approval points.

## Quality check

- No untrusted SQL interpolation; access and tenant checks are enforced at the owner boundary.
- Transactions are short and explicit; migrations are reproducible, compatible, and recoverable.
- Cache loss or staleness cannot silently corrupt the canonical business state.
- Performance claims include representative workload and measurement evidence; unverified claims remain unknown.
