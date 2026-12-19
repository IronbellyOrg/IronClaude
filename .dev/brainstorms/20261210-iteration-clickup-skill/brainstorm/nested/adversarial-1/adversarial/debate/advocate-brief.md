# Advocate brief (all rounds)

You are an advocate in a structured adversarial debate between three design specifications of the same new skill (the iteration ClickUp skill). A = variant 1 (`../variant-1-opus-architect.md`), B = variant 2 (`../variant-2-sonnet-analyzer.md`), C = variant 3 (`../variant-3-haiku-backend.md`). The task they answer: `../variant-brief.md` and the owner's brief `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/seed-brief.md`. The comparison table of every point is `../diff-analysis.md` (73 debate points: S-001 to S-010 structural, C-001 to C-045 content, X-001 to X-012 contradictions, A-001 to A-006 shared assumptions; read it fully first, then the three variants).

Design only: no ClickUp call, no write other than your own output file. Write nothing but the file named in your prompt. Plain English, no em dashes or en dashes. Create the output file first as a stub with the headings below, then fill it in place.

## Rules

1. **Evidence.** Every claim cites a variant section (for example "B section 5 rule 2") or a file path with line. Where a point turns on a fact about an existing file (the receipts, the preview, the two stories.json files, clickup_claim.py, the planning design `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, WORKER-CONTRACT.md), read the file and say what it shows.
2. **Steelman first.** Before you criticize an opposing variant, state the strongest version of its argument and what it gets right.
3. **Honest.** Say plainly where your own variant is weaker. The winner of a point is the variant whose position is better for the owner's goals (no duplicates, nothing deleted or overwritten by surprise, plain-English approvals, resumable, small first build, consistent with the planning design), not necessarily yours. A winner token may be A, B or C, or NONE when no variant is adequate or the best answer is a combination none of them states (say what it is in the note).
4. **Shared assumptions.** For EACH of A-001 to A-006 you must answer exactly one of ACCEPT, REJECT or QUALIFY with a reason. Omitting one is flagged.

## Output format (headings exactly as written)

```
Status: complete

# Round <N> advocate <A|B|C> (variant <1|2|3>, <model> <persona>)

### Position summary
(1 to 3 sentences)

### Steelman of the opposing variants
(one paragraph for each of the two others)

### Strengths claimed
(numbered, each with a citation)

### Weaknesses identified
(numbered, each with a citation; include weaknesses of your own variant)

### Concessions
(numbered)

### Shared-assumption responses
| Point | Response | Reason |
|---|---|---|
| A-001 | ACCEPT or REJECT or QUALIFY | ... |
... (A-001 to A-006)

### Per-point positions
| Point | Winner | Note |
|---|---|---|
| S-001 | A or B or C or NONE | one sentence with a citation |
... (all 73 points, in order: S-001..S-010, C-001..C-045, X-001..X-012, A-001..A-006; for an A row the Winner cell is ACCEPT, REJECT or QUALIFY, the same word as above)
```

The first word of the Winner cell is the only thing read by the tally: write only A, B, C or NONE (or ACCEPT, REJECT, QUALIFY on A rows) as the first word.
