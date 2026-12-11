# Work Output Protocol (WOP)

**Do not simplify the knowledge. Simplify access to knowledge.**

WOP is a model-agnostic reporting protocol for engineering, research and agent handoffs. It organizes evidence, conclusions and limitations without sacrificing technical detail or forcing readers through a chronological activity log.

Version: **v0.1.0-alpha** — design proposal, not an empirically validated intervention.

[简体中文](README.zh-CN.md) · [Specification](specification/protocol.md) · [Design principles](specification/design-principles.md) · [Visualization](skill/work-output-protocol/references/visualization.md)

## What changes?
| Question | Module | Medium |
|---|---|---|
| What happened and why? | Abstract | Plain language |
| What changed? | Changes | Comparison table |
| Why believe it? | Evidence | Data, warrants, diagrams |
| Where does it fail? | Boundaries | Scoped edges, risks |
| What next? | Actions | Priorities, decision tree |
| Where is the full work? | Artifacts | Versioned index |

```mermaid
flowchart LR
  E["Evidence"] -->|supports| C["Claim"]
  B["Boundary"] -->|qualifies| C
  C -->|motivates| A["Action"]
```

Evidence supports a claim; a boundary qualifies it; the claim motivates an action.

## Use
Copy the entire [skill/work-output-protocol](skill/work-output-protocol/) directory to a skill location supported by your Codex installation (for example, a repository's .agents/skills directory where supported). Invoke work-output-protocol for a substantial work report. For other models, provide its SKILL.md and relevant references as instructions. No runtime dependencies.

- [Compact template](templates/compact.md) / [Full template](templates/comprehensive.md)
- [Engineering](examples/software-engineering.md) / [Empirical research](examples/scientific-research.md) / [Mathematics](examples/mathematical-research.md)
- [Evaluation plan](evaluation/methodology.md) / [Benchmark tasks](evaluation/benchmark-tasks.md)

Run `python3 tests/validate.py` for static repository checks. Mermaid rendering and human performance require separate evaluation.
MIT licensed. Contributions and replication reports welcome.
