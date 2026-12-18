model: claude-opus-5-5 family: claude rung: top launch: opus family-fallback: no GPT spawn path verified on this install
outcome: dispute

No change to files can clear both blocking findings. The plan's own later tasks force edits to four paths that its allowed list leaves out. Keeping those edits breaks the allowed-files criterion (T29.AC2). Dropping them breaks the green-test criterion (T29.AC1).

1. **The catalogue entry is forced.**
   - Task 25 of the plan says to add `ask-format-check.sh` to `_FRESHNESS_SCRIPTS` in `install_hooks.py` (`/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/TASK-WF-designSpec-20261217-230952.md:317`).
   - The release-testing coverage test reads that same list as the set of shipped hooks (`/home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/skills/test_release_testing_coverage.py:136`, `:145`). It fails for any shipped name that has no `covers` cell (`:181-186`). Its fix text says "add it to `templates/catalogue.md` and its step file" (`:38`).
   - Neither `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` nor `docs/testing/release/G16-guard-hooks.md` is in the 35-path list (plan lines 364-398). They are the two edits in `/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/retries/T29/attempt-2.diff:9` and `:46`.
   - Without them, the full test run fails. That is F1.1 (`/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/retries/T29/review-2.md:8`).
   - With them, the changed files fall outside the list. That is F2.1 (`review-2.md:9`).

2. **The plan names test files that its own list leaves out.**
   - Task 20 asks for a new report test, and its criterion requires `tests/sweep/test_report.py` to pass (plan lines 260 and 263).
   - Task 25 requires `tests/cli/test_install_hooks.py` to pass after the new `Stop` registration (plan lines 317 and 320).
   - Neither test file is in the allowed list (plan lines 364-398). Yet plan line 28 says "a path outside that list fails the gate". Plan line 362 says a failing check is fixed "in the right earlier task's files", and here those files lie outside the list.

3. **What it would take.**
   - The plan cannot be edited during the run, because its hash is pinned.
   - The only fix suggested in `review-2.md:9` is a recorded owner Ruling for the four paths. Only the owner can give that, relayed by the coordinator. No change to files can stand in for it.
   - Once those paths are accepted, `review-2.md:8` still asks for the three environment failures to be accepted on the same Ruling, or for `make test` to exit 0.

differs-by: not applicable (dispute)

I did not check, and did not cite, what caused the three environment failures (the missing `ruff` module and the `git add` failure under /tmp). The files that record them are not on the citable list. The dispute rests on the catalogue and test-file conflict alone.
