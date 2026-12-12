# Agent Tooling Contract

- **Owner:** AI Enablement owner; product lifecycle and role-skill owners review their routes
- **Audience:** Product, design, architecture, engineering, test, and AI-agent platform maintainers
- **Status:** Implemented toolkit baseline; deployment and model qualification remain pending per environment
- **Scope:** Cross-platform local CLI, optional stdio MCP adapter, role-skill routing, lifecycle workspace setup, and evidence-structure audits
- **Assumptions / unknowns:** Each product workspace has a human owner and approved repository access. Agent hosts, distribution path, and tool permissions vary; no user-level MCP configuration is changed by this repository.
- **Acceptance:** All 16 repository skills have deterministic routes; CLI and MCP expose the same tool names; bootstrap is create-only; audits distinguish incomplete evidence from approval; tests run without external services.
- **Evidence:** `tools/product_dev_tools/` package, route registry, unit/in-process MCP tests, and the commands in this document
- **Risks:** Text/Markdown structure checks can miss semantic defects; a listed MCP tool is not proof the model selected or used it; local installation path is not yet a versioned team distribution.
- **Next decision:** Repository owner establishes the approved remote/package distribution and each AI host owner registers the stdio server in its own configuration.

## Delivery model

The toolkit is Python 3.10+ and has no core runtime dependencies. The CLI works as a standalone fallback; optional MCP support is a thin adapter around the same functions. It does not execute product code, call external services, run security scanners, collect user data, or approve product decisions.

Use the MCP server when the selected agent host supports local stdio MCP. Use the CLI when MCP is unavailable or the model host has no compatible tool bridge. The active skill remains responsible for task decisions; the route registry only selects relevant deterministic checks and scaffolding.

## Installation

From a checkout of this repository:

```powershell
python -m pip install -e .\tools\product_dev_tools
devskills doctor
```

Optional MCP support:

```powershell
python -m pip install -e ".[mcp]" # Run from tools/product_dev_tools
devskills-mcp
```

The MCP server uses stdio. Register `devskills-mcp` as a local MCP server in each supported host. Host configuration schemas differ, so use that host's documented command/args/env fields; do not copy credentials into its environment. Point the command at the interpreter where this package and its optional MCP extra are installed, set the server working directory to the product repository, and set `DEVSKILLS_WORKSPACE_ROOT` to that repository's absolute path. If the variable is omitted, the server restricts file tools to its process working directory; do not rely on a host's implicit or installation-directory working directory. File tools resolve paths and reject locations outside that root, including symlink escapes. This is a path-scope guard, not an OS sandbox; grant the agent host only the filesystem permissions it needs. On systems where the entry point is not on PATH, use the installed interpreter with `-m product_dev_tools.mcp_server`.

For host-neutral embedding, install the same package in a shared team environment or the product's approved Python environment, then register its MCP stdio entry in the chosen host. For products or hosts without MCP, install the CLI and run it from the product workflow; both interfaces use the same registry and checks. `devskills init` adds repository-local lifecycle scaffolds and instructions without overwriting existing files. This repository does not auto-edit agent-host settings because each host has a different schema and the target host must be explicitly selected. A centrally versioned package feed and host-specific deployment profiles remain deployment decisions, not assumed capabilities.

For a product repo, run `devskills init --root <product-repo> --product-name <name>`. It creates stage artifacts under `docs/product/`, `.devskills/config.json`, and an `AGENTS.md` instruction file only when those paths do not already exist. Existing files are reported and never overwritten. If the product already has `AGENTS.md`, merge `.devskills/agent-instructions.md` into the existing instructions through normal review.

## Skill-to-tool routing

At skill activation, call `resolve_skill_tools` with the exact skill directory name and current stage. If the stage is unknown, do not guess; first determine it from the checkpoint. Use only returned tool names relevant to the immediate task. The CLI equivalent is:

```text
devskills route --skill product-management --stage discover --intent "validate problem evidence"
```

All repository skills contain this routing instruction and the list of their mapped tools. The registry at `tools/product_dev_tools/src/product_dev_tools/data/tool-registry.json` is the single source of truth; tests verify every skill has a route and its documented mapped-tool list exactly matches the registry (excluding the resolver, which is always called at activation).

## Tool inventory

| Tool | Writes? | Use |
|---|---:|---|
| `resolve_skill_tools` | No | Map one active skill and stage to its exact tools and triggers |
| `tooling_status` | No | Check route integrity and CLI/MCP availability |
| `bootstrap_product_workspace` | Yes, create-only | Create lifecycle artifact scaffolds for a new or uninitialized product repo |
| `validate_product_artifact` | No | Check minimum fields for discovery, design, decisions, build evidence, security review, tests, release, or learning artifacts |
| `audit_lifecycle_checkpoint` | No | Check stage states and require evidence/recovery data; `final_review=true` disallows In progress |
| `audit_delivery_handoff` | No | Check named sender/receiver owners, handoff intent, receiver status and acceptance evidence |
| `audit_requirement_traceability` | No | Check stable requirement IDs and row-level acceptance/design/test/owner coverage |
| `audit_product_readiness` | No | Summarize evidence gaps; never means release approved or tests passed |

## Safe use and exit states

- Bootstrap is the only write-capable tool. It creates missing files only; it has no overwrite flag or delete behavior.
- Audit result `pass` means required structures were present. It does not verify claims, links' semantic accuracy, user research, test execution, security posture, accessibility, performance, or human approval.
- `incomplete` means the artifact needs information or evidence. `error` means the requested input/tool could not be processed. Neither may be rewritten as a pass.
- Readiness can return `evidence_complete_pending_human_review`; it never returns release authorization. Human owners retain approvals and any production actions.
- Do not pass secrets, customer data, or restricted content to an unapproved model. The tools read local artifacts only and do not sanitize content for external services.

## Verification

From `tools/product_dev_tools/`:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
python -m product_dev_tools doctor
python -m product_dev_tools route --skill product-lifecycle --stage discover
```

The tests cover all skill routes and skill-document mapping parity, stage filtering, workspace path boundaries (including symlinks where supported), create-only workspace setup, lifecycle and handoff edge cases, requirement row coverage, CLI dispatch, and MCP tool registration/call behavior when the optional SDK is installed.
