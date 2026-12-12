---
name: system-architecture
description: Designs system boundaries, integrations, data flows, quality attributes, resilience, and cross-system controls. Use when creating or reviewing system context, integration contracts, platform architecture, NFRs, or architecture decision records.
---

# System Architecture

## Tool routing

At skill activation, call `resolve_skill_tools` with `system-architecture` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_requirement_traceability`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill system-architecture --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Inputs

Business capabilities and flows, product requirements, system inventory, data classifications, deployment/operations constraints, and measurable quality attributes.

## Workflow

1. Define scope, stakeholders, external actors/systems, trust boundaries, constraints, and decision owner.
2. Translate quality attributes into measurable scenarios: workload, latency, availability, recovery, security, privacy, and cost as relevant.
3. Model context, containers/deployable units, data movement/ownership, APIs/events, identity, and failure domains at the minimum useful level.
4. Threat-model sensitive flows and trust boundaries; analyze abuse cases, authorization, secrets, third-party risk, and data lifecycle.
5. Design failure handling, timeouts/retries/idempotency, resilience, observability, capacity, backup/recovery, compatibility, and rollback.
6. Compare options and operational trade-offs; record high-impact decisions in ADRs and validate interfaces with affected owners.
7. For backend boundaries, apply `backend-architecture` and `docs/backend-architecture.md`; do not infer language, framework, database, broker, cache, workload, or SLO without evidence and an accountable owner.

## Deliverable

Provide diagrams/models, contracts, NFR scenarios, assumptions, alternatives, threats/mitigations, operations/recovery plan, migration risks, and open decisions.

## Quality check

- Every critical external dependency and data flow has an owner and failure behavior.
- Security/privacy and operability are designed in, not appended after implementation.
- Unknown scale or compliance requirements are explicit; human owners approve architecture.
