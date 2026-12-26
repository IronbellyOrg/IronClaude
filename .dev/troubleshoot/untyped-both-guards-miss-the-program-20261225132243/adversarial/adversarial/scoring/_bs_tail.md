
**Scoring record validation**: `uv run --no-project --no-sync python -I ~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py scoring-record.json --candidates candidate-inputs.json --report base-selection.md`; its result is saved as `validated-scoring.json` when it exits 0.

## Position-Bias Mitigation

Pass 1 read the variants in input order, pass 2 in reverse order; each was a separate evaluator that saw neither the other pass nor these totals (`scoring/pass-1.json`, `scoring/pass-2.json`). The orchestrator re-evaluated each disagreement with both pieces of evidence side by side (`scoring/reconcile.json`).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Re-evaluation |
|-----------|---------|--------|--------|-----------|---------------|
| COMP-2 | variant-1 | NOT MET | MET | DISAGREE | sided with pass 1: the edge case is named but not addressed |
| CORR-1 | variant-1 | MET | NOT MET | DISAGREE | sided with pass 1: the facts stated are true; the clash is an internal contradiction, counted under CORR-4 |
| CORR-5 | variant-1 | NOT MET | MET | DISAGREE | sided with pass 2: every claim it makes cites a run or a line |
| CLR-5 | variant-1 | NOT MET | MET | DISAGREE | sided with pass 1: no decision is stated for an edit its own Risks call a break |
| INV-2 | variant-1 | NOT MET | MET | DISAGREE | sided with pass 1: naming the interaction is not handling it |
| CLR-2 | variant-3 | NOT MET | MET | DISAGREE | sided with pass 1: the distinguishing launch guard edit has no name and no chosen form |
| CLR-5 | variant-3 | NOT MET | MET | DISAGREE | sided with pass 2: the timing re-run and the flipped row are stated next steps |
| INV-1 | variant-3 | NOT MET | MET | DISAGREE | sided with pass 2: the nothing-pending clause and the size limit are both treated |

Disagreements re-evaluated: 8 (variant-2: none)
Verdicts where the re-evaluation differs from pass 1: 3; from pass 2: 5

## Margin and Tiebreaker

- The top two candidates are variant-2 and variant-3. Their combined scores in the validated block differ by about 14 points on a 100-point scale, above the 5-point threshold.
- Tiebreaker applied: No.
- Debate performance, for the record: variant-2 won or shared every one of the 11 structural, content and contradiction points; variant-1 shared 3 (C-004, C-007, X-002); variant-3 shared 2 (C-002, X-001).

## Selection Rationale

Variant 2 is the base. It is the only proposal whose exact edits were run against today's scripts (Run 3, then Run 4 after the debate: no command went from refused to allowed), it keeps the owner's limit in both guards with a written reason for each, it changes the fewest lines of the launch guard, and its test plan names the rows. All three advocates, including the two arguing for the other variants, placed it first on every point where the variants differ.

Variant 1 cannot be the base: its worktree guard edit turns a command that is refused today into an allowed one, which its own Risks section states and Run 2 shows. Variant 3 keeps the owner's limit but refuses a message that is allowed today with no safety gain, was never run, and leaves its main edit unnamed.

### Strengths to Preserve from Base
1. The one-variable form in the launch guard (line 643 untouched, no new bracket in the pattern).
2. The "nothing pending" clause in the worktree guard.
3. The paragraph "Why nothing refused becomes allowed" and the measured comparison.
4. The named test rows, the version pins and the stale-version case.

### Strengths to Incorporate from Non-Base Variants
1. From the Variant 3 advocate (debate point N-3): word the launch guard argument so a reviewer can check it without following the loop: whenever a send or ask under the first name is seen, the pattern is today's text.
2. From the Variant 1 advocate (N-1) and the Variant 2 advocate's concession (N-2): name the rows with an empty `()` between two calls that stay allowed after the fix, as residual risks and as pinned test rows.
3. From all three advocates (A-001): state in writing that other spellings of the program name stay unseen, and keep the lookalike row.
4. From the Variant 2 advocate's concession 2 and Variant 1's critique: record the coverage of the measurement (now three level words and a session without a record, after Run 4).
5. From Variant 1 (U-005): a note that the name `LL_SI` is taken, so the implementer does not reuse it.
