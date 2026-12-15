# Result of the I-2 build run: iteration planning skill, increment I-2 (board write with read-back)

Status: BUILT, REVIEWED, ARCHIVED. All 23 tasks of plan 5 are complete, the final fresh review returned `pass` (second attempt), the package is in `.dev/tasks/done/`. No pull request was opened. Nothing was written to GitHub, `~/.claude` or any real board.

## Where it is

- Branch: `clayphi/iteration-plan-build-i2` on `origin` (IronbellyOrg/IronClaude), cut from `clayphi/iteration-plan-build-i1` (base head `a461ce0bd`; I-1 is pull request 1326, still open when this was written). Head: see `git log -1` on the branch (the commit that holds this file); the last code commit is `3a6f88418`.
- Pull request: none. The coordinator opens it with `/sc:pr-submit --monitor 3` after 1326 merges.
- Plan that was run: `.dev/tasks/done/TASK-WF-buildIncrementI2-20261214-193955/` (plan 5; 23 tasks, 7 phases). Lineage: plans 1 to 4 are in `.dev/tasks/archive/` (`...-141042`, `...-143041`, `...-144102`, `...-174417`). Plan 1 had 15 blocking findings, plan 2 had 7, plan 3 had 1, plan 4 had 2 (both wording of expected outcomes), plan 5 passed its review.
- Size against the base: 56 files, 8028 insertions, 174 deletions (27 files under `src/`, 26 under `tests/`).

## What was built

- Wave 11: `apply` (dry run, and `--approved <id>` with the checks of the approval, rows run in the order of design 11.1, intent row before each real call, one write, read-back, result row, count rule per target iteration, exit codes) and `ready-check` (read-only, writes `ready-check.md`). Run files: `apply-dry.md`, `apply-journal.tsv` (one writer, `lib/journal.py`), `apply-log.md`, `restricted-writes.md`, `ready-check.md`.
- Closed write calls in `Gh.write`; `set_approved()` with its guard (writer account, approval for the current plan hash, kind not dropped, conditions a to g); a value already set is never written over (two rulings are the exceptions: `move` for the Iteration, `assignee-remove` for one login); states `verified`, `already-correct`, `left-alone`, `drift`, `restricted`, `skipped-closed`, `failed`; an interrupted write is settled by reading the value and is never written twice.
- End check of wave 11 (`ends_11`), board counts from the journal in the escalations and the result block, `status --final` takes the lock before it writes `result.md`.
- I-1 follow-ups: selection rebuild reads `live/plan-facts.tsv`; `ruling approve` refuses a stale write plan; map check MAP-2 honours an `include` ruling; `qa.py` resolves a blocker by `repository_url`; `run_reads` no longer deletes earlier rounds' files; apply checks the plan is unchanged since the last live read.
- The approval brief now says what a yes does. Registration: SKILL.md, refs (`apply.md` rewritten as the built ref, 34 lines), `files.md`, `errors.md` with `error-codes.json` (37 codes), `return-contract.md`, the command file, CHANGELOG, user guide, design copy, mirrors (`make sync-dev`, `make verify-sync` pass).
- Tests: `test_apply.py`, `test_approved_guard.py`, `test_ready_check.py`, `test_wave_11_end.py`, the write cases of `test_release_order.py` and `test_never_overwrite.py`, the replay through waves 10 and 11 with the five paired negative cases (timeout after a successful add, third observed value, closed issue, read-only repository, interrupted journal resumed) and the stale variant, and the write path in `test_untrusted_sites.py`.

## Test and lint output

- Whole acceptance command of Task 23 on the final tree (`tests/skills/test_iteration_plan_protocol.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/skills/iteration_plan`): **2475 passed, 2 skipped, 0 failed** (`artifacts/t-final-full.log` in the package). Both skips are opt-in live tests in `test_live_smoke.py`.
- `ruff check src/ tests/` and `ruff format --check src/ tests/` pass (`t23-lint.log`); `make verify-sync` passes (`t23-verify-sync.log`); no `.claude/` path is staged.
- Rest of the repository (`tests` without the iteration_plan folder), run once: it hit my 1700 second limit at 92 percent, so it did NOT finish. The failures it showed before then are the three named below, all failing on the base commit. A second run of the folders after `tests/troubleshoot` also hit its time limit. So the repository outside the iteration-plan tests is checked up to about 92 percent only.

## Failing tests that also fail on the base commit (named, not fixed, except the first)

1. `tests/skills/iteration_plan/test_replay_fixture.py::test_the_replay_reaches_the_approval_brief_offline` fails on the base commit with `E-ITER-NO-ITERATION`, because the real date passed the invented Iteration 4 start (`t5-base.log:24`). Deviation: I fixed its clock (test-only change, Task 17) because Tasks 17, 19 and 22 need that replay to pass. The Task 5 and Task 6 logs still show this one failure.
2. `tests/cli/eval/test_claude_process_adapter.py`: the two ruff tests.
3. `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.

## Deviations, with reasons

- Plan review and per-task reviews used the shortened form: fresh `reflect-reviewer` agents only, no separate blind-calibration agent or debate.
- The `move` ruling's `iteration` row is built in I-2 (the brief asked for it as designed).
- `live.drift` gained an `ok_new` parameter (callers pass move-ruling keys). `set_approved` takes a third argument, `tmp_dir`. The body check does not compare the field id (the option name is sent as `/sc:issue` does).
- Extra dry-run words: "would leave: changed since planning (drift)" and "would skip: kind not run".
- A timed-out assignee call is judged by the read-back alone.
- After the first `live` read, waves 5, 6, 7 and 10 show as stale because `live/plan-facts.tsv` is an input of wave 5 (already so at the I-1 base); the replay runs `select`, `assign`, `build map`, `check map` again, as `status` says. The plan code stays the same.
- Task 18 needed a third attempt (the first two reviews found journal checks that read the plan, not the journal); Task 21 and Task 23 each had a fix pass.
- `test_apply.py` and `test_ongoing_live.py` gained shared builders and new fixtures (`apply_world`, `apply_box`, `apply_planned`); old fixtures behave as before.

## Not built, not run

- Nothing of I-3: waves 8 and 12, the refresh, handoff generators, `publish-prep`, messages, `--refresh`, the two blocked-by write kinds (a plan holding one is refused). Nothing of the ClickUp skill.
- The live write smoke test (`test_apply_live_smoke_on_a_throwaway_item`) is written, collected and skipped. It has never run against a real board and needs Clay's yes and a throwaway issue he names (`ITERPLAN_LIVE_CONFIG`, `ITERPLAN_LIVE_WRITE_ITEM`, optionally `ITERPLAN_LIVE_WRITE_APPROVED_OK`).

## Follow-ups: fixed and not fixed

Fixed: the four named I-1 follow-ups and the four earlier ones listed in the brief; wording mismatches the final review found (the "never write over a set value" bullets now name the two exceptions; one test reason text).

Not fixed (medium or note, from the notes files and the final review):
- `set_approved` does not compare the field id with the Approved field id resolved at wave 0.
- `apply` treats any extra assignee added since planning as drift (stricter than REQ 7.8); ready-check compares logins ignoring case, the watcher compares exactly.
- The Task 20 behaviour test proves only that the gh error line and the label refusal reach an output; the planted title, login, label and option name are not shown to arrive. In the replay test the dependent-rows check of `restricted-writes.md` is loose and one line is dead.
- No saved base-commit run for the fails-first half of Tasks 1, 2, 3, 4, 6 and 17.
- `refs/apply.md` and a few evidence tokens of Task 23 point at the nearest line, not the exact one.
