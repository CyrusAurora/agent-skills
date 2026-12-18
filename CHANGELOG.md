# Changelog

## 1.1.0 – 2026-12-18

- Cover new products and single features alongside legacy and manual work. Include return visits, failure recovery and changing host capabilities in design reviews.
- Adapt HTML to the reader and verify navigation and exported changes.
- Default shared ticket reports to aggregate evidence and remove arbitrary classification quotas.

## 1.0.2 – 2026-12-16

- Claude Code marketplace renamed to `cyrusaurora-skills`: Claude Code reserves `agent-skills` for Anthropic, so `/plugin marketplace add` failed. Install with `/plugin install <skill>@cyrusaurora-skills`.
- README: how to check the install, a free way to try the skills with OpenCode, permission flags for non-interactive runs, what the installer's security ratings and `skills-lock.json` mean, `mkdir -p` and project paths for manual copy.

## 1.0.1 – 2026-12-16

- README: `npx skills add` installs into the current project by default; document `-g`, `-y` and the Node.js version it needs, and list the skill folders for Codex, Cursor and OpenCode.
- CI: pin actions to commit SHAs, stop persisting the checkout token, pin tool versions, add `ruff check`; Dependabot keeps the actions current.
- Add issue and pull request templates.

## 1.0.0 – 2026-12-15

First public release: any2html, ticket-analysis-reporting, ai-native-reinvention.
