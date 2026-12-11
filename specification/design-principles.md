# Design rationale / 理论基础

WOP borrows from three complementary traditions:
- Grice's cooperative principle: quantity (enough, not excessive), quality (adequately grounded), relation (relevance), manner (clarity and order). H. P. Grice, “Logic and Conversation” (1975), in Syntax and Semantics 3: Speech Acts, pp. 41–58.
- Toulmin's model: claim, grounds/data, warrant, backing, qualifier, rebuttal. Stephen E. Toulmin, The Uses of Argument (1958), Cambridge University Press. WOP maps these to explicit evidence–claim–boundary relationships, not a mandatory one-to-one correspondence.
- Scientific papers: abstract, methods, results, discussion, supplements; WOP adds changes, action dependencies and delivery state for ongoing work.

## Expected-answer space
A user may accept a set of answers rather than one ideal sentence. Dimensions include topic, precision, detail, language, form, and intended decision. Repeated mismatch creates repair effort. Structure gives the reader semantic entry points even when exact preferences are uncertain.

## Conceptual cost model
C = C_locate + C_understand + C_reconstruct + C_repair.
These components may interact; the expression is a conceptual bookkeeping device, not a calibrated additive measurement. A longer but indexed report can be easier to use than a short unstructured report.

## Design axioms
1. Information preservation: preserve material evidence, qualifiers and failures across layers; do not promise literal losslessness.
2. Attention allocation: prominence follows decision relevance, not rhetorical intensity.
3. Explicit relationships: connect claims to supporting and limiting evidence, and actions to dependencies.
4. Minimal reconstruction: use structure to reduce reader work, not to decorate.
5. Proportionality: adapt depth, avoid empty sections and redundant disclaimers.

## Hypotheses, not results
WOP may reduce retrieval/repair cost without materially reducing fact retention; graphics may help relationship reconstruction. Excessive tables and diagrams may instead increase load. These hypotheses require controlled comparison; alpha contains no human-subject or model benchmark results.
