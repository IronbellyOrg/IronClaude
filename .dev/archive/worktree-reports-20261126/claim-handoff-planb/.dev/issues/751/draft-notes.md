# Draft notes

## New material

- Base revision `0dd726d18` from `git rev-parse --short origin/master`; relevant paths have no differences from that revision per `git diff --name-only origin/master`.
- Generated configs start disabled; first-run failure leaves them disabled, and the enabled check precedes the precheck (`src/superclaude/cli/issue_watch/generate.py:249`–`252`, `first_run.py:16`–`22`, `dispatch.py:428`–`445`).
- State initialization creates the lock and store; a missing lock maps to exit 6 (`src/superclaude/cli/issue_watch/record.py:380`–`395`, `753`–`795`; `audit.py:38`).
- R11 mentions both trigger and approved labels, while this bug concerns the trigger label (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:42`).
- Related #450 and #717 were found in `scout.md`; #717 is a future-feature list, not identified as a duplicate.
- Assumption: retry eligibility can distinguish an unfinished generated setup from an intentionally disabled project, without enabling the latter (`dispatch.py:428`–`435`).
- Assumption: fake runner and temporary worktree fixtures can reproduce the retry sequence without touching GitHub (`tests/issue_watch/test_security_invariants.py:18`–`20`).
- Codegraph and Auggie tools were unavailable; the quick pass used Grep and Read.

## Contradictions

- A failed first run leaves a generated config disabled, so the observed later `label_missing` and child `lock_missing` cannot follow from that failure alone: the dispatcher skips a disabled config before the precheck. The observed enabled-state changes are not known (`src/superclaude/cli/issue_watch/first_run.py:16`–`22`; `dispatch.py:428`–`445`).
- The failed-report writer itself creates the report directory if needed, so the state directory may already exist even though state initialization, the store and lock were not created (`src/superclaude/cli/issue_watch/first_run.py:86`–`95`, `175`–`183`, `207`–`209`).
