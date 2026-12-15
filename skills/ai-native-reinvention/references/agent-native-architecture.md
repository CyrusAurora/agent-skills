# Architecting for agents as primary actors

Use when designing a new agent-native product or checking whether an existing proposal is simply old software with a chatbot attached.

## Agent operating contract (six questions)

1. **Mission:** what outcome, service level, cost and external constraints does the actor optimize?
2. **Intelligence:** what judgment requires model reasoning vs deterministic computation?
3. **Context / memory:** which live states, domain policies, provenance, history and environment snapshots are available and refreshable?
4. **Tools / effectors:** what actions can it perform, with typed inputs and observable results? Which are idempotent, reversible or expensive?
5. **Authority / responsibility:** which actions can proceed autonomously, which require human/other approval, and who owns the real-world result?
6. **Evaluator:** how will the environment independently show success/failure, quality, cost, drift and unintended impact?

Design for actions and feedback, not only chat and retrieval. Context is a continuously scoped working set, not a warehouse of static PDF files. Memory must distinguish durable facts from unverified speculation and support correction.

## Architectural freedom

Possible forms include a single agent loop, role-specialized workers, workflow with agent decisions, event-driven agent, background invisible service, or an AI-augmented deterministic engine. Prefer the simplest shape that meets demonstrated needs. Coordination, queues, durable execution and watchdogs may be necessary for long-running tasks; a prototype often does not need them.

Examples from DeepSeek Harness / Super-agent to assess, **not blindly copy**: capability services and provider interfaces, Router vs Worker separation, task/event isolation, resumable state, environment/computation separation, cross-channel delivery, health monitoring. Never assume its research prototype is a generic production base.

## System qualities agents need

- **Discoverable capability surface:** names, schemas, clear effects, examples, current limits and permissions.
- **Typed and inspectable I/O:** stable contracts and error reports that can be understood without reading implementation code.
- **Observability:** task IDs, tool traces, state changes, business outcomes and auditable decisions.
- **Safe execution:** scoped credentials, sandbox and approval boundaries, quotas, cancellation, retries, idempotency and recovery.
- **Adaptability:** model/provider and capability substitutions with evaluations; avoid both tight model lock-in and pointless plugin layers.
- **Deterministic islands:** authorization, accounting, settlement, invariants and safety-critical decisions need non-probabilistic enforcement where appropriate.

**Relevant artifact:** `assets/templates/AGENT-OPERATING-BLUEPRINT.md`. A small application may require only a subset; do not generate a sprawling architecture for a basic mission.

## Required distinction: autonomy vs governance

An agent may choose **how** to pursue an authorized objective. This does not permit it to infer signing authority, spending limits, access privileges or an external commitment from a mission statement. Enforce consequential rules through real technical/business controls outside the prompt. An agent-friendly system should expose both actions and **independent completion signals**, with explicit partial and failed states. Compare a fully autonomous design to a simple deterministic service when outcomes would be equal or better without AI.

For data, tool and feedback readiness see [data and environment](data-and-environment.md). For business/org change see [operating-model change](operating-model-change.md).
