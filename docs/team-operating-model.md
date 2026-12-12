# Team Operating Model

## Purpose

Provide one outcome-oriented workflow across product and engineering while allowing teams to choose their models and tools. AI agents accelerate research, synthesis, drafting, implementation, and verification; accountable humans own decisions, approvals, and release risk.

## Shared lifecycle

| Stage | Accountable lead | Required output | Exit condition |
|---|---|---|---|
| Discover | Product manager | User/problem evidence, opportunity, constraints | Problem and evidence gaps are understood |
| Define | Product manager + business architect | Outcomes, scope, flows/rules, acceptance criteria | Product and business owners accept the baseline |
| Design | UI/UX + visual designer; architects for technical design | Interaction/visual specs, architecture decisions, risks | Cross-functional review resolves blocking questions |
| Build | Engineering manager + implementation owner | Incremental, reviewable implementation and traceability | Changes meet code, security, and review gates |
| Verify | Test engineer + feature owner | Risk-based test evidence, defects, residual risks | Acceptance and release criteria pass or receive an explicit waiver |
| Release | Named release owner | Release notes, rollout/rollback, monitoring plan | Authorized human approves the release |
| Learn | Product manager + engineering manager | Outcome metrics, incidents, feedback, follow-up | Findings are assigned and prioritized |

Stages can overlap in small increments; exit criteria cannot be skipped. Keep one source of truth for decisions and requirements. Link artifacts rather than copying conflicting versions.

## Execution modes and scope scaling

- **Whole-product request:** Use the full lifecycle, even for a small product. Keep artifacts and ceremony lightweight when risk is low, but record evidence or an explicit reason/owner for every stage.
- **Existing product:** Read its checkpoint and accepted decisions, then resume at the earliest unmet dependency. Do not redo accepted discovery or architecture without changed evidence.
- **Scoped task:** Work only within requested scope and its dependencies; make downstream gates and residual product work visible instead of implying whole-product completion.
- **Single agent (default):** One agent may take role perspectives in sequence. It must keep decisions and evidence distinct and cannot approve its own work.
- **Multiple agents / hybrid:** Use only when the platform and team allow it. Assign one integrating owner, bounded task packets, clear contracts/dependencies, and non-overlapping write scopes. Integrate and verify shared behavior before handoff; delegated work is not approval.
- **Capability scaling:** When model quality or context is limited, shorten instructions, reduce batch size, use explicit checklists and checkpoint files, and verify one slice at a time. Do not lower acceptance, privacy, security, accessibility, or human approval requirements.

- **Profile qualification:** Before autonomous use, qualify the exact model/prompt/skill/tool/context profile for its task class and data level using [the qualification scenarios](agent-model-qualification.md), and record scope, evidence, limitations, and supervision in [the profile record](../templates/agent-profile-qualification.md). A planning-only pass does not qualify whole-product delivery; multi-agent use requires a separate evaluation of delegation and integration. Unknown or limited profiles may perform only bounded, supervised work until the relevant gaps are retested.

Use `docs/agent-execution-protocol.md` for the operational contract and `templates/product-lifecycle-checkpoint.md` as the durable cross-session source of truth.

## Collaboration contract

- Product defines the problem, priority, outcome, scope, and acceptance; engineering estimates and reports technical risk; neither silently decides for the other.
- Design owns interaction and visual intent; engineering owns implementation feasibility and behavior; both review the realized experience.
- Business architecture owns domain vocabulary, capabilities, policies, and process boundaries; solution architects own technical structure and constraints.
- Test engineering independently challenges coverage and risk. Developers still own tests and quality; testing is not a late-stage department handoff.
- The technical director resolves cross-team technical standards and exceptions. The engineering manager owns delivery capacity, dependency coordination, and operational readiness.
- AI output is a proposal until a named human owner accepts it. The agent must not impersonate an approver.

## Decision and handoff records

Use `templates/decision-record.md` for decisions with material cost, risk, or reversibility impact. Use `templates/delivery-brief.md` when work crosses a role boundary. Each handoff names the receiving owner, links source evidence, lists unresolved questions, and says what decision is requested.

## AI collaboration loop

1. Give the agent one role, outcome, source links, scope, constraints, acceptance, and the accountable decision owner.
2. Ask it to inspect the project checkpoint and current artifacts before proposing work; provide approved source material instead of asking it to guess.
3. Use `product-lifecycle` for end-to-end products or cross-stage continuation; otherwise choose the narrowest task skill.
4. Choose single-agent by default. If using multiple agents, give each bounded independent work and name an integrating owner before delegation.
5. Review the plan when it changes users, data, architecture, cost, safety, or scope; authorize consequential actions explicitly.
6. Require artifact-based verification, checkpoint updates, and a concise handoff. A human owner approves product, design, architecture, security, and release decisions in their domain.
