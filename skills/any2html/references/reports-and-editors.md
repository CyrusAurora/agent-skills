# Reports and custom editors

## O1 — Weekly status

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/11-status-report.html
- **Reusable template:** Based on `{{time range and evidence}}`, create a concise HTML status report covering shipped work, carryover, blockers, next priorities, and only the metrics actually present in the evidence for `{{audience}}`.
- **Build:** Lead with status and decisions. Use charts only for real, comparable measures with units and time windows. Link work items and make carryover ownership explicit; show “not available” instead of manufacturing a metric.

## O2 — Incident timeline

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/12-incident-report.html
- **Reusable template:** Based on `{{logs, incident notes, and tickets}}`, create an HTML incident report with a TL;DR, impact, evidence-backed timeline, trigger, root cause, contributing factors, recovery, and follow-up actions with owners/status when known.
- **Build:** Preserve timestamps and quote only relevant log excerpts. Separate root cause from trigger and symptoms. Mark unknowns and unassigned actions instead of filling gaps.

## X1 — Ticket triage board

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/18-editor-triage-board.html
- **Reusable template:** Create a single-file HTML triage board for `{{items}}` across `{{decision columns}}`. Pre-sort only where evidence supports it, allow drag-and-drop and keyboard movement, and export the final ordering with a short rationale.
- **Build:** Preserve stable item IDs and source links, support reset, expose counts, and require a copy/export control because the user changes ordering.

## X2 — Feature flag or structured-config editor

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/19-editor-feature-flags.html
- **Reusable template:** Turn `{{JSON/YAML/config}}` into a constrained HTML editor grouped by domain. Show dependencies and validation warnings, preserve types, and export either the changed keys or the complete updated data.
- **Build:** Never write back to the source file unless explicitly requested. Keep the original state immutable for diffing, prevent impossible states where appropriate, explain dependencies, and require diff/full-data export.

## X3 — Prompt tuner

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/20-editor-prompt-tuner.html
- **Reusable template:** Create a split HTML editor for `{{prompt/template/copy}}`: editable source with highlighted variables on the left, representative example inputs and live rendered results on the right, useful counts, reset, and one-click copy.
- **Build:** Use real examples supplied by the user or label synthetic examples. Update previews locally, make variable substitution rules explicit, and require copy/export because the page changes the prompt. Label token counts as estimates unless an exact tokenizer is available.

## Export rule

Custom editing interfaces need an export loop: after the user manipulates the temporary UI, they need a “copy as JSON,” “copy as prompt,” or equivalent control to bring the result back into the AI conversation or codebase. Apply this rule to X1–X3 and to other stateful tuning/annotation pages. Do not generalize it to static reading artifacts.
