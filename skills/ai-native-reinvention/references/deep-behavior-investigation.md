# Deep behavior investigation: recover only what deserves to survive

**Use when:** important old functionality is opaque or missing source, a complex state/algorithm/format needs precise continuity, or an implementation/evaluation depends on a behavior not established by ordinary UI exploration and readable code.

The model decides whether the goal is **reimagine**, **understand and transform**, or **precise reconstruction**, potentially different per capability. Do not confuse reverse-engineering success with product value or enforce legacy parity by default.

## A working hypothesis before depth

Identify the smallest decisive unknown: e.g., a fee computation, timing rule, retry state, binary file format, edge case or hidden dependency. Find out whether a direct business redesign would make the unknown irrelevant. If so, skip reverse engineering.

When the behavior matters, pick the lightest effective evidence:
- Observed real example or test recording; compare ordinary inputs and exceptional cases.
- Existing readable implementation, integration tests or API trace.
- Only if these are insufficient, use **specialist engines**. See [specialist-engines.md](specialist-engines.md). REA has its own [official skill and docs](https://github.com/morluto/rea): install/use them when actually needed, not through invented commands in this skill.
- Sometimes a runtime instrumentation, binary analyzer or solver is more appropriate than a full REA setup.

## Evidence bundle, not a source-code brain dump

Capture for the exact question:
- User/business purpose, required compatibility scope, and why this behavior is worth retaining.
- Examined artifact and immutable identifier/version/hash, environment and authorized access.
- Input/output cases, states, external side effects, timing, errors, counterexamples and known unobserved paths.
- What the evidence **shows**, what is **inferred**, and what remains **unknown**.
- Any reconstructed algorithm as a behavioral specification or tests, not as a requirement to repeat the old architecture.

An independent model can challenge interpretation. It should receive the factual observations without being forced to read or copy every legacy implementation detail. This mirrors the useful part of Khazix's distillation and fresh-context handoff.

## Reconstruction with honest boundaries

- For strict compatibility, construct golden cases, differential comparisons, boundary/property tests and a fail/pass report. Pay attention to precision, locale, dates/time zones, ordering, idempotency, error semantics and external protocols.
- For a deliberately new business rule, write a **new acceptance oracle**; discrepancy with the old output may be intended, not a bug.
- Record which sampled cases and properties were checked; no result establishes 100% equivalence for arbitrary programs.
- Never copy licensed implementations merely because a reverse-engineering tool can expose them; respect authorization and licensing. Isolate production data and side effects.

## Different use across the two routes

- **Route A**: most relevant for opaque proprietary/binary functionality, costly regressions, required file/protocol compatibility and critical hidden rules.
- **Route B**: rarely relevant except when an authorized third-party tool involved in the manual work must be interoperated with; use observations and business interviews first.

Optional output: `assets/templates/DEEP-BEHAVIOR-EVIDENCE.md`. The agent may use a smaller note or runnable test instead if that conveys the same facts better.
