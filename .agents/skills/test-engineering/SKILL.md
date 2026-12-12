---
name: test-engineering
description: Builds risk-based test strategies, reproducible test cases, exploratory charters, and release evidence. Use when planning or executing QA, assessing coverage, investigating defects, or making a test-readiness recommendation.
---

# Test Engineering

## Tool routing

At skill activation, call `resolve_skill_tools` with `test-engineering` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_requirement_traceability`, `audit_product_readiness`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill test-engineering --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Workflow

1. Inspect product acceptance, system boundaries, design states, data classification, prior defects, and release context.
2. Rank risks by impact and likelihood; identify high-impact user journeys, permissions, integrations, boundaries, and failure/recovery paths.
3. Map criteria to test levels: unit/component, integration/contract, end-to-end, accessibility, performance, security, migration, and exploratory checks as appropriate.
4. Define environment, test data, setup/cleanup, expected outcomes, observability, and reproducible steps. Never use sensitive production data without approval and protection.
5. Execute checks; record exact build/environment, command/tool, result, evidence, defects, and limitations.
6. Classify each check as passed, failed, blocked, flaky, or not run. Investigate flakes; do not turn retry success into a false clean pass.
7. Summarize coverage rationale, residual risk, required fixes/waivers, and release recommendation to the authorized human owner.
8. For frontend releases, use the target matrix in `docs/frontend-architecture.md`. Record actual build/device/runtime versions separately for H5 desktop/mobile, WeChat, iOS, Android, and HarmonyOS NEXT; include safe areas, keyboard, accessibility, offline/error recovery, notification permission, and responsive states where in scope.
9. For backend releases, derive persistence, message, cache, contract, load, and recovery checks from `docs/backend-architecture.md` and the approved service workload/SLO; record exact runtime and test-tool versions plus test data/setup.

## Quality check

- Tests trace to acceptance and risk, including negative/boundary/authorization cases.
- Assertions verify observable behavior, not incidental implementation details.
- A pass is scoped to the tested build, configuration, and coverage; it is not proof of no defects.
- QA provides independent evidence and recommendation, not an unauthorized release approval.
- Cross-platform confidence is bounded to tested target/runtime/device combinations; successful compilation or shared source does not establish parity.
