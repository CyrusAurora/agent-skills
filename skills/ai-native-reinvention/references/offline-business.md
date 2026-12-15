# Route B: Offline business → agent-native product

**Use when:** there is no meaningful software system, and work lives in people, conversations, paper, Excel, messaging, meetings, informal approvals, external suppliers or memory. Do not simulate a legacy UI inventory: the relevant source of truth is lived work.

## Discover the work behind the description

Start from the desired outcome, customer, success measure, key decisions, resources and actual constraints. Obtain permission before observing people, retrieving records, or recording discussions. Use representative real cases, with sensitive data minimized or anonymized.

Find evidence through the lightest effective combination of:

- **Shadowing / walkthrough:** follow a recent real case from trigger → decision → action → outcome, including interruptions and exception paths.
- **Artifact trails:** forms, spreadsheets, chat exchanges, email, shared folders, call notes, receipts, SOPs, external portals and informal checklists. Track where facts originate and how they change.
- **Interviews:** front-line performers, exceptions handlers, decision owners and outcome recipients. Ask what actually happened last time, not just what the SOP says.
- **Decision reconstruction:** who decides, with what information, how often, with which uncertainty, and what happens after a wrong decision?
- **Time/cost baseline:** elapsed time vs touch time, rework, handoffs, error rates, waiting, hidden labor, user frustration and lost business opportunities.
- **Unobserved variation:** edge cases, month-end/peak workloads, urgent situations, customers with atypical needs, nonstandard approvals.

Distinguish `observed case`, `participant report`, `documented policy`, `hypothesis`, and `unknown`. One interview is not an entire organization's reality.

If actual event logs exist, specialist process-mining engines may help discover hidden variants; see [specialist-engines.md](specialist-engines.md). Do not invent event logs when the activity was never recorded. For owners with only a rough goal, use [goal-to-usable-product.md](goal-to-usable-product.md).

## Zero-based reinvention

Don't convert each spreadsheet into a screen or each employee action into a separate agent. Identify:

- Work that can disappear altogether.
- Judgment that can be entrusted to an agent with adequate tools, context, authorization and feedback.
- Rare or consequential decisions needing human deliberation.
- New capabilities that were previously impossible (continuous service, proactive action, personalized recommendations, simulation, dynamic interfaces).
- Organizational shifts: from department handoffs to outcome-owned missions, new responsibilities, and changed incentives.

Treat people as sources of domain knowledge, judgment and accountability, not merely as legacy roles to duplicate. Explicitly explore **no-app, background agent, lightweight workspace, generative UI, and fully independent product** alternatives.

## An illustrative pattern

A team manually reconciles requests across chat, spreadsheets and suppliers. Rather than creating a chat-entry form, approval workflow and reporting dashboard, consider an outcome-owning agent that receives the goal, gathers permitted facts, performs comparative reasoning, takes authorized actions, monitors results and escalates only material decisions. Verify whether customers, suppliers, controls and data access make that model viable before building.

## Prove feasibility, then productize

- Distinguish domain unknowns (what is correct), execution unknowns (what tools can do), adoption unknowns (will users rely on it), and economics (cost per successful outcome).
- Use service simulations, manual concierge pilots, narrow workflows or sandbox tool calls before committing to architecture.
- Capture exception taxonomy, measurable outcomes, human intervention costs, and operational feedback.
- Build only when the right problem, usable data/access and outcome feedback are sufficiently understood for the chosen risk level.

**Useful output if warranted:** `assets/templates/OFFLINE-OPERATIONS-DOSSIER.md`, `assets/templates/MISSION.md`, `assets/templates/AGENT-OPERATING-BLUEPRINT.md`. These are optional thinking aids, not questionnaires to hand to every user.

## From no system to an executable environment

Often there is no API, event log, canonical database or permission model to discover. After understanding a representative job, decide which **facts must become accessible**, which **actions must be made possible**, and what **feedback proves completion**. This is the main difference from designing a traditional CRM/ERP clone. See [data and environment](data-and-environment.md) and [operating-model change](operating-model-change.md).

Do not require a sophisticated tool stack before testing. A supervised trial with manual tool fulfillment can isolate whether model decisions are valuable; a production product subsequently needs reliable integrations, ownership, exception recovery and user adoption. Never claim a manual simulation is an autonomous deployed system.
