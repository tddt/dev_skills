"""Optional stdio MCP adapter over the same core functions as the CLI."""

from __future__ import annotations

import json
import os
import sys
from typing import Any
from pathlib import Path

try:
    from mcp.server.fastmcp import FastMCP
except ImportError as error:  # pragma: no cover - depends on optional deployment extra
    raise RuntimeError(
        "MCP support is optional. Install with `pip install '.[mcp]'` using Python 3.10+ first."
    ) from error

from . import core


server = FastMCP("product-dev-tools")
_definitions = {tool["name"]: tool for tool in core.load_registry()["tools"]}


def _workspace_error(path: str) -> dict[str, Any] | None:
    allowed_root = os.environ.get("DEVSKILLS_WORKSPACE_ROOT", str(Path.cwd()))
    return core.workspace_path_error(path, allowed_root)


@server.tool(description=_definitions["resolve_skill_tools"]["description"])
def resolve_skill_tools(skill_name: str, stage: str | None = None, intent: str = "") -> dict[str, Any]:
    """Return exact tool names, when-to-use conditions, and CLI fallback for a skill-stage pair."""
    return core.resolve_skill_tools(skill_name, stage, intent)


@server.tool(description=_definitions["tooling_status"]["description"])
def tooling_status() -> dict[str, Any]:
    """Return toolkit version, route integrity, and MCP/CLI availability."""
    return core.tooling_status()


@server.tool(description=_definitions["bootstrap_product_workspace"]["description"])
def bootstrap_product_workspace(root: str, product_name: str) -> dict[str, Any]:
    """Create missing lifecycle files under the selected product root; never overwrite existing files."""
    scope_error = _workspace_error(root)
    if scope_error:
        return scope_error
    return core.bootstrap_product_workspace(root, product_name)


@server.tool(description=_definitions["validate_product_artifact"]["description"])
def validate_product_artifact(path: str, artifact_type: str) -> dict[str, Any]:
    """Check required fields in one artifact without changing it or claiming approval."""
    scope_error = _workspace_error(path)
    if scope_error:
        return scope_error
    return core.validate_product_artifact(path, artifact_type)


@server.tool(description=_definitions["audit_lifecycle_checkpoint"]["description"])
def audit_lifecycle_checkpoint(path: str, final_review: bool = False) -> dict[str, Any]:
    """Check checkpoint stage status, evidence, and blocked/not-applicable recovery data."""
    scope_error = _workspace_error(path)
    if scope_error:
        return scope_error
    return core.audit_lifecycle_checkpoint(path, final_review)


@server.tool(description=_definitions["audit_delivery_handoff"]["description"])
def audit_delivery_handoff(path: str) -> dict[str, Any]:
    """Check sender/receiver owners, transfer state, acceptance evidence, and next-stage gate."""
    scope_error = _workspace_error(path)
    if scope_error:
        return scope_error
    return core.audit_delivery_handoff(path)


@server.tool(description=_definitions["audit_requirement_traceability"]["description"])
def audit_requirement_traceability(path: str) -> dict[str, Any]:
    """Check stable requirement IDs and row-level acceptance/design/test/owner coverage."""
    scope_error = _workspace_error(path)
    if scope_error:
        return scope_error
    return core.audit_requirement_traceability(path)


@server.tool(description=_definitions["audit_product_readiness"]["description"])
def audit_product_readiness(root: str, final_review: bool = False) -> dict[str, Any]:
    """Summarize evidence gaps and limitations; does not execute tests or authorize release."""
    scope_error = _workspace_error(root)
    if scope_error:
        return scope_error
    return core.audit_product_readiness(root, final_review)


@server.resource("product-dev://tool-registry", name="Product Development Tool Registry", mime_type="application/json")
def tool_registry_resource() -> str:
    """Expose the versioned registry used by the CLI and skill-routing rules."""
    return json.dumps(core.load_registry(), ensure_ascii=False, indent=2)


def main() -> None:
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
