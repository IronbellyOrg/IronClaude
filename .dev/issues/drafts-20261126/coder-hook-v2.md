## What was tried

IronClaude has a two-layer guard for agents started by the issue claim pipeline: a first-layer tool guard (`launch-level-guard.sh`) and a second-layer git pre-push hook (`launch-level-pre-push.sh`). Both stop a governed agent from pushing to a protected branch. Version 2 of both adds `integration`, which is IronClaude's default branch, to the protected branches. Version 2 is on IronClaude `integration` and, since the release promotion of 2026-11-26 (pull request 876, merge commit `2da1ed163`), on IronClaude `master`.

A live test on 2026-11-26 (IronClaude pull request 883, a scratch repository, no real remote) found that the hooks installed in this workspace are still the old ones:

- `~/.claude/hooks/launch-level-pre-push.sh` carries `# launch-level-pre-push-version: 1` and protects only `refs/heads/main` and `refs/heads/master`. The repository copy is version 2 and also protects `refs/heads/integration`.
- `~/.claude/hooks/launch-level-guard.sh` contains no `integration` line at all; the repository copy has two.

So a governed claim in a workspace like this one would not be refused when it pushes to `integration`. Nothing was changed in this repository. The IronClaude switch that makes a missing second layer refuse a launch (`IR7_REFUSE`) stays off until this is fixed.

## Relevant files and links

- IronClaude: `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and `launch-level-guard.sh` (installed by `src/superclaude/cli/install_hooks.py`).
- IronClaude pull request 883 (the live refusal evidence, draft) and its summary `.dev/launch-level-observations/evidence/ob-l2-summary.md`; pull request 851 (opened the ship gate); pull request 876 (release to `master`).
- IronClaude issue 442 (the launch-level guard rollout).
- This repository's pinned IronClaude version in the template and the upstream monitor that proposes new pins (issue 419).

## Done when

1. The workspace template pins an IronClaude version at or after `2da1ed163` (master of 2026-11-26).
2. In a workspace created or updated from that template, `grep version ~/.claude/hooks/launch-level-pre-push.sh` prints `launch-level-pre-push-version: 2`, `L2_PROTECTED` lists `integration`, and `launch-level-guard.sh` has the `integration` protection lines.
3. It is confirmed that the update path overwrites an older installed hook file (a workspace that already had version 1 gets version 2); if installers skip existing hook files, that is fixed or an explicit refresh step is added.
4. A note on this issue says when each existing workspace picks up the new hooks.

## Who it is for

The maintainer or orchestrator agent of the Coder workspace template (the owner of the template's IronClaude pin and update step).
