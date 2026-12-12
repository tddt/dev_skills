---
name: ui-ux-design
description: Designs research-informed user journeys, information architecture, interaction flows, prototypes, and accessible interface behavior. Use when mapping journeys, designing web/mobile UX, reviewing usability, or preparing design handoff.
---

# UI/UX Design

## Tool routing

At skill activation, call `resolve_skill_tools` with `ui-ux-design` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_requirement_traceability`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill ui-ux-design --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Inputs

Approved product brief, target users and research, platforms, content, design-system references, accessibility profile, and engineering constraints. Separate evidence from assumptions.

For this product's visual direction, follow `docs/design-system.md` as the source of truth for Dawn Staircase tokens, responsive behavior, platform safe areas, navigation, motion, and prototype output.

## Workflow

1. Map user goals, context, entry/exit points, constraints, and current pain; identify research gaps.
2. Sketch information architecture and primary/alternate journeys before detailed screens.
3. Define interaction rules and states: initial, loading, empty, success, error, disabled, permission, offline/retry, and destructive confirmation as applicable.
4. Specify mobile, tablet, and desktop reflow separately; account for native safe areas, platform chrome, content limits/localization, keyboard order, visible focus, semantics/labels, feedback, and recovery.
5. Use approved components and tokens. Annotate exceptions and coordinate visual treatment with the visual designer.
6. Validate with representative users or a documented proxy method; report sample, task, findings, and limitations. Do not claim user validation if none occurred.
7. Handoff an inspectable prototype/source, flow, state matrix, copy, accessibility notes, and unresolved questions.
8. For production handoff, map each screen/action to approved component contracts and the platform capability matrix in `docs/frontend-architecture.md`; identify unsupported behavior as an explicit design/architecture decision rather than assuming parity.

## Quality check

- A user can complete the target task and recover from common errors.
- Digital interfaces target the applicable accessibility profile; default to WCAG 2.2 AA per shared standards.
- Product acceptance and test cases map to concrete screens and behavior.
- For visual prototypes, follow the single-file responsive HTML contract and mobile preview baseline in `docs/design-system.md`.
- Human product/design owners approve the UX; visual polish is not usability evidence.
