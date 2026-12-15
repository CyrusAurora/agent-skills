# Technology and modularity decisions

Use when deciding new language/runtime, service boundaries, APIs, plugin architecture or performance characteristics. Prefer *future-facing* technology without fetishizing novelty.

## Language fit, not a dogmatic whitelist

- **Go:** strong candidate for services, APIs, concurrency and operational simplicity.
- **Rust:** strong candidate for resource-sensitive, secure, concurrent or performance-critical components, accepting higher initial complexity.
- **Zig:** consider for low-level tooling and explicit control; verify current compiler/package ecosystem.
- **Mojo:** investigate for specialized AI/numeric workloads; verify actual runtime, toolchain, deployment and library support today.
- **MoonBit / Wasm-oriented tools:** consider for portable sandboxed capabilities; verify maturity and compatible host.
- **TypeScript/other:** may be best for web UX, integration ecosystems, or fast experiments. Existing C/C++/Java components are not inherently bad simply because they are old; replace them when new architecture or measured value warrants it.

Measure the bottleneck first: query design, I/O, architecture, queues, memory, serialization and network often dominate language choice. Propose a representative prototype/benchmark and evaluate correctness, security, ergonomics for coding agents, ecosystem maturity, performance, cost and operational fit.

## Pluginability at meaningful seams

Distinguish **stable capability contracts** from **replaceable providers**. Use adapters/plugins when variability, vendor choice, domain extension or isolation warrants them, not for every function or table. Assess:

- Contract shape: API/schema, versioning, lifecycle, dependencies and observability.
- Process boundary: in-process where safe and justified; out-of-process services, HTTP/gRPC, events or Wasm where polyglot isolation helps.
- Effects: authentication, permissions, error handling, retries, resource limits and upgrade/rollback compatibility.
- AI accessibility: machine-readable, permissioned tools and rich feedback, not UI automation as the only interface.

Avoid unbounded microservices, universal plugin kernels and forced full DeepSeek Harness dependency without evidence. The mission and measurable system properties decide.

**Artifact:** optional `assets/templates/ARCHITECTURE-DECISION.md`. Include rejected alternatives and a falsifying benchmark, not just a technology list.

## AI-friendliness is an end-to-end property

Evaluate how well an agent can **locate behavior, make a bounded change, receive actionable compiler/tool feedback, test the result and understand runtime failure**. Strong typing and fast native execution can help, but are insufficient without coherent contracts, isolated tests, current docs and observable effects. A language that is new or markets itself as AI-native is not automatically the best production language. Build a small representative prototype or benchmark when the distinction is material.
