# ADR-001: Cross-Platform Frontend Stack

- Status: Proposed baseline; pending approval by the technical director and product lead
- Date: 2026-12-11
- Owners: Technical director (technical decision), product lead (user-facing scope)
- Scope: Responsive web/PC, WeChat Mini Program, iOS, Android, and HarmonyOS NEXT clients
- Supersedes: None

## Context

The product needs one coherent design and implementation system across responsive web/PC, WeChat Mini Program, and native mobile distribution. No application repository or platform code exists in this workspace. The framework must therefore be validated against real target builds, platform APIs, accessibility, and the Dawn Staircase design system before production implementation.

## Decision

Use this greenfield baseline unless the approval gate below rejects it:

- **Application framework:** Vue 3 Composition API with TypeScript strict mode, on uni-app's Vue 3 project mode.
- **Build workflow:** Use the uni-app Vite CLI project as the source-of-truth project when the approved compiler supports required targets. Pin Node, package-manager, compiler, and platform SDK versions. Use supported DCloud tooling for native packaging/device debugging where the CLI lacks equivalent support; never mix compiler versions silently.
- **Target model:** One responsive H5 experience serves mobile and desktop browsers; the same product codebase also targets WeChat Mini Program and native iOS/Android/HarmonyOS NEXT builds. PC layout is intentional and content-responsive, not a stretched phone frame. A separate desktop/admin product is out of scope until product requirements justify it.
- **UI foundation:** Use uni-app built-in components and `uni-ui` only as cross-platform primitives where their behavior and visual output pass project acceptance checks. Build and own a Dawn UI layer for branded controls, layout patterns, feedback, and tokens. Do not combine competing full UI kits in the same product surface.
- **Application state:** Use Pinia for genuinely cross-page client state; keep ephemeral view state local and server state in repository/query services. Pinia is not a persistence or authorization boundary.
- **Routes:** `pages.json` and uni-app navigation APIs define platform routes. App code uses a typed navigation facade so feature code does not scatter raw route strings or platform-specific navigation calls.
- **Network:** A single typed `HttpClient` facade over the platform request adapter is the only allowed application HTTP entry point. Feature code calls repositories, never `uni.request` or a vendor HTTP client directly.
- **Platform differences:** Put native/API differences behind `shared/platform` adapters or isolated platform files. Use conditional compilation only at those adapter boundaries; business rules and primary page flows must not fork by platform without an approved product reason.

## Alternatives considered

1. **Separate React/Vue applications for each platform:** Rejected as the default because it duplicates product behavior and design-system integration. Revisit if capabilities or team ownership require distinct products.
2. **Taro + React:** A credible Mini Program/H5 option, but exact native iOS/Android/Harmony distribution and UI compatibility still need project-specific proof. Reconsider only through a time-boxed target-device comparison.
3. **Independent native apps plus responsive web:** Offers platform-native control, but increases implementation and design-system parity cost. Reconsider if measured UX/performance or platform requirements cannot be met by the selected baseline.

## Approval and validation gate

Before production scaffolding, the application architect and senior full-stack engineer must complete a time-boxed proof of concept for representative screens and APIs on PC/mobile H5, WeChat Mini Program, iOS, Android, and HarmonyOS NEXT. Validate Dawn UI tokens/typography, safe areas, route/navigation, request cancellation and timeout, accessibility semantics, native build/debug path, and CI reproducibility. Record exact tool versions, tested devices/runtimes, unsupported components/APIs, test evidence, and remediation cost.

The technical director approves the framework/toolchain decision; the product lead approves user-visible platform limitations. If any mandatory target fails or needs a materially different experience, keep this ADR proposed and present a revised ADR with alternatives and ownership/migration cost. A successful build on one target is not cross-platform approval.

## Consequences

- Shared domain rules, API contracts, visual tokens, and feature behavior have one primary implementation.
- Platform adapter boundaries and per-target build verification are mandatory; “write once” is not proof of behavior parity.
- Native plugin, push, permission, deep-link, keyboard, and system-navigation capabilities require target-specific verification and an explicit fallback.
- This is a proposed default, not an already-approved production dependency decision. Dependency versions and licensing still require review during bootstrap.

## Sources

- [uni-app supported platforms and conditional compilation](https://uniapp.dcloud.net.cn/tutorial/platform.html)
- [uni-app CLI and target build workflow](https://uniapp.dcloud.net.cn/quickstart-cli.html)
- [uni-ui overview and platform scope](https://uniapp.dcloud.net.cn/component/uniui/uni-ui.html)
- [uni.request API and compatibility notes](https://uniapp.dcloud.net.cn/api/request/request.html)
- [Vue 3 guide](https://vuejs.org/guide/introduction.html)
- [Pinia documentation](https://pinia.vuejs.org/)
