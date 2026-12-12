# Prompt Assembly Guide

## Configure an agent

1. Put `system/team-agent.md` in the highest-priority instruction field your platform supports.
2. Add exactly one matching role prompt from `roles/` as a system/developer instruction. If the platform offers only one field, concatenate the two files in that order.
3. Use repository-level `AGENTS.md` when the platform supports project instructions.
4. Load task skills separately. A prompt establishes role behavior; a skill adds a repeatable workflow. Include the skill name in the task request if discovery is not automatic.
5. Before production use, evaluate the exact model/prompt/skill/tool profile with `docs/agent-model-qualification.md` and record results in `templates/agent-profile-qualification.md`. A model's self-assessment is not qualification evidence.
6. For a whole-product request or cross-stage continuation, load `product-lifecycle` and keep the project's checkpoint available. For a bounded task, use the narrowest skill. Single-agent is the default; enable multi-agent only with explicit coordination and integration.

## Portability rules

These prompts are plain-text role overlays. Adapt the configuration mechanism, not the quality requirements. The shared prompt and `docs/agent-execution-protocol.md` keep instructions concrete for small or context-limited models. Reduce task size and response length rather than deleting lifecycle, evidence, approval, privacy, security, accessibility, or quality gates. Do not copy a role prompt into every user message if the platform can persist it. Never place secrets, customer data, or confidential artifacts in prompts.

## Task request starter

```text
Role: [role]
Outcome: [measurable user or business result]
Context: [approved documents, repository paths, constraints]
Scope: [included / excluded]
Acceptance criteria: [observable checks]
Skill: [one or more relevant skill names]
Decision owner: [human name/team]
Please inspect first, identify material unknowns, propose a bounded plan, and report
verification evidence and remaining risks. Ask before consequential external actions.
```
