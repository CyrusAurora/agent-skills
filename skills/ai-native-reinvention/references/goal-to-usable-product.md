# From a vague ambition to a genuinely usable agent-native product

**Use when:** the user has only a rough goal ("make this business AI-native", "replace this mess", "I want an agent to handle X"), lacks engineering knowledge, wants a working outcome rather than a plan, or an impressive prototype risks being mistaken for a finished product.

The user's expertise is not a prerequisite. The model owns the difficult synthesis, discovery, technical decisions, coordination and candid progress reporting. Do not make the user choose architectures, agents, tools or document formats when those choices can be made from evidence.

## First interaction: make progress without a questionnaire

- Restate the *tentative* desired business outcome in everyday language; distinguish what the user said from your interpretation.
- Use whatever is accessible: repository, demo, website, files, a recent real case, customer complaints or live workflow. State precisely what has and has not been inspected.
- If there is no access, still offer a useful hypothesis, competing approaches and a concrete low-cost next action; ask for **one** high-leverage item when necessary, such as a test account, sample case, repo location or decision owner. Do not require every field of a form.
- Challenge the framing. What if no app were needed? What if most of the human process could disappear? Which single meaningful end-to-end outcome should an agent own?
- Do not assume the user wants an explainer. If the user requested delivery and execution tools exist, actually work toward a runnable outcome.

### Select evidence for this decision

**New product or feature:** see [product decisions](product-decisions.md). Start from the current alternative or a single moment of friction. A local fix should preserve the surrounding experience.

**Existing software:** use [legacy-system.md](legacy-system.md). Capture observable actions and important latent rules through UI, code, integrations, sample records and incidents. Separate factual legacy evidence from the new business design. Consider deep examination only for valuable opaque behavior. Don't implement every old screen or workflow.

**Offline/manual operation:** use [offline-business.md](offline-business.md). Start with a recent real case, spoken decisions, artifacts, and what happens when work goes wrong. Surface invisible work, tacit judgment, waits, policy conflicts and real handoffs. Never simply turn each spreadsheet into a CRUD page.

**Mixed environment:** follow the real job across application boundaries and humans; decide what evidence is needed case by case.

## The value bridge: from a business mission to autonomous action

A useful agent-native product usually needs an explicit answer to these questions, without prescribing the implementation:

- **Outcome:** what result should the customer/organization notice, and how do we know it happened?
- **Work to eliminate:** what no longer needs to happen at all?
- **Actor:** what meaningful work can the agent own from request to observable result, rather than merely recommend?
- **Ability:** what contextual data, trusted tools, authority, models, and environmental signals enable that work?
- **Experience:** when should the agent be invisible, proactive, collaborative or present a clear control/decision interface?
- **Economics & reliability:** why should users keep using it; what happens when inputs, tools, models or the business itself change?

The model may ask a user to select between **business trade-offs**. It should not ask them to pick Rust vs Go, MCP vs REST or model orchestration patterns without an actual business reason.

## Deliver something people can use

A coherent *walking slice* matters more than an elaborate architecture document: a real customer request enters; the agent obtains relevant facts, makes an authorized decision, acts through real or sandbox tools, observes the result and surfaces its outcome or an actionable exception. Build/ship proportional to the risk and tools available.

Before claiming the product works, seek relevant evidence of:

1. **Usefulness:** representative users can accomplish their job; workflow and language make sense to them.
2. **Correctness:** real scenarios, exceptions and success conditions pass; demonstrations aren't hard-coded.
3. **Operational reality:** permissions, integrations, data, failure recovery, observability and cost are credible.
4. **Adoption:** users understand where to intervene, how to correct mistakes and why to trust the system.
5. **Maintainability:** future models/tools/capabilities can be changed without rewriting everything.

For a new offline business, a supervised pilot may be necessary. For a legacy replacement, the release may require coexistence, data migration or external contract preservation. Neither route is complete merely because the front end looks impressive.

## Honest continuity across harnesses

Use the current harness's native capabilities. For transfers, preserve the smallest useful mission, decisions, evidence pointers, repo revision, what actually runs, tests/results, known gaps and next intention. See [resume-handoff.md](resume-handoff.md). A different agent cannot infer a hidden previous chat, nonexistent code, or unstated permissions.

## What success sounds like to a nontechnical user

Use plain language grounded in an observable result. For example, if verified, write “重试后只有一条预约记录。测试环境已核对，门店端还没验证。” Omit filler and internal method names. Adapt the detail to the recipient.

The statements must be backed by actual work. Don't replace candid evidence with optimistic rhetoric. Involve the user when domain truth or authorization genuinely cannot be inferred.
