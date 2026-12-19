## Bug Summary

A generated issue-watcher config whose first-run check fails because its Coordinator worktree does not yet exist is not automatically retried on later sweeps. The trigger label and initialized state can remain missing after the worktree appears.

## Environment (OS, version)

- OS: Linux (Coder workspace).
- Version: `origin/master` at `0dd726d18`.

## Current Behavior

On 2026-11-23 at 21:26 UTC, the IronClaude config was generated before its Coordinator worktree existed. The first-run report recorded `failed config: worktree_invalid`. The generated config stayed `enabled: false`, as the code leaves it after a failed first run. After the worktree appeared, a person set `enabled: true` by hand (about 21:46 UTC); the loop then reported `skipped label_missing`. After the trigger label was created by hand, it reported `ran lock_missing exit=6`. Running `init-state` by hand then led to `ran cycle_complete exit=0`. So three manual steps were needed: enable the config, create the label, create the state.

## Expected Behavior

Retry a failed first run on a later cycle, or when the worktree appears, until setup succeeds, creating the trigger label and the state directory, store and lock without manual commands. This supports zero-setup requirements R7 and R11.

## Steps to Reproduce

1. Generate a watcher config while its Coordinator worktree does not exist and observe the failed first-run report.
2. Create the worktree and allow subsequent watcher sweeps to run; observe that the first-run setup is not retried.
3. In the observed workspace, a person then set `enabled: true`; the loop reported `label_missing`; creating the trigger label manually exposed `lock_missing`, and manual `init-state` allowed a successful cycle.

## Impact Assessment (Severity, Blast Radius)

- Severity: high — automatic setup fails and can block watcher operation for affected projects until someone intervenes.
- Blast Radius: Projects whose generated config has a failed first run; the number affected is not known.

## Error Messages

```text
first-run: failed config: worktree_invalid
IronClaude: skipped label_missing
IronClaude: ran lock_missing exit=6
IronClaude: ran cycle_complete exit=0
```

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/cli/issue_watch/dispatch.py:414`–`427` calls `first_run` only immediately after generating a previously missing config; existing configs do not take that path. The enabled check at `dispatch.py:428`–`445` skips disabled configs before the precheck.
- `src/superclaude/cli/issue_watch/dispatch.py:274`–`294` checks the trigger label via `repo_init.trigger_label_state`; this precheck creates nothing and returns `label_missing` when absent.
- `src/superclaude/cli/issue_watch/first_run.py:86`–`95`, `149`–`183` writes the first-run report, including a failed config check. `cycle.py:396`–`402` gives a missing worktree the `worktree_invalid` reason. Generated configs start disabled (`generate.py:249`–`252`), and a failed first run leaves them disabled (`first_run.py:16`–`22`); the later precheck in the observed workspace was reached only because a person set `enabled: true` by hand.
- `first_run.py:192`–`209` calls `repo_init` to ensure the trigger label and then initializes state. `src/superclaude/cli/issue_watch/cli.py:227`–`233` exposes manual `init-state`; `record.py:753`–`795` creates the directory, lock and store. `record.py:380`–`395` reports `lock_missing` when opening the lock fails because it is absent; `cycle.py:728`–`732` propagates that reason, mapped to exit 6 in `audit.py:38`.
- `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:38` and `:42` record R7 and R11. The latter mentions both trigger and approved labels; this issue concerns the trigger label.
- Codegraph and Auggie tools were unavailable in this worker; this quick pass used Grep and Read. The analyzed paths match `origin/master` according to `git diff`.

## Related Issues

- #450 — issue-watcher rollout; related, not identified as a duplicate.
- #717 — future issue-watcher feature list; not identified as a duplicate of this initialization bug.

## Priority

High: a documented automatic initialization gate fails, blocking watcher operation until manual intervention.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: master.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: In `dispatch.py` and `first_run.py`, recommend retrying first-run setup for a generated config with a recorded failed or incomplete first run on a later sweep, including after the worktree appears. Alternative: trigger the retry specifically when the worktree appears; leave the exact design to the implementer. Assumption: retry eligibility can distinguish an unfinished generated setup from an intentionally disabled project, without enabling the latter.
- Step 2: Route any retry through `first_run` and its `repo_init.py` label-creation path; keep ordinary prechecks read-only and preserve existing state, dry-run behavior and security invariants. Do not add GitHub writes to the loop or cycle.
- Step 3: Cover retry, success, repeated failure, intentionally disabled configs and existing-state safety in the issue-watcher tests before submitting.

## Test plan

- Tests to add or change: `tests/issue_watch/test_dispatch.py` for failed setup followed by a later successful sweep and disabled/dry-run safety; `tests/issue_watch/test_first_run.py` for retry and existing-state preservation; `tests/issue_watch/test_security_invariants.py` to retain the GitHub-write boundary. Assumption: fake runner and temporary worktree fixtures can reproduce this sequence without touching GitHub.
- Regression gate: `uv run pytest tests/issue_watch`, `make lint`, and `make verify-sync`.
- How a reviewer verifies: in an isolated test fixture, generate a config while its worktree is missing, verify `worktree_invalid`, create a valid matching worktree, then run the next sweep; it must create the trigger label through the first-run initialization path and create the store and lock without manual label or `init-state` commands. Verify intentionally disabled projects remain disabled and dry runs make no writes.

<!-- sc:issue:create template=issue-bug-simple -->
