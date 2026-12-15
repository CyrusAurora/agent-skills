# HTML report

## Design

Ask whether the user has an existing report, style guide or brand. When they do, follow its structure, colors, type, number formatting and chart conventions, and confirm any planned departure.

Without one, write a short design plan before building: color tokens and their purpose, type scale, number formatting, spacing and content width, and a layout tied to the audience. Adapt `assets/report-shell.html` or build an equivalent self-contained page: inline CSS and JavaScript, system fonts, semantic HTML, keyboard navigation, visible focus, mobile layout, print styles and reduced-motion support.

## Structure

Keep only the sections the analysis supports:

1. **Summary:** the result, what changed, and the three to five actions that matter, each with expected impact.
2. **Volume and trend:** totals for the compared periods, absolute and percentage change, scope and exclusions.
3. **Top drivers:** Pareto chart and table; the vital few.
4. **Root causes:** per driver, the cause chain, evidence and its strength, the owner.
5. **Speed and SLA:** resolution and first-response medians and p90, breaches by priority and category, backlog.
6. **Quality:** CSAT and response rate, repeat contacts, reopens.
7. **Deflection:** candidates with volume, signals and the proposed article or self-service flow.
8. **Action plan:** lever, owner, expected reduction and basis, metric, guardrail, review date.
9. **Method and data:** sources, period, timezone, field mapping, exclusions with counts, definitions, skipped analyses and why.

## Navigation

On desktop, show a persistent table of contents with every section and useful subsection. Use stable IDs and normal anchor links so navigation works without JavaScript, and mark the current item with `aria-current="location"`. Below the desktop breakpoint, switch to a collapsible top menu with 44px touch targets that closes after selection. Hide navigation when printing.

## Drill-down

Make every decision-relevant number clickable: period totals, category counts, SLA breaches, open tickets, repeat contacts, low ratings, deflection candidates, and both parts of every fraction. Explain each fraction in one sentence beside it.

The drill-down lists the tickets behind the number. For each ticket show, as available: ID and subject, category and product, priority and channel, created and resolved time, the original description, the original resolution, and the analyst's category, cause and next action. Put durations last. Show "Not in export" for missing fields, and never present an analyst summary as the customer's words.

Escape all ticket text. Build the DOM with text nodes, not `innerHTML`. When embedding report data in a `<script>`, run `python3 <skill-dir>/scripts/encode_report_data.py report-data.json` (or escape `<`, `>`, `&`, U+2028 and U+2029, or embed base64 JSON), because a raw `</script>` in ticket text would end the script element.

## Claims

- Lead with the result and give the scope beside every figure.
- Show percentages with their counts when samples are small.
- Separate a measured change from its explanation, and state how strong the evidence is: confirmed fix, likely, coincidental, unknown.
- When categories mix different kinds of labels, apply one documented precedence rule.
- Keep excluded tickets visible in a drill-down.
