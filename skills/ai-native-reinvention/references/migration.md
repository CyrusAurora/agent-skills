# Transition, migration, deployment and rollback

Use for replacing an existing production product, moving old data, integrating into an organization, launching a new agent-native service, or performing irreversible cutover. This reference **does not require legacy feature parity**.

## Route A: legacy replacement

Distinguish the new product's goal from the **temporary transition contract**:

- Inventory information that must be retained, transformed, redacted, archived or lawfully removed; identify owners and retention rules.
- Check semantic mappings, identifiers, relationships, data quality, access control, historical auditability and reconciliation boundaries.
- Choose replacement approach proportional to risk: coexistence/gradual capability switch, dual reading, shadow results without side effects, phased rollout or one-time cutover.
- Pay special attention to externally consumed APIs, scheduled jobs, stateful workflows, notifications, payments and batch/month-end effects. Shadow mode must not duplicate irreversible actions.
- Design measurable go/no-go criteria, recovery point and rollback path, failback data semantics, backups and operator observability. A short shadow window does not validate rare periodic events.
- Old system retirement is an explicit decision: when is data archived, who signs off, which dependencies are removed and what can no longer be restored?

## Route B: offline operation → launch

The migration is **organizational adoption**, not database conversion:

- Move informal knowledge into accessible, revisable context/tools without inventing policies.
- Define who can request work, who supervises, what authority transfers to the agent, and how contested decisions are escalated.
- Pilot representative tasks, compare human baseline, measure trust and human attention saved, and gradually increase autonomy.
- Provide staff/customer onboarding, exception ownership, business continuity on model/tool outage and communication plans.
- Retire manual controls only when the new operating model produces reliable equivalent-or-better outcomes for real stakeholders.

## Permission boundary

A skill cannot confer production permissions. Never treat a prompt to 'complete the migration' as blanket authorization for data deletion, external messages, financial commitments or secret extraction. Request the minimum necessary approval and use the actual harness's permission tools. Avoid credentials in handoff documents.

**Optional output:** `assets/templates/TRANSITION-PLAN.md` and `assets/templates/RELEASE-DECISION.md`.
