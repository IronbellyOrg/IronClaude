# Issue 881: evidence record (2026-12-08)

Branch `ironbelly/issue-881-impl`, same commit as `origin/integration` (199aa3860) when checked. Plan: `.dev/issues/881/next-steps-agent.md`.

The closeout comment of 2026-12-03 (pull request 1164) lists two open items: (a) refuse whenever something would be lost, including a possible secret, and (b) symlinks, nested git folders and local-only commits saved and verified with tests. Both are now delivered (criteria 1 and 4 below): follow-up issue 1168 (secret-scanning gaps) is closed, fixed by pull request 1213 (merge commit 41e378c) with tests that failed before the fix. Separately from those two items, criterion 5 of the issue is still open: the side-tool retirement waits for the owner's typed yes, and the dry run is shown only as a substitute that the owner has to accept.

## The six acceptance criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | `--as` plus `--apply`; refuse whenever something would be lost, including a possible secret | Met | `docs/user-guide/commands.md:661`; tests in `tests/worktree_cleanup/test_archive.py` (`test_a_secret_named_file_added_in_a_local_commit_is_refused_by_name` line 2263, `test_a_url_password_in_a_local_commit_is_refused` line 2293) and `tests/worktree_cleanup/test_verbs.py`; issue 1168 closed by pull request 1213 |
| 2 | Ignored `.superclaude/` saved; uv cache and generated `.superclaude/.gitignore` no longer keep a worktree | Met | `scripts/worktree_cleanup.py:1247-1282`; `test_facts.py:413`, `test_rules.py:162`, `test_archive.py:136`, `test_removal.py:211` |
| 3 | Unreadable process entry outside the worktree ignored; one inside still keeps it | Met, only for the `chrome-sandbox` helper (`OUTSIDE_HELPER_COMMANDS`, `scripts/worktree_cleanup.py:1471`) | `test_facts.py:700`, `test_rules.py:709`, `test_removal.py:432` |
| 4 | Symlinks, nested git folders, local-only commits saved and verified, each with a test | Met | `test_archive.py:1101` (link and `.git-embedded`), `:1154`, `:2686`, `:2857` (bundle verified by real git); `test_verbs.py:995` |
| 5 | Dry run keeps what it kept on 2026-11-26, and the side tool in `run-evidence` is retired | NOT done as a whole. Dry run: a substitute is shown below (live list plus tests), awaiting the owner's acceptance because the 2026-11-26 run cannot be replayed. Side tool: not done, waiting for the owner's typed yes | see the next two sections |
| 6 | No force, no `git branch -D`, no `rm`, no source push, no remote delete, no agent or model name in output | Met | `test_safety.py:203` and `:299`, `test_removal.py:255`, `test_runner.py:924` |

## Tests run on 2026-12-08

`uv run pytest tests/worktree_cleanup tests/commands/test_worktrees_command.py -q`: 948 passed in 88 s.

## Dry run (criterion 5, first half)

Command: `uv run python scripts/worktree_cleanup.py list --out /tmp/wc-881-list` (read only). Result: `summary: removed 0, kept 31, failed 0`. The 31 worktrees are kept at rule 1 (8: six main checkouts, one detached HEAD, and the `issue-881` folder the script runs in), rule 2 no pull request (8), rule 3 commits after the pull request (11) and rule 4 open issue (4). None is kept for ignored `.superclaude` state, the uv cache or an unreadable process entry.

Limit: the 2026-11-26 table was never saved and those worktrees have since been saved and removed, so a replay of that exact day is not possible. The three named examples (`issue-393`, `issue-758`, `iteration-3-work-files`) are covered by the saved test cases in criteria 2 and 3. The owner should accept the live list plus those tests as the proof, or say what else is wanted.

One line in the run output, `failed: git worktree list failed in /tmp/coder-bmad-live-20261109.hTz8sG5f`, comes from an old temporary checkout that no longer lists. It did not change the result.

## Side tool retirement (criterion 5, second half): prepared, not opened

State today: `IronbellyOrg/run-evidence` `tools/archive-workspace.sh` is still the full 8.7 KB script, and the README of that repository (lines 35 and 36) still tells people to run it.

Prepared, not opened (files only, in this repository):

- `docs/designs/issue-881-run-evidence-handover/archive-workspace.sh`: the replacement stub. I ran it locally: it prints the notice naming `/sc:worktrees archive` and `retire` with `--as <label> --apply` and exits with code 1.
- `docs/designs/issue-881-run-evidence-handover/README-paragraph.md`: the README paragraph.

Nothing was opened or pushed in `IronbellyOrg/run-evidence`. That write needs the owner's typed yes, which the coordinator is asking for. Until it is given, criterion 5 stays open and issue 881 should not be closed.
