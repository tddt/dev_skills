# AI-Driven Product & Engineering Playbook

This repository is the source of truth for role skills, agent prompts, working agreements, and quality gates for a product-and-engineering organization using AI-assisted design and development.

## Start here

1. Read [the agent execution protocol](docs/agent-execution-protocol.md), [model-profile qualification](docs/agent-model-qualification.md), [team operating model](docs/team-operating-model.md), [design system](docs/design-system.md), [frontend architecture](docs/frontend-architecture.md), [backend architecture](docs/backend-architecture.md), and [quality standards](docs/quality-standards.md).
2. Select your role prompt in `prompts/roles/` and combine it with `prompts/system/team-agent.md` in your agent's system/custom-instructions field.
3. Load the relevant skill in `.agents/skills/` for the task. Skills are task playbooks; prompts set persistent role behavior. Follow [the tool-routing and installation guide](docs/agent-tooling.md) so the skill uses its mapped tools.
4. For a whole-product request, load `product-lifecycle` and maintain one durable checkpoint using `templates/product-lifecycle-checkpoint.md`. For a scoped task, load the narrowest skill and identify downstream gates.
5. Work through the shared lifecycle: Discover → Define → Design → Build → Verify → Release → Learn. Single-agent is the default; multi-agent work needs an integrating owner and bounded, non-overlapping tasks.
6. Use the routed `devskills` tools when available; the CLI and optional MCP adapter share one registry. Attach evidence to the deliverable and obtain the named human approval before release.

## Repository map

```text
AGENTS.md                    Shared repository instructions
.agents/skills/              Reusable task skills, one folder per capability
docs/                        Team workflow, quality gates, role boundaries
docs/agent-execution-protocol.md Model-neutral operating rules for small models and single/multi-agent work
docs/agent-model-qualification.md Repeatable acceptance scenarios for model/agent configurations
docs/design-system.md        Dawn Staircase visual and responsive standards
docs/frontend-architecture.md Frontend stack, layering, UI, network, and feedback standards
docs/backend-architecture.md  Backend system/application, language, API, data, messaging, performance, and test standards
docs/decisions/              Architecture decision records and approval status
prompts/system/              Model-neutral baseline system prompt
prompts/roles/               Role-specific system prompt overlays
templates/                   Reusable delivery and decision-record templates
tools/product_dev_tools/      Portable CLI and optional stdio MCP lifecycle tools
docs/agent-tooling.md         Skill-to-tool routing, installation, safety, and verification
templates/product-discovery-brief.md Product opportunity, user/evidence, outcome, and decision template
templates/requirement-traceability.md Versioned requirement baseline and change-control template
templates/product-lifecycle-checkpoint.md Durable per-product state and resume handoff
templates/agent-profile-qualification.md Records qualified scope, evidence, limitations, and review triggers
```

## Roles covered

Product manager, UI/UX designer, visual designer, business architect, technical director, engineering manager, system architect, application architect, senior full-stack engineer, and senior test engineer.

## Model and platform portability

The playbook is plain Markdown and does not assume a particular foundation model. Provide the common system prompt and the relevant role prompt through the agent's supported configuration; load the relevant skill when its task is active. `.agents/skills/` is directly usable by compatible Codex agents. For other agent platforms, map each skill folder to that platform's skill-discovery location and preserve the Markdown body. Do not assume a model has read a skill unless the platform confirms it was loaded.

When model capability or context differs, keep the same acceptance criteria, evidence, and human approval. Reduce task size or request additional review rather than lowering the quality bar.

## First task request

```text
Role: [your role]
Outcome: [user/business result]
Context: [links, constraints, known decisions]
Scope: [in scope / out of scope]
Acceptance: [observable pass conditions]
Use the [skill name] skill. First inspect existing artifacts, list material unknowns,
then propose a bounded plan. Do not claim completion without verification evidence.
```

## Governance

The technical director and product lead jointly own cross-functional standards. Role owners propose changes through review; changes to security, privacy, accessibility, release, or acceptance gates require explicit approval and a dated decision record. See [the standards](docs/quality-standards.md).
