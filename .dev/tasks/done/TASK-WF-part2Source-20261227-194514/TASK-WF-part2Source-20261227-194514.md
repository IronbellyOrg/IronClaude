---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part2Source-20261227-194514
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 2 of issue 1774: tests that exercise product code, and the unused test data

Source: ./source.md
Goal: the nine part 2 findings (C-0008, C-0313 to C-0316, C-1037, C-1064, C-1065, C-1546 to C-1549, C-1568) each have one recorded outcome, and each changed test fails when the thing it names is broken.

## Constraints

- One pull request against `integration` in `IronbellyOrg/IronClaude`, using `Refs` for issue 1774 and no closing word. The coordinator takes it in; this plan does not.
- File no follow-up issues. Fix medium and high review findings in the same pull request; leave the rest as known notes.
- Do not weaken any guard or check that part 1 added. This part changes code and test files only under `tests/pr_submit/` (M1); if a test shows a product defect, stop and report it instead of changing `src/`.
- Do not delete, move or merge a file. Do not run the whole test suite locally; run `uv run pytest tests/pr_submit -q`, `make lint`, `make sync-dev && make verify-sync` and `scripts/ruff.sh format --check src/ tests/`.
- Never edit under `.claude/`. Keep the diff under 1,500 changed lines. Find each place by its text.
- The pull request body lists each of the nine C-numbers with its outcome (fixed with its commit, not a defect with the line, or a known note). A file outside `tests/pr_submit/` and `src/superclaude/` needs one body line with its reason; files in this plan's folder under `.dev/tasks/` are expected (M1).

## Phase 1: Part 2, test quality and unused test data

## Task 1: Make the five stand-in differential tests exercise product code (C-1037)

In `tests/pr_submit/test_gate_helper_differentials.py`, five differential tests install a fake helper and then call the fake. Change each so that, before and after installing the fake, it calls a product caller and asserts that the caller's result flips. Keep the five test function names that `HELPER_TEST_MAP` lists (`tests/pr_submit/conftest.py` imports that map) and keep the negative tests as they are. The callers and what flips:

- `lockgate._paths_resolve` and `lockgate._emission_shape_observed`: `LockGate.evaluate` in `src/superclaude/pr_submit/contract_setup/lockgate.py`; the check name `paths_resolve` or `emission_shape_observed` is in `GateResult.failures` with the real helper and absent with the fake. The other checks may fail; assert only this name.
- `validation._negative_control_checks`: `validate_candidate` with `validation.classify` replaced by the existing permissive stand-in; the check `empty_negative_control` in the report fails with the real helper and passes with the fake.
- `diagnosis._resolve_optional_path`: `diagnose` with a locked local contract under `tmp_path` whose `probe_evidence` is empty; the state is evidence-missing with the real helper and moves past it with the fake.
- `diagnosis._stale_blockers`: `diagnose` with locked contract, evidence and a validation report whose evidence hash differs; the state is stale with the real helper and not stale with the fake.

Reuse the contract and evidence setup of `tests/pr_submit/test_contract_setup_diagnosis.py`. Every `diagnose` call passes `cwd=tmp_path`.

Acceptance criteria:
- Each of the five tests asserts the real result and then the flipped result through the named product caller, never by calling the fake.
- For each of the five, replacing the real helper's body with the fake's logic makes that test fail; the five observed failures are recorded in `./artifacts/t1-differentials.md`, and the product files are unchanged afterwards.
- `uv run pytest tests/pr_submit -q` passes, including the registry check in `conftest.py`.

## Task 2: Load the five unused test data files (C-0008, C-1568, C-0313 to C-0316, C-1546 to C-1549)

In `tests/pr_submit/test_detection_contract.py`, replace the inline payloads of T-201, T-202, T-203, T-211 and T-212 with `load_fixture(...)` from `tests/pr_submit/fixtures/`: T-202 `review-clean.json`; T-201 a copy of it with `reviews` and `comments` emptied; T-203 `review-with-findings.json`; T-211 `review-non-augment.json`; T-212 `review-interleaved.json`. Remove the "Phase 10" comments and the docstring paragraph that announces them. `review-non-augment.json` has no comment while the T-211 inline payload has one from another bot: first add one comment to the fixture from `github-actions[bot]` with `path`, `line` and `body`. The human-only half of T-212 is built from the interleaved fixture by dropping the Augment review and setting the human review's `has_findings` to true, so it still proves a human review with findings never drives the state.

In `tests/pr_submit/test_auggie_fallback.py`, make `test_t1113_decline_at_s5_retrigger_poll_routes_to_fallback` take `max_rounds`, `review_state`, `rereview_outcome` and its expected values from `rereview-then-decline.json`, keeping the `push_count` assertion. Update the docstring in `tests/pr_submit/test_loop_guard.py` that names that scenario so it names the file.

Acceptance criteria:
- `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` shows a loading test for each of the five files.
- The converted tests assert the same results as before and pass; every `expected` key of `rereview-then-decline.json` is asserted against the run.
- No fixture loses a field, and no other test that uses these fixtures changes its result.

## Task 3: Make the two weak tests check what their names say (C-1064, C-1065)

In `tests/pr_submit/test_edge_cases.py`, `test_ec16_base_branch_halt_documented` passes on the single word "behind". Rename it to say it checks the misrouted pull request URL halt, and assert the Wave 0 sentence of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` that reads: verify the returned URL's `owner/repo` equals `$REPO` (a misroute → HALT). In `tests/pr_submit/test_monitor_arm.py`, make `test_t230_session_close_midpoll_is_resumable` write a mid-poll run log with `superclaude.pr_submit.run_log.RunLog` under `tmp_path` (an event carrying `state_after` for the classify state), drop the object, rebuild with `superclaude.pr_submit.recovery.resume` from the `.jsonl` path, and assert the rebuilt state and last event id. Keep the existing assertions about the armed polling state and the `--resume` flag.

Acceptance criteria:
- Running the renamed assertion against a copy of the skill text with that sentence removed fails.
- The T-230 test fails when the rebuild returns a blank state.
- `uv run pytest tests/pr_submit -q`, `make lint`, `make sync-dev && make verify-sync` and the format check pass, and every changed code or test file is under `tests/pr_submit/` (M1).
