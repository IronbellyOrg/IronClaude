# Revision 1 log

- old package: TASK-WF-issue1366Ironbel-20261214-205220
- new package: TASK-WF-issue1366Ironbel-20261214-213412
- old plan sha256: 32b061c7e518dc6373b1d873da854508449bcb14a0397c9de6b3f193a77c95c9
- review report: .dev/reflect/pre-issue1366-20261214205717/REPORT.md
- finding_counts: {"blocking": 5, "label_high": 5, "medium": 12, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id":"F-01","action":"applied","reason":"Task 2 test sentence for finish-merge.sh --precheck now passes --base-sha <linked MERGE_HEAD>, expects FINISH_FAIL no_merge_head without --worktree and {\"precheck\":\"ok\"} with it, and drops FINISH_FAIL unmerged."}
{"id":"F-02","action":"applied","reason":"Task 2 probe test sentence now checks head_sha in the full probe only; --ops-only checks merge_head and foreign_op with --worktree and null for both without it."}
{"id":"F-03","action":"applied","reason":"Task 4 head-binding clause now adds one clause to SKILL.md's Wave 0 head-binding bullet with the two $WT reads (add only, nothing replaced), which Task 6's existing $WT bullet pin needs."}
{"id":"F-04","action":"applied","reason":"Task 7 phrase sentence now pins \"after the worker has sent `worker_done`\" with its backticks, character for character as in the contract text."}
{"id":"F-05","action":"applied","reason":"Four hunks: Task 4's script-start clause says 'the evidence script' and cites test_conflict_sync_protocol.py lines 567 to 580; Task 5's preamble sentence names only probe-merge.sh and finish-merge.sh for conflict-mechanical.md and the evidence script file for conflict-intent.md; Task 5's first acceptance bullet; Task 6's preamble and script-start check."}
{"id":"F-06","action":"applied","reason":"Task 2's sentence on the five unchanged scripts now labels the departure from the spec's 'every script start', gives the reason (every gh call is pinned to the repository), and adds --repo \"$REPO\" at refs/review-retrigger.md line 51 and refs/augment-poll.md line 126."}
{"id":"F-07","action":"applied","reason":"Task 1's first acceptance bullet now says the file fails first at the import and names the real proof: the named-folder case, Task 6's $WT bullet pin and Task 2's script tests."}
{"id":"F-08","action":"applied","reason":"Task 1 second paragraph gains a sentence giving build_arg_parser a --worktree option, SkillArgs a worktree field, parse_args its return value and a parse case in the new test file; 'Do not export it' now names worktree_same_repo."}
{"id":"F-09","action":"applied","reason":"Task 7's last acceptance bullet now runs make sync-dev again after the last edit, then make lint, make test and make verify-sync; a new bullet adds a git diff --stat against the merge base, excluding .dev/tasks, that lists only allowed files and totals under 800 lines."}
{"id":"F-10","action":"applied","reason":"Deleted the '--monitor 0 never rebases the folder' text from Task 3's option-text list and from Task 4's section description."}
{"id":"F-11","action":"applied","reason":"Task 7 gains an acceptance bullet: the issue's live --pr <N> --worktree <path> run stays pending, the pull request body says so, and after merge and install the coordinator runs it and records the result and the run-log path."}
{"id":"F-12","action":"applied","reason":"Three hunks: Task 4's uv rule now covers every uv subcommand (run, lock, lock --check) as uv --directory \"$WT\" <subcommand>; Task 5's preamble wording matches; Task 6's token list pins uv --directory \"$WT\" lock."}
{"id":"F-13","action":"applied","reason":"Two hunks: a Task 4 sentence says the launch and uv rules are prose only, SKILL.md line 240 and every pinned line stay, and no ~/.claude path goes in a fenced line; Task 5's 'Do not reword the fenced commands' sentence adds no new fenced line and no ~/.claude path in a fenced line."}
{"id":"F-14","action":"applied","reason":"Two hunks: Task 2's Usage-comment sentence and a Task 5 sentence after the preamble description both require 'linked worktree' and forbid git worktree and git rebase, citing test_conflict_sync_protocol.py lines 629 to 695."}
{"id":"F-15","action":"applied","reason":"A Task 4 sentence inserted before the worktree_invalid row clause says the uv rule does not cover worktree_same_repo, pr_head_ok and lock_trust_findings, which run from the invoking folder with the installed interpreter or uv run --no-sync python after $WT is validated."}
{"id":"F-16","action":"applied","reason":"Two hunks: Task 2's missing-value sentence now records whether --worktree was passed and fails an empty, missing or non-directory value with the usage reason, so an empty value never falls back to the current folder; Task 2's test sentence now includes an empty value."}
{"id":"F-17","action":"applied","reason":"Two hunks: Task 1's real-repository case now makes and pushes a commit on pr first (make_repos pushes only main); Task 2's fixture sentence adds that setup, starts each conflicted merge inside the linked worktree, and writes helpers against the linked worktree without editing the shared ones."}
```
