# Harness-aware without harness lock-in

An intelligent agent can do most planning/coordination itself; don't assume the user will install or understand technical components. Across harnesses preserve what is actually accessible, and use the native browser/computer/DB/code tools before introducing a duplicate wrapper. For rare deep capabilities see [specialist-engines.md](specialist-engines.md).

Use for Claude, Codex, DeepSeek Harness, other coding agents, multi-model workflows or cross-environment work.

## Capability discovery

At runtime learn which tools are actually available: code/file access, browser/vision/desktop, model/tool calling, subagent dispatch, background tasks, repo isolation, tests, sandbox, permissions, connected services, artifact export, memory and scheduling. Do not infer availability from a model name or skill description.

- **Architecture/debate setting:** investigate current mission, challenge proposals, produce just enough new-system decisions and evidence for others.
- **Explorer setting:** inspect pages, source or human workflow and create evidence with provenance; weaker models can gather mechanical observations, but material assumptions deserve stronger or independent scrutiny.
- **Builder setting:** act on the goal, reuse evidence, implement, test and report observable status. Plan/execution separation is optional, not mandatory.
- **Independent reviewer:** when risk or stakes warrant, review from a genuinely distinct context with access to both claims and evidence.

Avoid hard-coded claims about Claude, Codex or DeepSeek versions, tool names, availability, model choices and proprietary slash-command syntax. Load the current platform's native docs when necessary.

## Tool boundaries and continuation

If a harness cannot interact with a live UI, do not assert UI coverage; ask for a suitable browser/desktop session or alternate recording/evidence. If long tasks cannot run in background, checkpoint and offer a handoff instead of promising unattended progress. If different harnesses cannot share state, use accessible files/repo or an explicit transfer.

## Multi-agent only where beneficial

Use separate agents for independent critique, disjoint data exploration or parallel vertical slices **only** when expected quality or time gain outweighs context, coordination and merge costs. Ensure ownership and integration of shared interfaces; never equate number of agents with quality.

## Operator safety

Harness permission prompts and real credentials are the authority boundary. A plan or Skill does not grant new permissions, authorise destructive actions or bypass external security policies. Use concrete evidence to distinguish simulated and live execution.

## Avoid hidden coupling to the first model

The same model can research, invent and build when capable. Cross-model separation is an option for independence, cost or access—not proof of rigor. If exploration and build are separated, exchange a **mission + evidence + decisions + reproducible assets** bundle, not an unsourced chat synopsis. A fresh builder should be free to challenge the proposed architecture and choose its own implementation method while honoring real constraints and authorizations.
