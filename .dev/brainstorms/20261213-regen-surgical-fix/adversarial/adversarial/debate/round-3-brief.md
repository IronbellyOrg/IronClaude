# Round 3 brief: final arguments (sequential; blind mode)

Same rules as `advocate-brief.md` and `round-2-brief.md` (steelman, evidence for every claim, honest concessions, variants called only A, B, C, read-only on the repository except your own output file). Why a Round 3 runs: the Round 2.5 fault-finder (`../invariant-probe.md`, folder `.dev/brainstorms/20261213-regen-surgical-fix/adversarial/adversarial/`) found 2 HIGH and 13 MEDIUM UNADDRESSED invariant gaps in the emerging consensus, and a HIGH UNADDRESSED item blocks convergence however high the vote agreement is (30 of 32 points agreed after Round 2). You answer in order A, then B, then C; you see all earlier rounds and every Round 3 statement written before yours.

## Read first

`debate/advocate-brief.md`, `debate/invariant-probe-brief.md` (the consensus as it stood), `invariant-probe.md`, `debate/round-2-{A,B,C}.md`, and any `debate/round-3-*.md` already written. Read real files to check each claim you rely on.

## Your task (at most 90 lines, this order)

```
# Round 3 statement: advocate for Variant <X>
## Final position            (3-6 lines: what you now stand for, naming any point you changed)
## HIGH invariants           (INV-001 and INV-002: for each, verify the fault-finder's claim against the real files (say CONFIRMED or REFUTED with file:line), then give ONE concrete resolution: flag, key, row or wording)
## Other findings            (one line each for INV-003 to INV-021 that are UNADDRESSED: ACCEPT the fix suggestion, MODIFY it (say how), or REJECT it (say why, citing the owner decisions or scope); INV-017 to INV-019 together decide the gate question: say whether `gate` changes in this issue at all)
## Remaining disagreements   (points you still dispute, each with the strongest evidence)
## Final concessions
## Per-point positions       (only the points where your position differs from your Round 2 table, plus S-002 and X-006: point | superior variant (A, B, C or none) | confidence | one-line reason)
```

Questions that need an answer on disk, not an opinion: (1) INV-001: where do the Medium ids of the Medium pass come from when the re-review only grades changed hunks (`rules/prompts/document_review_loop_prompts.md:46`)? Propose how the Medium count passed to `route` and the id set given to the reviser are built, how an id whose anchor text a blocker repair already changed is handled, and how the fix map reports it. The owner's words are in the seed brief and `.dev/issues/1319/issue-summary.md`: Medium findings present in the tasklist get repaired once the blockers are gone. (2) INV-002: which exact validation on `--package` stops a mistyped path from reading as a first review, given that a brand-new package legitimately has no contract before Wave 5 (`SKILL.md:109`)? (3) The gate: change it in this issue (which condition, which error code, which test files), or record it as a follow-up because the same gap exists for the blocker process today?

When done, reply with only the output file path and the number of lines.
