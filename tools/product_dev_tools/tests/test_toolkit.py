from __future__ import annotations

import asyncio
import json
import os
import re
import tempfile
import unittest
from pathlib import Path

from product_dev_tools import core
from product_dev_tools.cli import build_parser, dispatch


REPO_ROOT = Path(__file__).resolve().parents[3]


class RegistryTests(unittest.TestCase):
    def test_every_repo_skill_has_a_route(self) -> None:
        registered = set(core.load_registry()["skills"])
        available = {
            path.parent.name
            for path in (REPO_ROOT / ".agents/skills").glob("*/SKILL.md")
        }
        self.assertEqual(available, registered)

    def test_all_routes_reference_real_tools_and_stages(self) -> None:
        result = core.tooling_status()
        self.assertEqual("pass", result["status"])
        for skill_name in core.load_registry()["skills"]:
            for stage in core.load_registry()["skills"][skill_name]["stages"]:
                resolved = core.resolve_skill_tools(skill_name, stage)
                self.assertEqual("matched", resolved["status"], (skill_name, stage))
                self.assertTrue(resolved["tools"], (skill_name, stage))

    def test_skill_document_tool_lists_match_registry(self) -> None:
        registry = core.load_registry()
        for skill_name, skill in registry["skills"].items():
            path = REPO_ROOT / ".agents/skills" / skill_name / "SKILL.md"
            content = path.read_text(encoding="utf-8")
            match = re.search(r"(?m)^Mapped tools:\s*(.*)$", content)
            self.assertIsNotNone(match, skill_name)
            listed = set(re.findall(r"`([^`]+)`", match.group(1)))
            expected = set(skill["tools"]) - {"resolve_skill_tools"}
            self.assertEqual(expected, listed, skill_name)

    def test_lifecycle_routes_artifact_validation_only_for_supported_stages(self) -> None:
        verify = core.resolve_skill_tools("product-lifecycle", "verify")
        verify_names = {tool["name"] for tool in verify["tools"]}
        self.assertIn("validate_product_artifact", verify_names)
        self.assertNotIn("bootstrap_product_workspace", verify_names)

    def test_unknown_skill_and_stage_are_explicit(self) -> None:
        self.assertEqual("unknown_skill", core.resolve_skill_tools("made-up")["error"])
        self.assertEqual("unknown_stage", core.resolve_skill_tools("product-lifecycle", "ship")["error"])


class WorkspaceTests(unittest.TestCase):
    def test_workspace_paths_must_resolve_inside_allowed_root(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "product"
            root.mkdir()
            inside = root / "docs/product/checkpoint.md"
            outside = Path(temp_dir) / "other/checkpoint.md"

            self.assertIsNone(core.workspace_path_error(str(inside), root))
            rejected = core.workspace_path_error(str(outside), root)

            self.assertEqual("path_outside_allowed_workspace", rejected["error"])
            self.assertEqual(str(outside.resolve()), rejected["path"])
            self.assertEqual(str(root.resolve()), rejected["allowed_root"])

    def test_workspace_paths_reject_symlink_escape(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "product"
            outside = Path(temp_dir) / "outside"
            root.mkdir()
            outside.mkdir()
            link = root / "external"
            try:
                link.symlink_to(outside, target_is_directory=True)
            except OSError as error:
                self.skipTest(f"Directory symlinks are unavailable: {error}")

            result = core.workspace_path_error(str(link / "secret.md"), root)

            self.assertEqual("path_outside_allowed_workspace", result["error"])

    def test_init_creates_scaffold_and_never_overwrites(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "sample-product"
            first = core.bootstrap_product_workspace(str(root), "North Star")
            self.assertEqual("created", first["status"])
            brief = root / "docs/product/product-brief.md"
            instructions = root / "AGENTS.md"
            self.assertIn("North Star", brief.read_text(encoding="utf-8"))
            self.assertTrue(instructions.is_file())
            self.assertFalse((root / "docs/product/AGENTS.md").exists())
            brief.write_text("human-owned content", encoding="utf-8")
            second = core.bootstrap_product_workspace(str(root), "Changed Name")
            self.assertEqual("unchanged", second["status"])
            self.assertIn("docs/product/product-brief.md", second["skipped_existing"])
            self.assertEqual("human-owned content", brief.read_text(encoding="utf-8"))
            config = json.loads((root / ".devskills/config.json").read_text(encoding="utf-8"))
            self.assertEqual("North Star", config["product_name"])
            self.assertEqual("AGENTS.md", config["agent_instructions"])

    def test_init_preserves_existing_root_agent_instructions(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "sample-product"
            root.mkdir()
            instructions = root / "AGENTS.md"
            instructions.write_text("existing repository rules", encoding="utf-8")

            result = core.bootstrap_product_workspace(str(root), "North Star")

            self.assertIn("AGENTS.md", result["skipped_existing"])
            self.assertEqual("existing repository rules", instructions.read_text(encoding="utf-8"))
            self.assertTrue((root / ".devskills/agent-instructions.md").is_file())

    def test_empty_product_name_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            self.assertEqual("error", core.bootstrap_product_workspace(temp_dir, "  ")["status"])


class ArtifactAuditTests(unittest.TestCase):
    def test_handoff_requires_receiver_acceptance(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "handoff.md"
            path.write_text(
                """# Handoff
- **Source artifact and revision/date:** req-v1 / 2026-12-12
- **Sender role / named owner:** PM / Lin
- **Receiver role / named owner:** Engineering / Kai
- **Handoff purpose and requested action:** Implement accepted scope
- **Related requirement / acceptance IDs:** PROD-REQ-001
- **Open issues / risks and owners:** None / PM Lin
- **Receiver status:** Pending
- **Receiver acceptance evidence / date:** TODO
- **Next-stage exit criteria:** Build and tests reviewed
- **Next action / owner:** Kai / estimate
""",
                encoding="utf-8",
            )
            result = core.audit_delivery_handoff(str(path))
            self.assertEqual("incomplete", result["status"])
            self.assertIn("handoff_not_accepted", {item["code"] for item in result["findings"]})

    def test_requirement_traceability_checks_unique_ids_and_coverage(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "requirements.md"
            path.write_text(
                """| ID | User/context | Requirement / behavior | Evidence / assumption | Acceptance scenario | Design / contract / architecture | Test evidence | Owner / status |
|---|---|---|---|---|---|---|---|
| PROD-REQ-001 | New user | Create a plan | Interview note | Saved plan appears | design.md | test-001 | PM / accepted |
""",
                encoding="utf-8",
            )
            result = core.audit_requirement_traceability(str(path))
            self.assertEqual("pass", result["status"], result)
            self.assertEqual(1, result["rows_checked"])

    def test_checkpoint_final_review_rejects_in_progress(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "checkpoint.md"
            rows = "\n".join(
                f"| {label} | {'In progress' if label == 'Build' else 'Complete'} | evidence.md | owner / next step |"
                for label in ("Discover", "Define", "Design", "Build", "Verify", "Release", "Learn")
            )
            path.write_text(
                f"""- **Current stage:** Build

| Stage | Status | Evidence / source links | Gap, owner, or reason |
|---|---|---|---|
{rows}
""",
                encoding="utf-8",
            )
            result = core.audit_lifecycle_checkpoint(str(path), final_review=True)
            self.assertEqual("incomplete", result["status"])
            self.assertIn("in_progress_at_final_review", {item["code"] for item in result["findings"]})

    def test_parser_dispatch_uses_same_core_function(self) -> None:
        args = build_parser().parse_args(["route", "--skill", "product-management", "--stage", "discover"])
        result = dispatch(args)
        self.assertEqual("matched", result["status"])
        self.assertIn("validate_product_artifact", {tool["name"] for tool in result["tools"]})


class McpAdapterTests(unittest.TestCase):
    def test_mcp_server_exposes_registry_tools_and_calls_router(self) -> None:
        try:
            from mcp.shared.memory import create_connected_server_and_client_session
            from product_dev_tools.mcp_server import server
        except ImportError as error:
            self.skipTest(f"Optional MCP dependency is unavailable: {error}")

        async def exercise() -> None:
            async with create_connected_server_and_client_session(server) as client:
                result = await client.list_tools()
                names = {tool.name for tool in result.tools}
                expected = {tool["name"] for tool in core.load_registry()["tools"]}
                self.assertEqual(expected, names)
                routed = await client.call_tool(
                    "resolve_skill_tools",
                    {"skill_name": "product-management", "stage": "discover", "intent": "problem discovery"},
                )
                text = routed.content[0].text
                self.assertEqual("matched", json.loads(text)["status"])

                with tempfile.TemporaryDirectory() as temp_dir:
                    allowed_root = Path(temp_dir) / "product"
                    outside_root = Path(temp_dir) / "outside"
                    allowed_root.mkdir()
                    outside_root.mkdir()
                    prior_root = os.environ.get("DEVSKILLS_WORKSPACE_ROOT")
                    os.environ["DEVSKILLS_WORKSPACE_ROOT"] = str(allowed_root)
                    try:
                        initialized = await client.call_tool(
                            "bootstrap_product_workspace",
                            {"root": str(allowed_root), "product_name": "MCP Product"},
                        )
                        denied = await client.call_tool(
                            "audit_product_readiness", {"root": str(outside_root)}
                        )
                    finally:
                        if prior_root is None:
                            os.environ.pop("DEVSKILLS_WORKSPACE_ROOT", None)
                        else:
                            os.environ["DEVSKILLS_WORKSPACE_ROOT"] = prior_root
                    self.assertEqual(
                        "created", json.loads(initialized.content[0].text)["status"]
                    )
                    self.assertTrue((allowed_root / "AGENTS.md").is_file())
                    self.assertEqual(
                        "path_outside_allowed_workspace",
                        json.loads(denied.content[0].text)["error"],
                    )

        asyncio.run(exercise())


if __name__ == "__main__":
    unittest.main()
