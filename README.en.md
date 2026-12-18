# agent-skills

[中文](README.md)

Three skills for Claude Code, Codex and other agents that read the Agent Skills format.

| Skill | What it does | Use it when |
|---|---|---|
| [any2html](skills/any2html) | Turns files, notes, code, data or the last AI answer into a readable, interactive single-file HTML page | A long answer is hard to read, you need to compare options, want a report you can drill into, or need a small tool whose result you can export |
| [ticket-analysis-reporting](skills/ticket-analysis-reporting) | Analyzes CSV/XLSX exports from any ticketing system, checks recurring problems, possible causes and actions, and builds an HTML report | Monthly or quarterly support reviews, cutting ticket volume, management reporting, building a knowledge base |
| [ai-native-reinvention](skills/ai-native-reinvention) | Find the value in a product, build a feature or rethink an existing workflow | Starting a product, refining an interaction, replacing old software or taking over a project |

## Install

**npx skills** ([skills CLI](https://github.com/vercel-labs/skills), needs Node.js 22.20 or later). Without `-a` and `-y` it asks which skills and agents to install; run inside an agent such as Cursor it skips the questions and installs. It installs into the current project unless you add `-g`:

```bash
npx skills add CyrusAurora/agent-skills -g                                # all projects
npx skills add CyrusAurora/agent-skills --skill any2html -a claude-code   # one skill, this project only
npx skills add CyrusAurora/agent-skills -g -a codex cursor opencode -y    # no questions
```

The installer shows security ratings from Gen, Socket and Snyk. Snyk's Med Risk (W011) for any2html and ai-native-reinvention means they read files, pages and ticket text you give them, and that content could carry instructions aimed at the agent. The bundled scripts use only the Python standard library and make no network calls. A project install also writes `skills-lock.json` with the source and commit; `npx skills update` uses it. Commit it if your team should get the same version.

**Claude Code plugin marketplace:** these are slash commands typed in a Claude Code session. From a terminal, use `claude plugin marketplace add …` and `claude plugin install …`.

```text
/plugin marketplace add CyrusAurora/agent-skills
/plugin install any2html@cyrusaurora-skills
/plugin install ticket-analysis-reporting@cyrusaurora-skills
/plugin install ai-native-reinvention@cyrusaurora-skills
```

**Manual copy:** copy the directories you want from `skills/` into `~/.claude/skills/` for Claude Code, or `~/.agents/skills/` for Codex, Cursor and OpenCode. For a single project use `.claude/skills/` or `.agents/skills/` in the project root.

```bash
git clone https://github.com/CyrusAurora/agent-skills
mkdir -p ~/.claude/skills && cp -r agent-skills/skills/any2html ~/.claude/skills/     # all projects
mkdir -p .agents/skills && cp -r agent-skills/skills/any2html .agents/skills/         # this project only
```

### Check the install

- `npx skills list` (add `-g` for global installs) lists installed skills. Cursor, Codex and OpenCode share `.agents/skills`, so not every agent name shows up in the list.
- Claude Code: in a new session type `/` and look for `/any2html` and the others; plugin installs also show under `/plugin`.
- OpenCode: `opencode debug skill`.

Start a new session afterwards; agents load skills at startup. Describe the task and the skill triggers, or name it: "use any2html to turn the plan above into a page".

### Try it

A skill only works inside an agent that is signed in and can call a model. Without a paid account, OpenCode's free models work with no sign-up (the ones ending in `-free` in `opencode models opencode`):

```bash
npm i -g opencode-ai
npx skills add CyrusAurora/agent-skills -a opencode -y
cp .agents/skills/ticket-analysis-reporting/samples/helpdesk-export.csv .
opencode run --auto -m opencode/deepseek-v4.1-flash-free \
  "Use ticket-analysis-reporting to analyze helpdesk-export.csv and write ticket-report.html"
```

A ticket report means the agent runs the scripts and writes the page step by step; on a free model it takes about 5 minutes. In non-interactive runs the agent must be allowed to write files or it waits for approval indefinitely: `--auto` in OpenCode, `claude -p --permission-mode acceptEdits` in Claude Code, `codex exec --approve-for-me` in Codex. To see the analysis without a model, run the scripts in the ticket-analysis-reporting section below.

## any2html

Say "turn the last answer into HTML" or type `/any2html`. It works out what you need to do with the page (understand, compare, decide, tune or export) and can draw on 31 examples, including option comparisons, implementation plans, PR walkthroughs, flowcharts, decks, incident reviews, drag-and-drop boards, prompt tuners and more. The result is one offline HTML file, checked by a bundled validator.

## ticket-analysis-reporting

Give it an export from Jira Service Management, Zendesk, Freshdesk, ServiceNow or an in-house tool:

1. It checks field meanings against the rows and asks about ambiguities that affect the decision.
2. It measures volume and trend, Pareto of drivers, resolution time and SLA, backlog, repeat contacts, reopens, CSAT and channel mix.
3. It builds categories from the ticket text when the export has none worth using.
4. It separates observations from possible causes and recommends one priority and a way to test it.
5. It finds knowledge-base and self-service candidates and drafts the Q&A.
6. Shared reports default to aggregate evidence and definitions. Authorized detail reports can link counts to records.

The scripts use only the Python standard library and run locally. Try them on the synthetic samples:

```bash
cd skills/ticket-analysis-reporting
python3 scripts/discover_schema.py samples/helpdesk-export.csv
python3 scripts/analyze_tickets.py samples/helpdesk-export.csv --sla-target high=8 --sla-target normal=48
```

## ai-native-reinvention

Try “Every week we explain the same filters. Is there a product here?” or “People submit twice on a slow connection. Fix just that step and verify it.”

Compare the existing path with the proposed change. Ask what will still matter as models and host tools improve. For builds, check first use, return and recovery. Legacy systems, offline work, project handoffs and critique-only requests remain supported.

## Requirements

- Python 3.10 or later for the bundled scripts, with no extra packages.
- Node.js 22.20 or later, only for `npx skills`.
- A browser to open reports and pages.

## Contributing

Issues and pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). For security issues see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE). The html-effectiveness prompts quoted in any2html are under the Apache License 2.0; see [NOTICE](NOTICE).
