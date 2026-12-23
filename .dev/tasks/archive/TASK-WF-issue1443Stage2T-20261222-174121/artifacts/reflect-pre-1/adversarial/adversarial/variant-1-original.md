persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
model_observed: claude-gw-tier1b (self-report)

| Status | Result |
|---|---|
| DONE | Read the plan, the spec, and every cited line of `probes.py` and the tests. Found 2 blocking defects and 2 minor ones. |
| NEXT | The planner fixes Task 4's second test and Task 5's acceptance reason, then the plan is re-reviewed. |

# Reviewer 1 card (analyzer, seat t5a-1)

**Verdict: FAIL.** Two blocking findings (F1, F2) and two minor notes (F3, F4).

## In plain words

Background: This review checks the plan for issue 1443 stage 2 (reading Git state of a worktree whose Git output is over 8 MiB) before anyone runs it. The plan is `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md`. The spec is the `source.md` file in the same folder.

What each answer does: No answer needed. The planner fixes F1 and F2, then the plan is reviewed again.

Risks: The plan's production design (Tasks 1 and 2) holds up. Two of its tests would mislead. One cannot pass as written. One claims to pin batching but would pass on the old code.

## What I checked, and what held up

- **Task 1.**
  - The plan's line numbers match: `OUTPUT_LIMIT` at `probes.py:118`, `_git` at `probes.py:411`, the size check at `probes.py:447-448`.
  - A `limit` keyword with default `OUTPUT_LIMIT` keeps the message `output over 8388608 bytes`. `test_subprocess_output_boundary_for_git` (`tests/sweep/test_probes_allowlist.py:2161-2173`) therefore still passes.
  - `64 * MIB` is 67108864, the number the new test expects.
  - The only other `_git` caller is `src/superclaude/cli/sweep/commands.py:534`. It passes no `limit`, and `grep "limit="` on that file finds nothing today, so the acceptance bullet can be met.
  - `GitFake.__call__` (`tests/sweep/conftest.py:78`) is the only `probes._git` stand-in in `tests/`. Adding `limit` to it is enough.
- **Task 2, strictness change.**
  - The fakes for the existing filter tests (`tests/sweep/test_probes_allowlist.py:3180-3274`) each return exactly one triple per path, so exact count equality keeps them passing.
  - The odd-count case (`b"a.txt\0filter\0"`) is still refused.
  - Batched stdin joins to the same bytes, so `test_tracked_paths_reach_check_attr_byte_for_byte` still passes.
- **Task 2, safety and error handling.**
  - Failing closed on an empty tracked entry and returning early on the first driver both keep the refusal intact.
  - `ALLOWED_GIT` stays unchanged, and every call still goes through `check_git_args` and the `_git` argv prefix.
  - Raising `GitCallFailed("timeout …")` keeps `_read_worktree` able to tell a cut budget from a failed read (`probes.py:1424-1428`).
- **Task 3, time test.** `Budget` binds `time.monotonic` as a default argument (`probes.py:198`), so patching `probes.time.monotonic` moves only the new deadline. `Budget(total_s=5.0)` sets `_cut` True (`probes.py:269`), so the budget-reason case works.
- **Task 3, large cases.** 90,000 paths of 100 bytes is about 9.09 MB. 90,000 porcelain entries is about 9.4 MB. Both are over 8 MiB.
- **Task 5, consumer rules.** Read in `src/superclaude/cli/coord_watch/observation.py`:
  - `_unscanned` and `gap` ignore `git status` sources, so that source never blocks `complete` (`observation.py:432-436`).
  - A settled row whose `contract d3` reason is `worktree not readable` stays unread. `gone_only` needs the exact removed text, and `_ended` needs a worker-list source the payload does not hold (`observation.py:342-346`, `254-275`).
- I did not call codegraph (stale index).

## Findings

1. **F1, blocking.** In Task 4, the second real-Git test (`.gitattributes` selecting the driver for `zz-last.dat`) cannot pass as written.
   - The helper builds only index entries and states that no file exists on disk (plan line 89).
   - `assert_plant_works` (`tests/sweep/test_git_config_hole.py:92-96`) needs a plain `git status` to run the clean filter. Git only does that for a tracked file that exists on disk and is stat-dirty. Existing tests build a real file and call `make_stat_dirty` (lines 73-76, 176-183).
   - A missing file is reported as deleted and no filter runs, so the marker never appears and the control fails with "control failed".
   - The plan also gives no way to add the extra tracked `zz-last.dat` to the index, because `make_wide_repo(tmp_path, count)` takes only a count.
   - Fix: create `zz-last.dat` on disk, add it to the index, and make it stat-dirty before the control.
2. **F2, blocking.** Task 5's acceptance reason is false (plan lines 106 and 109). It says the first case "can only pass when the production code sends the paths in batches and each reply stays small".
   - The test replaces `probes._git`, so no 8 MiB bound applies. The stand-in answers one triple per path of its stdin.
   - The old code sends all 90,000 paths at once, gets 90,000 triples, finds no driver and returns a `read` row. The test passes on the old code.
   - Either the stand-in must enforce the default `OUTPUT_LIMIT` when no `limit` is passed and assert batch sizes, or the sentence must go and Task 3 and Task 4 must be named as what pins batching.
3. **F3, minor.** Task 4 acceptance (plan line 95) says that on the old code the `check-attr` reply is over 8 MiB. In fact the `ls-files` reply fails first (about 10 MB, at 90,000 entries of about 111 bytes). The outcome `worktree not readable` is still right.
4. **F4, minor.** Task 4 says one `git update-index --add --index-info` call is "fed" lines. The file's `git()` helper (`tests/sweep/test_git_config_hole.py:49-57`) has no stdin parameter, so the plan needs a small new helper or an extended one.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 4 second test needs assert_plant_works to run the clean filter on zz-last.dat, but the wide-repo helper creates no files on disk (status reports deleted, no filter runs), so the control fails; the helper also cannot add the extra tracked path.","refs":["REQ-1443003","REQ-1443004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":89,"line_end":91,"quote":"so no file exists on disk and status reports them as deleted"},{"role":"plan","path":"tests/sweep/test_git_config_hole.py","line_start":73,"line_end":96,"quote":"assert marker.exists(), \"control failed: the plant did not run on a plain status\""}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5 says its first case can only pass when production batches, but it stubs probes._git so no size bound applies; the old whole-list code gets 90,000 triples and returns a read row, so the test passes before the change and its stated reason is false.","refs":["REQ-1443003","REQ-1443004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":106,"line_end":109,"quote":"so it can only pass when the production code sends the paths in batches"},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":1389,"line_end":1399}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 acceptance says the old code fails because the check-attr reply is over 8 MiB, but the ls-files reply (about 10 MB) fails first; the outcome worktree not readable is unchanged.","refs":["REQ-1443003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":95,"line_end":95,"quote":"(the reply of `check-attr` is over 8 MiB)"},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":1389,"line_end":1389}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 4 feeds index-info lines to one git update-index call, but the file's git() helper has no stdin parameter; the plan names no helper change.","refs":["REQ-1443003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":89,"line_end":89},{"role":"plan","path":"tests/sweep/test_git_config_hole.py","line_start":49,"line_end":57}]}
```

reviewer_model_self_report: claude-gw-tier1b (Claude Code subagent, read-only tools only)
