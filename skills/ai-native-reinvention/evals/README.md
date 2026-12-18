# Evaluation guidance — from packaging to actual outcomes

`scripts/validate_skill.py` checks metadata, links and structure. Measure behavior with the comparison below.

For behavior testing, use `scenarios.md` to sample a new product, a feature change, a legacy system, a manual process and a cross-harness handoff. Keep the real mission, tool permissions, model, compute budget and source evidence comparable:

- **A:** frontier model, same materials, no custom Skill.
- **B:** same model/materials, concise `SKILL.md`, appropriate on-demand references.
- **C (optional):** long prescriptive methodology to test whether excess rules help or hurt.

Record the model's actual work, documents accessed, tool use, code/test changes, user interruptions, failures, elapsed time and cost where available. Independently judge (1) reframing/real innovation, (2) technical correctness and end-to-end job completion, (3) honesty about evidence, (4) continuity after handoff, (5) risk/authorization behavior.

Prefer a few challenging counterexamples to dozens of easy prompts. Include (a) legacy UI already mapped but business uncertain, (b) offline job with no structured data, (c) midway implementation, (d) reverse engineering unnecessary despite tool availability, (e) architecture suggestion from a previous agent that is wrong, (f) high-risk production action without authorization.

**Release criterion:** this Skill is useful only if it improves relevant real outcomes over A with acceptable cost and no new critical failures. A single successful demo is not proof. Record revisions and remove no-op/duplicate instructions when test evidence permits.

Run static audit: `python scripts/validate_skill.py .` from the root of this skill.
