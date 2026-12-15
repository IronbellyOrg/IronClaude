# Wave 3: who authors a fix, from which branch, and where its changelog line goes

Loaded in wave 3 of `SKILL.md`; `<staging>` is the staging role value of Wave 0. This session is the owner's or the orchestrator's, never a worker, and it authors no fix itself.

## Who authors a fix

- One fix agent per bug issue, made by this session: `orca worktree create --name issue-<n>-<words> --base-branch origin/<staging> --agent claude --prompt "<the fix brief>"`. `<n>` is the bug issue. The base is the staging branch of `origin`, so the fix is cut from the code under test.
- The worktree is always made together with its agent: never leave out `--agent claude --prompt`. Never pass an Orca link flag (`--issue`, `--pr`): the project rules forbid them.
- `/sc:issue --claim` is not this route: it cuts from the default branch, not the staging branch. `/sc:pr-submit` is not an author either: it edits only to fix review findings.
- This session never edits product source in the owner's checkout.

## The fix brief

The prompt names the bug issue (number and link), the failed row and its evidence, the staging branch as the base, and the three rules below, in plain words.

## What the fix agent does

- It may run `/sc:troubleshoot` on the failure first, then makes the smallest change that fixes it.
- It opens the pull request with `/sc:pr-submit --monitor 3 --base <staging>`. It never merges and never approves.
- Its changelog line goes under the candidate's `[X.Y.Z]` section, never under `## [Unreleased]`: `release` stops on entries there, after the whole test cycle.

## After the pull request is open

This session merges it, reruns the rows and settles the bug issue as `refs/run.md` says.
