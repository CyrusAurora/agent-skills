# Operate, learn and evolve the agent-native product

The owner's test is whether the product solves the real problem for its users. See [real-user-outcome.md](real-user-outcome.md) for practical trial and adoption evidence, not just system monitoring.

Use after an initial working product exists, or when assessing whether the entire design should change with new AI capabilities.

## Operating evidence

Monitor outcomes, not just HTTP uptime or model tokens:

- Success per mission, error/harm and intervention rates, latency to outcome, unit economics and user trust.
- Agent tool execution errors, repeated retries, stuck work, context drift, data staleness and missing results.
- Human handoff reasons, disputed decisions, partial completion and changed external conditions.
- Model/provider changes and capability drift, including previously valid tools whose APIs have changed.

Build proportionate alerting and recovery; a long-running agent may need durable state, retries and a watchdog, while a simple scheduled helper may not.

## Continuous reinvention loop

Periodically ask whether recent models, tools, data sources, interaction patterns or user behaviors render the current interface, workflow, product or even business model obsolete. Prefer a targeted frontier scan and a small experiment to a ceremonial quarterly rebuild.

Keep outcomes, failure cases, experimental findings and architectural decisions accessible to future agents. Treat memories, prompts and documented assumptions as editable hypotheses, not sacred artifacts. Archive stale sources; retain minimal operating history needed for accountability.

## Decision horizons

- **Optimize:** same mission and architecture, better performance or quality.
- **Recompose:** replace model, tool, provider or service without remaking the whole product.
- **Reinvent:** current solution is solving the wrong problem or a new business mode is now feasible.
- **Retire:** the product no longer generates sufficient value.

Use `assets/templates/EVOLUTION-REVIEW.md` if a durable decision needs tracking.
