---
name: product-lifecycle
description: Orchestrates a complete product from discovery through learning, or resumes an existing product across sessions, using single-agent, multi-agent, or hybrid execution. Use for end-to-end product requests, lifecycle planning, and cross-stage continuation; use a narrower role skill for a bounded task.
---

# Product Lifecycle Orchestration

## Tool routing

At skill activation, call `resolve_skill_tools` with `product-lifecycle` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `tooling_status`, `bootstrap_product_workspace`, `validate_product_artifact`, `audit_lifecycle_checkpoint`, `audit_delivery_handoff`, `audit_requirement_traceability`, `audit_product_readiness`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill product-lifecycle --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Quick start

Read [the execution protocol](../../../docs/agent-execution-protocol.md), [team operating model](../../../docs/team-operating-model.md), and [quality standards](../../../docs/quality-standards.md), plus the product repository's current checkpoint. Copy [the checkpoint template](../../../templates/product-lifecycle-checkpoint.md) into that repository when none exists. Inspect project artifacts before relying on conversation memory.

## Workflow

1. Classify the request as a new end-to-end product, continuation, or scoped task. Identify the accountable human owner, users/outcome, scope/non-goals, acceptance, constraints, current stage, and material unknowns.
2. Choose single-agent by default. Use multi-agent or hybrid work only when supported and enabled; delegate only independent work with explicit interfaces, non-overlapping write scope, and evidence requirements.
3. For an end-to-end product, create a small, risk-scaled plan across Discover → Define → Design → Build → Verify → Release → Learn. For existing work, start at the current checkpoint's earliest unmet dependency. For a scoped task, stay in scope and state the remaining product gates.
4. Work in reviewable slices. Each slice names the artifact/change, owner, acceptance check, dependencies, and human decision gate. Use the narrowest role skills and standards for each slice; do not invent missing product or technical decisions.
5. Verify the integrated result against user acceptance, design, architecture, security/privacy, accessibility, tests, and operational needs as applicable. Report exact evidence and not-run/blocked items.
6. Update the product checkpoint and provide a delivery brief based on [the shared template](../../../templates/delivery-brief.md), with status, risks, approvals needed, and one next action. Do not call a proposal accepted, a product released, or an unrun check passed.

## Deliverable

Provide a product brief and lifecycle status, linked requirements/design/architecture/build/test/release evidence, decisions and unknowns with owners, risk-scaled verification, human approval points, and the next action. Every lifecycle stage is Complete, Blocked with recovery owner/action, or Not applicable with rationale; never silently omit a stage for whole-product scope. Do not call a product release-ready while a required gate is blocked, unverified, or awaiting human approval. A learning handoff assigns outcome measures and owners without claiming outcomes that have not been observed.

## Quality check

- The plan fits the user's outcome and actual project state; accepted decisions are not reopened without a reason.
- Scope and verification depth match risk, while whole-product requests retain every lifecycle gate.
- Delegated tasks have an integrating owner, clear contracts, and disjoint write scopes; integration is verified.
- The checkpoint enables a weaker or fresh agent to resume without hidden chat memory.
- Agents recommend; named humans own approval, exceptions, and release risk.
