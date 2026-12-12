# Product Discovery and Delivery Playbook

Use this as an operational checklist. Work in order, keep evidence linked to its source, and stop at a human decision gate when authority or evidence is missing.

## 1. Start from the decision

Write one sentence for the decision needed, who owns it, when it is needed, and what becomes costly or irreversible if delayed. Check the product checkpoint, prior decisions, user feedback, metrics, support reports, designs, and delivery constraints before asking for information already recorded.

Classify the request:

- **Whole product:** start at the earliest unmet lifecycle stage; use `product-lifecycle` and its checkpoint.
- **Continuation:** preserve accepted decisions and reopen only when new evidence or a changed constraint justifies it.
- **Scoped task:** keep the boundary; identify downstream gates without expanding the assignment.

## 2. Identify users and opportunity

Describe a segment with observable context and behavior: who is trying to do what, in which situation, with what constraint, and what outcome matters. Do not use age, income, or a persona name as a substitute for a need. For each relevant journey, distinguish:

- primary and secondary users;
- buyer/payer, daily user, administrator/operator, approver, and people affected by the product;
- excluded users and edge cases, including accessibility needs, low connectivity, shared devices, language, and permission limits where relevant.

Record how each segment was identified (approved research, product data, support case, stakeholder report, or assumption), the date/source, sample or coverage limits, and what remains unknown. Do not imply a small or biased sample represents all users.

Frame an opportunity without prescribing a feature:

> [Segment] needs to [job/outcome] in [context] because [evidence-backed obstacle], resulting in [observed or estimated impact].

Separate the user's stated solution from the underlying job. Capture current workaround, trigger/frequency, consequence of inaction, alternatives already available, and evidence that might disprove the problem.

## 3. Gather and judge evidence

Use available approved sources first. When discovery is needed, ask neutral questions about past behavior, not leading questions about a proposed feature. Prefer concrete examples (“上一次遇到这个问题是什么时候？当时怎么处理？”) over hypothetical intent (“如果有这个功能你会用吗？”). Ask permission before recording or retaining personal data; collect only what the approved research plan permits.

Maintain a compact evidence ledger:

| Claim | Type | Source/date | Coverage or limitation | Confidence | Next check |
|---|---|---|---|---|---|
| | Observation / inference / assumption / unknown | | | High / medium / low | |

Confidence is a reasoned judgment, not a statistical guarantee. Raise confidence only when independent sources or methods converge and known counter-evidence is addressed. If no approved research or product data exists, say so and propose a low-cost validation step; never fabricate interview notes or numbers.

## 4. Turn insight into an outcome and decision

State the desired user outcome and business outcome separately when they differ. For each metric, provide definition, population, numerator/denominator if applicable, time window, source, baseline, target owner, and guardrail. If baseline or target cannot be supported, mark it unknown and propose how to establish it. Avoid engagement or conversion metrics that can improve while user outcomes worsen.

Compare at least two viable options when a material product choice exists. Include:

- keep current behavior / do nothing;
- the smallest experiment or reversible slice;
- larger options only when justified by evidence or constraints.

Discuss user impact, outcome potential, evidence confidence, effort and dependencies, privacy/safety/accessibility risks, operational cost, reversibility, and failure cost. A prioritization framework (including RICE or a scorecard) is a conversation aid only: show inputs and uncertainty, do not manufacture precise scores from unknown values. Recommend an option with rationale, decision owner, review trigger, and explicit unresolved questions.

## 5. Build and control the requirement baseline

Give every requirement a stable ID (for example `PROD-REQ-001`) and write one behavior or constraint per row. Keep outcome, user need, functional behavior, quality requirement, acceptance, and implementation proposal distinct. A requirement should answer who needs what behavior in which condition and why; avoid solution-only statements unless the solution is a recorded constraint or decision.

Use observable acceptance scenarios, preferably:

> Given [known initial state and permissions], when [user/system action], then [observable result and persisted/communicated effect].

Add negative and boundary scenarios for validation, permissions, duplicates/retries, empty/loading/error/recovery, accessibility, and data retention when relevant. State what is explicitly out of scope. Identify dependencies and assumptions by owner and due point. Every requirement links to its source/outcome and to design, contract/architecture, and test references as they become available.

For a change request, record the old baseline, requested delta, reason/evidence, impact on users and outcome, acceptance/tests/design/architecture, estimates/dependencies, risks, and approver. Keep the prior decision visible. If a change undermines the outcome or adds material privacy/security/accessibility/operational risk, pause for the relevant accountable owner instead of silently accepting it.

## 6. Handoff across product, design, and engineering

Provide a short brief with the problem, target segment, evidence and confidence, outcome/metrics, scope/non-goals, requirements, acceptance, risks, dependencies, unresolved questions, and requested decision. Link the requirement baseline rather than pasting conflicting copies.

Ask the receiving roles to validate their ownership:

- **UI/UX and visual design:** journey, content, interaction states, accessibility intent, responsive/platform behavior, and design handoff. Product owns the problem and outcome, not the designer's craft decision.
- **Business architecture:** domain terms, policies, processes, exception paths, and rule ownership.
- **System/application architecture and engineering:** feasibility, boundaries, contracts, data flows, non-functional targets, dependencies, failure modes, and migration. Product states user/business constraints; engineers choose implementation with the technical owner.
- **Test engineering:** observability of acceptance, risk coverage, test data, negative/recovery paths, and evidence needed for acceptance.
- **Security/privacy/operations owners:** review sensitive data, identity, privileged actions, external integrations, retention, reliability, and production impact when applicable.

Resolve inconsistent terms, conflicting requirements, or technical/product trade-offs in a decision record with an accountable human. For multi-agent work, name one integrating owner, keep assignments non-overlapping, and merge evidence before presenting a recommendation. For a single agent, self-review is not independent approval.

## 7. Accept, learn, and report honestly

At acceptance, compare each criterion with its evidence and mark pass, fail, blocked, or not tested. Obtain the named human product acceptance; involve relevant design, engineering, test, security/privacy, and release approvers for their gates. Never infer approval from agent output or a green build.

After release, review the agreed outcome and guardrails over the declared time window. Separate observed effect from causal claims; note rollout, seasonality, sample, and instrumentation limits. Decide to continue, adjust, expand, or stop, and record the owner and next review point.
