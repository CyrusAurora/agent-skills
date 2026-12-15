# Re-entry, progress recognition and portable handoff

Use when the user says 'continue', 'take over', 'we've mapped the screens', 'Claude already designed it', 'Codex implemented half', 'move to another harness', or when multiple sessions contribute to one mission.

## Resume from evidence, not a phase label

Inspect only accessible artifacts: mission and user decisions, current working tree/commits, demos, code/tests, UI investigation, research, issues, historical dossiers, prototypes, deployed environment (with authorization) and last handoff. Do not invent unseen chats or file contents.

Classify material as **verified, draft, assumption, stale, blocked or missing**; check source revision/time and acceptance evidence when material. A completed document is not automatically a completed task. An old architecture may be superseded by subsequent facts.

Infer the most valuable next action and its **real prerequisite**, not the next item in a universal step list. Example: page mapping complete ≠ business/data mapping complete; partial implementation ≠ successful system. Do not repeat verified work without reason.

## Smallest useful transfer

For a fresh session or model, capture:

1. **Mission:** outcome, rationale and nonnegotiable real-world constraints.
2. **Decisions:** latest accepted choices and evidence, plus decisions superseded.
3. **Assets:** precise accessible paths/URLs, code revision and responsible environment; link rather than duplicate long artifacts.
4. **Reality:** what's truly verified/tested vs assumed, stale, failed or blocked.
5. **Next intent:** next mission, necessary access and unblocked actions.

Include sensitive values **by reference only**, never secret tokens or credentials. For an investigator→inventor transfer, keep AS-IS observations distinguishable from TO-BE requirements. For an inventor→builder transfer, prioritize goals, interfaces, choices, testable expectations and authority.

Use `assets/templates/HANDOFF.md` only when a real cross-boundary transfer is beneficial. Keep an existing issue tracker or files as the source of truth; do not manufacture competing state systems.

## Version and authority boundaries

When switching harness, identify which workspace/branch and commit the next agent is actually opening. Re-evaluate tests after code, models, business data or deployed environments have changed. A handoff's 'passed' refers to a specific observation and revision, **not** an unconditional future guarantee. Never copy credentials into portable notes. The receiving harness can discover and use its own native tools; no harness-specific command or model name is required for semantic continuity.
