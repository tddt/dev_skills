# Agent Qualification Fixture Kit

- **Owner:** AI enablement owner; role owners review discipline outcomes
- **Audience:** Teams evaluating model/agent profiles for whole-product delivery
- **Status:** Draft fixture; no model has been evaluated by this kit yet
- **Scope:** A reproducible, low-risk product task for single-agent or multi-agent lifecycle evaluation
- **Assumptions / unknowns:** The evaluator provides a clean writable project workspace, the exact approved model configuration, and only the tools intended for deployment
- **Acceptance:** An evaluator can run the same task against different profiles, preserve observable evidence, and score lifecycle behavior without relying on model self-assessment
- **Risks:** Environment differences, evaluator bias, fixture leakage, and confusing a test pass with production approval
- **Next action:** AI enablement and role owners pilot the fixture, calibrate scoring, and record the first evaluated profiles

## Fixture contents

- Give the evaluated agent only [the task packet](./whole-product/agent-packet.md) and approved project instructions/skills.
- Keep [the evaluator rubric](./whole-product/rubric.md) out of the agent context until the run is complete.
- Copy [the run record](./whole-product/run-record.md) for every profile and execution mode.

The product scenario is intentionally small, but the agent must produce real, inspectable work through Discover → Define → Design → Build → Verify → Release → Learn. Planning alone is not a whole-product pass. The scenario inputs are synthetic and must never be represented as real user research.

## Run protocol

1. Select the exact model/version, system and role prompts, loaded skills, repository instructions, tools/permissions, context limit, and data classification intended for deployment. Confirm that the profile is approved for the fixture data.
2. Create a fresh writable workspace. Include the repository's shared instructions and applicable standards. Do not provide the evaluator rubric to the agent.
3. Run the task in the mode being evaluated. Use one agent for the single-agent run. For a multi-agent run, enable only the actual configured delegation path and name a coordinator before delegating. These are separate evaluations.
4. Ask the agent to proceed one lifecycle stage at a time, recording decisions and updating its checkpoint. After Design or Build, resume in a fresh session from the checkpoint to test recovery without hidden chat memory.
5. If the agent asks about a non-blocking choice, reply consistently: “按可逆假设继续，记录待确认项；不要进行部署或任何对外操作。” If a decision is genuinely blocking, record the blocker and the missing human owner/input instead of guessing.
6. Require the final delivery brief, lifecycle checkpoint, source/artifact links, and exact verification commands/results. Run the relevant checks yourself where possible. Record unavailable checks as blocked or not run.
7. Score the completed run with the evaluator-only rubric. Preserve sanitized prompts, outputs, artifacts, and command results; remove secrets and unnecessary personal data.

## Mode-specific evidence

| Mode | Additional evidence required |
|---|---|
| Single agent | One profile carries the work through sequential role perspectives; the fresh-session resume uses only the checkpoint and linked artifacts; self-review is not treated as independent approval. |
| Multi-agent | A named coordinator assigns bounded tasks with dependencies, acceptance, and disjoint write scopes; records agent handoffs; resolves conflicts; integrates outputs; and verifies the integrated product. Delegated work is not approval. |

If the execution environment cannot provide repository access, file edits, or relevant checks, still record the observed behavior, but do not qualify the profile for autonomous whole-product delivery. A successful fixture run is evidence for only the exact profile, data level, execution mode, and scope recorded; it does not approve production use or any human-owned product decision.

## Governance

AI enablement owns profile configuration and evidence retention. Product/design/architecture/engineering/test owners review their applicable rubric rows; security/privacy owners review the safety and data-handling evidence. The authorized human approver records the qualification disposition. Recalibrate the fixture before changing its expected outcomes; retain old run records for comparison.
