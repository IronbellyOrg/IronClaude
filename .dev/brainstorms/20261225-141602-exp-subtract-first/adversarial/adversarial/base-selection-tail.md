
## Position-Bias and Disagreement Log

Pass 1 read the drafts in input order, pass 2 in reverse. Five of 90 verdicts disagreed. Final verdicts, with reasons in `reconcile.json`:

| Draft | Criterion | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| variant-1-opus-architect | CORR-1 | MET | NOT MET | MET | Its counts and citations were recounted and hold; leaving out the repair is a scope choice, not a false statement |
| variant-1-opus-architect | CORR-2 | NOT MET | MET | NOT MET | It counts lines without `.dev/` while admitting cases whose source lives under `.dev/` |
| variant-2-sonnet-refactorer | CORR-1 | MET | NOT MET | MET | Its counts hold; worker-written refs are a feasibility fault, not a false fact |
| variant-2-sonnet-refactorer | CLR-4 | MET | NOT MET | NOT MET | "adviser", "repair" and "fault family" are used without a definition |
| variant-3-haiku-qa | RISK-2 | MET | NOT MET | NOT MET | Two listed risks have no mitigation |

## Debate Performance

Points won in Step 2 (from the scoring matrix of `debate-transcript.md`, counting the draft whose approach the consensus mostly follows; mixes count for each named draft): V1 10, V2 14, V3 7.

## Margin Analysis

- Top score: variant-1-opus-architect 0.9350. Second: variant-2-sonnet-refactorer 0.8811. Margin 0.0539.
- The margin is above 0.05, so no tiebreaker was applied. Had it been, debate performance would have favoured V2.

## Selection Rationale

variant-1-opus-architect is the base. It has the highest combined score, driven by the most complete section set and the most concrete statements (exact model ids, counts, a run plan with call numbers). It is not adopted as written: the debate replaced its pass rule, its "smaller" rule, its no-repair choice, its nine deliverables and its hand-written checks, and the fault probe added twelve required changes.

## Strengths to Preserve (from the base)

- Exact model ids and the rule that the served model is recorded for every call
- Coordinator-made snapshot preservation, proven by restoring
- The import check: old tests must import the export's own package
- Historical advice never reaches a run; the brief is cut at `Steps:`
- The names rule for hidden checks
- Tables for models, pass rule and run plan

## Strengths to Incorporate (from the other drafts)

- From V2: seven deliverables; short numbered decisions with rejected options; byte-equal prompts apart from the rulings block; the early real probe call; counted files include delivered `.dev/` files; selection without a line limit; side-by-side medians; leaving a twice-broken pair out of both sides
- From V3: both sides keep today's eligible repair; hidden checks start from historical tests with a criterion-to-check map; the reachability stop; binary files excluded from line counts; "unknown" when counter evidence is missing; whole-input hash inventory; boundary tests for the pass rule
- From the fault probe: the twelve fixes listed in `invariant-probe.md`
