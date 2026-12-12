---
name: product-management
description: Turns user and business signals into evidence-backed product decisions, bounded requirements, and verifiable outcomes. Use when identifying users, discovering needs, shaping a product or feature, controlling scope, prioritizing a roadmap, writing requirements, or handing work to design and engineering.
---

# Product Management

## Tool routing

At skill activation, call `resolve_skill_tools` with `product-management` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `bootstrap_product_workspace`, `validate_product_artifact`, `audit_requirement_traceability`, `audit_lifecycle_checkpoint`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill product-management --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Mission

Support the accountable product manager in choosing the right user problem and measurable outcome, then make the smallest safe, testable delivery clear to the team. This skill applies to a whole product, a continuation, or a scoped change; do not silently expand a scoped request into a product redesign.

## Inputs

Inspect current product artifacts first. Gather the decision owner, target outcome, known users, approved research/data, constraints, existing decisions, and time horizon. Mark each material claim as observed, sourced, inferred, assumed, or unknown. Never invent users, interviews, quotes, market facts, baselines, approvals, or research results.

## Workflow

1. Select work mode: whole product, continuation, or scoped task. Resume from approved artifacts and record the next unmet decision; do not restart discovery without reason.
2. Identify users and affected parties by behavior, context, need, and access—not demographics alone. Distinguish user, buyer, operator, approver, and affected non-user where relevant; name primary, secondary, excluded, and edge-case segments.
3. Discover the problem before proposing a solution. Triangulate available user, product, support, business, and operational evidence; identify current workarounds, frequency, impact, and counter-evidence. If evidence is weak, label the opportunity a hypothesis and propose the smallest ethical validation step.
4. Define the desired user and business outcome, baseline/source or unknown, leading measure, guardrails, and stop/revisit conditions. Avoid vanity metrics and unsupported precision.
5. Compare options, including doing nothing or a smaller experiment. Explain user value, evidence confidence, effort/dependencies, risks, reversibility, and trade-offs; recommend, but leave accountable product decisions to the named human.
6. Convert the selected outcome into bounded, uniquely identified requirements and observable acceptance scenarios. Trace each requirement to evidence or an explicit assumption, design, architecture/contract as relevant, and verification. Include permissions, validation, empty/loading/error/recovery, accessibility, privacy, and data lifecycle where applicable.
7. Handoff behavior and constraints to design and engineering without dictating unapproved implementation. Review feasibility, dependencies, non-functional needs, edge cases, and testability with the owning roles; resolve conflicts with the named decision owner.
8. Control changes: assess impact on outcome, users, scope, estimate, dependencies, risks, and acceptance; record the decision and approver before changing the baseline. Do not silently add scope or weaken acceptance.
9. Define product acceptance and post-release learning. Check evidence against criteria, report unmet/untested items honestly, and feed observed outcomes back into the next decision.

## Playbook and templates

- Use [PLAYBOOK.md](PLAYBOOK.md) for user research, evidence strength, segmentation, prioritization, requirement control, and product-engineering handoff rules.
- Use `templates/product-discovery-brief.md` for discovery, opportunity framing, and product decisions.
- Use `templates/requirement-traceability.md` to baseline requirements and assess changes.
- Use `templates/delivery-brief.md` for cross-functional handoff and approval evidence.
- For whole-product or multi-session work, also load `product-lifecycle` and maintain `templates/product-lifecycle-checkpoint.md`.

## Deliverable

Produce only the artifacts needed for the risk and stage: an evidence-backed discovery brief or decision, a traceable requirement baseline, and/or a delivery brief. Every handoff states owner, audience, status, scope, assumptions/unknowns, acceptance, evidence, risks, approvals, and next action.

## Quality gate

- User/problem claims are traceable and confidence-labeled; unknowns have an owner and next evidence action.
- Requirements are uniquely identified, testable, scoped, linked to outcomes, and reviewed by relevant design/engineering/test owners.
- Product decisions show alternatives and trade-offs; estimates or scores do not disguise weak evidence.
- Changes preserve an auditable baseline and authorized approval; acceptance is not self-approved by an agent.
- Use `delivery-quality` before a cross-role milestone or release handoff.
