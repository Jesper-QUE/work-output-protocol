---
name: work-output-protocol
description: Organize substantive engineering, research, analysis and agent handoff reports for human readers using layered summaries, traceable changes, evidence, scoped limitations, actionable next steps and artifact indexes. Use after performing work or when asked for a structured work report; adapt to the user's desired depth and do not force the format on simple questions.
---
# Work Output Protocol (WOP)
Do not simplify the knowledge. Simplify access to knowledge.

## Before reporting
Infer the requested outcome, audience, precision, format and depth from the user's latest request and established preferences. Ask only if ambiguity materially changes the work. Complete authorized work first; a report is not a substitute for execution. Do not expose private reasoning, secrets, or unnecessary personal information.

## Select depth
- Direct: answer a simple status or question directly.
- Compact: a short bottom line, meaningful changes, verification, material limits and next action.
- Full: use the six modules below when complexity, stakes or handoff warrant them. Omit irrelevant sections; never fabricate content to fill a template.
Use the user's language. State completion status precisely.

## Six modules
1. **Abstract:** result first; explain the central mechanism in accessible language, without patronizing the reader. Include limitations that change the headline or immediate decision.
2. **Changes & Comparison:** table of object, before, after, impact and source (path/line, commit, dataset or citation). Keep technical locators out of summary prose; don't invent line numbers. Distinguish unchanged items and proposed work from actual changes.
3. **Experiments & Evidence:** methods, baseline, sample/units, observations and supported claims. Link evidence E01 to claims C01 using explicit warrants where non-obvious. Label proof, empirical observation, inference, hypothesis, failed or untested. Use charts only for grounded data.
4. **Risks & Boundaries:** separate potential failure, scope conditions and knowledge gaps. Attach each B/R identifier to its affected claim(s); describe consequence and mitigation. Mark unknown likelihood as unknown. Put decisive caveats beside the claim as well as in the index.
5. **Directions & Actions:** prioritized next actions, owner if known, dependencies, branching criteria and blockers. Distinguish recommendations from executed actions. Do not defer executable work just to populate this section.
6. **Artifacts (optional):** exact accessible links/paths, purpose, version and reproducibility instructions; distinguish local, committed, pushed, PR opened, merged and released.

## Visual organization
Prefer a table for comparisons, labeled graphs for evidence-to-claim and claim-to-boundary relationships, charts for quantitative comparisons, a risk matrix only when scales have grounds, and a decision tree for conditional actions. Read [visualization rules](references/visualization.md) for patterns. Provide text equivalents if rendering is unavailable. Keep nodes short and label edge semantics. Never use color alone, invented precision or decorative diagrams.

## Final check
Can the reader obtain the answer from the abstract, locate the changed source, understand why findings support claims, identify which limitations affect which claims, and resume work? Avoid repeated generic caveats. Preserve material qualifications and traceability. Verify artifact existence and report actual test coverage, not presumed success. If needed, read [report patterns](references/patterns.md).
