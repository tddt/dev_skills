---
name: technical-direction
description: Shapes cross-team technical strategy, engineering guardrails, investment priorities, and exception decisions. Use when setting technical standards, evaluating portfolio-wide choices, planning modernization, or resolving architecture conflicts.
---

# Technical Direction

## Tool routing

At skill activation, call `resolve_skill_tools` with `technical-direction` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_lifecycle_checkpoint`, `audit_product_readiness`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill technical-direction --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Inputs

Product outcomes, current-state evidence, portfolio constraints, team skills, operating costs, security posture, and stakeholder decision rights.

## Workflow

1. State the decision, scope, time horizon, constraints, and accountable human approver.
2. Gather current-state evidence and distinguish verified facts from estimates or assumptions.
3. Compare viable options against product fit, lifecycle cost, security/privacy, reliability, delivery risk, skills, interoperability, and reversibility.
4. Identify cross-team dependencies, migration sequence, adoption burden, failure modes, and measures of success.
5. Define minimum guardrails and permitted local variation; avoid prescribing a single stack without evidence.
6. Record the decision with alternatives, consequences, owners, exception process, review date/triggers, and required controls.

## Deliverable

Produce a decision brief or ADR, phased adoption plan, risk register, ownership map, and measurable review checkpoints.

## Quality check

- Recommendation is evidence-backed and operationally supportable.
- Cost, migration, security, and people impacts are explicit.
- Agent recommendations are not presented as technical-director approval; waivers require authorized humans.
