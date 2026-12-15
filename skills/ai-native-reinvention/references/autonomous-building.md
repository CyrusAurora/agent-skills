# Autonomous building from an agent-native mission

If the user can describe only a vague ambition, combine this with [goal-to-usable-product.md](goal-to-usable-product.md): the model is responsible for moving from an understandable goal to a runnable, user-testable vertical result. To examine critical opaque legacy behavior, read [deep-behavior-investigation.md](deep-behavior-investigation.md). Do not invent a specialist tool where the current harness lacks access; see [specialist-engines.md](specialist-engines.md).

Use during actual implementation, system construction, integration, refactoring, debugging or completing partially delivered work. This is a **quality reference**, not a micromanaging coding tutorial.

## Builder's responsibility

Understand the mission, existing evidence, authoritative decisions, available tools, current repository/build state and authorized scope. Choose a technically coherent approach and make a **working outcome**, not a decorative demo.

- Build end-to-end slices where possible; connect real tools, state and business effects before polishing every page.
- Give agent-facing capabilities useful names, typed schemas, clear failure reports and observability. Avoid burying business decisions in opaque prompt strings.
- Use proven ecosystem primitives instead of reimplementing authentication, migrations, job processing, observability or sandboxing without reason.
- Use tests, type checks, linters, schema checks, runtime probes and representative examples appropriate to the changes; do not declare success from code generation alone.
- For high-risk code, use deterministic checks and independent review. For uncertain architecture, an exploratory spike may precede code-quality polish.
- Keep changes understandable to the next agent: small enough ownership boundaries, useful commits when permitted, intent-based summaries and references to code/test evidence.

## When legacy replacement is involved

Fresh new-system development may intentionally avoid reading old implementation to reduce anchoring. **But** migration, integration, security audit and data-compatibility tasks may require access to old code. Keep factual legacy evidence separate from new design decisions, not inaccessible by dogma.

## When no system existed

Do not build a full ERP merely because spreadsheets were used. Implement the narrowest useful agent capability, tool environment, outcome tracking, and interface (possibly no UI) that can validate the new business model. Expand only after real use justifies it.

## Debugging and revision

Prefer reproducible failing evidence → localized hypothesis → instrumentation → correction → regression evidence. If the requirement itself is wrong, return to the mission and challenge it instead of patching a misguided design forever.

## Finish conditions

Report implemented scope, runnable entry points, dependencies/configuration, verification actually run, real-world limits, unresolved defects, changes requiring authorization and the remaining path to business outcome. `NOT TESTED` is different from `PASSED`.

See `evaluation-and-review.md` for independent evaluation and `migration.md` for deployment/cutover. `assets/templates/BUILD-DELIVERY.md` can help when transferring to operators.

## Reality-aligned implementation contract

Before elaborate coding, choose an outcome that can be demonstrated end to end under the current access/authorization. The first usable vertical may expose a single business action—not a full traditional app. Once the slice works, verify an external state or user result independently of the model. Expand along validated opportunity and actual dependencies; do not polish secondary features while the primary user job is blocked by absent data or permissions.

For bigger changes, preserve integration evidence, code revision and any important irreversible decisions so another harness can resume. If the user only asked for an architecture discussion, do not independently deploy code or modify a system merely because this Skill supports building.
