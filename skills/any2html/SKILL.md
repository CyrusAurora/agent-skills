---
name: any2html
description: Convert any source material into a readable, visual, and appropriately interactive HTML artifact. Use when the user invokes /any2html or asks to turn a file, pasted text, code, Markdown, JSON/YAML, data, a long explanation, proposed options, or the immediately preceding AI response into HTML for easier reading, comparison, exploration, tuning, annotation, or export. Also use for throwaway HTML readers, reports, explainers, diagrams, prototypes, decks, and custom editing interfaces.
---

# Any2HTML

Turn the material the user means into an HTML artifact they will actually read or manipulate. Treat HTML as a communication surface, not as a decorative wrapper around unchanged prose.

## Resolve the source

Use the first matching source:

1. If the user names files, attachments, URLs, or pasted content, use them.
2. If the user says “上一个回答”, “刚才的方案”, “这个结果”, “把它变成 HTML”, or equivalent, use the immediately preceding AI output from the conversation. Do not ask the user to save or paste it again.
3. If the user invokes `/any2html` without another target, convert the immediately preceding AI output regardless of its length or format.
4. If several sources are named, combine them only when the user wants one artifact; otherwise preserve their boundaries with tabs, sections, or separate files.

Preserve facts, code, numbers, uncertainty, and attribution from the source. Do not invent missing evidence to make the page look complete.

## Build workflow

1. **Identify the job.** Determine what the user should be able to understand, compare, decide, tune, or export after opening the page.
2. **Choose a scenario.** Read [references/scenario-index.md](references/scenario-index.md). Load the one matching prompt catalog; load at most two when the request is genuinely composite.
3. **Compose the prompt.** Treat a catalog’s reusable template as a kernel, not a complete instruction. Fill every catalog placeholder from the source, add the adjacent **Build** constraints, identify the audience and intended decision, and carry over the global fidelity rules. Never leave catalog `{{...}}` placeholders unresolved or reuse demo-specific names as if they came from the user. Preserve `{{...}}` only when it is intentional source material being edited, such as an X3 prompt template.
4. **Resolve ambiguity automatically.** Choose the best-matching primary scenario and proceed. If another shape is also plausible, mention it only as an optional follow-up after delivering the artifact. Ask a question only when the source itself cannot be identified or proceeding would be unsafe.
5. **Design around the material.** Select the smallest useful structure: reader, comparison, explainer, report, diagram, deck, prototype, or editor. Do not default every request to cards and charts.
6. **Generate the artifact.** Default to one self-contained `.html` file with inline CSS and JavaScript, no build step, and no remote runtime dependency. Follow an existing project design system when one is available; otherwise create a restrained, content-specific visual system.
7. **Add only useful interaction.** Use navigation, search, filters, collapsible detail, tabs, linked highlighting, sliders, toggles, drag-and-drop, or live preview only when they reduce cognitive load or let the user answer the stated question.
8. **Close stateful loops.** Require a visible copy/export/download control when the page lets the user change parameters, ordering, labels, configuration, annotations, or generated state. Do not force export controls onto ordinary readers, reports, explainers, or comparisons. A static artifact may still offer copying or downloading when taking out a reusable asset is its specific purpose, as in the html-effectiveness design-token and SVG demos.
9. **Validate.** Read [references/html-quality-gates.md](references/html-quality-gates.md), then run:

   ```bash
   python3 <skill-dir>/scripts/validate_artifact.py <artifact.html>
   ```

   Pass `--mode editor` for stateful editors. For an editor that intentionally preserves `{{...}}` variables from the user’s source, also pass `--allow-source-placeholders`; never use that flag to excuse unresolved catalog placeholders. Use each tool's built-in browser for visual and interaction verification when a browser connection is available. If it is unavailable, report that limitation rather than claiming browser verification.
10. **Hand off.** Return a clickable absolute path and name the selected scenario plus any important interaction. Keep the explanation shorter than the artifact.

## Prompt catalogs

Read only the catalog selected by the index:

- [references/exploration-and-code.md](references/exploration-and-code.md) — option exploration, implementation plans, PR review/writeups, module maps
- [references/design-and-prototyping.md](references/design-and-prototyping.md) — design systems, component sheets, animation and interaction prototypes
- [references/diagrams-decks-and-research.md](references/diagrams-decks-and-research.md) — SVG figures, flowcharts, presentations, feature and concept explainers
- [references/reports-and-editors.md](references/reports-and-editors.md) — status/incident reports and stateful custom editors
- [references/unknowns.md](references/unknowns.md) — pre-, during-, and post-implementation unknown discovery

Each entry marks its prompt as `official` or `synthesized`. Never present a synthesized template as text copied from the source. Sources and license: [references/source-audit.md](references/source-audit.md).

## Content rules

- Render the source’s real content. For code and diffs, show exact snippets and clearly label omissions.
- Give long material navigation and progressive disclosure; keep the conclusion and decision-relevant content visible.
- Make comparisons use shared axes. Make diagrams explain relationships. Make charts show actual data and units.
- Keep source links and citations near the claims they support.
- Escape untrusted content. Do not expose secrets, silently send data to remote services, or inject source text through unsafe `innerHTML`.
- Support mobile widths, keyboard navigation, visible focus, semantic landmarks, sufficient contrast, and reduced motion.
- Prefer inline SVG and native browser APIs. Add a dependency only when the existing project already uses it or the user explicitly needs it.
