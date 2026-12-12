---
name: business-architecture
description: Models business capabilities, domain language, policies, processes, ownership, and traceability. Use when clarifying business rules, operating models, capability maps, process changes, domain boundaries, or cross-team business decisions.
---

# Business Architecture

## Tool routing

At skill activation, call `resolve_skill_tools` with `business-architecture` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_requirement_traceability`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill business-architecture --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Inputs

Business objective, authoritative policies/processes, stakeholders, impacted capabilities, systems/data owners, and known constraints. Ask a business owner to resolve conflicting sources.

## Workflow

1. Bound the business question and identify accountable policy and process owners.
2. Establish glossary terms, actors, capabilities, value streams, and organizational boundaries relevant to the question.
3. Model current and target process, key events, decisions/rules, inputs/outputs, exception paths, handoffs, and data ownership.
4. Trace each rule to a source or named owner; mark proposed interpretation separately from approved policy.
5. Identify impacts on roles, controls, segregation of duties, customer experience, data classification/retention, and connected systems.
6. Reconcile business boundaries with product acceptance and system architecture; record unresolved conflicts and decisions.

## Deliverable

Provide a readable capability/process/domain model, glossary, rule catalogue with sources, current/target differences, affected stakeholders/systems, risks, and human approval requests.

## Quality check

- Terms and ownership are unambiguous; rules have traceable authority.
- Exceptions and operational consequences are visible.
- No model or AI suggestion is represented as approved policy without owner confirmation.
