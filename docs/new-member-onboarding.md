# New Member Onboarding

This guide applies to all ten roles. The goal is one quality bar across different AI products and foundation models—not identical tools or identical artifacts for every task.

## First-day setup

1. Read `AGENTS.md`, `docs/agent-execution-protocol.md`, `docs/team-operating-model.md`, `docs/design-system.md`, `docs/quality-standards.md`, and `docs/role-accountability.md`.
2. Confirm which AI products/models are approved for your work and what data classifications may be shared with each. Never paste credentials, personal data, customer records, or confidential material into an unapproved service.
   - Model approval is scoped: use only a profile qualified for the task class and data level. Before production use or after material configuration changes, run `docs/agent-model-qualification.md` and record scope/limitations in `templates/agent-profile-qualification.md`.
3. Configure `prompts/system/team-agent.md` as your shared system/custom instruction and add exactly one role prompt from `prompts/roles/`.
4. Ensure your agent can read `AGENTS.md`. In Codex-compatible environments, skills in `.agents/skills/` are available for discovery. In other tools, map each skill folder to that tool's supported skill location or include the relevant skill text in context; confirm that it was loaded.
5. Find the team's source of truth for product requirements, design files, architecture decisions, code, test evidence, and release approvals. Ask your manager for access and the human approver for your workstream.
6. If you work on frontend design or implementation, read `docs/frontend-architecture.md` and `docs/decisions/ADR-001-frontend-stack.md`. The stack is a proposed baseline until the named technical/product owners approve it after the required target proof.
7. If you work on backend services, read `docs/backend-architecture.md` and `docs/decisions/ADR-002-backend-standards.md`. The backend standards and technology choices remain proposed until the technical director and relevant owners approve them; follow the existing service ADR rather than assuming a framework.
8. Install the portable toolkit and run `devskills doctor` as described in `docs/agent-tooling.md`. If your host supports MCP, register the local stdio server; otherwise use the CLI. At skill activation, call `resolve_skill_tools` (or `devskills route`) for the exact skill and current stage.

## Starting product work

- For a new end-to-end product or work spanning stages, load `product-lifecycle` and begin with the project checkpoint. If none exists, copy `templates/product-lifecycle-checkpoint.md` into the product repository and establish only what is known; label assumptions and unknowns.
- For a new product repository, run `devskills init --root <repo> --product-name <name>` to add non-overwriting lifecycle scaffolds. If an `AGENTS.md` already exists, merge the generated `.devskills/agent-instructions.md` through review; do not replace repository instructions.
- For an existing product, resume from its earliest unmet dependency and accepted decisions. For a scoped task, load the narrowest skill and identify downstream product gates without expanding scope.
- Single-agent work is the default. Use multiple agents only when enabled and authorized; name an integrating owner and give each agent bounded, non-overlapping work with explicit acceptance.
- Model capability changes task size and instruction detail, not the quality bar. Keep steps small, verify evidence, and hand off with one clear next action.

## Choose role prompt and skills

| Your role | Role prompt | Start with these skills |
|---|---|---|
| Product manager | `prompts/roles/product-manager.md` | `product-management`, `delivery-quality`; use `templates/product-discovery-brief.md` for discovery and `templates/requirement-traceability.md` for the accepted requirement baseline |
| UI/UX designer | `prompts/roles/ui-ux-designer.md` | `ui-ux-design`, `frontend-architecture`, `delivery-quality` |
| Visual designer | `prompts/roles/visual-designer.md` | `visual-design`, `frontend-architecture`, `delivery-quality` |
| Business architect | `prompts/roles/business-architect.md` | `business-architecture`, `delivery-quality` |
| Technical director | `prompts/roles/technical-director.md` | `technical-direction`, `security-privacy-review` |
| Engineering manager | `prompts/roles/engineering-manager.md` | `engineering-management`, `delivery-quality` |
| System architect | `prompts/roles/system-architect.md` | `system-architecture`, `backend-architecture`, `security-privacy-review` |
| Application architect | `prompts/roles/application-architect.md` | `application-architecture`, `backend-architecture`, `database-engineering`, `security-privacy-review` |
| Senior full-stack engineer | `prompts/roles/senior-fullstack-engineer.md` | `fullstack-engineering`, `backend-architecture`, `database-engineering`, `security-privacy-review` |
| Senior test engineer | `prompts/roles/senior-test-engineer.md` | `test-engineering`, `backend-architecture`, `database-engineering`, `delivery-quality` |

Use only skills relevant to the task. Skills provide workflows; role prompts provide persistent responsibilities. Both inherit the shared system prompt and repository instructions.

## Request pattern

```text
Role: [your role]
Outcome: [user/business result]
Context: [approved source links and repository paths]
Scope: [in scope / out of scope]
Acceptance: [observable pass conditions]
Skill: [task skill]
Decision owner: [human name/team]
First inspect existing artifacts and summarize material unknowns. Then propose a bounded
plan. Do not invent missing facts or approvals. For consequential changes, stop for
human authorization. Finish with evidence, limitations, and the next decision needed.
```

## During work

- Ask the agent to read the relevant sources before drafting or editing; provide paths and constraints, not just a role title.
- Keep each task small enough to review. Approve the plan before broad, irreversible, externally visible, or high-risk changes.
- Review AI-generated content, designs, assets, code, and tests. Verify claims against sources; inspect diffs; run or witness checks appropriate to your role.
- Record decisions in `templates/decision-record.md` and cross-role handoffs in `templates/delivery-brief.md`.
- Report checks as passed, failed, blocked, flaky, or not run. Never relabel unknown as passed.

## Before handoff or release

Use `delivery-quality` and confirm the applicable gates in `docs/quality-standards.md`. Include owner, status, acceptance, evidence, residual risk, and next action. Obtain explicit human approval from the accountable product, design, architecture, security/privacy, or release owner. Agents cannot approve their own work or grant waivers.

## If something is unclear

Ask your human lead who owns the decision. For model/platform setup, ask the AI enablement owner. For sensitive data or a possible security/privacy issue, stop sharing or processing the data and contact the designated security/privacy owner.
