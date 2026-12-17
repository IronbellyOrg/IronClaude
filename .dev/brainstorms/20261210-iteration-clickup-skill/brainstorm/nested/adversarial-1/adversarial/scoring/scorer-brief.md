# Qualitative scorer brief (Step 3 of the adversarial protocol)

You score three design specifications of the iteration ClickUp skill on the 30-criterion additive binary rubric, with a Claim-Evidence-Verdict (CEV) entry for every criterion and variant (90 verdicts). Variants: A = `../variant-1-opus-architect.md`, B = `../variant-2-sonnet-analyzer.md`, C = `../variant-3-haiku-backend.md`. Source requirements: the owner's brief `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/seed-brief.md` (the eight questions, fixed decisions, constraints) and `../variant-brief.md`. Context you may use: `../diff-analysis.md` (it records which facts were checked against files and who was right), `../debate/tally-round2.md` and `../invariant-probe.md`. You may read any real file to check a claim. Design only; no ClickUp call; write only your own output file; stub first then fill in place; plain English, no em dashes or en dashes.

## Rules of the rubric

- Each criterion is MET (1) or NOT MET (0). No partial credit. MET needs a specific cited piece of evidence (a quote or a section reference in that variant); if you cannot cite it, the verdict is NOT MET.
- Judge each variant on its own text. Do not let the order in which you read them or the debate outcome decide a verdict; do not reward length.
- The criteria:

**Completeness (C1 to C5):** C1 covers all explicit requirements of the owner's brief (the eight questions, the fixed decisions, the constraints); C2 addresses edge cases and failure scenarios; C3 includes dependencies and prerequisites (planning skill, token, list and field ids, installed skills); C4 defines success or completion criteria (what "done" means for each step and for a run); C5 states what is explicitly out of scope.
**Correctness (K1 to K5):** K1 no factual errors or hallucinated claims (check against the real files); K2 technical approaches are feasible with the stated constraints (including what ClickUp calls are verified versus UNVERIFIED); K3 terminology used consistently and accurately; K4 no internal contradictions; K5 claims supported by evidence or rationale in the document.
**Structure (S1 to S5):** S1 logical section ordering; S2 consistent hierarchy depth; S3 clear separation of concerns; S4 navigation aids (tables, cross-references, an index); S5 follows the conventions of a skill design in this repository (thin command, protocol skill, refs, scripts, tests, error codes).
**Clarity (L1 to L5):** L1 unambiguous language (no "should consider", "might", "as appropriate"); L2 concrete rather than abstract (named files, scripts, fields, checks); L3 each section has a clear purpose; L4 terms and acronyms defined on first use; L5 actionable next steps and decision points clearly identified.
**Risk Coverage (R1 to R5):** R1 at least 3 risks with probability and impact; R2 a mitigation for each; R3 failure modes and recovery procedures; R4 external dependencies and their failure scenarios (ClickUp API, GitHub, the planning skill); R5 a monitoring or validation mechanism for risk detection (read-back, verify step, tests).
**Invariant and Edge Case Coverage (E1 to E5):** E1 boundary conditions for collections (empty, single element, maximum size, paging); E2 state variable interactions across components (journal, mapping, receipt, approval, preview); E3 guard condition gaps (missing validation, unguarded assumptions); E4 count divergence (off-by-one, inclusive and exclusive ranges, counts that must add up); E5 interaction effects when features combine (rollover with create, hand edit during apply, two writers).

## Output format

```
Status: complete

# Qualitative scoring, pass <1 or 2> (order <A, B, C or C, B, A>)

## 1. Completeness
| Criterion | Variant | Verdict | Evidence |
|---|---|---|---|
| C1 all explicit requirements of the brief | A | MET or NOT MET | Claim: ... Evidence: "..." (section ref). Verdict: MET. |
... (one row per criterion and variant, in the order of your pass)

## 2. Correctness
... (same table, K1 to K5)
... (Structure, Clarity, Risk Coverage, Invariant and Edge Case Coverage)

## Totals
| Variant | C | K | S | L | R | E | Total of 30 |
```

The first cell of a row starts with the criterion code (C1, K3, E5 and so on); the second cell is exactly A, B or C; the third cell exactly MET or NOT MET. Do not put the pipe character inside any cell. 90 rows are required.
