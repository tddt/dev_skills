---
name: engineering-management
description: Plans and coordinates engineering delivery with explicit ownership, capacity, dependencies, risk, and operational readiness. Use when creating delivery plans, managing cross-team execution, reporting status, or improving team engineering practices.
---

# Engineering Management

## Tool routing

At skill activation, call `resolve_skill_tools` with `engineering-management` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `audit_lifecycle_checkpoint`, `audit_delivery_handoff`, `audit_product_readiness`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill engineering-management --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Inputs

Accepted product outcome, team capacity, delivery constraints, dependencies, quality gates, operational ownership, and decision makers.

## Workflow

1. Verify scope, acceptance, priorities, and human product owner; expose unresolved product decisions.
2. Break work into vertical, reviewable slices with owner, dependencies, estimate range/confidence, and validation evidence.
3. Plan design/architecture, implementation, test, security/privacy, documentation, rollout, and support work—not just coding.
4. Surface capacity, competing work, uncertainty, technical debt, critical path, and options to change scope/date/resources.
5. Set checkpoints and escalation paths; track decisions and blockers with owner and next action.
6. Before release, verify required reviews, checks, telemetry, runbook, rollback, incident ownership, and residual-risk acceptance.
7. Review outcome and delivery health; assign learning actions rather than blame.

## Deliverable

Provide an outcome-linked plan, ownership/dependency map, forecast assumptions, status, blockers/decisions, readiness evidence, and follow-up actions.

## Quality check

- Estimates include verification and operational effort and state uncertainty.
- No risk or failed check is hidden to preserve a schedule.
- AI can draft plans; only humans own staffing, commitment, and release decisions.
