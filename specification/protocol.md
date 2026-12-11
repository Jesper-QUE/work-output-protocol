# WOP specification v0.1.0-alpha

MUST denotes a required constraint, SHOULD a default that can be adapted, MAY an option.

## 0. Expectation alignment
Infer goal, audience, scope, desired precision, language and deliverable. Prefer established preferences and explicit instructions over defaults. Ask only for material ambiguity. Do not confuse a request for one status fact with a full report.

## 1–6. Report modules
| Module | Required when applicable | Preferred format |
|---|---|---|
| Abstract | Actual status, key result, accessible mechanism, decisive caveats | concise prose |
| Changes | actual before/after, effect, evidence locator | table |
| Evidence | method, result, baseline, units, coverage, inference warrant | table/chart/argument graph |
| Boundaries | affected claim, scope, risk or uncertainty, consequence, mitigation | labeled graph/table |
| Actions | priority, dependency, decision criterion, execution status | prose/tree |
| Artifacts | existing verified location, version, reproducer, sync status | index |

A report MUST distinguish results from plans, and observation from inference. It MUST preserve material conditions in the same reading layer as the corresponding claim. Source locators belong mainly in comparison tables or indexes. The main narrative SHOULD be coherent without reading file paths.

## Relation model
Use stable report-local identifiers if useful: E evidence, C claim, B boundary, R risk, A action. Relations: supports, qualifies, contradicts, motivates, requires. A warrant explains why evidence supports a claim. Backing may justify the warrant. A boundary may be a restriction, counterexample condition, or missing inference—not necessarily a probable failure. Do not infer an unmeasured probability. A claim without adequate support MUST be marked unverified or hypothetical.

## Severity and prominence
A risk that changes the immediate decision MUST be surfaced in the abstract. For others, use qualitative severity with explicit rationale; optionally plot a grounded likelihood/severity matrix. Unknown remains unknown. A claim's confidence and a risk's probability are distinct.

## Depth and delivery
Direct, compact or full mode. Skip empty sections. Progressive disclosure is not concealment: the reader must not need an appendix to discover a material caveat. Diagrams are optional unless they materially aid retrieval or interpretation. Complete authorized work before reporting; label blockers and user decisions explicitly. No secrets or unnecessary private data.

## Conformance
A report conforms when its relevant modules are present, claims trace to evidence, limitations match claims, status is truthful, and artifact links are verified. No formal machine schema or performance guarantee is claimed by this alpha.
