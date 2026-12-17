# Fix 1062 merge

Worktree: /home/coder/workspaces/worktrees/IronClaude/issue-1062 (branch ironbelly/issue-1062)
Result: merge of origin/integration (266a3680e) finished as commit 5df451fb3. Local only, nothing pushed.

## What the clash was

1. A plain text conflict in /home/coder/workspaces/worktrees/IronClaude/issue-1062/tests/issue_watch/test_cycle.py (line 24 to 28): the import line. Kept `launch`, as the coordinator said.
2. The four failing `status_report` tests. They were not a source bug. They were a fixture problem that only shows up when both sides are joined.
   - This branch changed `retry_due` in /home/coder/workspaces/worktrees/IronClaude/issue-1062/src/superclaude/cli/issue_watch/record.py (lines 745 to 762; the new check is at line 753 to 755): an operation id whose time is more than 5 minutes after `now` is refused as `retry_id_unusable`. The reason: the watcher now makes the id itself just before the launch, so an id can never be later than the cycle that made it.
   - Integration's newer status tests (issue 1105, tests starting at line 7622 of test_cycle.py) seed the entry with `_seed_unknown` (line 8420 onward), which makes the id at `CYCLE_NOW - 10 min` = `FIXED_NOW + 50 min`. They then call `cycle.status_report` with `now = FIXED_NOW + 120 s`. So the id was 48 minutes after `now`.
   - Result: `retry_due` returned `retry_id_unusable`, `status_report` (src/superclaude/cli/issue_watch/cycle.py lines 2552 to 2558) set `retry_state` to `not_possible`, and `_pending_retry_item` (test_cycle.py line 7615 before my edit) asserted `pending`.

## Which side I changed and why

The test fixtures, not the source. The branch rule is right: a real status call always runs after the launch that made the id, so a future id means a bad id. Integration's four tests only built an impossible clock (id made after the read). I did not touch any assertion.

Change (tests/issue_watch/test_cycle.py only):
- New helper `_seed_status_unknown` (line 7615): calls `_seed_unknown(..., op=orca_id_at(FIXED_NOW, n))`, with a docstring that says why.
- The four status tests now call it instead of `_seed_unknown`: lines 7639, 7671, 7728, 7774 (`test_status_report_reads_the_tail_once`, `..._feeds_every_consumer_from_the_one_tail_it_read`, `..._keeps_the_streak_retry_reason_and_roles_warning_values`, `..._ignores_a_list_or_dict_reason_for_a_pending_retry`).
- `now`, `healthy` and every other status test are unchanged. The retry tests that use `_seed_unknown` with `CYCLE_NOW` are unchanged.

## Test results (after the merge commit)

- `uv run pytest tests/issue_watch -q`: 4393 passed.
- `make lint`: all checks passed (architecture policy: 5 warnings, already present).
- `make sync-dev` then `make verify-sync`: all components in sync.
- `git status --short | grep -v '^??'`: empty (nothing unstaged or modified). `.dev/tasks` staged and included. No `.claude/` path staged.

## Commits (`git log --oneline origin/integration..HEAD`)

```
5df451fb3 Merge origin/integration into ironbelly/issue-1062
fc3ceef8a feat(issue-watch): make the operation id before the first launch call (issue 1062)
```

The fixture fix is inside the merge commit (it was needed to finish the merge), with the Co-Authored-By line.

## NOT verified

- I ran only `tests/issue_watch`, not the full suite (`make test`). The coordinator reported the other tests passing before this change; I changed only one test file, so I expect no effect, but I did not re-run them.
- Untracked, not staged and not mine: `.dev/brainstorms/20261211-issue-1062-watcher-operation-id/`, `.dev/issues/1062/`, `.dev/reflect/pre-designSpec-20261211174528/`. They are not under `.dev/tasks`, so I left them.
- The design doc docs/designs/issue-watcher.md has no sentence on the 5-minute future-id rule (I searched for it); my evidence for the branch's intent is the `retry_due` docstring and code in record.py, and the branch diff.
- Nothing pushed, no PR, no remote check of CI.
