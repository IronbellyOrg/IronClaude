## Bug Summary

The L1 launch-level command guard (`src/superclaude/hooks/scripts/launch-level-guard.sh`) classifies only `master` and `main` as protected branches. On 2026-11-24 the default branch of IronbellyOrg/IronClaude became `integration`, so a launched agent's `git push origin integration` is no longer stopped by the first layer. Pull request 824 added `integration` to the second layer (the L2 pre-push hook) as a backstop.

## Environment (OS, version)

- OS: Linux 6.8.0-149-generic
- Version: `origin/integration` and `origin/master` at `f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9`; pull request 824 (open) changes the L2 hook only.

## Current Behavior

Read on 2026-11-24 from `origin/integration`:

- `launch-level-guard.sh` line 59: the refusal text says `a push to master or main.`
- line 736: `case $LL_D in master | main) LL_CLASSES+='PROTECTED ' ;; HEAD) LL_CLASSES+='PUSHFORM ' ;; esac`. A push destination of `integration` gets no `PROTECTED` class, so it is judged like any feature branch.
- Pull request 824 changes `launch-level-pre-push.sh` (version 1 to 2) to refuse `refs/heads/integration`. That hook runs only where it is installed, and an already-installed version 1 hook is reported as a stale conflict, never upgraded automatically (`docs/designs/sc-issue-launch-level-hook.md`); a person must remove it with the printed `rm` command so the new hook installs.

## Expected Behavior

Both layers refuse a governed launch session pushing to the default branch, whatever it is called. The L1 guard refuses it before the command runs; a stale L2 hook does not leave a window.

## Steps to Reproduce

1. Start an agent through `/sc:issue --claim <N> --pipeline full --submit` (a governed launch).
2. In that session run `git push origin integration` (or `git push origin HEAD:integration` after checking out `integration`).
3. Expected: the L1 guard blocks it. Observed by reading the code: no `PROTECTED` class is assigned. A live run has NOT been done.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium. The L2 hook is the backstop and refuses the push where it is installed and current, so the gap is a missing first layer plus a stale-hook window, not an open door.
- Blast Radius: every launch-level governed agent in this repository; the hook text in `docs/designs/sc-issue-launch-level-hook.md`, which still quotes version 1 and the two-ref list.

## Error Messages

```text
None. The gap is a missing refusal.
```

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/hooks/scripts/launch-level-guard.sh:59,60,736`: the protected-branch text and class.
- `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (L2, changed by pull request 824) and its `plugins/superclaude/hooks/scripts/` mirror.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: `GUARD_VERSION_LINE` (line 876) and `L2_VERSION_LINE`; the guard version is 2 today.
- Tests: `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_pre_push.py`.

## Related Issues

- #824 is the pull request that adds the L2 backstop (open at the time of filing).
- #702 (protect the default branch: no direct push, no force push) and #723 (protect master and integration with GitHub rules, parked) cover the same branch on the GitHub side; this issue is the in-repo hook side.
- #394 (closed) built the launch-level hook.
- #769 follow-up 1 (base branch change) is where this was found.

## Priority

Medium: degraded protection with a backstop in place (Priority rule set, Medium trigger "degraded behaviour with a workaround").

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow` on this issue, then `/sc:implement`, then `/sc:pr-submit --monitor 3 --base integration`.

Steps, in order:

- Step 1: in `launch-level-guard.sh`, make the protected set one list that includes `integration` (lines 59, 60 and 736); better, read the repo default branch once than hard-code names, if the guard can do so without a network call.
- Step 2: bump `GUARD_VERSION_LINE` in the guard and in `orca_worktree.py`, and re-pin the sha256 if the file is pinned; mirror in `plugins/superclaude/hooks/scripts/`.
- Step 3: make a stale L2 hook visible and fixable: have the claim installer say which version it found and the one-line `rm` command, and add a test for it (the stale case is documented but only printed today).
- Step 4: update `docs/designs/sc-issue-launch-level-hook.md` to version 2 and the three-ref list.

## Test plan

- Tests to add or change: extend `tests/hooks/test_launch_level_guard.py` with `git push origin integration` and `HEAD:integration` for a governed actor (refused) and a feature branch (allowed); a stale-L2 test in `tests/cli/test_install_hooks.py`.
- Regression gate: `uv run pytest tests/hooks tests/cli/test_install_hooks.py -q`, then the full `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run the hook tests; in a disposable governed session try `git push origin integration` and confirm the guard blocks it before git runs.

<!-- sc:issue:create template=issue-bug-simple -->
