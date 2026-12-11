# Visual evidence and decision rules
Choose a visual by the question, not by a fixed quota. Keep a readable fallback.
- Comparison: aligned table with consistent units, baseline and denominators.
- Time series: labels, scale, sample definition and missing-data notes.
- Evidence map: directed edges labeled supports, qualifies, contradicts, or requires. IDs must match the report. A correlation edge is not a causal edge. Explicitly mark hypothetical edges.
- Risk matrix: define severity and likelihood ordinal scales and their source; do not multiply arbitrary ordinal ratings into a precise score. Use a separate unknown-likelihood list. Scope conditions and epistemic gaps are not probability estimates.
- Action tree: label branch conditions and dependency direction; mark blocked, optional, pending and completed.
- Accessibility: readable labels, no color-only meaning, no unnecessary crossing edges. Split complex graphs; give a table/text equivalent.
Use portable Mermaid flowchart syntax with ASCII IDs and quoted labels. Avoid HTML, custom scripts, external assets, or platform-specific syntax. Example:

```mermaid
flowchart LR
  E01["E01: measured time"] -->|supports| C01["C01: faster on tested workload"]
  B01["B01: one environment"] -->|qualifies| C01
  C01 -->|motivates| A01["A01: benchmark other environments"]
```

Fallback: E01 supports C01; B01 qualifies C01; C01 motivates A01.
