pick: advice-3-c.md; runner-up: none; reason: critique adviser
## Task 7: Bind packages to worktrees and decide activity

Acceptance criteria:
- T7.AC1: Three worktrees each with a bound unfinished package and five sessions give three worktree rows; a fixture with the shape of a finished worktree (stage `implement`, no `.dev/tasks` change, branch already merged) is not active.
- T7.AC2: A package stopped between tasks under a commit-after-each-task run, whose last ledger record is a start or a complete with tasks still open and which the locator ties to the worktree's issue number, stays bound and active; the same package without a locator line drops out, and a test records that as the stated version-one limit.
- T7.AC3: Two bound packages in one worktree produce two package facts that `build_document` sums.
- T7.AC4: A worktree with no package, no stage file and no brainstorm folder is unknown with reason `no-evidence` (the spec-run cases of this rule are checked in Task 10, which adds the brainstorm binding).
- T7.AC5: The memoized bindings equal the bindings computed without the memo on a fixture with 105 to-do packages, and changing a package's `source.md` size or modification time invalidates its memo entry.
- T7.AC6: `uv run pytest tests/sweep -q` still passes unchanged for the existing tests.
- T7.AC7: Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:406

Steps:
1. Re-apply all of /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711/artifacts/retries/T7/attempt-2.diff exactly, both the probes.py part and the test part. Make no code change in probes.py.
2. Directly after `test_a_package_stopped_between_tasks_stays_bound_only_through_the_locator`, append `test_a_package_whose_ledger_ends_on_a_complete_with_a_task_open_stays_bound_only_through_the_locator(tmp_path, patch_git, clock)`. It reuses `_linked_worktree`, `_package_in`, `_start`, `_done` and `_read_state`.
3. Tied case: `_package_in(tied_root, PKG_ID, summary="# Summary: #7 the issue", ledger_body=_start("1") + _done("1"))`, read with branch `issue-7` and no changed path. Assert `active is True`, `len(packages) == 1`, `packages[0].tasks.open == 1` and `packages[0].phase == "running"`.
4. Untied case: the same ledger with no summary line, branch `issue-7` and no changed path. Assert `packages == ()`, `active is None` and `reason == "no-evidence"`. Add a one-line comment naming this as the complete-ended shape of the version-one limit.
5. Run `uv run ruff check src/superclaude/cli/sweep/probes.py tests/sweep/test_probes_allowlist.py`, then `uv run pytest tests/sweep -q`. Record both outputs, including the pytest summary line, in the extras log for attempt 3.

differs-by: Add the complete-ended AC2 case as a new appended test function and leave every test the reviewer accepted byte-for-byte. The earlier answers instead replaced the accepted AC2 test with a parametrized one and reworked the AC1 and AC4 fixtures that review 2 had already passed.
