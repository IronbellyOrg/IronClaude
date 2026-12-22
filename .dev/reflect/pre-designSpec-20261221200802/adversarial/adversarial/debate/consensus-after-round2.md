# Emerging consensus after Round 2 (orchestrator summary of round1-*.md and round2-*.md in this folder)

Both advocates converged. Verdict on the plan: FAIL (open blocking findings). Findings to carry into the merged verdict, with the grade each advocate finally gave:

## Blocking
- M-B1 (A1 = Q1, Decision): Task 5 says a first-seen row of class "working" joins silently, but tests `tests/engine/test_quiet_tick.py:37-38`, `:199-241`, `:300-313`, `:342-348` and `tests/coord_watch/test_changes.py:38,84-124` use a "working" new row and expect a wake; Task 5 (plan:117) and Task 1 (plan:43) require some to "pass unchanged". Fix: list each test whose fixture changes; move single-wake and no-model-process fixtures to a wake-now class; replace "pass unchanged" with "pass after the fixture moves, still one send and no model process". The `:650` constants-pin sub-point was dropped (a fifth constant fails nothing).
- M-B2 (A2 = C-002, Decision): Task 10 (plan:181, :184) allows exactly one gh template with `--limit 100`; Task 11 (plan:195, :198) needs "at most 3 pages of 100" and paging tests; `gh pr list` has no page flag. Fix agreed: one template with a higher `--limit` (300), one call, no paging; a result with exactly the limit is "unscanned, unknown coverage", never `pr_gone`; edit plan:94, :181, :195, :198 and the spec lines source:119-121, :183, :187; behaviour above 100 rows is UNVERIFIED until one read-only check.
- M-B3 (Q3, Decision): Task 11 (plan:195) takes the repo name from "the already-allowed `git remote get-url origin`", but `src/superclaude/cli/sweep/probes.py:99-111` ALLOWED_GIT (pinned at 4 by `tests/engine/test_allowlist_sweep.py:20-24`) has no such read; `_origin_repo` (`probes.py:1225-1239`) lower-cases. Fix: use `_origin_repo` over the allowed `config --show-origin --list -z` read, compare to `ironbellyorg/ironclaude`, do not widen ALLOWED_GIT, test real origin vs fork URL.
- M-B4 (Q4, Missing): Tasks 2 and 8 lack the `- Start state:` bullet the plan gate (`quality-gates.md:32`) requires. Task 2 gets a real bullet (hand tick in an Orca terminal with both identity variables set, worker env lacks both); Task 8 gets `- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:181`. Task 12 (blocked branch edits `engine status`) is Medium. Tasks 3-7, 10, 11, 14 need none.

## Medium
- M-M1 (Q2): the held record must be written to baseline AND snapshot; it is lost when first written in the same tick as an accepted wake or while a send slot retries (`changes.py:246-247, :286-294`; `pending.py:163-175, :349-358`); delay is one hold period per hit, not forever. Add tests for both cases.
- M-M2 (Q5): spec (`source.md:177`) wants red and green runs recorded; only Task 1 has an artifact. Add a bullet to Tasks 2-12 and 15 (`./artifacts/t<N>-red-green.md`). Task 10's "passes before" sub-point dropped.
- M-M3 (Q6): Task 11 names no check for the gh call; name `Allowlist.check_gh` with the Task 10 Policy; test a rejected argv starts no process.
- M-M4 (Q7): Task 9 must call discover through `_isolated_orca(workspace)` (`workspace.py:117-118, 267-270`; `discover.py:118-123, 189-211`); test that a planted `orca` is never run. Read, not run.
- M-M5 (Q9): no task delivers the Q-D1 runbook row (`source.md:239`) or the second half of I5 (`source.md:223`, never reset `watch.json` or `fault.json`).
- M-M6 (Q10): one pull request for Tasks 13 and 15 is required by `source.md:141, :213, :281`; no acceptance line ties them.

## Notes and report-level items
- Q9 start-up sentence naming `asks` and the read-only D-1 run: Note. Q11 garbled Task 4 sentence: Note. Q12 regression guards (gh pages in the 100 s sweep timeout, `events/` vs folder-equality helper, runbook:102 "--module sweep stays"): Note.
- Q8 coverage-matrix gaps: not a plan finding; belongs in the report's coverage notes (Medium there): matrix measured over an incomplete row set, two REQ rows cite :141-142 instead of :281-282.
- Confidence: V1 self 0.96 vs calibrated 0.74; V2 self 0.80 vs calibrated 0.89 (38 citations, 2 off-by-line in Q9, corrected here).
- Shared assumption outcome: A-001 and A-003 accepted by both; A-004 qualified by both (label runtime claims "read, not run"); A-006 accepted by V2, qualified by V1 (a FAIL sends the plan to repair, so cited plan lines will move).
