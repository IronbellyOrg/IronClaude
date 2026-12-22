review: final, outside the 4-review cap

## Step 1: evidence block (from /tmp/w13_rr3.diff)

BEFORE (baseline), lines starting `<`:
- `slug: TASK-WF-designSpec-20261222-085946`
- Goal: `...writes one `store_size_limit` audit warning whenever it removed something or the file is still above the limit;...`
- `- A cycle over the limit saves a smaller store and `audit.jsonl` holds exactly one valid `store_size_limit` line ... followed by the cycle line.`
- `- A write that fails before the atomic replace (patch `write_prepared_bytes` to raise) keeps the old bytes, ends with `state_dir_unwritable` and logs no warning; the test does not claim rollback ...`
- `Depends on: Task 2, Task 3` (Task 7)
- Task 7 body ending `See `./source.md` section 3.5.`
- `- No other line of either document changes.`
- Task 8 body ending `It names, without filing, the follow-up of a durable completion record written by the coordinator. See `./source.md` section 8.`
- `- The file states that the follow-up record for bounding `claimed` entries is named and not filed.`

AFTER (candidate), lines starting `>`:
- `slug: TASK-WF-designSpec-20261222-090414`
- Goal: `...writes one `store_size_limit` audit warning in a cycle that saves, whenever it removed something or the file is still above the limit;...`
- Constraints: `- Gates: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (`./source.md` section 7.3) (M-1).`
- Task 2: `- `uv run pytest tests/issue_watch/test_record.py -q` passes (M-1).`
- Task 5: `- `uv run pytest tests/issue_watch/test_cycle.py -q` passes with the six new tests (M-1).`
- Task 5: `... followed by the cycle line. A cycle with failed discovery and a clean store saves nothing and so writes no warning (M-6).`
- Task 5: `... logs no warning, checked as `_warnings_of(res.lines, "store_size_limit") == []` because `audit.jsonl` is empty on this path (M-2); the test does not claim rollback ...`
- Task 6: `- `uv run pytest tests/issue_watch tests/issue_pipeline -v` passes (M-1).`
- Task 7: `Depends on: Task 2, Task 3, Task 6`
- Task 7 body adds: `In `docs/designs/issue-watcher-setup.md` the sentence at line 576 changes "79 names" to "80 names" and "lists 78" to "lists 79" (M-5).`
- Task 7: `- No other line of either document changes, except the count sentence at line 576 of the setup document (M-5).`
- Task 7: `- Line 576 of `docs/designs/issue-watcher-setup.md` says 80 names and lists 79 (M-5).`
- Task 7: `- `make lint` and `make test` pass, or each remaining failure is shown to fail identically on a clean copy of `origin/integration` (M-1).`
- Task 8 body adds: `It also names, without filing, per-issue audit lines if the owner wants them.`
- Task 8: `- The file states that both follow-ups, the durable completion record for bounding `claimed` entries and per-issue audit lines, are named and not filed (M-4).`
- Task 8: `- `./artifacts/pr-body.md` names issue 821 on exactly one line, ... so `grep -c 821 ./artifacts/pr-body.md` prints 1 (M-3).`
- Task 8: `- `./artifacts/pr-body.md` contains none of the nine words ... so `grep -ciw -e close ... -e resolved ./artifacts/pr-body.md` prints 0 (M-3).`

## Checks

1. **Task 8 greps.** The required text does not force a second 821 or one of the nine words.
   - The verbatim sentence, the three limits and the two sibling items contain no 821 and none of the nine words.
   - The only 821 is the `Refs IronbellyOrg/IronClaude#821` line, so a count of 1 and a count of 0 can both pass.
   - The per-issue audit lines follow-up is not a Constraints violation. The Constraints bar a per-issue audit line from the build, and naming it as an unfiled follow-up in the PR body does not build one.
2. **Task 7 gates and `Depends on`.** The `make lint` / `make test` bullet and the `Gates:` line are bullets, not numbered or checkbox lines, and Task 7 still changes docs, so it is not a verification-only task. The new `Depends on: Task 6` is consistent with Task 8's `Depends on: Task 6, Task 7`. The `Gates:` line matches `source.md` section 7.3 (line 197).
3. **Task 5 bullets.**
   - **`_warnings_of`:** `_warnings_of(lines, reason)` is at `tests/issue_watch/test_cycle.py:9585` and filters `_of_kind(lines, "warning")`. `CycleResult` carries `lines=lines` (`cycle.py:2235`), and the tests already use `list(res.lines)`. When the save fails, `_conclude` raises `OSError("state_dir_unwritable")` before any append (`cycle.py:2220-2221`), so `audit.jsonl` is empty. The warning is only appended after `save` returns, so `res.lines` holds no `store_size_limit` line. The check is sound.
   - **Failed discovery with a clean store:** `_discover` raises `_Stop`, which sets `stop_reason`. `_commit_store` then skips `set_last_completed`, and `changed = self.dirty` stays false unless an earlier step called `_set`. The sentence is therefore true as qualified by "clean store". It does not contradict the `source.md` row at line 150 ("a warning still fires if above the limit"), because that row applies in a cycle that saves, and line 160 says "per saving cycle". No listed test checks this sentence. I rate that a minor gap, not a blocker.
4. **Setup document line 576.** It reads "the 79 names ... (the table below lists 78 of them; the other one is `ready_level_none`...)". Task 3 raises the name count from 79 to 80. Task 7 adds one row to the table, and `ready_level_none` is still the one name not listed. So 80 names and 79 listed is correct, and both quoted strings occur in the file. I did not recount the 78 table rows. The other "79" hits in `docs/designs/issue-watcher.md` (lines 636, 684, 923) are Orca source line ranges, not reason counts. No test file in `tests/` pins the 79 or 78 text.
5. **Goal wording.** "in a cycle that saves" matches `source.md` section 3.3 and the section 6 "Warning volume" row. It does not contradict Task 4's criteria, which write the warning only after `save`.

## Findings

No open finding of any grade in the changed lines.

Not covered: I did not run any test or grep command, because I cannot. I did not recount the 78 listed table rows. Unchanged text is out of scope.

## Findings block

```findings-v1
```

scoped PASS: changed lines; 0 critical or major finding(s) deferred, demoted or withdrawn
