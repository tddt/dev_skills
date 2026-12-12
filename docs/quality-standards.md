# Shared Quality Standards

These are minimum gates, not a promise that every product needs identical artifacts. Tailor depth to risk, document exclusions, and never represent an untested or unapproved item as passed.

## Lifecycle coverage (applies to every product)

- Classify work as a new whole product, continuation, or scoped task. Resume from approved artifacts and the current checkpoint instead of restarting or assuming chat memory.
- For whole-product delivery, record Discover, Define, Design, Build, Verify, Release, and Learn as Complete with evidence, Blocked with an owner/recovery action, or Not applicable with a reason. No stage is silently skipped.
- Scale artifact depth and verification effort to user impact, data sensitivity, blast radius, irreversibility, and operational risk—not to the presumed capability of the model.
- A scoped task may finish before release, but its handoff identifies remaining product gates and owners. A prototype or implementation alone is not a complete/released product.
- For single-agent work, self-review is not independent approval. For multi-agent work, require an integrating owner, non-overlapping assignments, and integrated verification.
- For end-to-end or multi-session projects, keep `templates/product-lifecycle-checkpoint.md` current and use `delivery-quality` before milestone/release handoffs.

## 1. Product and business readiness

- State target users, problem evidence, desired measurable outcome, non-goals, dependencies, and constraints.
- Write testable acceptance criteria, including permissions, validation, empty/error/loading states, and accessibility where applicable.
- Identify data classification, retention, privacy impact, regulatory obligations, and abuse cases before implementation.
- Link requirements to designs, architecture decisions, tests, and release notes; record unresolved decisions with owners and due points.

## 2. Design readiness

- Apply the shared product visual system and reusable tokens in `docs/design-system.md`; document any approved exception rather than inventing a parallel palette.
- Cover primary and alternate user flows, responsive breakpoints, content constraints, loading/empty/error/success states, and interaction feedback.
- Reuse approved design tokens and components; record intentional deviations and source assets/licenses.
- For digital interfaces, target WCAG 2.2 Level AA unless the product's approved compliance profile requires a stricter or different standard. Include keyboard, focus, semantic labels, contrast, zoom/reflow, touch-target, and assistive-technology checks in the design and verification plan.
- Check measured contrast for actual color pairs. Do not use the low-contrast brand secondary gray or bright coral/blue/gold as small text on warm white; pair bright surfaces with tested dark text and never rely on color alone.
- Mobile prototypes use the 390×844 reference, platform safe areas, ≥44px target controls, and the five-item navigation; desktop deliverables need their own responsive composition, not a stretched handset layout.
- Make handoff inspectable: source file/prototype, component/state annotations, copy, asset exports, and open questions.

## 3. Architecture and engineering readiness

- Record functional and quality-attribute requirements, system boundaries, data flows, integrations, failure modes, and operational ownership.
- Compare material options and trade-offs; record high-impact decisions in an ADR. Avoid choosing technology without repository, team, security, and operating constraints.
- For frontend work, apply `docs/frontend-architecture.md`: approved framework/UI/toolchain, layer and dependency rules, single network boundary, typed error/feedback/notification behavior, responsive/accessibility requirements, and target-specific validation evidence. A compatibility table or single-target build is not proof of product support.
- For backend work, apply `docs/backend-architecture.md` and the approved service ADR: explicit system/module boundaries and dependency direction; owned API/event/data contracts; bounded timeouts, retries, concurrency and payloads; reviewed schema/cache/message behavior; measurable workload/SLO targets; secure error handling; migration/recovery; and language-specific quality-gate evidence. A language/framework listed in a standards profile is not automatically approved for a product.
- Define API/data contracts, compatibility and migration strategy, observability, capacity assumptions, recovery, and rollback before risky changes.
- Require peer review, maintainable code, input validation, least privilege, secret-safe configuration, dependency provenance, and automated checks appropriate to risk.
- For web application security verification, use OWASP ASVS 5.0.0 as the default baseline as of 2026-12-10, selecting a risk-appropriate profile and recording any applicable regulatory overlay. ASVS is a verification baseline, not a substitute for threat modeling or legal review.

## 4. Test and release readiness

- Derive tests from acceptance criteria and risk; include unit/component, integration/contract, end-to-end, accessibility, performance, and security tests when applicable.
- Test positive, negative, boundary, permission, failure/recovery, migration, and regression paths. Use production-like data only when authorized and protected.
- Keep tests deterministic and maintainable; document environment, test data, command, result, failures, and flaky/blocked checks.
- Release requires passed mandatory checks, reviewed changes, known-risk disposition, owner, rollout/rollback plan, monitoring/alerts, and user-facing notes.
- A waiver names the approver, scope, rationale, compensating controls, expiry/revisit date, and evidence. Agents cannot grant waivers.

## 5. Evidence and AI-generated work

- Mark claims as observed, inferred, assumed, or unknown. Link material claims to repository files, approved research, test output, design source, or decision records.
- Do not fabricate citations, benchmark results, user research, test passes, screenshots, approvals, or tool execution.
- Review generated copy, images, code, tests, and architecture for factuality, bias, accessibility, IP/licensing, security, and fit before acceptance.
- Keep prompts and context free of credentials, personal data, and confidential source material unless the model/service is explicitly approved for that classification.
- Qualify the exact model, prompts, skills, tool permissions, and context configuration for its intended work scope using `docs/agent-model-qualification.md`. Limited profiles require a documented narrower scope and human supervision; a model's self-review is not qualification evidence.

## Minimum Definition of Done

- Acceptance criteria are traceable and pass, or have a documented owner-approved exception.
- Design, business, security/privacy, and architecture reviews are complete where applicable.
- Relevant automated and manual checks have evidence; failures and untested areas are visible.
- Documentation, operational handoff, telemetry, release/rollback notes, and known limitations are updated as applicable.
- A human accountable owner accepts the deliverable; an AI agent's completion message is not approval.

## Standards currency

The baseline above was checked on 2026-12-10 against the [W3C WCAG 2 overview](https://www.w3.org/WAI/standards-guidelines/wcag/) and the [OWASP ASVS project](https://asvs.owasp.org/). WCAG 2.2 is the W3C recommendation baseline referenced here; ASVS 5.0.0 is the OWASP project's latest stable release observed at that check. The standards owner reviews these references at least annually and whenever a product's legal, regulatory, or customer requirements change. This repository does not replace jurisdiction-specific compliance assessment.
