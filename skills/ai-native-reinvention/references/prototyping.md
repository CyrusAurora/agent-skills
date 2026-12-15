# Prototype to resolve the expensive uncertainty

Use when a decision hinges on behavior, feasibility, a new UX, model reliability, system throughput, or adoption. Borrow the **tracer bullet / throwaway prototype** mindset, not a compulsory build-first workflow.

Find the cheapest test that can change the decision:

- Scenario-based walkthrough of a real business case.
- Concierge or human-in-the-loop trial for offline work.
- Model/tool sandbox trial with recorded evidence and external evaluation.
- Thin vertical slice: trigger → agent decision → tool → observation → outcome.
- Single-file interactive UI, or multiple contrasting views, when visual judgment matters.
- Focused performance benchmark on representative inputs, not synthetic empty tests.

State the hypothesis, what would falsify it, measured outcome, known limitations and next decision. Never promote a mocked capability as production-ready. Prefer disposable experiments to building platform infrastructure merely to test an idea.

Example: For an agent that should autonomously resolve a manual request, simulate a small set of representative normal and abnormal requests with access to sandbox tools; measure completion, human interventions, harmful actions, cost and recoverability. A success in five easy examples does not establish production reliability.

**Artifact:** `assets/templates/EXPERIMENT.md` if the result must be compared or handed off.
