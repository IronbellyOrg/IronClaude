# Round 1 Advocate Brief (common to all three advocates)

You are an advocate agent in a structured adversarial debate (sc-adversarial-protocol, Mode A, depth standard, Round 1, parallel).
Model: the session's current model (Mode A default; no override; served backend unknown, never claim one).
Focus areas: correctness, coverage, deviation-classification.

A = /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial

## Read before writing

1. A/debate-rules.md (binding adjudication rules, grading rules, write discipline).
2. Your own variant, both other variants: A/variant-1-original.md, A/variant-2-original.md, A/variant-3-original.md.
3. A/diff-analysis.md (the 38 debate points: S-001..S-010, C-001..C-011, X-001..X-010, promoted A-009..A-015).
4. The three calibration reports (paths in debate-rules.md).
5. Ground truth: read the plan, source.md, story 915.md and every repository line you rely on. You must personally read any line you cite.

## RULES

1. Argue for your variant's strengths with EVIDENCE: cite full repository-relative paths with line numbers.
2. STEELMAN each opposing variant BEFORE critiquing it: state the strongest version of its argument and what it genuinely gets right, then critique.
3. Acknowledge genuine weaknesses in your own variant honestly. Winning is not the goal; a correct merged verdict is. When the ground truth goes against your variant on a point, concede it.
4. Apply the grading rules in debate-rules.md exactly: Blocking needs Decision, Missing or Safety with a named affected action and evidence. A reviewer label (HIGH/MEDIUM/LOW) is not a grade.
5. Obey the lead adjudication rules 1-10 in debate-rules.md. In particular: no new findings outside the three cards; deduplicate the scratch-lifecycle topic (C-001); do not lift or route around the headless hold; do not require #916 production migrations; distinguish campaign slot data, the `cli/lab` framework package and the plan's unverified `src/superclaude/cli/eval/slots/` reserve, and do not propose a replacement package location.
6. Speculative claims must be labelled SPECULATIVE.
7. For EACH promoted shared assumption A-009..A-015 respond with exactly one of ACCEPT / REJECT / QUALIFY (with conditions or counter-evidence). Omitting one is flagged as an omission.

## Output: exactly one file, your assigned path

STUB FIRST: write the file with every heading below and `<!-- TODO -->` under each, then fill each section in place as you finish it.

```markdown
# Round 1: Advocate for Variant <N> (<persona>)

## Position Summary
<1-3 sentences>

## Steelman: Variant <X>
<strongest version of its argument; what it gets right; then your critique>

## Steelman: Variant <Y>
<same>

## Key Strengths Claimed
1. <strength, with full path:line evidence>

## Weaknesses Identified in Other Variants
1. <Variant X / finding or point ID: critique with full path:line evidence>

## Concessions
- <genuine weaknesses in your own variant>

## Shared Assumption Responses
| A-NNN | Response | Conditions or counter-evidence (full path:line) |
|---|---|---|
| A-009 | ACCEPT/REJECT/QUALIFY | ... |
... one row each for A-009 to A-015

## Per-Point Positions
| Point | Winner | Grade or response | Grounded evidence (full path:line) | Confidence |
|---|---|---|---|---|
| S-001 | ... | n/a | ... | <50-100>% |
... one row for EVERY one of the 38 points: S-001..S-010, C-001..C-011, X-001..X-010, A-009..A-015
```

Per-Point Positions vocabulary (use exactly these tokens; the orchestrator computes convergence from them mechanically):

- Winner: `V1`, `V2` or `V3`; or a `+`-joined combination in ascending order (`V1+V3`, `V1+V2+V3`) when those variants' treatments are equally correct; or `NONE` when no variant's treatment is correct (then state the correct treatment in the evidence cell). For C and X points the winner is the variant whose treatment (finding upheld or rejected, and its grade) matches the grounded truth best. For S points the winner is the variant whose structure the merged card should follow. For A points the winner is the variant whose implicit reliance is best founded, or `NONE`.
- Grade or response: for C and X points one of `Blocking-Decision`, `Blocking-Missing`, `Blocking-Safety`, `Medium`, `Note`, `Not-a-defect`, or `n/a` when the point is not about one finding (C-011, intra-variant presentation points). For A points one of `ACCEPT`, `REJECT`, `QUALIFY`. For S points `n/a`.
- Confidence: 50-100%. Never 100% unless every advocate could only concede the point.

Write only your assigned file. No product edits, no git, no mutating Bash, no network, no headless claude. Return only the path and a one-line status.
