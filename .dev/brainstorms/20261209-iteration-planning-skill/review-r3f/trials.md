# Trials of the shared review engine on the planning skill's files (revision 3f, 11 December 2026)

Read-only trials. The repository was only read; every file the trials wrote is under `/tmp/r3f-trials/run1/` (copies of the two scripts, `trial.py` and `trial2.py`, are beside this file). The CLI is `superclaude` 6.1.0 (`/home/coder/.local/bin/superclaude`), run as `uv run superclaude review ...` in the IronClaude worktree. No GitHub or ClickUp call.

## The input

The candidate is a joined file built like the design's `qa/candidate-plan.md`: a heading, the published Iteration 4 `WORK-MAP.md` (`.dev/iterations/iteration-4/WORK-MAP.md`), then a TSV of the first 40 stories of `stories.json` (tab separated: key, owner, feature, size, starts). The reviewer reports were written by the trial script in the engine's `findings-v1` form (one JSON object per line in a fenced block under `## Findings block`), with anchors copied from the candidate.

## Results

| # | Case | Result | What it means for the design |
|---|---|---|---|
| 1 | A plain report ("review: 1 of 3", block, verdict line), 4 findings: a contradiction with two anchors, an `other` on a TSV row (tabs inside the anchor), a `missing-requirement` anchored on the sentence that promises the missing thing, a `safety` finding | exit 0; verdict FAIL, decision REVISE; ledger rows L1 to L4; brief ids L1, L3, L4 (the non-blocking L2 is not in the brief) | the engine takes the joined plan file; a TSV row anchors; a missing item can be anchored on the text that promised it |
| 2 | The same report as a filled stub whose first line is `Status: incomplete` and which has a title line before the block | exit 0, same output | a filled stub with `Status: incomplete` merges; the engine does not read that first line, so the driver must keep checking that no fill marker is left and must flip the first line itself |
| 3 | Stub with `Status: incomplete`, block, no "review:" line, no verdict line | exit 0, same output | the "review: n of 3" and verdict lines are not needed |
| 4 | The same report with first line `Status: complete` | exit 0, same output | the first line makes no difference |
| 5 | An anchor that is not in the candidate at all | exit 0, finding opened, no warning | **the merge does not check that an anchor occurs in the candidate**; the driver must (a plain substring test) |
| 6 | A report with no `## Findings block` heading | exit 1: "round 1 cannot be merged: no reviewer produced a valid findings block ... heading '## Findings block' is missing ... the ledger was not changed" | a review that did not happen cannot certify PASS |
| 7 | A stub left with the fill marker `{{RF_PLACEHOLDER:findings}}` in place of the block | exit 1: "no fenced block with info string findings-v1 after the heading" | an untouched stub is refused |
| 8 | A clean empty block with a PASS line | exit 0; verdict PASS, decision PASS | an empty block means no findings |
| 9 | `ledger defer` on L4 (`safety`), L3 (`missing-requirement`) and L2 (`other`) | all three exit 0; brief ids shrink to L1; `ledger verdict` exit 10 (REVISE) | **the engine does not refuse a defer by category**: the rule "only a Decision finding (category `other`) can be accepted at the cap" must be enforced by the driver or session before it calls `ledger defer` |
| 10 | Round 1 with one contradiction; the candidate edited; `ledger revise` with a `fixmap-v1` block naming it applied; round 2 with a `prior` line `resolved` and an empty set of new findings | revise: `resolved_check` ["L1"]; round 2: cleared ["L1"], verdict PASS, `ledger verdict` exit 0 | the review, fix, re-review loop works as the report said; the fix map is a small file the session writes |

## Smallest changes the design needs (the engine can take these files, so none is a change to the engine)

1. The driver checks that every `anchor` and `anchor2` of every finding occurs in the candidate (substring), and refuses the merge otherwise (case 5).
2. The session (not the engine) refuses `ledger defer` for any row whose category is not `other` (case 9).
3. The driver still checks that no fill marker remains in a qa stub and flips its first line itself (cases 2, 7).
4. The driver builds the joined candidate file per target (case 1), so a plan finding can anchor on a PLAN.md line or a TSV row.
5. The `superclaude` command must be present: a missing command stops wave 0 with a code (the engine has no fallback).
