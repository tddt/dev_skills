# Frontend Component Contract

Use this for shared UI and reusable feature components. Do not create a contract for every trivial private component.

## Ownership and intent

- Component name:
- Owner:
- Status: proposed / approved / deprecated
- User need and purpose:
- Use when:
- Do not use when:
- Design source and token references:

## API and state

- Props (name, type, required/default, validation):
- Events (name, payload, when emitted):
- Slots/content contract:
- Controlled state vs internally owned state:
- Loading/disabled/selected/error/empty variants:
- Side effects or platform APIs (must be behind an approved adapter):

## Platform and responsive behavior

| Target | Supported? | Tested version/device | Differences/fallback | Evidence |
|---|---|---|---|---|
| H5 mobile | | | | |
| H5 desktop | | | | |
| WeChat Mini Program | | | | |
| iOS | | | | |
| Android | | | | |
| HarmonyOS NEXT | | | | |

## Accessibility and visual behavior

- Accessible name, role, state, and description:
- Keyboard/focus behavior (web):
- Screen reader/platform accessibility behavior:
- Minimum target size and focus visibility:
- Contrast and non-color status cues:
- Dynamic text/zoom and overflow behavior:
- Safe-area/keyboard behavior:
- Reduced-motion behavior:

## Verification and release

- Unit/component tests:
- Integration/contract tests:
- Visual regression viewports:
- Known limitations and residual risks:
- Reviewer/approver:
- Next decision/action:
