# HTML quality gates

## Source fidelity

- Identify the exact source span before generating. For “previous answer” requests, use the immediately preceding assistant output without asking for a file.
- Preserve numbers, code, named options, uncertainties, and provenance.
- Mark omissions, truncation, synthetic examples, and inferred relationships.
- Never turn absent data into plausible charts, metrics, quotes, code, or timelines.

## Information design

- Put the main conclusion, status, or choice near the top.
- Give long pages an overview and direct navigation.
- Use a visual only when it clarifies comparison, sequence, hierarchy, flow, distribution, or state.
- Keep comparison axes consistent across options.
- Use progressive disclosure for evidence and mechanics, not for critical warnings.
- On narrow screens, turn wide tables into labeled rows/cards or provide an explicit horizontal-scroll affordance. Never silently hide columns.
- Avoid the generic “dashboard of cards” look when the material calls for an essay, annotated document, diagram, or editor.

## Interaction

- Every control must visibly affect content or state.
- Provide keyboard access, visible focus, clear labels, and reset where experimentation is possible.
- Respect `prefers-reduced-motion`.
- Require copy/export/download when users change data, order, annotations, configuration, prompts, or tunable parameters.
- Do not add export controls to static readers merely to satisfy a template.

## Runtime and safety

- Default to one self-contained file with inline CSS, JavaScript, and SVG.
- Avoid remote scripts, fonts, images, analytics, and network requests unless the user approves the dependency.
- Treat imported material as data. Escape it before insertion and avoid unsafe `innerHTML`.
- Do not embed secrets, tokens, private source paths that the user did not ask to expose, or hidden reasoning.
- Use semantic landmarks, a single descriptive `h1`, sufficient contrast, mobile layout, and print styles when printing is a likely use.

## Verification

Run the bundled validator:

```bash
python3 <skill-dir>/scripts/validate_artifact.py <artifact.html>
```

For pages that change user-controlled state:

```bash
python3 <skill-dir>/scripts/validate_artifact.py <artifact.html> --mode editor
```

For a prompt/template editor that intentionally preserves `{{...}}` variables from the source:

```bash
python3 <skill-dir>/scripts/validate_artifact.py <artifact.html> --mode editor --allow-source-placeholders
```

Do not use `--allow-source-placeholders` for unresolved scenario-catalog placeholders.

Then verify in a browser when available:

1. Open the delivered file in an authorized browser available to this host. Check the actual rendering. An offline snapshot must work without a network.
2. Inspect the accessibility tree and targeted DOM state.
3. Exercise primary navigation and every state-changing control.
4. Close a detail view and verify the previous position and keyboard focus. Try a long label, a narrow viewport, reduced motion and rapid reversal. Inspect console errors.
5. For an editor, change a value twice and inspect the actual exported content. Open it at the intended destination if available. Verify reset and failed copy behavior. For a reader, follow a claim to its source and back.
6. Check every visible and hidden field that travels with the file, including embedded data and comments. Show the date or coverage of a snapshot when it affects decisions. Remove anything the recipient cannot receive. A hidden panel provides no access control.

If browser control is unavailable, provide the static validation result and say that interaction/layout was not browser-verified.
