---
name: visual-design
description: Produces consistent, accessible visual systems, screen compositions, and production-ready design assets. Use when creating or reviewing visual UI, brand expression, design tokens, illustrations, icons, or asset handoff.
---

# Visual Design

## Tool routing

At skill activation, call `resolve_skill_tools` with `visual-design` and the actual lifecycle stage. Use only the returned tools that match the immediate task; do not guess a stage when the checkpoint or request is unclear.
Mapped tools: `validate_product_artifact`, `audit_requirement_traceability`.
Prefer the exact MCP tool names when exposed. Otherwise run `devskills route --skill visual-design --stage <stage>` and use the equivalent CLI commands from `docs/agent-tooling.md`. If neither interface is available, follow this skill manually and record tool unavailability.
Tool audits check structure and recorded evidence only; they do not prove truth, execution, quality, or approval.

## Inputs

Approved UX structure, brand rules, target platforms, design tokens/components, content, asset provenance/licensing requirements, and implementation constraints.

For this product, `docs/design-system.md` is the canonical source for audience, Dawn Staircase visual direction, color use, tokens, responsive layouts, illustration, iconography, motion, and standalone HTML previews.

## Workflow

1. Confirm audience, purpose, brand, medium, content, and required states/variants.
2. Use the existing design system; define visual hierarchy, typography, color, spacing, imagery, and motion intentionally.
3. Compose mobile first at 390×844; then create intentional tablet and desktop layouts rather than stretching the handset canvas. Cover long/short content, localization expansion, error/empty/success, and focus/hover/pressed/disabled states.
4. Check measured contrast and legibility, non-color cues, scaling, high zoom, motion sensitivity, and dark/high-contrast modes if supported. Pair bright brand surfaces with tested dark text.
5. Coordinate structure and interaction with UI/UX; document tokens, component properties, and deviations.
   - Production UI tokens and reusable component variants must map to `docs/frontend-architecture.md` and canonical `docs/design-system.md`; do not introduce a parallel palette or platform-specific visual variant without an approved reason.
6. Export assets with source, format, dimensions, density, naming, optimization, and rights/provenance notes.
7. Review AI-generated art for artifacts, bias, cultural context, trademark/IP, licensing, and fit before use.

## Deliverable

Provide editable source, preview, design tokens/values, component variants, export bundle/spec, provenance, accessibility notes, and review questions.

## Quality check

- Visual decisions reinforce hierarchy and do not conceal required information or state.
- Contrast, scalable text, consistent tokens, and responsive use are addressed.
- Standalone prototypes use one self-contained HTML file, inline SVG/CSS, and the shared `:root` tokens; they include the responsive mobile shell and a desktop composition when needed.
- Assets have verified origin/usage rights; unknown provenance is marked and blocked from release.
