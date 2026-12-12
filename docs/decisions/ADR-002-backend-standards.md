# ADR-002: Backend Architecture and Language-Neutral Standards

- **Status:** Proposed
- **Decision owner:** Technical director
- **Reviewers:** System architecture owner, application architecture owner, senior full-stack/backend engineering owner, test engineering owner, security/privacy owner, data owner
- **Date:** 2026-12-11
- **Review trigger:** Before the first backend production service; when workload, security/compliance, runtime support, deployment, or team ownership materially changes

## Context

The organization needs one quality bar across AI-assisted delivery and several backend languages. This repository has no production backend, deployment model, workload, database, broker, or language decision to ground a concrete stack selection. A language-independent baseline is needed without prematurely mandating all listed languages or a specific vendor/framework.

## Options considered

| Option | Benefits | Costs / risks | Reversibility |
|---|---|---|---|
| Mandate one backend language/framework now | Consistency and simpler staffing/tooling | No product/workload evidence; may constrain future services unnecessarily | Medium; migration can be costly |
| Use the same architecture and quality gates with reviewed language-specific profiles | Consistent outcomes while allowing evidence-based service choices | Requires ADR discipline and profile maintenance | High; profiles evolve incrementally |
| Allow each team to choose without shared controls | Maximum local autonomy | Fragmented security, operations, testing, and maintainability | Low; divergence compounds |

## Decision

**Proposed:** Adopt the language-independent requirements in `docs/backend-architecture.md`, with reviewed implementation profiles for Java, Python, .NET, Go, Rust, and a defined extension process for other languages. Do not require every product to use every language. Select language, framework, runtime versions, database, broker, cache, and deployment architecture per service through an approved ADR.

Architecture defaults are modular boundaries and inward dependency direction; the fewest deployable units that satisfy validated ownership/quality needs; explicit API/event/data contracts; owned persistence and migrations; bounded resources; and risk-based tests. Framework names in the standard are examples, not approvals.

## Consequences and controls

- **Positive:** Shared quality gates do not depend on foundation model or language; service owners can select appropriate tools with recorded trade-offs.
- **Negative:** Multiple profiles add maintenance and require review discipline; no single framework can be assumed by tooling or onboarding.
- **Controls:** Every service ADR records supported language/runtime/framework versions, formatter/linter/analyzers, test toolchain, deployment model, data owner, measurable SLO/workload, security support, and lifecycle policy.
- **Approval:** This is not accepted until the technical director and relevant human reviewers approve it. Project-specific stack decisions remain separate.
- **Exceptions:** Record scope, risk, compensating controls, owner, approver, and expiry; AI agents cannot approve exceptions.

## Open questions

- [ ] Which product/service is the first backend reference implementation, and who owns its runtime operations?
- [ ] Which hosting, identity, data classification, compliance, and recovery constraints govern its stack decision?
- [ ] Which language profiles should receive executable reference repositories/CI templates first?
