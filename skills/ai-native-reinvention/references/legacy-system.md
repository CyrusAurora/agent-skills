# Route A: Legacy software → AI-native reinvention

**Use when:** an existing system, web/mobile UI, source tree, API, data store, or deployment exists and the user wants to replace or reinvent it. This route is about gathering reality, **not** feature-parity as the default.

## What to discover

- **Mission and environment:** what business outcome users actually seek; stakeholders, real constraints, operating scale, cost, deadlines, integrations, permissions, and critical commitments.
- **UI evidence:** accessible roles; screen inventory; navigation; controls; form rules; meaningful states (empty, error, loading, success, permission denied); cross-screen journeys; exports/imports; responsiveness and accessibility. Screenshots alone do not establish behavior.
- **Behavior:** sample inputs and outputs, exception handling, retries, approvals, workarounds, scheduled/background actions, API side effects, external channels, latency and failure cases.
- **Implementation evidence if accessible:** routes, modules, schemas, dependencies, domain rules, queues, jobs, external consumers, secrets boundaries, event flow, tests, operational logs, deployment constraints and data quality.
- **User evidence:** actual user jobs, complaints, handoffs, shadow workflows and outcomes. Distinguish observable needs from legacy design choices.

For opaque or binary-only components whose *specific behavior* is valuable, use [deep-behavior-investigation.md](deep-behavior-investigation.md) and the optional engines indexed in [specialist-engines.md](specialist-engines.md). Do not reverse engineer every component by default.

## Distill, don't copy

One approach that works (see [source-notes.md](source-notes.md)): study the old code and distill it into a decoupled capability document and handoff, with alternative models reviewing the material; a fresh builder can implement the new solution without mechanically inheriting implementation structure. Independent comparison, test execution and operational review matter **when old behavior is a useful baseline**.

Adapt this to zero-based business reinvention:

1. Investigate *what happens*, *who needs the result*, and *what evidence supports it*; don't just copy screens or classes.
2. Produce a **Legacy Dossier** and a separate **Reality vs Opportunity** section. Label claims `observed`, `documented`, `inferred`, `unknown` and include accessible source pointers / reproductions and date or revision.
3. Identify contractual obligations, required external integrations, data semantics, regulatory commitments and must-not-break outcomes. Separate them from inefficient historical practices, known bugs and unconfirmed folklore.
4. Give an inventor/architect the mission and evidence, not automatically a copy of the source tree. Isolation is a useful *anti-anchoring technique*, not a ban on investigating legacy code where required for migration or defect analysis.
5. Allow the inventor to delete/reimagine any nonessential feature. Evaluate new business outcomes; compare old vs new behavior selectively for contractual or migration-critical equivalence only.
6. If a builder needs a fresh handoff, supply new goals, decisions, relevant evidence, access constraints, objective acceptance and next intent. Do not leak secrets or reproduce unsupported assumptions.

## Evidence completeness, not page-count completeness

A thorough page inventory can still omit authentication, role permissions, data transformations, integration consumers, scheduled jobs, month-end tasks and rare exceptions. Conversely a simple app may need only a small number of tests and observations. Ask: **What undiscovered fact could reverse this reinvention or make cutover unsafe?** Prioritize that gap.

## Why this is not a legacy rewrite SOP

- `AS-IS`: reality as supported by evidence.
- `TO-BE`: unconstrained business and product invention, except for genuine external commitments and authorization boundaries.
- `TRANSITION`: temporary coexistence, data movement, user retraining, rollback and retirement where needed.

These are different truth sets. The old system's many screens are not the target system's requirements. If the best result is no conventional application, propose that.

**Useful output if warranted:** copy `assets/templates/LEGACY-DOSSIER.md`; for capture/repro coverage add `assets/templates/BEHAVIOR-EVIDENCE.md`; for transfer use `assets/templates/HANDOFF.md`. No universal requirement to fill every field.

## Evidence firewall between the old and invented systems

A useful handoff separates (1) **AS-IS verified facts** with sources, (2) **real-world commitments** that may constrain the transition, and (3) **TO-BE hypotheses** which should be invented afresh. If a fresh-context inventor is used, start with the mission and evidence dossier, not copied legacy implementation paths or old UI screenshots as mandatory design. An auditor or migration specialist may inspect both implementations. The builder may inspect old code *when a specific justified integration, data mapping or defect question requires it*. This is a contamination-control option, not an artificial prohibition on useful evidence.

Before marking investigation sufficient, ask which **critical unseen path** might change the decision (permissions, scheduled jobs, month-end states, long-running work, irreversible effects or hidden external consumers). 'All pages inspected' does not mean full business understanding. When the new solution deliberately changes a rule, write a new acceptance condition rather than forcing old output parity.
