# Backend Architecture and Engineering Standards

- **Owner:** Technical director (policy); application and system architecture owners (technical review)
- **Audience:** System/application architects, backend and full-stack engineers, database owners, test engineers, security reviewers
- **Status:** Proposed team baseline; project-specific technology choices require approved ADRs
- **Scope:** Server-side application and system design, Java/Python/.NET/Go/Rust conventions, data access, messaging, APIs, performance, documentation, and tests
- **Assumptions / unknowns:** No backend product repository, deployment platform, workload profile, database vendor, broker, language, or framework has been selected in this standards workspace. This document does not approve any of them.
- **Acceptance:** A project ADR selects its stack and measurable NFRs; implementation follows this baseline or records a human-approved exception; tests and operational evidence are linked to acceptance criteria.
- **Risks:** Treating examples as approvals, premature microservices, unmeasured performance targets, unbounded retries, and incompatible schema/API changes.
- **Next action:** Technical director and application architecture owner review and accept/adapt this proposal before backend bootstrap.

## 1. Policy and decision model

This document defines language-independent controls first. Language, runtime, framework, database, broker, cache, deployment topology, and versions are selected per product/service through an ADR based on existing code, team capability, security support, operations, workload, and migration cost. Do not introduce all supported languages into one product by default. A language listed below is a supported profile, not a mandate.

Use the repository's existing formatter, compiler, static analyzer, test runner, dependency manager, and approved runtime version. Pin versions in the repository's normal lock/configuration mechanism. Consult current official documentation for version-sensitive APIs. A new language or framework profile must define equivalent build, formatting, lint, type/static analysis, error, concurrency, dependency, security, test, and support-lifecycle rules before production use.

Normative terms **MUST**, **MUST NOT**, **SHOULD**, and **MAY** indicate requirement strength. Any exception to a MUST requires a named human owner, rationale, compensating controls, expiry/review date, and approval; an agent cannot grant it.

## 2. System architecture

- Start with a modular monolith or the fewest deployable units that satisfy ownership, isolation, scaling, release, and availability needs. Split into services only for a documented independent boundary or measurable quality-attribute need; avoid a distributed monolith.
- Model business capabilities, bounded contexts, actors, trust boundaries, data ownership, external dependencies, deployment units, and failure domains. Name one accountable owner for each service and its data.
- A service owns its write model and schema. Other services use published APIs/events, not direct writes or undocumented reads of its tables. Shared infrastructure does not imply shared ownership.
- Define synchronous request/response and asynchronous event boundaries deliberately. Avoid dual writes; use an outbox/inbox or equivalent consistency mechanism when committing data and publishing/consuming messages must be coordinated.
- Select patterns only to solve an observed or accepted problem. CQRS, event sourcing, sagas, generic plugin systems, and distributed transactions require explicit trade-offs and operational evidence; they are not defaults.
- For every critical dependency, specify timeout, failure behavior, retry safety, circuit/back-pressure behavior where needed, degraded mode, observability, and recovery owner.

## 3. Application layering and modularity

Use dependency direction as the invariant; folder names can follow the repository. A practical default is:

1. **Transport / delivery adapters:** HTTP, RPC, CLI, scheduled jobs, and message handlers. Parse/validate boundary input, authenticate/authorize through approved controls, map transport contracts, and translate errors. No business rules or direct persistence logic.
2. **Application / use cases:** Orchestrate domain operations, authorization policy checks, transactions, ports, and side effects. Keep use cases explicit and testable.
3. **Domain:** Business rules, invariants, value objects, and domain events. Keep framework, transport, database, and vendor SDK types out unless a documented trade-off justifies coupling.
4. **Infrastructure adapters:** Database, cache, broker, filesystem, clock, and external API implementations behind owned interfaces/ports. Centralize framework/vendor wiring in a composition root.

- Dependencies point toward policy/domain code; do not allow cycles or imports into another module's private implementation.
- A module owns its public contract and data invariants. Expose a small API; keep persistence entities, generated clients, and internal DTOs private.
- Prefer cohesive feature/domain modules over technical-layer mega-packages. Do not create an interface for every class or a generic abstraction without at least two concrete needs or a justified test/seam requirement.
- Use design patterns as named solutions to a demonstrated variation or boundary: Adapter for vendor/transport seams, Strategy for real policy variation, and Decorator for composable cross-cutting behavior are examples, not required scaffolding. Prefer direct code when a pattern adds indirection without a concrete change/test need.
- Keep transaction boundaries in the application use case that owns the invariant. Do not hold database transactions open during slow network calls or user interaction.
- Separate API DTOs, persistence models, and domain types when their change lifecycles or semantics differ; do not add mapping layers mechanically for trivial CRUD.
- Configuration is validated at startup and injected through explicit settings. Secrets come from approved secret management, never source control, prompts, tests, or logs.

## 4. Language implementation profiles

These are idiomatic defaults, not exhaustive language laws. Existing repositories may retain an established consistent style. Automated formatters/linters enforce mechanical rules; human review focuses on semantics, boundaries, and risk.

| Language | Names and structure | Error, concurrency, and test rules |
|---|---|---|
| **Java** | Lowercase package segments; `UpperCamelCase` types; `lowerCamelCase` methods/fields; `UPPER_SNAKE_CASE` true constants. Keep packages aligned to domain/module boundaries. | Use explicit exception/result contracts; preserve causes; do not use exceptions for normal branching. Bound executor/task concurrency and propagate cancellation/deadlines where supported. Unit tests use the repository-approved JUnit-compatible runner; isolate external systems in integration tests. |
| **Python** | Follow PEP 8: `snake_case` modules/functions/variables, `CapWords` classes, `UPPER_SNAKE_CASE` constants. Add type hints at public/module boundaries and validate untrusted input at entry points. | Raise typed/domain-appropriate exceptions and translate them at adapters; do not use broad catch-and-continue. Use structured concurrency/async APIs consistently; do not block an async event loop. Use the existing `unittest`/pytest setup; fixtures must be isolated and deterministic. |
| **.NET (C# profile)** | Follow .NET conventions: `PascalCase` public types/members, `camelCase` locals/parameters, `I`-prefixed interfaces; use `Async` suffix for task-returning async methods. Follow nullable reference types and repository analyzer settings. F# or VB.NET requires a language-specific profile while retaining approved .NET runtime/security controls. | Prefer `CancellationToken` propagation for cancellable I/O and avoid `.Result`/`.Wait()` on async paths. Preserve exception context and map only at boundaries. Use the repository-approved xUnit/NUnit/MSTest setup with isolated fixtures. |
| **Go** | Use short lowercase package names; exported identifiers start uppercase and unexported identifiers lowercase; avoid package-name stutter. Keep packages focused and accept interfaces at consuming boundaries only when useful. | Return/wrap errors with context and use `errors.Is/As` where appropriate; do not panic for expected failures. Pass `context.Context` for request-scoped cancellation/deadlines; bound goroutines and close owned resources. Use `*_test.go` and the standard `testing` package; add race checks where concurrency risk warrants. |
| **Rust** | Follow Rust API naming: `snake_case` modules/functions/variables, `UpperCamelCase` types/traits, `SCREAMING_SNAKE_CASE` constants/statics. Respect ownership and visibility boundaries. | Use `Result` for expected failures; reserve panic for violated programmer invariants or unrecoverable conditions. Bound spawned tasks and propagate cancellation/shutdown. Use built-in unit/integration tests; keep unsafe code minimal, justified, and directly tested. |
| **Other backend language** | Add a reviewed language profile naming the authoritative style guide, package/module rules, public/private names, formatter, linter, and type/static-analysis expectations. | Define typed error mapping, async/cancellation/resource lifetime rules, dependency/security controls, test runner, deterministic test patterns, and CI commands equivalent to the profiles above. |

Framework examples (such as Spring Boot, FastAPI/Django, ASP.NET Core, Go `net/http`-based routers, Axum/Actix) are candidates only. Compare supported runtime versions, security posture, team experience, deployment/observability integrations, ecosystem health, and migration cost in an ADR; do not infer selection from this list.

## 5. Database and persistence

- Choose the data store from access patterns, consistency, query, scale, operational, compliance, and recovery requirements. A relational database is a common default for transactional business records, not an automatic fit for every workload.
- The service that owns a business invariant owns its writes and migrations. Define canonical ownership for each datum; avoid duplicate mutable sources of truth.
- Access persistence through an infrastructure adapter/repository or query component owned by the application module. Transport handlers and domain objects do not open connections or issue SQL. Avoid a generic repository wrapper that hides necessary database semantics.
- Bind parameters; never build SQL by concatenating untrusted values. Apply least-privilege database identities, bounded pools, query/transaction timeouts, and safe parameter/PII logging.
- Keep transactions short and explicit. Document isolation/locking assumptions for invariants, concurrent updates, retries, and idempotency. Do not assume ORM behavior removes N+1, full-table scans, lock contention, or query-plan risk.
- Model keys, nullability, constraints, uniqueness, indexes, retention, tenant isolation, and deletion semantics intentionally. Use UTC instants for timestamps; define domain timezone separately. Use exact decimal representations for money and explicit units/ranges for numeric measures.
- Normalize relational write models enough to protect invariants and prevent update anomalies; denormalize only for a measured read/performance need with explicit source-of-truth, refresh/invalidation, and repair strategy. Soft delete is a domain/retention decision, not a universal default.
- Every schema change is versioned, reviewed, and reproducible. Production changes use expand → migrate/backfill → contract where rolling compatibility is required; backfills are restartable, bounded, observable, and safe to resume. Test migration from the actual supported prior schema and define rollback/forward-fix limits.
- Use pagination with stable ordering; use keyset/cursor pagination for large or changing datasets when justified. Bound result sizes and batch operations.
- Domain logic owns transaction semantics. Do not hold a DB transaction open while calling remote services; use an outbox/saga/compensation model when cross-boundary consistency requires it.

## 6. Cache policy

- Cache is an optimization, never the sole source of truth for durable business data, authorization, consent, or financial state.
- Document cache key ownership, value schema, sensitivity, TTL/expiry, maximum size, invalidation/update strategy, consistency expectations, and behavior on cache miss/outage before adding a cache.
- Prefer cache-aside for read-through application caching unless a measured workload or platform contract warrants another policy. Prevent stampedes with bounded single-flight/locking or jittered refresh where appropriate; avoid synchronized unbounded retries.
- Keep cached values versioned/serializable and compatible across rolling deploys. Bound memory, entry size, and cardinality; avoid user-controlled unbounded keys.
- Do not cache secrets, credentials, sensitive personal data, tenant-specific data, or authorization results without explicit security/privacy review, isolation guarantees, retention, and invalidation proof.
- Test stale, missing, corrupted, expired, and unavailable cache behavior. Correctness must recover from cache loss or flush.

## 7. Messaging and asynchronous work

- Distinguish domain events (internal facts) from integration events (versioned external contracts); publish only the minimum required data.
- Assume delivery may be repeated unless the selected broker contract proves otherwise. Consumers must be idempotent using stable message/event IDs or an equivalent deduplication strategy.
- Use transactional outbox/inbox or an equivalent documented mechanism when database commit and message delivery must not diverge. Do not rely on an uncoordinated database-plus-broker dual write.
- Define schema/version compatibility, partition/order key, acknowledgement point, visibility/lease behavior, maximum payload, retention, retry schedule, backoff/jitter, poison-message handling, DLQ owner, replay procedure, and alert thresholds.
- Retry only transient and safe operations, with bounded attempts and total time. Never retry validation, authorization, or permanent contract errors blindly. Prevent retry storms and duplicate side effects.
- Propagate trace/correlation and causation IDs; avoid sensitive payloads in logs. Define cancellation, shutdown draining, concurrency limits, back-pressure, and lost-worker recovery.
- Treat user notifications as a delivery workflow, not as the domain event itself: check consent/preferences and urgency policy, use a provider adapter, deduplicate sends, record provider acknowledgement/status, and define bounded retry/fallback and privacy-safe payloads. Never claim delivery from queue acceptance alone.
- Tests cover duplicate delivery, out-of-order delivery if possible, consumer restart, transient/permanent failure, poison messages, schema evolution, and replay safety at the appropriate integration level.

## 8. API and error contracts

- Define consumer, owner, authentication/authorization, resource semantics, validation, compatibility, and deprecation policy before implementation. Publish a machine-readable contract such as OpenAPI for HTTP APIs or the equivalent schema for RPC/events.
- Keep transport contracts separate from persistence schema. Validate syntax and business constraints server-side; authorize every object/action at the owning boundary.
- Use stable resource-oriented semantics and explicit pagination/filter/sort limits. Do not expose internal stack traces, SQL, provider errors, or secrets.
- Use one shared error envelope per interface. For HTTP APIs, Problem Details (RFC 9457) is the default candidate unless a compatible existing contract requires another format. Include stable machine-readable type/code, safe human-readable detail, and trace/correlation ID; do not make clients parse prose.
- Version only where compatibility strategy needs it; prefer additive changes, tolerant readers, deprecation windows, and contract tests. Breaking changes require an approved migration and consumer inventory.
- Set request deadlines and response-size limits. Apply idempotency keys to retryable non-idempotent commands where duplicate execution would cause harm. Use conditional requests/ETags where concurrency semantics require them.
- Authentication establishes identity; authorization is checked at the server-side owner boundary. Never rely on client-supplied tenant/user ownership without verification.

## 9. Performance, reliability, and operations

No universal latency or throughput number is approved in this workspace. Before implementation/release, the service owner records a measurable workload profile and SLOs: request/message mix, payload sizes, concurrency, peak/burst, data volume, p50/p95/p99 latency where meaningful, throughput, availability/error rate, resource ceilings, and recovery objectives. Product and operations owners approve user-visible objectives.

- Establish budgets per critical journey/API/job from product needs and dependency latency; state measurement point, percentile, environment, load shape, and error treatment.
- Benchmark representative data and realistic concurrency before and after performance-sensitive changes. Record hardware/runtime/build/configuration, dataset, command, repetitions, warm/cold state, result, and uncertainty. Do not cite synthetic microbenchmarks as production SLO evidence.
- Profile before optimizing. Inspect query plans, allocations, queue lag, saturation, contention, memory, and tail latency. Add indexes only with query evidence and write/storage cost considered.
- Bound every queue, pool, body, batch, concurrency, retry, timeout, and cache. Use load shedding/back-pressure where overload could cascade.
- Design health/readiness separately; expose actionable metrics, structured redacted logs, traces, and alerts tied to user/service objectives. Keep high-cardinality and personal data out of metric labels.
- Define graceful shutdown, deployment compatibility, startup/config validation, secrets rotation, backup/restore, RPO/RTO, rollback/forward-fix, and on-call ownership.
- Verify resiliency under dependency timeout, partial outage, exhausted pool, full queue, cache miss/outage, DB failover, and worker restart as applicable.

## 10. Names, file headers, and comments

- Names describe domain intent and units; avoid ambiguous abbreviations, boolean names that hide meaning, misleading “manager/helper/util” buckets, and names that encode transient implementation details.
- Prefer explicit names such as `timeout_seconds`, `amount_minor_units`, or `created_at_utc` where the unit/time semantics are not otherwise unambiguous. Avoid duplicating type information in names when the language provides it.
- Do not add a per-file author, AI-agent, generation-model, or timestamp signature by default. Prefer repository history and CODEOWNERS for ownership. Add SPDX/license headers only when legal policy requires them and the exact identifier/format is approved.
- Generated files carry the generator's standard marker and are not hand-edited; document the regeneration command and source. Binary artifact/code signing is a release/supply-chain control, not a source-code comment/header, and is governed separately.
- Comments explain why, invariants, non-obvious trade-offs, safety constraints, and public API semantics—not what the next line plainly does. Keep public docs synchronized with behavior; delete stale comments.
- Document concurrency, units, ordering, idempotency, ownership, failure, and security assumptions at the boundary where a future maintainer needs them. Use the language's doc-comment format for public APIs.
- TODO/FIXME requires owner or issue reference and a removal/expiry condition. Never put secrets, PII, credentials, or exploitable operational details in comments.

## 11. Unit testing and verification

- Derive tests from acceptance criteria and risk, not from implementation line count. Keep unit tests fast, isolated, deterministic, and focused on one observable behavior.
- Unit-test domain rules and use-case decisions without live databases, brokers, clocks, network, or sleeps. Inject clocks/IDs/randomness where determinism matters; use fakes for owned ports, not a mock for every internal call.
- Cover equivalence classes, boundaries, invalid input, authorization outcomes, concurrency/invariants where feasible, and error mapping. Assert externally meaningful results, state, and interactions; avoid brittle private-method tests.
- Integration tests verify real adapter contracts against an isolated, version-pinned dependency/container or approved test service. Contract tests verify producer/consumer compatibility. End-to-end tests cover a small set of critical journeys, not every branch.
- Every test controls setup/cleanup and owns its data; tests must be parallel-safe and leave no shared mutable state. No hidden network calls or production credentials.
- Test migrations from the supported previous schema; test consumer duplicate/retry/replay semantics; test cache outage/freshness policies where relevant.
- Run formatter, linter/static analysis, unit suite, relevant integration/contract suite, dependency/security checks, and targeted performance checks according to risk. Capture exact commands, runtime/tool versions, environment, results, skips/flakes, and residual unknowns.
- Do not impose a blanket coverage percentage as proof of quality. Set thresholds only if the project approves them; require meaningful assertions for critical business/security paths.
- Report checks as passed, failed, blocked, flaky, or not run. Passing evidence is scoped to the commit/configuration/environment actually tested.

## 12. Delivery and review checklist

- [ ] ADR records runtime/language/framework/versions, deployment and data ownership, alternatives, approvers, and review triggers.
- [ ] System and module boundaries, dependencies, trust/data flows, contracts, and failure behavior are reviewable.
- [ ] API/event/schema compatibility and migration/rollback plans are testable.
- [ ] Database/cache/message semantics, privacy, authorization, and resource bounds are explicit.
- [ ] Performance workload and SLO acceptance are measurable; evidence exists or is blocked with an owner/recovery action.
- [ ] Security/privacy, operational dashboards/alerts, backup/recovery, and on-call ownership are addressed.
- [ ] Tests map to acceptance/risk and actual tool commands/results are recorded.
- [ ] Human owners review the design and authorize exceptions/releases; agents do not approve their own work.

## References

These are primary references for the cited language conventions and API/security topics. Use the edition applicable to the service's approved runtime and record version-sensitive choices in its ADR; references do not approve a framework or replace security review.

- [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html)
- [Python PEP 8](https://peps.python.org/pep-0008/)
- [Microsoft C# coding conventions](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions)
- [Effective Go](https://go.dev/doc/effective_go) and [Go Code Review Comments](https://go.dev/wiki/CodeReviewComments)
- [Rust API Guidelines: Naming](https://rust-lang.github.io/api-guidelines/naming.html)
- [IETF RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
