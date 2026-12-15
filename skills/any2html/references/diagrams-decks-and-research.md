# Diagrams, decks, and research

## G1 — SVG figure sheet

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/10-svg-illustrations.html
- **Reusable template:** Draw `{{count}}` coherent inline SVG figures for `{{topic}}`, each sized for `{{destination}}`, with a consistent visual grammar and a way to copy or download each SVG independently.
- **Build:** Use semantic grouping and readable labels, keep strokes and colors consistent, include accessible titles/descriptions, and avoid rasterizing vector content.

## G2 — Annotated flowchart

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/13-flowchart-diagram.html
- **Reusable template:** Turn `{{process or pipeline}}` into an inspectable HTML flowchart. Make each step reveal its command, inputs/outputs, typical duration, and failure path when those facts are available.
- **Build:** Preserve the real sequence and branches. Visually distinguish success, waiting, retry, and failure without relying on color alone. Prefer SVG connectors and accessible node controls.

## K1 — Arrow-key slide deck

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/09-slide-deck.html
- **Reusable template:** Turn `{{source material}}` into a concise single-file HTML deck for `{{audience and meeting}}`, with keyboard navigation, a visible slide count, useful visuals, and print styles.
- **Build:** One idea per slide, short speaker-facing copy, left/right and space navigation, direct hash links, and print/PDF-friendly layout. Do not force a fixed slide count when the content needs fewer.

## R1 — How a feature works

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/14-research-feature-explainer.html
- **Reusable template:** Inspect the relevant sources and create a single-page HTML explainer for how `{{feature}}` works. Include a TL;DR, the real request/data path, annotated core snippets, configuration, and the failure modes or gotchas a maintainer must know.
- **Build:** Cite file paths and commits when available. Separate current behavior from historical context and proposed changes. Use collapsible depth, tabbed variants, and a glossary only when they improve navigation.

## R2 — Interactive concept explainer

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/15-research-concept-explainer.html
- **Reusable template:** Teach me `{{concept}}` through an HTML explainer with a concrete example, a comparison, and a linked glossary. Add a manipulable visualization only when changing its state can demonstrate the concept’s core invariant.
- **Build:** When interaction is useful, keep the explanation synchronized with visual state and provide reset and keyboard access. Otherwise use a stepwise static visual rather than decorative controls that teach nothing.
