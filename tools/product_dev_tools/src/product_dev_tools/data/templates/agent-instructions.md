# Product Development Agent Instructions

Use the product skills and shared standards approved for this repository. For whole-product work, preserve Discover → Define → Design → Build → Verify → Release → Learn and maintain `docs/product/checkpoint.md`.

When a skill is active, call `resolve_skill_tools` with the exact skill name and current lifecycle stage. Invoke only the returned tools that match the task. If MCP is unavailable, use `devskills route --skill <name> --stage <stage>` and then the equivalent `devskills` CLI command. If neither interface is available, follow the skill's manual checks and state that tool execution was unavailable.

Use `devskills init` only for a new scaffold. It never overwrites existing files. Structural audit results are evidence of field presence only; they do not prove truth, quality, user validation, test execution, security, approval, or release readiness. Human owners retain all product, architecture, security, exception, and release decisions.
