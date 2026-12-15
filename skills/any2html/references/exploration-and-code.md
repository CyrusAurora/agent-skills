# Exploration, planning, and code

## E1 — Three code approaches

- **Source:** `official`
- **Page:** https://thariqs.github.io/html-effectiveness/01-exploration-code-approaches.html
- **Official prompt:** “Show me three different ways to implement debounced search for the task filter input in our React codebase, with tradeoffs for each.”
- **Reusable template:** Show me three different ways to implement `{{feature}}` for `{{context}}` in our `{{stack}}`, with tradeoffs for each.
- **Build:** Align the approaches on shared criteria, show real code, call out pros/cons inline, quantify dependency/bundle/testability implications when known, and end with a contextual recommendation.

## E2 — Visual design directions

- **Source:** `official`
- **Page:** https://thariqs.github.io/html-effectiveness/02-exploration-visual-designs.html
- **Official prompt:** “Explore four visual directions for our empty-state component. Render each live so we can compare tone, density, and how well they hold up on light and dark surfaces.”
- **Reusable template:** Explore `{{count}}` genuinely different visual directions for `{{target}}`. Render each live so we can compare `{{shared axes}}`.
- **Build:** Make the directions structurally different, not palette swaps. Label the intended mood, strengths, risks, and trade-offs. Use a grid at desktop widths and a clear sequence on mobile.

## E3 — Thorough implementation plan

- **Source:** `official`
- **Page:** https://thariqs.github.io/html-effectiveness/16-implementation-plan.html
- **Official prompt:** “Create a thorough implementation plan for adding threaded comments to task cards. Include mockups, the data flow from client to persistence, the key code I'll need to write, and a risk table. Make it easy to skim on a phone — I'm going to pass this to the implementer as-is.”
- **Reusable template:** Create a thorough implementation plan for `{{change}}`. Include the relevant mockups, end-to-end data flow, key code or interfaces, milestones, verification, and risks. Optimize it for handoff and mobile scanning.
- **Build:** Lead with scope and decisions, then architecture/data flow, milestones, code touchpoints, tests, rollout, and risks. Use diagrams only where relationships matter.

## C1 — Annotated pull request

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/03-code-review-pr.html
- **Reusable template:** Review `{{PR or diff}}` and create an HTML artifact that explains the change. Render the real diff with line-level annotations, concrete labels such as Blocking or Nit, severity-coded navigation, and focused diagrams for `{{unfamiliar area}}`.
- **Build:** Never fabricate diff lines or findings. Preserve file paths and line numbers, separate confirmed problems from questions, provide jump links, and summarize required actions by severity.

## C2 — PR writeup for reviewers

- **Source:** `official`
- **Page:** https://thariqs.github.io/html-effectiveness/17-pr-writeup.html
- **Official prompt:** “Write up PR #312 for my reviewers. Explain the motivation, walk them through the change file by file with the why for each, show before/after behavior, and tell them exactly where to focus. They haven't touched the notification code in six months.”
- **Reusable template:** Write up `{{PR}}` for its reviewers. Explain the motivation, show before/after behavior, tour the change file by file with the reason for each, and identify review focus for readers unfamiliar with `{{module}}`.
- **Build:** Optimize for review, not celebration. Make risk, testing evidence, and review hotspots visible. Collapse mechanical files when they add little insight.

## C3 — Module map

- **Source:** `synthesized`
- **Page:** https://thariqs.github.io/html-effectiveness/04-code-understanding.html
- **Reusable template:** Generate an HTML module map for `{{scope}}`: show the real packages and boundaries, highlight the hot path, list entry points, and walk through the decisive request path or call stack.
- **Build:** Base the graph on inspected code. Use boxes and arrows for relationships and an ordered call-stack walkthrough for execution. Distinguish inbound calls, outbound dependencies, shared state, and external boundaries. Keep the default view understandable in roughly one minute, with detail on demand.
