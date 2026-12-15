# Know your unknowns

All 11 demo pages display their prompt. Preserve the official text as provenance; adapt only the reusable template.

## U1 — Blindspot pass

- **Phase:** Pre-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/01-blindspot-pass.html
- **Official prompt:** “I'm adding a new SSO auth provider to Acme but I've never touched the auth module. Do a blindspot pass: find my unknown unknowns in this part of the codebase, explain each one, and tell me how to prompt you better for the implementation.”
- **Reusable template:** I'm adding `{{change}}` to `{{project}}` but I've never touched `{{area}}`. Do a blindspot pass: find my unknown unknowns, explain each one, and tell me how to prompt you better for the implementation.
- **Build:** Use code, docs, and history to identify landmines, hidden conventions, missing concepts, and prior attempts. End with improved prompts grounded in the findings.

## U2 — Teach me my unknowns

- **Phase:** Pre-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/02-color-grading-explainer.html
- **Official prompt:** “I don't know what color grading is but I need to grade the Acme launch video. Teach me color grading well enough that I understand my unknown unknowns and can prompt you with real vocabulary.”
- **Reusable template:** I don't know what `{{domain}}` is but I need to `{{task}}`. Teach me enough to understand my unknown unknowns and prompt you with real vocabulary.
- **Build:** Create a vocabulary ladder, concrete before/after examples, manipulable controls where the domain benefits from them, and a prompt builder using the learned terms.

## U3 — Four design directions

- **Phase:** Pre-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/03-design-directions.html
- **Official prompt:** “I want a review-queue dashboard for Acme but I have no visual taste and don't know what's possible. Make me one HTML page with 4 wildly different design directions so I can react to them.”
- **Reusable template:** I want `{{product}}` for `{{context}}` but I cannot yet describe the visual direction. Make one HTML page with four radically different directions so I can react to them.
- **Build:** Make the directions mutually distinct in structure and information density. Provide a lightweight way to record “steal/skip” reactions and copy the resulting feedback.

## U4 — Mock before you wire

- **Phase:** Pre-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/04-toolbar-mock.html
- **Official prompt:** “Before wiring anything up, make a single HTML file mocking Acme's new frame-annotation toolbar with fake data. I want to react to the layout before you touch the real app.”
- **Reusable template:** Before wiring anything up, make a single HTML file mocking `{{feature}}` with realistic fake data. I want to react to the layout before you touch the real app.
- **Build:** Focus on the decision under review, offer only materially different placements/behaviors, and make feedback easy to state. Mark all data and behavior as prototype-only.

## U5 — Brainstorm the intervention

- **Phase:** Pre-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/05-churn-brainstorm.html
- **Official prompt:** “Here's my rough problem: Acme users churn after onboarding. Search the codebase and brainstorm 10 places we could intervene, from cheapest to most ambitious. I'll tell you which ones resonate.”
- **Reusable template:** Here's my rough problem: `{{problem}}`. Search the available evidence and brainstorm 10 places we could intervene, from cheapest to most ambitious. I'll tell you which ones resonate.
- **Build:** Tie each option to an actual leverage point, display cost/impact/evidence/risks, and let the user mark resonance before copying a concise response.

## U6 — The interview

- **Phase:** Pre-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/06-interview.html
- **Official prompt:** “Interview me one question at a time about anything still ambiguous in the annotation-export feature. Prioritize questions where my answer would change the architecture.”
- **Reusable template:** Interview me one question at a time about anything still ambiguous in `{{scope}}`. Prioritize questions where my answer would change the architecture.
- **Build:** Ask one high-blast-radius question at a time. When converting an already completed interview to HTML, show decisions, remaining unknowns, consequences, and the resulting implementation prompt.

## U7 — Point at a reference

- **Phase:** Pre-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/07-reference-port.html
- **Official prompt:** “This Rust crate in vendor/rate-limiter implements the exact backoff behavior I want. Read it and reimplement the same semantics in our TypeScript API client — but first show me a semantics map so I can confirm you understood it.”
- **Reusable template:** This `{{reference}}` implements the exact behavior I want. Read it and reimplement the same semantics in `{{target}}` — but first show me a semantics map so I can confirm you understood it.
- **Build:** Map each source concept to a target concept, quote the decisive source excerpts, identify semantic traps and edge cases, and stop before implementation when confirmation is required.

## U8 — The tweakable plan

- **Phase:** Pre-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/08-implementation-plan.html
- **Official prompt:** “Write an implementation plan for annotation export as HTML, but lead with the decisions I'm most likely to tweak: data model changes, new type interfaces, and anything user-facing. Bury the mechanical refactoring at the bottom — I trust you on that part.”
- **Reusable template:** Write an implementation plan for `{{feature}}` as HTML, but lead with the decisions I'm most likely to tweak: `{{decisions}}`. Put mechanical work later.
- **Build:** Order by reversibility and likelihood of user intervention, not execution sequence. Show alternatives beside tweakable decisions and collapse trusted mechanics.

## U9 — Implementation notes

- **Phase:** During implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/09-implementation-notes.html
- **Official prompt:** “Keep an implementation-notes file as you build the export feature. If you hit an edge case that forces you to deviate from the plan, pick the conservative option, log it under ‘Deviations’, and keep going.”
- **Reusable template:** Keep implementation notes as you build `{{feature}}`. If an edge case forces a deviation, take the authorized conservative option, log the deviation and evidence, and continue.
- **Build:** Show planned versus actual decisions, timestamped deviations, evidence, impact, and follow-up questions. Do not disguise unresolved authorization gates as routine deviations.

## U10 — The buy-in doc

- **Phase:** Post-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/10-pitch-doc.html
- **Official prompt:** “Package the prototype, the spec, and the implementation notes into a single doc I can drop in Slack to get buy-in on shipping annotation export. Lead with the demo.”
- **Reusable template:** Package `{{prototype}}`, `{{spec}}`, and `{{implementation notes}}` into one HTML document for buy-in on `{{change}}`. Lead with the demo.
- **Build:** Lead with observable behavior, then problem, evidence, trade-offs, risks, objections, rollout, and named decisions/sign-offs.

## U11 — Quiz me before I merge

- **Phase:** Post-implementation
- **Page:** https://thariqs.github.io/html-effectiveness/unknowns/11-change-quiz.html
- **Official prompt:** “I want to make sure I understand everything that happened in this change before I merge. Give me an HTML report on the export-feature diff — context, intuition, what was done — with a quiz at the bottom that I must pass.”
- **Reusable template:** I want to understand everything that happened in `{{change}}` before I merge. Give me an HTML report covering context, intuition, and implementation, with a quiz at the bottom that I must pass.
- **Build:** Ground questions in the real change, explain why wrong answers are wrong, link remediation to the relevant section, and avoid trivial recall questions.
