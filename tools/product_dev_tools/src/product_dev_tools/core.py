"""Deterministic, non-executing product artifact checks and workspace setup."""

from __future__ import annotations

import importlib.resources
import importlib.util
import json
import re
from pathlib import Path
from typing import Any


STAGES = ("discover", "define", "design", "build", "verify", "release", "learn")
STAGE_LABELS = {
    "discover": "Discover",
    "define": "Define",
    "design": "Design",
    "build": "Build",
    "verify": "Verify",
    "release": "Release",
    "learn": "Learn",
}
STAGE_ARTIFACTS = {
    "discover": ("product-brief.md", "discovery"),
    "define": ("requirements.md", "requirements"),
    "design": ("design-handoff.md", "design-handoff"),
    "build": ("build-evidence.md", "build-evidence"),
    "verify": ("verification.md", "verification"),
    "release": ("release-readiness.md", "release-readiness"),
    "learn": ("learning-review.md", "learning-review"),
}


def load_registry() -> dict[str, Any]:
    registry_path = importlib.resources.files("product_dev_tools").joinpath(
        "data/tool-registry.json"
    )
    return json.loads(registry_path.read_text(encoding="utf-8"))


def _tool_index(registry: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {item["name"]: item for item in registry["tools"]}


def resolve_skill_tools(
    skill_name: str, stage: str | None = None, intent: str = ""
) -> dict[str, Any]:
    registry = load_registry()
    skill = registry["skills"].get(skill_name)
    if skill is None:
        return {
            "status": "error",
            "error": "unknown_skill",
            "skill": skill_name,
            "known_skills": sorted(registry["skills"]),
        }
    if stage is not None and stage not in registry["stages"]:
        return {
            "status": "error",
            "error": "unknown_stage",
            "stage": stage,
            "supported_stages": registry["stages"],
        }
    if stage is not None and stage not in skill["stages"]:
        return {
            "status": "no_match",
            "skill": skill_name,
            "stage": stage,
            "intent": intent,
            "tools": [],
            "reason": "This skill has no declared route for the requested stage.",
        }

    tools = _tool_index(registry)
    selected = []
    for name in skill["tools"]:
        definition = tools[name]
        if stage is None or stage in definition["stages"]:
            selected.append(
                {
                    "name": name,
                    "description": definition["description"],
                    "writes_files": definition["writes_files"],
                    "invoke_when": _trigger_for(name),
                }
            )
    return {
        "status": "matched" if selected else "no_match",
        "skill": skill_name,
        "stage": stage,
        "intent": intent,
        "tools": selected,
        "fallback": "Run `devskills <command>` from an installed toolkit; if neither MCP nor CLI is available, follow the skill's manual checklist and mark the tool check unavailable.",
    }


def _trigger_for(tool_name: str) -> str:
    triggers = {
        "resolve_skill_tools": "At skill entry, or whenever the work changes lifecycle stage.",
        "tooling_status": "At session start when toolkit availability or version is uncertain.",
        "bootstrap_product_workspace": "Only for a new product workspace that lacks the toolkit scaffold; it never overwrites files.",
        "validate_product_artifact": "After drafting or materially revising a discovery, design, decision, test, release, or security artifact.",
        "audit_lifecycle_checkpoint": "After changing stage status, before handoff, and during final lifecycle review.",
        "audit_delivery_handoff": "Before transferring ownership to another role, agent, or release owner.",
        "audit_requirement_traceability": "After baseline requirements change and before verification or release review.",
        "audit_product_readiness": "At verification/release checkpoints or when the owner requests a whole-product readiness summary.",
    }
    return triggers[tool_name]


def tooling_status() -> dict[str, Any]:
    registry = load_registry()
    errors = []
    names = {tool["name"] for tool in registry["tools"]}
    for skill_name, skill in registry["skills"].items():
        unknown = sorted(set(skill["tools"]) - names)
        unknown_stages = sorted(set(skill["stages"]) - set(registry["stages"]))
        if unknown or unknown_stages:
            errors.append(
                {
                    "skill": skill_name,
                    "unknown_tools": unknown,
                    "unknown_stages": unknown_stages,
                }
            )
    try:
        mcp_available = importlib.util.find_spec("mcp") is not None
    except (ImportError, ValueError):
        mcp_available = False
    return {
        "status": "pass" if not errors else "error",
        "toolkit_version": registry["toolkit_version"],
        "registry_schema_version": registry["schema_version"],
        "tool_count": len(registry["tools"]),
        "routed_skill_count": len(registry["skills"]),
        "mcp_sdk_available": mcp_available,
        "cli_entrypoint": "devskills" if _entrypoint_available() else "python -m product_dev_tools",
        "registry_errors": errors,
        "scope_note": "This checks toolkit wiring only; it does not qualify a model or approve product work.",
    }


def _entrypoint_available() -> bool:
    try:
        from shutil import which

        return which("devskills") is not None
    except OSError:
        return False


def workspace_path_error(path: str, allowed_root: str | Path) -> dict[str, Any] | None:
    root = Path(allowed_root).expanduser().resolve()
    candidate = Path(path).expanduser().resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        return {
            "status": "error",
            "error": "path_outside_allowed_workspace",
            "path": str(candidate),
            "allowed_root": str(root),
        }
    return None


def bootstrap_product_workspace(root: str, product_name: str) -> dict[str, Any]:
    name = " ".join(product_name.replace("|", "／").split())
    if not name:
        return {"status": "error", "error": "product_name_required"}

    workspace = Path(root).expanduser().resolve()
    if workspace.exists() and not workspace.is_dir():
        return {"status": "error", "error": "workspace_root_is_not_a_directory"}
    workspace.mkdir(parents=True, exist_ok=True)

    template_root = importlib.resources.files("product_dev_tools").joinpath(
        "data/templates"
    )
    names = {
        "docs/product/product-brief.md": "product-brief.md",
        "docs/product/requirements.md": "requirements.md",
        "docs/product/checkpoint.md": "checkpoint.md",
        "docs/product/delivery-brief.md": "handoff.md",
        "docs/product/design-handoff.md": "design-handoff.md",
        "docs/product/decision-record.md": "decision.md",
        "docs/product/build-evidence.md": "build-evidence.md",
        "docs/product/verification.md": "verification.md",
        "docs/product/release-readiness.md": "release-readiness.md",
        "docs/product/learning-review.md": "learning-review.md",
        "AGENTS.md": "agent-instructions.md",
        ".devskills/agent-instructions.md": "agent-instructions.md",
    }
    created: list[str] = []
    skipped: list[str] = []
    errors: list[dict[str, str]] = []

    for output_name, template_name in names.items():
        relative = Path(output_name)
        target = workspace / relative
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            resolved_parent = target.parent.resolve()
            resolved_parent.relative_to(workspace)
            if target.exists() or target.is_symlink():
                skipped.append(relative.as_posix())
                continue
            content = template_root.joinpath(template_name).read_text(encoding="utf-8")
            target.write_text(content.replace("{{product_name}}", name), encoding="utf-8")
            created.append(relative.as_posix())
        except (OSError, ValueError) as error:
            errors.append({"path": relative.as_posix(), "reason": str(error)})

    config_rel = Path(".devskills") / "config.json"
    config_path = workspace / config_rel
    try:
        config_path.parent.mkdir(parents=True, exist_ok=True)
        config_path.parent.resolve().relative_to(workspace)
        if config_path.exists() or config_path.is_symlink():
            skipped.append(config_rel.as_posix())
        else:
            config = {
                "schema_version": 1,
                "toolkit_version": load_registry()["toolkit_version"],
                "product_name": name,
                "checkpoint": "docs/product/checkpoint.md",
                "requirements": "docs/product/requirements.md",
                "handoff": "docs/product/delivery-brief.md",
                "agent_instructions": "AGENTS.md",
                "agent_instructions_fragment": ".devskills/agent-instructions.md",
            }
            config_path.write_text(
                json.dumps(config, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            created.append(config_rel.as_posix())
    except (OSError, ValueError) as error:
        errors.append({"path": config_rel.as_posix(), "reason": str(error)})

    return {
        "status": "error" if errors else "created" if created else "unchanged",
        "workspace": str(workspace),
        "product_name": name,
        "created": created,
        "skipped_existing": skipped,
        "errors": errors,
        "overwrite_policy": "Existing files are never overwritten.",
        "next_action": "Assign human owners, replace TODOs with evidence-backed content, and use the relevant role skill before claiming a stage complete.",
    }


FIELD_SPECS: dict[str, tuple[tuple[str, ...], ...]] = {
    "discovery": (
        ("Accountable product owner",),
        ("Target users and problem", "User/problem statement"),
        ("Desired outcome and measure", "Measurable outcome"),
        ("Scope / non-goals", "Scope and non-goals"),
        ("Decision owner and next decision", "Decision needed / owner / due point"),
        ("Next action / owner",),
    ),
    "design-handoff": (
        ("Product / requirement IDs",),
        ("Design owner / engineering receiver",),
        ("Target platforms / viewport",),
        ("Source prototype / design system",),
        ("Review evidence / date",),
    ),
    "decision": (
        ("ID / title",),
        ("Status",),
        ("Decision owner / approver", "Decision owner"),
        ("Date / review trigger", "Date"),
    ),
    "build-evidence": (
        ("Product / requirement IDs",),
        ("Implementation owner / reviewer",),
        ("Change summary / source revision",),
        ("Checks run / evidence",),
        ("Known gaps / next action",),
    ),
    "verification": (
        ("Product / requirement IDs",),
        ("Test owner / reviewer",),
        ("Build / commit / environment",),
        ("Test data and setup",),
        ("Date / tool versions",),
    ),
    "release-readiness": (
        ("Product / release identifier",),
        ("Release owner / approver",),
        ("Target environment / window",),
        ("Status",),
        ("Build and change set",),
        ("Human decision, approver, and date",),
        ("Next action / owner",),
    ),
    "learning-review": (
        ("Product / review period",),
        ("Product owner / engineering partner",),
        ("Outcome measure / baseline / target",),
        ("Observed result / source / date",),
        ("User feedback / coverage limits",),
        ("Next action / owner / due point",),
    ),
    "security-review": (),
}
SECTION_SPECS: dict[str, tuple[str, ...]] = {
    "security-review": (
        "scope and trust boundaries",
        "data inventory and flows",
        "threats or abuse cases",
        "mitigations and evidence",
        "residual risks and owner",
    )
}


def validate_product_artifact(path: str, artifact_type: str) -> dict[str, Any]:
    artifact_type = artifact_type.strip().lower()
    if artifact_type == "checkpoint":
        return audit_lifecycle_checkpoint(path)
    if artifact_type == "handoff":
        return audit_delivery_handoff(path)
    if artifact_type == "requirements":
        return audit_requirement_traceability(path)
    artifact_type = {
        "architecture": "decision",
        "adr": "decision",
        "test": "verification",
        "release": "release-readiness",
        "learn": "learning-review",
    }.get(artifact_type, artifact_type)
    if artifact_type not in FIELD_SPECS:
        supported = sorted((*FIELD_SPECS, "checkpoint", "handoff", "requirements", "architecture"))
        return {"status": "error", "error": "unsupported_artifact_type", "supported_types": supported}
    text, error = _read_file(path)
    if error:
        return error

    findings: list[dict[str, str]] = []
    for alternatives in FIELD_SPECS[artifact_type]:
        if not any(_field_is_filled(text, label) for label in alternatives):
            findings.append(
                {
                    "code": "required_field_missing",
                    "field": alternatives[0],
                    "message": "Required field is empty, missing, or still a placeholder.",
                }
            )
    for heading in SECTION_SPECS.get(artifact_type, ()):
        if not _section_is_filled(text, heading):
            findings.append(
                {"code": "required_section_missing_or_empty", "field": heading, "message": "Required section is missing, empty, or still a placeholder."}
            )
    if artifact_type == "requirements":
        return audit_requirement_traceability(path)
    return {
        "status": "incomplete" if findings else "pass",
        "artifact_type": artifact_type,
        "path": str(Path(path).expanduser()),
        "findings": findings,
        "scope_note": "Structural checks only; they do not prove truth, quality, user validation, security, or approval.",
    }


def audit_lifecycle_checkpoint(path: str, final_review: bool = False) -> dict[str, Any]:
    text, error = _read_file(path)
    if error:
        return error
    findings: list[dict[str, str]] = []
    current_stage = _extract_field(text, "Current stage")
    stage_name = _canonical_stage(current_stage or "")
    table_rows = _stage_rows(text)
    if not table_rows:
        return {
            "status": "incomplete",
            "artifact_type": "checkpoint",
            "path": str(Path(path).expanduser()),
            "findings": [{"code": "stage_table_missing", "message": "No lifecycle stage evidence table was found."}],
            "current_stage": stage_name,
            "final_review": final_review,
        }

    required_stages = STAGES if final_review else STAGES[: STAGES.index(stage_name) + 1] if stage_name else ()
    if not stage_name:
        findings.append({"code": "current_stage_missing", "message": "Current stage is missing or unresolved."})

    for stage in required_stages:
        row = table_rows.get(stage)
        if row is None:
            findings.append({"code": "stage_row_missing", "stage": stage, "message": "Required stage row is missing."})
            continue
        cells = row
        status_value = _cell_status(cells[1] if len(cells) > 1 else "")
        evidence = cells[2] if len(cells) > 2 else ""
        recovery = cells[3] if len(cells) > 3 else ""
        if status_value not in {"complete", "in progress", "blocked", "not applicable"}:
            findings.append({"code": "stage_status_unresolved", "stage": stage, "message": "Stage needs an explicit status."})
            continue
        if final_review and status_value == "in progress":
            findings.append({"code": "in_progress_at_final_review", "stage": stage, "message": "In progress is not a final lifecycle disposition."})
        if status_value == "complete" and not _filled(evidence):
            findings.append({"code": "complete_without_evidence", "stage": stage, "message": "Complete requires linked evidence."})
        if status_value == "blocked" and not _filled(recovery):
            findings.append({"code": "blocked_without_recovery_owner", "stage": stage, "message": "Blocked requires a recovery owner and action."})
        if status_value == "not applicable" and not _filled(recovery):
            findings.append({"code": "not_applicable_without_reason", "stage": stage, "message": "Not applicable requires a reason and owner."})

    return {
        "status": "incomplete" if findings else "pass",
        "artifact_type": "checkpoint",
        "path": str(Path(path).expanduser()),
        "current_stage": stage_name,
        "final_review": final_review,
        "stages_checked": [STAGE_LABELS[stage] for stage in required_stages],
        "findings": findings,
        "scope_note": "A pass verifies declared structure only; it does not approve stage completion or product release.",
    }


def audit_delivery_handoff(path: str) -> dict[str, Any]:
    text, error = _read_file(path)
    if error:
        return error
    fields = (
        ("Source artifact and revision/date",),
        ("Sender role / named owner",),
        ("Receiver role / named owner",),
        ("Handoff purpose and requested action",),
        ("Related requirement / acceptance IDs",),
        ("Open issues / risks and owners",),
        ("Receiver status",),
        ("Receiver acceptance evidence / date",),
        ("Next-stage exit criteria",),
        ("Next action / owner",),
    )
    findings = []
    values: dict[str, str | None] = {}
    for alternatives in fields:
        value = next((_extract_field(text, label) for label in alternatives if _extract_field(text, label) is not None), None)
        values[alternatives[0]] = value
        if not _filled(value):
            findings.append({"code": "handoff_field_missing", "field": alternatives[0], "message": "Handoff data is missing or unresolved."})

    receiver_status = (values.get("Receiver status") or "").strip().lower()
    if receiver_status and not any(token in receiver_status for token in ("accepted", "returned", "blocked", "pending")):
        findings.append({"code": "receiver_status_invalid", "field": "Receiver status", "message": "Use Pending, Accepted, Returned for updates, or Blocked."})
    if receiver_status.startswith("accepted") and not _filled(values.get("Receiver acceptance evidence / date")):
        findings.append({"code": "acceptance_evidence_missing", "field": "Receiver acceptance evidence / date", "message": "Accepted handoffs require evidence and date."})
    if receiver_status.startswith(("pending", "blocked", "returned")):
        findings.append({"code": "handoff_not_accepted", "field": "Receiver status", "message": "Receiver has not accepted this handoff; do not treat it as complete."})
    return {
        "status": "incomplete" if findings else "pass",
        "artifact_type": "handoff",
        "path": str(Path(path).expanduser()),
        "receiver_status": receiver_status or None,
        "findings": findings,
        "scope_note": "The tool checks recorded handoff fields; it cannot verify that a named person actually reviewed the work.",
    }


def audit_requirement_traceability(path: str) -> dict[str, Any]:
    text, error = _read_file(path)
    if error:
        return error
    lines = text.splitlines()
    header_index = None
    header: list[str] = []
    for index, line in enumerate(lines):
        cells = _split_table_row(line)
        joined = " ".join(cells).lower()
        if cells and "id" in [cell.strip().lower() for cell in cells] and ("requirement" in joined or "behavior" in joined):
            header_index = index
            header = cells
            break
    if header_index is None:
        return {
            "status": "incomplete",
            "artifact_type": "requirements",
            "path": str(Path(path).expanduser()),
            "findings": [{"code": "requirement_register_missing", "message": "No requirement register table with an ID and requirement/behavior column was found."}],
            "rows_checked": 0,
        }

    normalized_header = [_normalize(cell) for cell in header]
    indices = {
        "id": _find_column(normalized_header, ("id",)),
        "requirement": _find_column(normalized_header, ("requirement behavior", "requirement")),
        "evidence": _find_column(normalized_header, ("evidence assumption", "evidence")),
        "acceptance": _find_column(normalized_header, ("acceptance scenario", "acceptance")),
        "design": _find_column(normalized_header, ("design contract architecture", "design architecture", "design")),
        "test": _find_column(normalized_header, ("test evidence", "test")),
        "owner": _find_column(normalized_header, ("owner status", "owner")),
    }
    findings: list[dict[str, str]] = []
    missing_columns = [name for name, value in indices.items() if value is None]
    if missing_columns:
        findings.append({"code": "requirement_columns_missing", "message": "Missing required columns: " + ", ".join(missing_columns)})

    rows_checked = 0
    seen: set[str] = set()
    for line in lines[header_index + 1 :]:
        cells = _split_table_row(line)
        if not cells or all(not cell.strip() for cell in cells) or all(set(cell.strip()) <= {"-", ":", " "} for cell in cells):
            if rows_checked and not line.strip().startswith("|"):
                break
            continue
        if len(cells) != len(header):
            continue
        row_id = cells[indices["id"]].strip() if indices["id"] is not None else ""
        if not row_id or _is_placeholder(row_id):
            if any(_filled(cell) for cell in cells):
                findings.append({"code": "requirement_id_missing", "row": str(rows_checked + 1), "message": "Populated requirement rows need a stable ID."})
            continue
        rows_checked += 1
        if not re.fullmatch(r"[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d{3,}", row_id):
            findings.append({"code": "requirement_id_invalid", "requirement_id": row_id, "message": "Use a stable ID such as PROD-REQ-001."})
        if row_id in seen:
            findings.append({"code": "requirement_id_duplicate", "requirement_id": row_id, "message": "Requirement ID is duplicated."})
        seen.add(row_id)
        for field in ("requirement", "evidence", "acceptance", "design", "test", "owner"):
            column_index = indices[field]
            value = cells[column_index] if column_index is not None and column_index < len(cells) else ""
            if not _filled(value):
                findings.append({"code": "requirement_coverage_missing", "requirement_id": row_id, "field": field, "message": f"Requirement {row_id} has no resolved {field} entry."})
    if not rows_checked:
        findings.append({"code": "requirement_register_empty", "message": "No populated requirement rows were found."})
    return {
        "status": "incomplete" if findings else "pass",
        "artifact_type": "requirements",
        "path": str(Path(path).expanduser()),
        "rows_checked": rows_checked,
        "findings": findings,
        "scope_note": "Trace completeness is structural; links and evidence content are not semantically verified.",
    }


def audit_product_readiness(root: str, final_review: bool = False) -> dict[str, Any]:
    workspace = Path(root).expanduser().resolve()
    if not workspace.is_dir():
        return {"status": "error", "error": "workspace_directory_not_found", "workspace": str(workspace)}

    checkpoint_path = workspace / "docs/product/checkpoint.md"
    checks: list[dict[str, Any]] = []
    if checkpoint_path.exists():
        checks.append(audit_lifecycle_checkpoint(str(checkpoint_path), final_review=final_review))
    else:
        checks.append({"status": "incomplete", "artifact_type": "checkpoint", "findings": [{"code": "checkpoint_missing", "message": "Product checkpoint has not been created."}]})

    artifact_paths = {
        "requirements": ("requirements.md", audit_requirement_traceability),
        "handoff": ("delivery-brief.md", audit_delivery_handoff),
    }
    for artifact_type, (filename, validator) in artifact_paths.items():
        path = workspace / "docs/product" / filename
        if path.exists():
            checks.append(validator(str(path)))
        elif final_review:
            checks.append({"status": "incomplete", "artifact_type": artifact_type, "findings": [{"code": "artifact_missing", "message": f"Required {artifact_type} artifact is missing."}]})

    if final_review:
        for stage, (filename, artifact_type) in STAGE_ARTIFACTS.items():
            path = workspace / "docs/product" / filename
            if not path.exists():
                checks.append({"status": "incomplete", "artifact_type": artifact_type, "stage": stage, "findings": [{"code": "stage_artifact_missing", "message": "Required stage artifact is missing."}]})
            else:
                checks.append(validate_product_artifact(str(path), artifact_type))

    failing = [check for check in checks if check.get("status") not in {"pass", "created", "unchanged"}]
    return {
        "status": "incomplete" if failing else "evidence_complete_pending_human_review",
        "workspace": str(workspace),
        "final_review": final_review,
        "checks": checks,
        "failing_check_count": len(failing),
        "approval_note": "This report does not authorize or certify a release; human owners must review source evidence and record decisions.",
    }


def _read_file(path: str) -> tuple[str, dict[str, Any] | None]:
    target = Path(path).expanduser()
    try:
        if not target.is_file():
            return "", {"status": "error", "error": "artifact_file_not_found", "path": str(target)}
        return target.read_text(encoding="utf-8"), None
    except (OSError, UnicodeError) as error:
        return "", {"status": "error", "error": "artifact_read_failed", "path": str(target), "reason": str(error)}


def _normalize(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def _extract_field(text: str, label: str) -> str | None:
    wanted = _normalize(label)
    for line in text.splitlines():
        match = re.match(r"^\s*[-*]\s+\*\*(.+?)\*\*\s*(.*)$", line)
        if match:
            found_label = match.group(1).strip().rstrip(":").strip()
            value = match.group(2).strip()
            if value.startswith(":"):
                value = value[1:].strip()
            if _normalize(found_label) == wanted:
                return value
    return None


def _field_is_filled(text: str, label: str) -> bool:
    value = _extract_field(text, label)
    return _filled(value)


def _filled(value: str | None) -> bool:
    if value is None:
        return False
    return not _is_placeholder(value)


def _is_placeholder(value: str) -> bool:
    normalized = value.strip().lower()
    if not normalized:
        return True
    if normalized in {"-", "—", "n/a", "na", "todo", "tbd", "unknown", "|"}:
        return True
    return bool(re.search(r"\b(todo|tbd|to be decided|fill in|placeholder)\b", normalized))


def _has_heading(text: str, heading: str) -> bool:
    target = _normalize(heading)
    return any(line.startswith("#") and _normalize(line.lstrip("# ")) == target for line in text.splitlines())


def _section_is_filled(text: str, heading: str) -> bool:
    target = _normalize(heading)
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("#") and _normalize(line.lstrip("# ")) == target:
            for content_line in lines[index + 1 :]:
                if content_line.startswith("#"):
                    break
                if _filled(content_line.strip(" -*|`")):
                    return True
            return False
    return False


def _canonical_stage(value: str) -> str | None:
    normalized = value.strip().lower()
    for key, label in STAGE_LABELS.items():
        if normalized == key or normalized == label.lower():
            return key
    return None


def _split_table_row(line: str) -> list[str]:
    trimmed = line.strip()
    if not trimmed.startswith("|") or not trimmed.endswith("|"):
        return []
    return [cell.strip() for cell in trimmed[1:-1].split("|")]


def _stage_rows(text: str) -> dict[str, list[str]]:
    rows: dict[str, list[str]] = {}
    for line in text.splitlines():
        cells = _split_table_row(line)
        if len(cells) < 4:
            continue
        stage = _canonical_stage(cells[0])
        if stage:
            rows[stage] = cells
    return rows


def _cell_status(value: str) -> str:
    normalized = value.strip().lower()
    for status in ("not applicable", "in progress", "complete", "blocked"):
        if normalized == status or normalized.startswith(status + " —") or normalized.startswith(status + ":"):
            return status
    return ""


def _find_column(header: list[str], options: tuple[str, ...]) -> int | None:
    for index, value in enumerate(header):
        normalized = value
        if any(normalized == option for option in options):
            return index
    for index, value in enumerate(header):
        if any(all(term in value for term in option.split()) for option in options if len(option) > 4):
            return index
    return None
