# Skills Catalog

For new end-to-end products or cross-stage continuation, start with `product-lifecycle`; for a bounded task, load the narrowest skill. UI/UX and visual design work must also follow `docs/design-system.md`; production frontend work must follow `docs/frontend-architecture.md`; backend work must follow `docs/backend-architecture.md` and the approved service ADR. Load `database-engineering` for schema, migration, query, transaction, or cache changes. Combine a role skill with `delivery-quality` for cross-functional handoffs. Combine architecture, engineering, or test work with `security-privacy-review` when the task handles sensitive data, identity, privileged actions, external integrations, or other material risk. Follow `docs/agent-execution-protocol.md` for model-size adaptation and single/multi-agent execution.

| Skill | Primary users | Produces |
|---|---|---|
| `product-lifecycle` | All roles; product/engineering coordinator | Risk-scaled product plan/checkpoint from discovery through learning; single-agent, multi-agent, or hybrid execution |
| `product-management` | Product manager | Evidence-backed user/problem discovery, segmentation, product decisions, controlled requirement baseline, and product-engineering handoff |
| `ui-ux-design` | UI/UX designer | Journeys, interaction model, states, prototype and handoff |
| `visual-design` | Visual designer | Visual system, screen compositions, accessible asset handoff |
| `business-architecture` | Business architect | Capability/process/domain models, glossary, sourced rules |
| `technical-direction` | Technical director | Cross-team technical decision, guardrails and adoption plan |
| `engineering-management` | Engineering manager | Delivery plan, ownership, dependencies, readiness and status |
| `system-architecture` | System architect | System boundaries, contracts, NFRs, resilience and ADRs |
| `application-architecture` | Application architect | Application structure, contracts, migration and test strategy |
| `backend-architecture` | System/application architects, backend/full-stack engineers | Backend boundaries, layering, APIs/events, performance targets, and language-profile decisions |
| `database-engineering` | Application/backend engineers, data owners, test engineers | Schema, migrations, transactions, query access, cache consistency, and persistence verification |
| `frontend-architecture` | Application architect, senior full-stack engineer, UI/UX and test engineers | Approved frontend stack and boundaries, component/network/error/notification contracts, platform verification matrix |
| `fullstack-engineering` | Senior full-stack engineer | Implemented vertical slice, tests and verification report |
| `test-engineering` | Senior test engineer | Risk-based test strategy, results and residual-risk report |
| `delivery-quality` | All roles | Gate checklist and evidence-backed handoff |
| `security-privacy-review` | All roles, with security owner | Scoped threat/privacy findings and verification needs |

Skills live under `.agents/skills/<skill-name>/SKILL.md`. Each includes a trigger description, workflow, deliverable, and quality checks. Update this catalog when adding or renaming a skill.

Every skill also declares an exact route to the portable tools in [the agent tooling contract](agent-tooling.md). At activation, resolve the skill and current lifecycle stage using `resolve_skill_tools`; use only the returned relevant tools. When MCP is unavailable, use the equivalent `devskills` CLI. Tool checks validate structure and evidence presence only; they do not approve work or prove evidence truth.
