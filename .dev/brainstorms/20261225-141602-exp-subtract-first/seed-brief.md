---
topic: "run the experiment that replays 12 past tasks which needed a third attempt and compares the retry steps of /sc:implement as they are today with a variant that first rules on what can be removed against a short fixed goal: settle the true starting point of a past case (the saved file snapshot, not the q0-head commit), what the remove-first rulings act on, whether 12 usable cases exist and the pass rule first, then cut the work into small deliverables that can each be tested alone @.dev/issues/1670/issue-summary.md"
domain: code
strategy: agile
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-25T14:40:00Z
---

# Seed Brief: exp-subtract-first

## Problem Statement

When a task of `/sc:implement` fails review twice, today's third step brings in two advisers and rebuilds from the start. The owner wants proof, from an experiment on past tasks, whether a different third step (first rule on what can be removed, against a short fixed goal) gives a smaller accepted change at no extra cost. The issue text rests on one wrong and two incomplete claims about today's steps, so the experiment's design must be settled before anything is frozen or run. The work must then be cut into deliverables of about 8 hours or less, each testable alone.

## Known Context

Answers to the dialogue questions, taken from the issue, the accuracy check and a count made today (the session is not interactive; details in `enrichment/codebase-context.md`):

- Entry point: a new, isolated folder `.dev/eval-workspaces/exp-subtract-first/`. No installed command, skill, agent or hook changes. A PASS adopts nothing; the owner decides.
- True start of a past case: the snapshot on the task's `start sha=` ledger line. Not `q0-head`.
- Today's steps: attempt 1, one fix pass, an optional local repair, then attempts 3 to 5, each rebuilt from the start snapshot after two advisers write a brief. Code cannot pile up across attempts 3 to 5.
- The failed second attempt (after any repair) is saved as the `checkpoint=` snapshot, with `review-2.md` and the acceptance criteria in brief 3.
- 87 past tasks reached a third attempt. 55 are usable (both snapshots, the review, the criteria, finished). 42 of those changed code. 40 of those also have the accepted end state.
- Free finding from history: in 36 of 39 comparable cases the accepted change has more added lines than the failed second attempt (median growth about 15%; the failed second attempt has a median of 352 added lines).
- All but one past case finished, 34 of the 42 at attempt 3.
- The snapshots are held by no ref and can be removed by an automatic cleanup after two weeks. The oldest usable case is from 2026-12-12.
- Both advisers run on `opus` today, because no second-family route is verified.

## Enrichment Context

Codebase context (tier fallback_1: direct reading and one read-only count; no research run): `enrichment/codebase-context.md`. The per-case rows are in `enrichment/case-census.json`. Reusable parts found: the read-only adviser agent as the model for the helper, the snapshot and undo functions of `retry.md`, the `at=` and `family=` fields of review findings, the hash and seeded-order helpers in `src/superclaude/cli/review/decide/eval/runner_env.py`, and the folder layout of `.dev/eval-workspaces/shadow-model-combos/`.

## Constraints

- Allowed files: `.dev/eval-workspaces/exp-subtract-first/` and `.dev/tasks/`. Under 1,500 changed lines. Raw logs and transcripts stay out of the commit.
- Freeze the plan, the cases, the two sides, the scorer and the pass rule by hash before the first scored call. A change after that means a rerun, never a rescore.
- No GLM 5.4 seat in any test. Never two large models in one panel; only small models may hold two seats.
- Size every paid run first: run the smallest set that answers the question and extrapolate. Cost is not a reason to ask; it is a reason to keep the run small.
- Do not invent cases. An agent may not change a goal; only a person may.
- Deliverables of about 8 hours or less, each with acceptance checks and failing-first tests, marked as sequential or parallel.
- Replays run old code, so they run in a throwaway export with no push access.

## Success Criteria

- A written, hashed analysis plan that names: the start point, the shared entry point of both sides, what the remove-first rulings act on, the case list, the models, the measures and the pass rule.
- A result file with every number per case and per side, the spread, tokens in and out, wall time, and every failed or excluded run with its reason, ending in one word: PASS or FAIL.
- Every line of the pass rule measured and reported.
- The runner's own tests pass: `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`.
- A list of sub-issues that a worker can take one at a time.

## Open Questions

1. What do the remove-first rulings act on? (a) They are extra input to the advisers and the brief, and the rebuild from the start happens as today. (b) They edit the failed change in place and no rebuild happens. (c) They replace the advisers: the brief is built from the rulings alone.
2. Where does a replay begin: at the saved failed second attempt (both sides share one history and differ only in the third step), or from attempt 1 (dearer and noisier)?
3. How far does a replay run: one third attempt only, or on to attempts 4 and 5?
4. Who decides "accepted" so that neither side can see the check: hand-written hidden checks per case, the tests from the historically accepted end state, a blind reviewer with the original criteria, or a mix?
5. Which cases, and how many, in what order: a small pilot first, then the 12 cases twice? How are cases picked without bias (fixed rule or seeded draw)? Code cases only?
6. Does the issue's pass rule (accepted at least as often; smaller in 17 of 24 pairs with a median of 20% fewer added lines; median tokens no higher) survive the facts above, and how is "lines added" counted?
7. Which models sit where, given that today's two advisers are both a large model and the test rule forbids two large models in one panel?
8. What does "fixes to the same place" mean for the counter: same file and line, same file, or same fault family?
9. How are the snapshots kept safe from cleanup, and who does that write?
10. What are the deliverables, in what order, and which can run in parallel?
