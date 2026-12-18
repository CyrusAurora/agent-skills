# HTML report

## Design

Use a supplied design system when available. Lead with the decision and its strongest evidence. Use a consistent type scale, aligned numbers, explicit units and restrained emphasis. Adapt `assets/report-shell.html` or use a self-contained equivalent with keyboard access, focus, narrow layout, print styles and reduced motion. Remove the comparison block and its script references when periods are unavailable. A missing baseline must never display as zero.

## Structure

Keep only the sections the analysis supports:

1. **Summary:** the result, what changed, and the first action to take and why.
2. **Volume and trend:** totals for the compared periods, absolute and percentage change, scope and exclusions.
3. **Top drivers:** Pareto chart and table; the vital few.
4. **Root causes:** per driver, the cause chain, evidence and its strength, the owner.
5. **Speed and SLA:** resolution and first-response medians and p90, breaches by priority and category, backlog.
6. **Quality:** CSAT and response rate, repeat contacts, reopens.
7. **Deflection:** candidates with volume, signals and the proposed article or self-service flow.
8. **Action plan:** lever, owner, expected reduction and basis, metric, guardrail, review date.
9. **Method and data:** sources, period, timezone, field mapping, exclusions with counts, definitions, skipped analyses and why.

## Navigation

For long reports only, offer a table of contents on desktop with every section and useful subsection. Use stable IDs and normal anchor links so navigation works without JavaScript, and mark the current item with `aria-current="location"`. Below the desktop breakpoint, switch to a collapsible top menu with 44px touch targets that closes after selection. Hide navigation when printing.

## Drill-down

Explain each consequential figure with its definition, period, exclusions and denominator. For a shared file default to safe aggregate counts and methodology. Strip raw ticket arrays, private keys, text, comments and disclosive small groups before packaging. The example shell accepts plain values without a view. Remove unused views, records and controls. Never equate hiding a drawer with removing its contents.

Only in an authorized detail report, open exact supporting records on demand and return focus to the trigger. Label analyst judgments separately. For fractions reconcile numerator and denominator independently. Rebuild matching sets from eligible rows. Some script ID lists are truncated. If detail cannot be reconciled, state the limitation and omit the link. Keep only necessary fields.

Escape all ticket text. Build the DOM with text nodes, not `innerHTML`. When embedding report data in a `<script>`, run `python3 <skill-dir>/scripts/encode_report_data.py report-data.json` (or escape `<`, `>`, `&`, U+2028 and U+2029, or embed base64 JSON), because a raw `</script>` in ticket text would end the script element.

## Claims

- Lead with the result and give the scope beside every figure.
- Show percentages with their counts when samples are small.
- Separate a measured change from its explanation, and state how strong the evidence is: confirmed fix, likely, coincidental, unknown.
- When categories mix different kinds of labels, apply one documented precedence rule.
- Account for exclusions with counts and reasons. Apply the same audience boundary to excluded records and exports.
