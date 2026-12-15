# Evaluating agent autonomy and business value

**Read when:** deciding whether a proposed agent can actually achieve the mission, or when a demo, green tests or a model-reported success hides uncertainty.

Design evaluation around the **whole work**, not a single happy-path response. Start with several representative real cases and deliberately contrasting failures; use more when stakes and variability require it. Hold one success oracle *outside* the model being evaluated. A business owner may need to confirm what success means, but need not design the test harness.

Useful evidence levels (do not collapse them):

1. **Concept:** a plausible mechanism exists; key assumptions identified.
2. **Executable:** an end-to-end test run reaches expected tool/data effects in a sandbox.
3. **User-valid:** representative people can obtain intended results without engineering assistance.
4. **Operational:** errors, recoveries, cost, trust and relevant exceptional cycles are observed at realistic scale.
5. **Business-valid:** an observed improvement vs a meaningful baseline or alternative.

Check **agent-specific errors**: misunderstood intent, wrong context, stale knowledge, hallucinated tool results, duplicate/excessive actions, permission crossing, looping/retry storms, unattended timeouts, ignored user correction, silent partial completion, model upgrades that regress behavior, and inappropriate escalations.

Use task traces, environment state checks, replay, deterministic tests or a qualified independent reviewer as appropriate. Golden legacy cases are mandatory **only for consciously retained compatibility**. New business policies need a new oracle. For high-stakes decisions, external side effects should be simulated or gated, not repeated just to achieve coverage.

**Experiment:** compare a small AI-native slice against the best alternative (including doing less or using no AI); record value, elapsed and human touch time, error/harm, completion rate, unit economics and user effort. Reconsider the business thesis when its assumptions fail rather than optimizing a misguided prompt.

**Skill eval:** compare equal-model/available-tools runs without this skill, with the concise entry, and with relevant references. Measure incremental benefit and costs; remove instruction text that produces no observable change. See `evals/scenarios.md`.

Optional template: `assets/templates/AGENT-EVAL-CASES.md`.
