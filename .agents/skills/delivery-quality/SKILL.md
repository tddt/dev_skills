---
name: delivery-quality
description: Runs the shared cross-functional readiness and evidence checklist for product, design, architecture, implementation, and release work. Use when preparing a handoff, review, milestone exit, or release with multiple disciplines.
---

# Cross-Functional Delivery Quality

## Tool routing

At skill activation, call `resolve_skill_tools` with `delivery-quality` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `audit_lifecycle_checkpoint`, `audit_delivery_handoff`, `audit_requirement_traceability`, `audit_product_readiness`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill delivery-quality --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Workflow

1. Identify deliverable, accountable human owner, audience, status, scope, and applicable risk tier.
2. Classify work as whole product, continuation, or scoped task. For whole-product work, confirm every lifecycle stage has evidence, a blocked owner/recovery action, or a reasoned not-applicable status; for continuation, check the existing checkpoint.
3. Trace the outcome to approved requirements, business rules, design/architecture, implementation, and tests.
4. Check role-specific evidence: product acceptance; design states/accessibility; business rule ownership; architecture/security decisions; code review; risk-based test results; operations/release plan.
   - For frontend work, also check approved stack/ADR status, component and capability matrices, one network/error/feedback contract, responsive/accessibility evidence, and build/device results for every required target or a named blocked owner/recovery action.
5. Verify evidence is linked, current for the candidate version, reproducible where practical, and honest about scope and limitations.
6. List unresolved risks, failed/blocked/not-run checks, decisions, owners, due points, and compensating controls.
7. Apply the relevant gates in `docs/quality-standards.md`. Mark each pass/fail/blocked/not-applicable with rationale.
8. Request the accountable human's approval. Never infer approval from silence, agent output, a green build, or prior release.

## Deliverable

Use `templates/delivery-brief.md` for a concise evidence-backed handoff. For exceptions, use an explicit owner-approved waiver with scope, rationale, controls, and revisit date.
