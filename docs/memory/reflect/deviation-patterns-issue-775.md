# Deviation patterns: issue-775

## reflect-pre-issue-775-20261225023414

- date: 2026-12-25 (pre-execution review of a plan; no deviations to classify)
- Pattern: a plan that adds a GitHub write to the issue watcher changed the source-scan allow-list but not the runtime tests that check every command a watcher run makes (`tests/issue_watch/test_security_invariants.py`).
- Pattern: a plan offered the owner an answer ("both places") that none of its tasks builds.
- Pattern: a plan recorded an option as chosen although no question let the owner decline it.
- Pattern: a new watcher call was not given the rate-limit handling every existing call has.

## reflect-pre-issue-775-20261225032113

- date: 2026-12-25 (pre-execution review of the replacement plan; no deviations to classify)
- Pattern: user-facing wording of a rule was written from a summary of the rule, not from the code; the rule goes by who wrote a comment, not who edited it (`src/superclaude/cli/issue_watch/predicates.py`).
- Pattern: a step moved outside the watcher cycle lost the cycle's time limit and its lock, so it could overrun the scheduled job's kill time and run twice at once.
- Pattern: an acceptance check on `git status` or `git diff` did not name its starting point, so it could not pass in a worktree that already holds untracked files.
- Pattern: a plan updated some of the documents that a new behaviour makes false and left others, including code headers outside the task's allowed files.
