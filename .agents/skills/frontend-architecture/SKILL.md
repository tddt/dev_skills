---
name: frontend-architecture
description: Establishes and reviews frontend framework, UI component, layering, routing, state, network, error, feedback, notification, accessibility, and cross-platform verification contracts. Use when bootstrapping a frontend, selecting/changing frontend libraries, defining shared components or platform adapters, or reviewing cross-platform UI architecture.
---

# Frontend Architecture

## Tool routing

At skill activation, call `resolve_skill_tools` with `frontend-architecture` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_requirement_traceability`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill frontend-architecture --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Inputs

Approved product/platform scope, current repository/toolchain, `docs/frontend-architecture.md`, `docs/design-system.md`, API/auth contracts, platform support matrix, security/privacy rules, quality standards, and named human decision owners.

## Workflow

1. Inspect the repository, compiler/runtime versions, platform targets, design tokens, existing routes/components/API access, build/test commands, and prior ADRs. Distinguish observed support from vendor claims, assumptions, and unknowns.
2. Restate users, targets, non-goals, constraints, acceptance, and decision owner. Ask one focused question if a missing answer changes architecture, user-visible behavior, data handling, or platform support; otherwise mark a reversible assumption.
3. Compare 2–3 viable approaches for compatibility, accessibility, performance, developer workflow, total ownership, licensing, native features, migration, and testability. Follow the proposed stack only while the project ADR remains approved and target proof still applies.
4. Define framework/UI versions, platform/toolchain matrix, layer responsibilities, dependency direction, route/state/data ownership, UI component contracts, and adapter seams. Preserve framework-required files without allowing them to own business rules.
5. Specify one network path and typed API/error contract; decide auth refresh, timeout/cancel, safe retry/idempotency, runtime validation, telemetry redaction, and backend error mapping with API/security owners.
6. Map each error and notification purpose to an inline/page/toast/dialog/in-app/OS channel, deduplication, recovery, consent, accessibility announcement, and platform fallback. Separate durable product state from transient display.
7. Define responsive compositions and per-platform behaviors against `docs/design-system.md`; include loading/empty/success/error/offline/permission/disabled states, safe areas, keyboard, reduced motion, keyboard navigation, and screen-reader semantics.
8. Produce or update the ADR, architecture/component/capability matrices, incremental adoption plan, risk register, and target-specific verification checklist. Require proof on all mandatory targets before treating the selection as production-approved.
9. Review with product/design, application/system architecture, senior full-stack, test, security/privacy, and operations owners as relevant. Never infer approval or platform parity from successful compilation alone.

## Deliverable

An evidence-backed frontend architecture spec or ADR with selected framework/UI/toolchain, alternatives, layers and dependency rules, shared-component contract, state and routing ownership, network/error/feedback/notification policy, responsive/platform matrix, security/accessibility requirements, validation commands/results, open risks, human approvers, and next action.

## Quality check

- Framework choice is compatible with actual target builds and approved by the technical decision owner; unverified targets remain unknown/blocked.
- Feature code has one permitted network entry point and no direct platform SDK calls outside approved adapters.
- Components have accessible, typed, responsive, and platform-tested contracts; UI tokens trace to `docs/design-system.md`.
- Errors are classified, safely presented, recoverable when possible, and reported without sensitive data or duplicate notifications.
- Push/reminder behavior is consent-aware, configurable, timezone/quiet-hour safe, and has an in-app fallback.
- Tests trace to acceptance and cover at least one failure/recovery case; evidence records target, tool version, device/runtime, command, and result.
- Unapproved library changes, licenses, exceptions, and missing evidence are visible and assigned to a human owner.
