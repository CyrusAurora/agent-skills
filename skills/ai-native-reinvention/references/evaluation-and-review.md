# Evaluate the reinvention, not the amount of code

For usability, adoption and a real pilot, see [real-user-outcome.md](real-user-outcome.md). A good demo or complete PR is not evidence that intended users can finish their job. Use [specialist-engines.md](specialist-engines.md) when genuinely independent experimental/solver evidence is required.

Use to challenge an idea, audit an architecture, judge agent autonomy, compare multiple models, evaluate a new build, or verify after deployment. **Separate invention value from implementation correctness.**

## Two evaluation axes

**Business / invention:** measurable mission outcome, reduced elapsed and human touch time, quality, newly enabled value, user acceptance, robustness, cost per successful case, and whether the new design simply automates old bureaucracy.

**Agent / engineering:** task success on representative cases, correct tool use, trace quality, side effects, security, performance, dependency failures, recovery, no-human completion rate, false completion, permission compliance, cost and maintenance burden.

## Adversarial review when worth the cost

- Have an independent reviewer attack unverified assumptions, missing user groups, accessibility, integration semantics, illegal/dangerous side effects and the core business thesis.
- When comparing new and old systems, use differential tests or golden cases for **must-preserve contracts**, not mandatory parity with every obsolete feature.
- Test normal, adversarial, rare and high-stakes cases; include lack of data, tool timeout, duplicate event, ambiguous instruction, stale context, unauthorized action and model disagreement as relevant.
- Obtain machine-verifiable evidence where possible. Model-review agreement is weaker than runnable tests or real-world results.
- If deploying agent autonomy, use appropriate offline simulations, shadow mode with controlled side effects, staged authorization and evaluation of decision quality.

## Review the whole promise

For a full review read every in-scope source, including unchanged instructions, examples, captions and edge cases. Walk a single promise from the user need through the contract and interface to an observed effect. Try to break it with a change of identity, context or timing. Check contradictions, missing transitions, inaccurate copy and adjacent behavior. Tie findings to evidence, consequence and a check that would close them. Respect narrower review requests.

## Skill-level evaluation

Compare (A) strong model + mission without custom skill, (B) this lean skill with relevant references, and optionally (C) an exhaustive methodology prompt. Hold task data, tools, budget and model as comparable as practical. Blind-review creative quality; machine-check artifact validity and end-to-end outcomes. Measure human interruptions, needless documents, elapsed time and token/cost overhead. Remove material with no demonstrated contribution.

## Verdict language

Distinguish **observed pass, observed fail, not tested, blocked, assumed**, and residual risk. When results invalidate the goal or architecture, recommend pivot/reinvention rather than cosmetically patching code.

Templates: `assets/templates/EVALUATION-PLAN.md`, `assets/templates/REVIEW-REPORT.md`, `assets/templates/EXPERIMENT.md`.

## Evaluation before false completion

Check distinct levels of evidence: hypothesis, executable end-to-end path, real user success, operational robustness, and business improvement. These are not synonyms. A successful model Run or API response does not establish completed business work. Use [agent evaluation and experiments](agent-evals-and-experiments.md) when autonomy/failure behavior needs systematic assessment; avoid formal ceremony for trivial cases.
