# Design and prototyping

## D1 — Living design system

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/05-design-system.html
- **Reusable template:** Inspect `{{repository or style sources}}` and create a living HTML reference for the actual colors, typography, spacing, radii, shadows, and component conventions. Make reusable token values easy to copy.
- **Build:** Derive tokens from real sources and cite their paths. Show names, raw values, rendered examples, usage notes, and inconsistencies without silently “fixing” them.

## D2 — Component variants

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/06-component-variants.html
- **Reusable template:** Render the meaningful supported variants of `{{component}}` in one HTML contact sheet. Show the real prop combinations and let me compare `{{useful dimensions}}` without generating a useless cross-product of every prop.
- **Build:** Cover default, hover/focus, disabled, loading, error, empty, and long-content states only when they exist. Select representative combinations, identify omitted dimensions, and never invent unsupported API.

## P1 — Animation sandbox

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/07-prototype-animation.html
- **Reusable template:** Build a self-contained HTML sandbox for `{{motion}}`. Bind the controls to the live result, let me replay and reset it, and surface the resulting CSS or parameter values in a form I can copy back into the implementation.
- **Build:** Isolate the motion, show current numeric values, honor `prefers-reduced-motion`, and provide copy/export because tuning changes state. Avoid controls that do not visibly affect the result, and label browser-specific approximations.

## P2 — Clickable interaction flow

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/08-prototype-interaction.html
- **Reusable template:** Create a throwaway single-file HTML prototype of `{{interaction flow}}` with realistic fake data and only enough fidelity to judge `{{design question}}` before implementation.
- **Build:** Start from an existing task, preserve surrounding behavior, show how returning users resume, exercise interruption and recovery where relevant, surface the current state, support reset, and label the prototype as non-production. Add export only if the user is making a persistent ordering, selection, or parameter decision; a pure click-through does not require it.
