# Frontend Architecture and Component Standards

## Delivery record

- Owner: Technical director for the baseline; application architect for the living standard
- Audience: Product, design, architecture, frontend/full-stack engineering, and test engineering
- Status: Baseline proposed in [ADR-001](./decisions/ADR-001-frontend-stack.md); target-platform proof and human approval are still required
- Scope: Responsive H5/PC, WeChat Mini Program, iOS, Android, and HarmonyOS NEXT clients for the consumer product
- Assumptions and unknowns: No shipped frontend codebase exists in this workspace. Actual API contracts, authentication model, push provider, supported OS/browser versions, service-level objectives, and device support matrix must be decided by their accountable owners.
- Acceptance: ADR approved after target proof; architecture, design, error/network, accessibility, and test gates below are met or explicitly blocked with an owner and recovery action
- Risks: Cross-platform APIs and third-party components vary by compiler/runtime version; do not infer support from a generic platform matrix
- Next action: Application architect and senior full-stack engineer run the proof of concept; technical director and product lead review the ADR

## 1. Selected frontend baseline

Adopt the proposed baseline in [ADR-001](./decisions/ADR-001-frontend-stack.md): Vue 3 Composition API, TypeScript strict mode, uni-app Vue 3 mode and the Vite CLI workflow, with uni-ui as a primitive library and a product-owned Dawn UI component layer. Use Pinia only for cross-page client state. The same H5 product serves mobile and desktop browsers; platform builds remain independently verified. Pin exact versions only after the proof of concept and approval.

Do not silently substitute Vue 2, a second UI kit, a second router, direct platform calls in features, or an unreviewed networking/state library. Any change to framework, compiler, UI foundation, routing, state, or network transport requires an ADR update and compatibility evidence.

### Toolchain and target boundaries

- Keep `package.json`, lockfile, compiler packages, Node and package-manager versions, environment definitions, and build scripts reviewable and pinned. Do not commit credentials or environment-specific secrets.
- Use one documented compiler/toolchain version per release candidate. If native packaging or device debugging requires HBuilderX, pin the supported version and document how it aligns with the CLI compiler; do not assume the latest editor and project compiler are interchangeable.
- Produce distinct build artifacts and verification evidence for web/H5, WeChat, iOS, Android, and HarmonyOS NEXT. A platform's presence in a framework's compatibility table is only a candidate, not product acceptance.
- Maintain a capability matrix: API/component, H5, WeChat, iOS, Android, HarmonyOS NEXT, minimum tested version, fallback, owner, and evidence link. Mark unknown cells `unknown`, not supported.
- Gate external links, native plugins, permissions, push, local storage, file access, and deep links behind platform adapters and security/privacy review.

## 2. Layering and dependency direction

Keep framework entry points thin. One possible source structure (adapt names to the approved CLI template without moving required framework files) is:

```text
src/
  app/          app bootstrap, route registration, global providers, error boundary
  pages/        route-level composition; no reusable domain policy
  widgets/      composed cross-feature screen sections
  features/     user actions and use cases, with feature-specific UI/state
  entities/     domain types, invariants, repository interfaces
  shared/
    ui/         Dawn UI and accessible shared primitives
    api/        HttpClient, transport, response decoding, API error mapping
    platform/   navigation, storage, permissions, notifications, telemetry adapters
    lib/        pure utilities, validation, formatting, error types
    config/     typed public runtime configuration (never secrets)
```

Dependency direction is `pages → widgets/features → entities/shared contracts`; infrastructure implements domain-facing interfaces. `shared` must not import `pages`, `features` must not import other feature internals, and business/domain modules must not import Vue, uni-app globals, UI libraries, or platform SDKs. Cross-feature behavior goes through an explicit public feature API or a domain/application service, not deep file imports.

Responsibility rules:

- **Pages:** own route parameters, screen composition, page lifecycle, and screen-level loading/empty/error states; delegate business operations.
- **Features:** own a user action from intent to completion, local interaction state, field validation presentation, and calls to application/domain services.
- **Widgets:** compose approved features/entities into reusable, meaningful screen regions; do not become arbitrary layout junk drawers.
- **Entities/domain:** own names, types, business invariants, and mapping rules independent of UI/runtime.
- **Shared UI:** own reusable presentation and interaction primitives with documented props, events, slots, states, accessibility semantics, responsive behavior, and token use.
- **Platform adapters:** own native API differences, permission flows, route/storage/notification behavior, and typed fallbacks. No app feature imports a platform global directly.

## 3. UI system and component contracts

`docs/design-system.md` is canonical for Dawn Staircase. Production components consume the same token names/values via one generated or verified source; never copy token values into each page. The proposed Dawn UI layer wraps platform primitives, preserves brand behavior, and avoids pretending that a component is cross-platform before testing it on all mandatory targets.

Every shared component documents purpose/owner/avoid-use cases; typed inputs/events/slots and state ownership; variants and states; keyboard/focus and screen-reader semantics on web; accessible name/role/state on native; responsive and safe-area behavior; minimum 44px targets; measured contrast; platform support evidence; tests and limitations.
Use [`templates/frontend-component-contract.md`](../templates/frontend-component-contract.md) when a reusable component needs a reviewable cross-role handoff.

Component hierarchy:

1. **Primitives:** buttons, text/input, icon, surface, divider, progress, dialog/sheet. Use native accessible primitives or `uni-ui` when they pass the contract.
2. **Dawn components:** branded controls, step/progress motifs, badges, cards, feedback containers, tabs and empty/loading states, built on tokens and primitives.
3. **Feature components:** domain-specific compositions with explicit ownership; do not promote to shared UI solely because they appear twice.
4. **Page compositions:** arrange features and widgets, not bespoke one-off controls that bypass shared behavior.

Use the approved icon set as inline/vector assets; do not use emoji as icons. Decorative SVG is hidden from assistive technology; actionable icons have accessible names. Design-system motif and motion honor reduced-motion preferences. Avoid strong/continuous motion, flashing, or success animation as the sole status signal.

## 4. Responsive and platform presentation

- Mobile design baseline remains 390×844, with real device safe areas, WeChat top-right capsule reservation, status/navigation chrome, keyboard, orientation, and bottom inset considered.
- Use content-driven responsive breakpoints documented in the design source; provide a distinct desktop composition with readable max-widths and intentional navigation, not a phone mockup scaled up.
- Keep one primary action per screen; preserve focus order and avoid sticky/fixed controls covering content, system UI, or the software keyboard.
- Test viewport zoom/reflow, dynamic text sizing, long Chinese strings, validation, offline, loading, empty, success, and error states.
- Do not show a fake status bar or native bottom tab in production H5 unless it is an intentional product navigation element. Prototype-only phone frames belong to the standalone HTML deliverable contract in `docs/design-system.md`.

## 5. State, routing, and persistence

- Keep state at the narrowest owner: component-local for ephemeral UI; feature store/composable for a feature flow; Pinia for cross-page client state; repository/query service for remote data.
- Treat server data as asynchronously refreshed and potentially stale. Define cache lifetime/invalidation per resource. Do not mirror the same server entity in several independent stores.
- Never put authorization decisions in client state. The server remains authoritative. Never persist access tokens, secrets, or sensitive profile data in unreviewed local storage.
- Routes are declared in the platform route manifest and accessed through a typed navigation facade. Validate route params at entry; treat deep links as untrusted input; handle missing, expired, and unauthorized destinations safely.
- Persistence must define data classification, retention, encryption/platform protection, logout cleanup, offline behavior, schema migration, and recovery. Obtain privacy/security review before persisting sensitive data.

## 6. Unified network access

The only allowed path is `feature/use case → repository → HttpClient → platform transport adapter`. Components and page lifecycle hooks do not call HTTP directly. Use one API contract and normalized error model; platform-specific transport details stay in the adapter.

### Request and response contract

- A typed request includes method, path, query/body types, deadline, cancellation where supported, auth requirement, idempotency classification, and a safe request/correlation ID.
- Resolve base URLs from validated environment configuration. Allow only approved schemes/origins; reject malformed paths and never accept arbitrary caller-provided hosts from page input.
- Apply authentication in one interceptor/adapter. Refresh is single-flight; on expiry, preserve/restore a user action only when safe, otherwise route to sign-in. Never log tokens, cookies, secrets, full sensitive bodies, or unredacted personal data.
- Decode transport response and API envelope separately. Validate untrusted response shape at the boundary. Preserve status, stable backend error code, request ID, and retryability without exposing raw server messages as user copy.
- Support bounded request deadlines, cancellation on page/task teardown, and explicit offline/timeout states. A timeout is not proof that a mutation failed; use idempotency keys or server reconciliation before retrying non-idempotent operations.
- Retry only transient failures for safe/idempotent operations, with bounded exponential backoff and jitter; respect server retry hints when defined. Never retry auth/validation/business failures blindly. Avoid retry storms and duplicate writes.
- Pagination, uploads, downloads, streaming, and large payloads need separate contracts and per-platform support tests; don't assume `uni.request` behaves identically on every target.

### Error taxonomy

Normalize errors into typed categories: `validation`, `business`, `unauthenticated`, `forbidden`, `not-found`, `conflict`, `rate-limited`, `server`, `network`, `timeout`, `cancelled`, `decode`, and `unknown`. Preserve a stable machine code and correlation ID. Human copy comes from approved localized/product copy, not raw exceptions or backend internals.

Handling ownership:

- Field validation is shown beside the field and announced accessibly.
- Expected business outcomes are handled by the feature/use case, with next action and recovery path.
- Page-load failures are page-level and persistent until recovered/dismissed; provide retry only when retry is safe.
- Auth/session expiry is handled once at the app boundary; prevent cascaded duplicate dialogs.
- Unknown failures reach the global boundary for sanitized telemetry and a safe generic recovery experience. Global handlers observe/report, but do not swallow errors silently.
- Cancellation is not presented as an error. Empty `catch` blocks and success-shaped fallbacks are prohibited unless explicitly justified and tested.

## 7. User feedback, reminders, and notifications

Use a single feedback service/interface so feature code describes intent and the platform adapter chooses presentation. Do not call raw platform toast/modal APIs from arbitrary components.

| Mechanism | Use | Rules |
|---|---|---|
| Inline helper/validation | Local instruction or field error | Persistent while relevant; associate programmatically with input; do not rely on color only |
| Page banner/state panel | Recoverable page/network/business failure | Include cause at user level, safe action, and retry only if safe; remains visible until resolved |
| Toast/snackbar | Brief, non-critical acknowledgement | One at a time; short, deduplicated; never the only evidence for a critical action or important error |
| Dialog | Destructive, contractual, irreversible, or blocking decision | Explain consequence, offer explicit cancel/confirm, move focus correctly, no coercive default; indigo/gold is visual treatment, never substitute for informed consent |
| In-app notification center | Durable, revisitable product notices | Persist read/unread and expiry semantics server-side; link to a safe destination; allow users to manage preferences where applicable |
| OS push/local notification | Time-sensitive reminder or explicit product notification | Separate permission request from first launch; explain value, respect opt-in/opt-out and quiet hours/timezone; minimize lock-screen sensitive content; validate deep links; provide in-app fallback and delivery observability |

Product habit reminders are supportive, configurable, and non-shaming. Respect the user-set schedule, quiet hours, frequency caps, timezone changes, pause/cancel state, and consent. Never use push as a substitute for in-app task state or as pressure to accept a contract. Important outcomes must be reflected in durable UI/server state, not just a transient alert.

## 8. Security, privacy, and telemetry

- Treat URL parameters, deep links, clipboard, storage, API data, and platform bridge messages as untrusted; validate and encode at trust boundaries.
- Use least privilege for permissions; explain purpose before permission prompts where platform policy permits; support denied/revoked states.
- Prevent XSS/injection: avoid unsafe HTML rendering; sanitize approved rich text; do not put untrusted data into HTML, styles, or navigation targets.
- Telemetry is structured, sampled where appropriate, and redacted. Record error category/code, app/build/platform, and correlation ID; exclude secrets, tokens, raw content, and sensitive identifiers unless approved and minimized.
- Check dependencies, licenses, provenance, update policy, and platform artifacts. Security-sensitive changes require `security-privacy-review` and a threat/data-flow update.

## 9. Frontend verification and release matrix

For each change, derive checks from risk and changed targets. Minimum checks where applicable:

- Static: format, lint, type-check, forbidden-import/direct-network-call checks, dependency/license scan.
- Unit/component: domain rules, API error mapping, feedback deduplication, component states, keyboard/accessibility semantics.
- Contract/integration: request headers/body/timeout/cancel, auth refresh single-flight, response decoding, repository mapping, backend error fixtures.
- Build: every affected target; mandatory release candidate matrix includes H5 desktop/mobile, WeChat Mini Program, iOS, Android, and HarmonyOS NEXT.
- End-to-end: primary journeys plus one failure/recovery journey per risk area on representative simulator/real device; record exact environment and gaps.
- Accessibility/visual: keyboard/focus, accessible names/states, contrast, zoom/text scaling, safe areas, touch targets, reduced motion, and visual regressions on representative sizes.
- Performance: agreed startup/interaction/network budgets; measure on named lower-tier devices and throttle conditions; do not invent budgets or claim unmeasured results.

No single compiler build, mocked test, screenshot, or AI self-review proves cross-platform parity. Missing target/device evidence is `blocked` with an owner and recovery action, not silently `passed`.

## 10. Handoff and decision record

Every frontend design/implementation handoff includes owner, audience, status, scope, assumptions/unknowns, acceptance criteria, platform/component matrix, error/feedback states, accessibility and responsive behavior, verification commands/results, risks, and the next human decision. Record framework/tooling, dependency, API, state ownership, notification, and platform-boundary decisions in ADRs. Technical director approves architecture/toolchain exceptions; product lead approves user-visible trade-offs; security/privacy owner approves material data/permission changes.
