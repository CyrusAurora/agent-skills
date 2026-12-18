---
name: any2html
description: Convert any source material into a readable, visual, and appropriately interactive HTML artifact. Use when the user invokes /any2html or asks to turn a file, pasted text, code, Markdown, JSON/YAML, data, a long explanation, proposed options, or the immediately preceding AI response into HTML for easier reading, comparison, exploration, tuning, annotation, or export. Also use for throwaway HTML readers, reports, explainers, diagrams, prototypes, decks, and custom editing interfaces.
---

# Any2HTML

Turn the material the user means into an HTML artifact they will actually read or manipulate. Treat HTML as a communication surface, not as a decorative wrapper around unchanged prose.

## Resolve the source

Identify the intended material from the request.

1. If the user names files, attachments, URLs, or pasted content, use them.
2. If the user says “上一个回答”, “刚才的方案”, “这个结果”, “把它变成 HTML”, or equivalent, use the immediately preceding AI output from the conversation. Do not ask the user to save or paste it again.
3. If the user invokes `/any2html` without another target, convert the immediately preceding AI output regardless of its length or format.
4. If several sources are named, combine them only when the user wants one artifact; otherwise preserve their boundaries with tabs, sections, or separate files.

If the intended material is inaccessible or genuinely ambiguous, say what is missing and ask only for that. Preserve facts, code, numbers, uncertainty, and attribution from the source. Do not invent missing evidence to make the page look complete.

## Build for the reader

Start where the reader can understand the point or make the intended choice. Preserve the project's own visual language. Use real headings, typography, spacing and alignment to group material before adding containers. Keep one obvious way forward when an action is needed. A short answer can stay short. A comparison needs common axes. A long report needs a way back to the reader's place.

Use the [scenario index](references/scenario-index.md) when it helps choose a form. Borrow the useful parts of a matching example. Adapt it to the audience and evidence. Leave no example names or unresolved placeholders, except intentional template variables in source material. Do not expose scenario IDs or prompt mechanics to the reader.

Default to a single self-contained HTML file with inline CSS, JavaScript as needed, and no remote runtime or build step. Add interaction only for a real reader task. Give users a useful starting state without a tour. Opening detail should preserve context. Closing it should restore focus, scroll and filters. Show an empty result distinctly from missing evidence or a failed load.

For editors, provide a visible way to take the changed work away. Check that copy, export or download contains the latest edits and can be used at its destination. Explain loss on closing if work is temporary. Do not silently store private material on a shared device. A reader, filter or click-through needs no extra export control unless requested.

Read [quality checks](references/html-quality-gates.md). Run `python3 <skill-dir>/scripts/validate_artifact.py <artifact.html>`. Use `--mode editor` for editable results. Use `--allow-source-placeholders` only with editor mode for intentional source variables. Inspect the rendered file and exercise the task with an available authorized browser. Return the usable file first, any essential instruction and the actual limits of verification.

## Prompt catalogs

Read the relevant catalog only if it helps:

- [references/exploration-and-code.md](references/exploration-and-code.md) — option exploration, implementation plans, PR review/writeups, module maps
- [references/design-and-prototyping.md](references/design-and-prototyping.md) — design systems, component sheets, animation and interaction prototypes
- [references/diagrams-decks-and-research.md](references/diagrams-decks-and-research.md) — SVG figures, flowcharts, presentations, feature and concept explainers
- [references/reports-and-editors.md](references/reports-and-editors.md) — status/incident reports and stateful custom editors
- [references/unknowns.md](references/unknowns.md) — pre-, during-, and post-implementation unknown discovery

Each entry marks its prompt as `official` or `synthesized`. Never present a synthesized template as text copied from the source. Sources and license: [references/source-audit.md](references/source-audit.md).

## Content rules

- Read every label in context. Use the reader’s words, direct verbs and observable status. Remove generic praise, repeated headings and filler.
- Render the source’s real content. For code and diffs, show exact snippets and clearly label omissions.
- Give long material navigation and progressive disclosure; keep the conclusion and decision-relevant content visible.
- Make comparisons use shared axes. Make diagrams explain relationships. Make charts show actual data and units.
- Keep source links and citations near the claims they support.
- Escape untrusted content. Do not expose secrets, silently send data to remote services, or inject source text through unsafe `innerHTML`.
- Support mobile widths, keyboard navigation, visible focus, semantic landmarks, sufficient contrast, and reduced motion.
- Prefer inline SVG and native browser APIs. Add a dependency only when the existing project already uses it or the user explicitly needs it.
