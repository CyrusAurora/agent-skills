# Source notes, provenance and updating discipline

The material here is **design inspiration**, not a set of automatically installed dependencies. Recheck current repository state and model documentation for time-sensitive claims.

## Legacy distillation

- AIHOT public repository: https://github.com/KKKKhazix/AIHOT . Ideas used: distilling a legacy implementation into functional documentation and a handoff; independent model scrutiny; fresh implementation; repeated audit; operational comparison.

## Skill writing, recent or actively maintained

- OpenAI, skill-creator: https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md . Key points: concise trigger and body, references loaded on demand, appropriate degrees of freedom, test actual scripts and realistic prompts.
- OpenAI Codex skill-creator sample: https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/skill-creator/SKILL.md . Assumes competent model; avoid generic advice and scope creep.
- Matt Pocock's actively developed skills: https://github.com/mattpocock/skills ; writing reference: https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md ; handoff: https://github.com/mattpocock/skills/blob/main/skills/productivity/handoff/SKILL.md ; task slicing: https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md . Inspired by conditional context pointers, concise composability, domain vocabulary, blocker edges, targeted fresh-session handoff. We do not reproduce Matt's repo or claim his workflows are required.
- Agent Skills open standard / current Cloudflare guide (updated 2026-10-29): https://developers.cloudflare.com/agents/concepts/agent-skills/

## Optional architecture examples (actively verify)

- DeepSeek Harness: https://github.com/deepseek-ai/deepseek-harness . Inspires plugin/service seams and composability, **not** universal app runtime recommendation.
- DeepSeek superagent research prototype: https://github.com/deepseek-ai/dsh-superagent-prototype . Inspires router/worker, task separation and long-running autonomy; check limitations before production use.
- Fission AI OpenSpec: https://github.com/Fission-AI/OpenSpec . Dynamic artifacts and non-fixed entry points.
- GitHub Spec Kit: https://github.com/github/spec-kit . Idea validation / specifications / planning, useful when needed but not default.

## Application rule

Prioritize evidence within 90 days when it might change a recommendation. Older methods are included above only when explicitly requested by user or from actively maintained primary repositories. Distinguish observation, derived judgment and author claim. Don't paste historical model version numbers as current truth.

## Specialist execution engines (live official sources; revalidate before recommendation)

- REA: https://github.com/morluto/rea ; official specialist skill linked from its README and repository: https://github.com/morluto/rea . Investigate artifact/behavior evidence only when needed; tooling availability differs by target and analysis provider.
- Keploy: https://github.com/keploy/keploy . eBPF-derived capture and replay in supported environments; confirm privileges/protocols and privacy.
- PM4Py: https://github.com/process-intelligence-solutions/pm4py . Open-source AGPL-3.0 version; may require separate terms for proprietary deployment.
- Frida: https://github.com/frida/frida ; angr: https://github.com/angr/angr ; AFL++: https://github.com/AFLplusplus/AFLplusplus ; Z3: https://github.com/Z3Prover/z3 . Dedicated runtime instrumentation, binary symbolic analysis, fuzzing and SMT solving. Verify each current release/license before installation.
- Debezium: https://github.com/debezium/debezium ; OPA: https://github.com/open-policy-agent/opa ; OTel eBPF: https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation . Optional deployment/infrastructure technologies, not thinking methods or universal dependencies.

**Selection principle:** Avoid generic browser/computer-use/code-search wrappers if the current harness already supplies equivalent capabilities. A tool belongs here only if it brings an independent domain-specific execution/analysis capability.

## Packaging references

- [Agent Skills specification](https://agentskills.io/specification): minimal `SKILL.md` frontmatter, relative links, progressive disclosure, optional resources. Checked as release packaging guidance, not as a recipe for product invention.
- [OpenAI Skill Creator](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md): concise skills, only add knowledge not already possessed, match instruction freedom to fragility, test real prompts.
- [Matt Pocock / writing-for-agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md): context pointers, behavioral no-op pruning, minimal cross-session handoff. Inspiration only; no copying of proprietary workflows or treating planning as mandatory.
- [REA official agent skill](https://github.com/morluto/rea/blob/main/.agents/skills/reverse-engineer-anything/SKILL.md): a skill-only install is not guaranteed to register its MCP server; current published provider and main repository may differ.

Scientific/business design judgments here are synthesis, not universal proof. Don't claim any specific framework or model is definitively SOTA without live verification at time of use.
