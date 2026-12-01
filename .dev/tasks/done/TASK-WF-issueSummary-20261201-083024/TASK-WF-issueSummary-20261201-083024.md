---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261201-083024
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Raise the issue watcher's daily claim cap from 6 to 50

Source: ./source.md
Goal: The issue watcher allows up to 50 counted claim launches per repository in a rolling 24-hour window (was 6), with the cap-specific tests rescaled, the four watcher documents updated, and `uv run pytest tests/issue_watch/` passing.

## Constraints

- Change the one production constant only. Do not add a setting, do not touch the rolling-window or counting logic (`DAY_CAP_WINDOW` and `day_cap_count` in `src/superclaude/cli/issue_watch/record.py`), the one-launch-per-cycle limit (`MAX_LAUNCHES_PER_CYCLE`), the 10-candidate budget (`MAX_CANDIDATES`), approval checks, status output or the `day_cap` skip reason.
- Do not fix blocked-claim or unknown-outcome retry accounting (separate issues 819 and the blocked-claim report) and do not rescale unrelated sixes (exit code 6, `_numbered_launches` and similar fixtures).
- Test expectations stay literal (49, 50, 51); never derive an expected ceiling from `cycle.DAY_CAP`.
- The issue's own test recipe is wrong: 48 one-launch cycles per day cannot reach 50 launches, and the dry-run clock subtraction must change with the cycle count. Follow this plan, not the recipe.
- The FU-11 store-growth estimate (setup guide, "about 2,200 a year") is optional and stays out of scope. Edit nothing under `.claude/`.
- The codegraph index was still building when this plan was made, so all code references below come from Grep and Read of `origin/integration` at commit 6cc2e8291.

## Phase 1: Raise the cap and rescale its tests

## Task 1: Change `DAY_CAP` from 6 to 50 in cycle.py

In `src/superclaude/cli/issue_watch/cycle.py` change line 36 `DAY_CAP = 6` to `DAY_CAP = 50`. Its only consumer is `_day_cap_reached` (line 943), which both admission checks (the `day_cap` skips near lines 1134 and 1301) call; keep those untouched.

Acceptance criteria:
- `DAY_CAP` equals 50 and the diff of `src/` is that single line; `record.py`, `audit.py`, `cli.py` and `dispatch.py` are unchanged.
- `DAY_CAP_WINDOW` in `src/superclaude/cli/issue_watch/record.py` is still `timedelta(hours=24)`.

## Task 2: Rescale the day-cap admission and rearm tests in test_cycle.py

Depends on: Task 1

In `tests/issue_watch/test_cycle.py` rescale these tests that seed the store through `_day_cap_entries` (line 3141) to the new ceiling, keeping their one-issue worlds:
- `test_six_launches_in_the_rolling_day_skip_day_cap__fr024` (line 3159): rename to a fifty-launch name; the three parametrized cases become 50 entries one hour ago, 49 one hour ago plus one one second inside the window, and 50 now, each skipping `day_cap` (ids renamed from the six-names). Add a fourth case: 49 entries in the window launches issue 9 (the 49 boundary), and a fifty-first-over-the-cap expectation stays covered by the skip cases.
- `test_the_day_cap_window_is_half_open_at_24_hours__fr024` (line 3176): 49 entries one hour ago plus one at exactly 24 hours old; issue 9 launches because only 49 are inside the window.
- `test_the_consumed_log_counts_toward_the_day_cap__fr024` (line 3187): 49 entries plus one `consumed_log` time skips `day_cap`.
- `test_the_rearm_leaves_the_day_cap_count_unchanged__b3` (line 5546): seed 48 entries plus the claimed entry, assert count 49 before and 50 after the launch.
- `test_a_full_day_cap_ends_day_cap_and_the_rearm_is_undone__b3` (line 5560): seed 49 entries plus the claimed entry, assert count 50 before and after.
- `test_fifty_cycles` (line 4626-4629): change the "no rolling 24 h window holds more than 6 launches" comment and `<= 6` bound to 50.

Acceptance criteria:
- The listed tests pass with `uv run pytest tests/issue_watch/test_cycle.py -k "day_cap or rearm or fifty_cycles"`, and the 49-entry cases launch while the 50-entry cases skip `day_cap`.
- No expected value is computed from `cycle.DAY_CAP`.

## Task 3: Rescale the dry-run shadow day-cap test in test_cycle.py

Depends on: Task 1

In `tests/issue_watch/test_cycle.py` rewrite `test_a_dry_run_shadow_rotates_and_simulates_the_day_cap__fr019_fr024` (line 4391): create 51 issues (`range(1, 52)`), run 51 dry-run cycles each followed by a 60-second clock advance, expect `would_launch` of 1 to 50 and then `None` (the 51st is over the cap), and expect 50 shadow launch timestamps (`range(50)`). Change the boundary advance from `24 * 3600 - 7 * 60 - 1` to `24 * 3600 - 51 * 60 - 1` so the cycle just before the oldest shadow launch turns 24 hours old is still capped and the next one second later is freed (`would_launch == 1`). Rewrite the final `_decisions` expectation from the real candidate-rotation behaviour with the 10-candidate budget (the last cycle examines at most 10 candidates, not all 51): read the rotation in `cycle.py` and assert a literal list. Keep the byte-identical `dispatch.json` assertions.

Acceptance criteria:
- The test passes with `uv run pytest tests/issue_watch/test_cycle.py -k dry_run_shadow`, with the 51st cycle capped, the just-before-24-hours cycle capped and the exactly-24-hours cycle freed.
- `dispatch.json` stays byte-identical across all dry runs.

## Task 4: Rescale the acceptance property test in test_cycle.py

Depends on: Task 1

In `tests/issue_watch/test_cycle.py` update `test_acceptance_property` (line 4638): change the parametrization `[1, 2, 6, 7, 50, 99]` to `[1, 2, 49, 50, 51, 99]`, the docstring wording to "fifty per rolling day", `capped = min(count, 6)` to `min(count, 50)` and `second_day = min(count - capped, 6)` to `min(count - capped, 50)`. Replace the 48-cycle, `_HALF_HOUR` schedule with 96 cycles per day at a 15-minute step (add a module constant next to `_HALF_HOUR`, same type) in both loops, so more than 50 launch opportunities fit in the day and the first launch is 23.75 hours old at the end of day one. Update the comments to match, and change the final completeness condition `if count <= 12` to `if count <= 100`.

Acceptance criteria:
- `uv run pytest tests/issue_watch/test_cycle.py -k acceptance_property` passes for counts 1, 2, 49, 50, 51 and 99: day one launches exactly `min(count, 50)` issues, the rest skip `day_cap`, and day two launches one more per cycle up to `min(count - 50, 50)`.
- Count 99 launches all 99 issues across the two days and no launch happens twice for one issue.

## Task 5: Reword cap-specific wording in test_record.py

Depends on: Task 1

In `tests/issue_watch/test_record.py` keep the six-entry `six_in_window` fixture and every numeric membership assertion, because they test counting and not the ceiling. Remove the comment text `# at 6 the next issue skips day_cap` on line 1596, and rename `test_ac10_reset_then_a_new_issue_still_hits_the_cap__fr024_fr026` (line 1632) to a name that states what it asserts (the count rises by one after the next `mark_pending`), for example `test_ac10_reset_then_a_new_issue_adds_one_to_the_day_cap_count__fr024_fr026`.

Acceptance criteria:
- No comment or test name in `tests/issue_watch/test_record.py` says that six is the cap; every `record.day_cap_count` expected value (6, 7, 5, 3 and the others) is unchanged.
- `uv run pytest tests/issue_watch/` passes in full after Tasks 1 to 4 are applied, including `test_cli.py`, `test_audit.py` and `test_slo_helper.py` unmodified.

## Phase 2: Update the documentation

## Task 6: Update the cap in the technical reference

In `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` edit the constants cell at line 1742: change "`DAY_CAP` 6 launches per rolling 24 hours" to 50, and refresh the stale references in that cell to the current locations (`DAY_CAP` at `cycle.py:36`, `_day_cap_reached` at `cycle.py:943`, `DAY_CAP_WINDOW` at `record.py:478`, `day_cap_count` at `record.py:734`). Read the cell first and change only the cap number and these references. Leave line 1504 (it states no number) and the rest of the document alone.

Acceptance criteria:
- The cell at line 1742 states 50 launches per rolling 24 hours and its cited line numbers match the files at `origin/integration`.
- `git diff` of this file touches only that cell.

## Task 7: Update the cap in the watcher design

In `docs/designs/issue-watcher.md` change the cap from 6 to 50 at line 380 (budget table, "day cap 6 per rolling 24 h"), line 507 (defaults table, "Day cap | 6 in (now − 24 h, now]"), line 823 ("day cap | 6 per rolling 24 h") and line 794 (the `test_acceptance_property` row: the set becomes {1, 2, 49, 50, 51, 99} and "exactly min(N, 6)" becomes "exactly min(N, 50)").

Acceptance criteria:
- No remaining statement in the file gives the day cap as 6; `grep -n "day cap" docs/designs/issue-watcher.md` shows only 50 or numberless mentions.
- The row at line 794 matches the acceptance test parametrization from Task 4.

## Task 8: Update the cap in the setup guide

In `docs/designs/issue-watcher-setup.md` change the cap from 6 to 50 at line 215 ("At most 6 would-launch decisions are made in any 24 hours"), line 234 ("the day cap of 6 launches in 24 hours"), line 366 (`day_cap` row: "6 launches already count in the last 24 hours") and line 443 (`day_cap_used` row: "out of 6"). Leave the FU-11 estimate at line 679 as written.

Acceptance criteria:
- The four statements say 50, and line 679 is unchanged.
- No other line in the file changes.

## Task 9: Update the cap in the status-pipelines note

In `docs/designs/issue-watcher-status-pipelines.md` change "`DAY_CAP = 6` (`cycle.py:36`)" at line 149 to "`DAY_CAP = 50` (`cycle.py:36`)". Leave the rearm and `consumed_log` semantics in that paragraph as written.

Acceptance criteria:
- Line 149 states `DAY_CAP = 50` and the rest of the paragraph is unchanged.
- `grep -rn "DAY_CAP = 6" docs/ src/` returns no match.
