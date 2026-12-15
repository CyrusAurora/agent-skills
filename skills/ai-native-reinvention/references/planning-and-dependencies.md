# Goal-driven planning, dependencies and execution readiness

Use when the mission is sufficiently understood to implement a substantial product, when a project spans sessions/agents, or when resuming incomplete work. Do not build a giant task DAG for small work.

## Turn a mission into autonomous work

- Keep the **outcome contract** visible: a real user/business result, known constraints, acceptance evidence, and allowed actions.
- Identify the highest-uncertainty dependencies first: access, data, external integration, model/tool reliability, user evidence and permission to operate.
- Prefer thin **vertical tracer bullets** that produce an independently demonstrable outcome from user/event → capability → effect → feedback. Avoid splitting only by frontend/backend/schema when that prevents meaningful verification.
- Name genuine **blocking edges** (schema, contract, credentials, product decision, API quota, dependency). Do not invent dependencies merely to make a tidy plan.
- Choose independent vs coordinated tasks based on ownership, shared files, stateful migrations, integration surfaces and review cost. Multi-agent parallelism is optional.
- Plan bounded work that survives context resets. A short checkpoint or the existing issue tracker may be enough; full structured state only when operationally valuable.

## Decisions vs missing information

- Can read or test? Gather facts autonomously.
- Can test an assumption safely? Run an inexpensive experiment.
- Consequential business ambiguity, money, external obligations or irreversible change? Produce a decision brief and seek authorization.
- Tool/harness missing? Record the blocker, do nonblocked work, and hand off the relevant capability request.

## What a ticket should communicate

Why it matters, what verifiable end-to-end behavior it produces, references to spec/evidence, genuine blockers, acceptance evidence and who may do external actions. Use `assets/templates/GOAL-TASK.md` only where separate tasks actually help coordination.

## Replanning is a feature

An exploration finding can invalidate architecture, a prototype can remove a whole feature, and a new model can eliminate work. Update decisions and dependent work explicitly; sunk cost is not a reason to continue.
