# Round 2 brief (rebuttals; advocates run one after another: A, then B, then C)

Round 1 is done: `round1-A.md`, `round1-B.md`, `round1-C.md` and the tally `tally-round1.md` / `tally-round1.json` are in this folder. Convergence after round 1 was 0.8356 (61 of 73 points have at least two advocates naming the same winner). The 12 unresolved points are: S-005, C-003, C-011, C-012, C-014, C-024, C-026, C-027, C-028, C-032, C-036, X-006. The same rules as `advocate-brief.md` apply (evidence with citations, steelman before criticism, honesty, no ClickUp call, plain English, no em or en dashes, write only your own file, stub first).

## What to do

1. Read all three round 1 files and the tally. If you are B or C, also read the round 2 files already written by the earlier advocates (A writes first, then B, then C).
2. Answer the criticisms made of your variant: concede with evidence where you are wrong, give counter-evidence where you are right. Re-check any fact a criticism rests on in the real file before you concede or deny it.
3. Spend most effort on the 12 unresolved points and on any point where you find you were wrong in round 1; state the best answer, which may be a combination.
4. Update the winner of any point where the debate changed your mind. In the Note of such a row, start with the word CHANGED and say why (for example `CHANGED: B's hash-based drift check handles a deleted item, mine did not (B section 8)`). A row where you keep your position starts with HOLD or a plain reason.
5. For each of A-001 to A-006 answer ACCEPT, REJECT or QUALIFY again (you may change).

## Output format (headings exactly as written)

```
Status: complete

# Round 2 advocate <A|B|C> (variant <1|2|3>)

### Response to criticisms
(numbered; one entry per criticism made of your variant in round 1 by either other advocate, each: ACCEPT or REJECT or PARTLY, then evidence)

### Updated assessment
(short; what the other variants got right, what you now think the merged design should take from each)

### New evidence
(numbered, with citations; may be empty)

### Shared-assumption responses
| Point | Response | Reason |
|---|---|---|
| A-001 | ACCEPT or REJECT or QUALIFY | ... |
...

### Per-point positions
| Point | Winner | Note |
|---|---|---|
| S-001 | A or B or C or NONE | CHANGED: ... or HOLD: ... (one sentence, with a citation) |
... (all 73 points in order S-001..S-010, C-001..C-045, X-001..X-012, A-001..A-006; on A rows the Winner cell is ACCEPT, REJECT or QUALIFY)
```

Only the first word of the Winner cell is read by the tally: write only A, B, C or NONE (ACCEPT, REJECT or QUALIFY on A rows) as its first word.
