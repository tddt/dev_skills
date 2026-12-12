# Product Development Tools

Portable, create-only workspace scaffolding and read-only lifecycle audits used by the skills in this repository. See [the agent tooling contract](../../docs/agent-tooling.md) for installation, MCP registration, command examples, safety boundaries, and qualification caveats.

The base package uses Python 3.10+ and only the standard library. Install optional MCP support with `pip install -e ".[mcp]"` from this directory. The CLI remains available when MCP is not installed.
