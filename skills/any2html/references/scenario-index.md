# Scenario index

Choose by the user’s job, not by the input file extension. `official` means the demo page displays an exact prompt; `synthesized` means the reusable prompt was reconstructed from the published artifact and its description.

| ID | Choose when the user needs to… | Artifact shape | Prompt source | Catalog |
|---|---|---|---|---|
| E1 | compare several code implementations | aligned code columns + shared trade-off axes | official | exploration-and-code.md |
| E2 | react to distinct visual directions | live side-by-side design variants | official | exploration-and-code.md |
| E3 | read or hand off an implementation plan | timeline + data flow + mockups + risks | official | exploration-and-code.md |
| C1 | review a PR or diff | annotated real diff + severity navigation | synthesized | exploration-and-code.md |
| C2 | explain a PR to reviewers | motivation + before/after + file tour | official | exploration-and-code.md |
| C3 | understand an unfamiliar module | boxes/arrows + entry points + hot path | synthesized | exploration-and-code.md |
| D1 | inspect repository design tokens | living swatches + typography + spacing | synthesized | design-and-prototyping.md |
| D2 | compare component states and variants | component contact sheet + controls | synthesized | design-and-prototyping.md |
| P1 | feel and tune animation parameters | isolated animation sandbox + sliders | synthesized | design-and-prototyping.md |
| P2 | test an interaction before implementation | clickable or draggable throwaway flow | synthesized | design-and-prototyping.md |
| G1 | create reusable vector figures | inline SVG figure sheet | synthesized | diagrams-decks-and-research.md |
| G2 | understand a process or pipeline | annotated, inspectable flowchart | synthesized | diagrams-decks-and-research.md |
| K1 | present material in a meeting | arrow-key HTML deck | synthesized | diagrams-decks-and-research.md |
| R1 | understand how a codebase feature works | navigable feature explainer | synthesized | diagrams-decks-and-research.md |
| R2 | learn an abstract concept by manipulating it | interactive concept explainer | synthesized | diagrams-decks-and-research.md |
| O1 | scan a recurring status update | concise status report + small truthful chart | synthesized | reports-and-editors.md |
| O2 | understand an incident | minute-by-minute timeline + evidence + actions | synthesized | reports-and-editors.md |
| X1 | reorder or triage items | draggable board + export | synthesized | reports-and-editors.md |
| X2 | edit constrained structured configuration | dependency-aware form + diff export | synthesized | reports-and-editors.md |
| X3 | tune a prompt, template, or copy | live split editor + preview + copy | synthesized | reports-and-editors.md |
| U1 | surface unknown unknowns in unfamiliar code | blindspot report + improved prompts | official | unknowns.md |
| U2 | acquire vocabulary for an unfamiliar domain | interactive vocabulary ladder | official | unknowns.md |
| U3 | react to visual possibilities they cannot name | four incompatible design directions | official | unknowns.md |
| U4 | see a UI before real wiring | fake-data clickable mock | official | unknowns.md |
| U5 | brainstorm codebase-grounded interventions | options ordered by cost/ambition | official | unknowns.md |
| U6 | resolve ambiguous requirements | one-question-at-a-time interview | official | unknowns.md |
| U7 | port the semantics of a reference implementation | semantics map before code | official | unknowns.md |
| U8 | review tweakable decisions before mechanics | plan ordered by likelihood of change | official | unknowns.md |
| U9 | retain implementation deviations | running implementation-notes view | official | unknowns.md |
| U10 | build buy-in from prototype, spec, and notes | demo-led pitch document | official | unknowns.md |
| U11 | prove understanding before merge | change explainer + pass-required quiz | official | unknowns.md |

## Common conversions

- **Previous AI answer or long prose → HTML:** choose by its purpose. Options usually map to E1/E2/U3; plans to E3/U8; explanations to R1/R2; decisions requiring user manipulation to X1–X3.
- **Markdown document → HTML:** retain hierarchy but redesign navigation and information density; do not merely apply typography.
- **Code or diff → HTML:** use C1, C2, C3, R1, or U7 according to whether the goal is review, explanation, architecture, or semantic transfer.
- **JSON/YAML/config → HTML:** use X2 for editing, O1 for reporting, or a content-specific reader when no editing is needed.
- **Mixed sources → HTML:** select one primary job and use a second scenario only for a clearly subordinate section.
