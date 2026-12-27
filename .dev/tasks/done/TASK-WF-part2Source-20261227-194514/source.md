# Summary: #1774 part 2 of 5: test quality and unused test data

Plan ONLY part 2 of the approved five-part split of issue 1774 (pull request submit audit clean-up). Part 1 is delivered as pull request 2039, and this branch starts from the integration branch that holds it.

## Rules

- One pull request for this part, against `integration`, in repository `IronbellyOrg/IronClaude`, with `Refs` for issue 1774 and no closing word.
- File no follow-up issues and no sub-issues. Fix medium and high review findings in the same pull request; leave the rest as known notes.
- Do not weaken any guard or check that part 1 added. The pull request is left for the coordinator to take in.
- Do not run the whole test suite locally. Run `uv run pytest tests/pr_submit -q` plus any other test file a task names, `make lint`, `make sync-dev` and `make verify-sync`; check format with `scripts/ruff.sh`.
- Edit under `src/superclaude/` and `tests/`, never `.claude/`. Keep the diff under 1,500 changed lines.
- The pull request body lists each C-number below with its outcome and commit; a file outside `tests/pr_submit/` and `src/superclaude/` needs one body line with its reason.
- Line numbers may have moved; find each place by its text.

The three tasks below are copied from Phase 2 of the approved plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-172334/TASK-WF-issueSummary-20261227-172334.md`.

## Task 1: Make the five stand-in differential tests exercise product code (C-1037)

In `tests/pr_submit/test_gate_helper_differentials.py`, five tests swap a helper for a fake and then call the fake: the ones for `lockgate._paths_resolve`, `lockgate._emission_shape_observed`, `diagnosis._resolve_optional_path`, `diagnosis._stale_blockers` and `validation._negative_control_checks`. After installing the fake, each must call a real product caller (`LockGate.evaluate`, `validate_candidate` or the diagnosis entry point) and assert that the caller's result flips. Keep the test function names that `HELPER_TEST_MAP` (near the top of that test file) lists.

Acceptance criteria:
- For each of the five, breaking the real helper the way its fake does makes the test fail; record the five observed failures in `./artifacts/t1-differentials.md`.
- `uv run pytest tests/pr_submit -q` passes.

## Task 2: Load the five unused test data files (C-0008, C-1568, C-0313 to C-0316, C-1546 to C-1549)

In `tests/pr_submit/test_detection_contract.py`, replace the inline payloads of T-202, T-203, T-211 and T-212 (and T-201 with an emptied copy) with `load_fixture(...)` of `review-clean.json`, `review-with-findings.json`, `review-non-augment.json` and `review-interleaved.json`, and remove the "Phase 10" comments and matching docstring lines. In `tests/pr_submit/test_auggie_fallback.py`, make `test_t1113_decline_at_s5_retrigger_poll_routes_to_fallback` take its inputs and expected values from `rereview-then-decline.json`, and update the comment in `tests/pr_submit/test_loop_guard.py` that names it. No file is deleted. `review-non-augment.json` has no comments while T-211 has one inline comment from another bot: add that comment to the fixture first.

Acceptance criteria:
- `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` shows a loading test for each of the five files.
- The converted tests assert the same results as before and pass.

## Task 3: Make the two weak tests check what their names say (C-1064, C-1065)

In `tests/pr_submit/test_edge_cases.py`, the edge case 16 test passes on the word "behind". No sentence in the skill describes a missing base branch halt, so rename the test to what it checks and assert the exact Wave 0 sentence about a misrouted pull request URL halting. In `tests/pr_submit/test_monitor_arm.py`, make `test_t230_session_close_midpoll_is_resumable` write a mid-poll run log, drop the object, and rebuild the state with `recovery.resume` from the file.

Acceptance criteria:
- Removing the asserted sentence from a copy of the skill text makes the edge case 16 assertion fail.
- The T-230 test fails if the run log rebuild returns a blank state.

## Revision 1

- Replaces package: TASK-WF-part2Source-20261227-191756 (archived under .dev/tasks/archive/TASK-WF-part2Source-20261227-191756/)
- Review report: .dev/reflect/pre-part2Source-20261227191903/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
