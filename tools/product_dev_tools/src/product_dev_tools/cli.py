"""Command-line entry point for the product development toolkit."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from . import __version__
from . import core


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="devskills",
        description="Route product skills to deterministic lifecycle and handoff tools.",
    )
    parser.add_argument("--version", action="version", version=f"devskills {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("tools", help="List available toolkit tools and their descriptions")
    subparsers.add_parser("doctor", help="Check toolkit wiring and optional MCP availability")

    route = subparsers.add_parser("route", help="Resolve tools for an active skill")
    route.add_argument("--skill", required=True, dest="skill_name")
    route.add_argument("--stage", choices=core.STAGES)
    route.add_argument("--intent", default="")

    init = subparsers.add_parser("init", help="Create a non-destructive product workspace scaffold")
    init.add_argument("--root", required=True, help="Product repository root")
    init.add_argument("--product-name", required=True)

    validate = subparsers.add_parser("validate", help="Validate one product artifact")
    validate.add_argument("--path", required=True)
    validate.add_argument("--type", required=True, dest="artifact_type")

    lifecycle = subparsers.add_parser("audit-lifecycle", help="Audit checkpoint stage evidence")
    lifecycle.add_argument("--path", required=True)
    lifecycle.add_argument("--final-review", action="store_true")

    handoff = subparsers.add_parser("audit-handoff", help="Audit a cross-role delivery handoff")
    handoff.add_argument("--path", required=True)

    trace = subparsers.add_parser("audit-traceability", help="Audit requirement-to-design/test traceability")
    trace.add_argument("--path", required=True)

    readiness = subparsers.add_parser("readiness", help="Summarize lifecycle evidence without granting approval")
    readiness.add_argument("--root", required=True)
    readiness.add_argument("--final-review", action="store_true")

    return parser


def dispatch(args: argparse.Namespace) -> dict[str, Any]:
    if args.command == "tools":
        registry = core.load_registry()
        return {"status": "pass", "toolkit_version": registry["toolkit_version"], "tools": registry["tools"]}
    if args.command == "doctor":
        return core.tooling_status()
    if args.command == "route":
        return core.resolve_skill_tools(args.skill_name, args.stage, args.intent)
    if args.command == "init":
        return core.bootstrap_product_workspace(args.root, args.product_name)
    if args.command == "validate":
        return core.validate_product_artifact(args.path, args.artifact_type)
    if args.command == "audit-lifecycle":
        return core.audit_lifecycle_checkpoint(args.path, args.final_review)
    if args.command == "audit-handoff":
        return core.audit_delivery_handoff(args.path)
    if args.command == "audit-traceability":
        return core.audit_requirement_traceability(args.path)
    if args.command == "readiness":
        return core.audit_product_readiness(args.root, args.final_review)
    return {"status": "error", "error": "unsupported_command"}


def _emit(result: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    result = dispatch(args)
    _emit(result)
    return 1 if result.get("status") in {"error", "incomplete"} else 0


if __name__ == "__main__":
    raise SystemExit(main())
