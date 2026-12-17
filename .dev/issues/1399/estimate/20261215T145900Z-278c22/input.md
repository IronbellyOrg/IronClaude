# [BUG] After a workspace restart the coordinator is not resumed and coordinator sessions multiply

## Issue body

## Bug Summary

After a workspace restart the standing coordinator is not resumed and coordinator sessions multiply.

## Environment (OS, version)

- OS: Linux 6.8.0-155-generic, as reported by the session environment.
- Version: IronClaude checkout commit `1f561e256`, reported by the session context on 2026-12-15. Installed Coder script version: Not known yet.

## Current Behavior

The owner reported that on 2026-12-15 the previous coordinator was not resumed after a restart, a new one was started, and new Claude sessions appeared every five minutes. On the IronClaude workspace on 2026-12-13/14, a fresh coordinator was launched after restart, old tabs resumed later, and the Coordinator worktree reached 22 connected Claude sessions. The launcher warned that extras had to be closed by hand. The other workspace was not accessible for an independent reproduction; the IronClaude observations are recorded in `.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/tier1-observation.md`.

## Expected Behavior

Owner's desired behaviour, verbatim (2026-12-15):

> The desired behavior upon restart is that the previous COORD session is resumed, NO new sessons are created if a COORD session already exists, if no previous session exists then one is created
> There is a hard limit in place on how many sessions can be automatically created by this automation, that limit is 1 and then that session must be re-used, but that is only if there is no previous COORD sesion
> In addition, the coordinator session must take ownership over ALL worktrees
> All worktrees must be under the run that that coordinator owns.
> Everything must be consolidated upon restart, if it wasn't consolidated already

## Acceptance Criteria

- [ ] Owner's acceptance criterion, verbatim: "The acceptance criteria is that I, in this workspace, with all of the worktrees and sessions that I have, can restart this workspace and have THIS session be resumed, owning all worktrees and everythign consolidated under it's run". THIS session is the IronClaude coordinator session in `/home/coder/workspaces/worktrees/IronClaude/Coordinator`, ccsession label `Coordinator-1213-204041-06d1`, Claude session `2471fb62-497b-40bb-8f15-efa296348b43`.
- [ ] An existing coordinator is resumed without creating another; when none exists, at most one is automatically created and reused on subsequent runs.
- [ ] Coder issues [516](https://github.com/IronbellyOrg/Coder/issues/516), [531](https://github.com/IronbellyOrg/Coder/issues/531), and [552](https://github.com/IronbellyOrg/Coder/issues/552) are sub-issues of this umbrella issue, fixed on one branch and all closed together. Owner's words: "Make all of these issue sub-issues of this new umbrella issue.  We need to fix them all in the same branch and close them all."

## Steps to Reproduce

1. Restart a workspace with a saved coordinator session and existing worktrees and sessions.
2. Observe whether the existing coordinator resumes, whether a new coordinator is launched after the grace period, and whether scheduled automation adds sessions.

Re-check: Not known yet. The failing workspace was not accessible for a live reproduction; the existing IronClaude observations are in the evidence file named above.

## Impact Assessment (Severity, Blast Radius)

- Severity: high, because the standing coordinator does not reliably resume and extra sessions can complicate ownership and coordination.
- Blast Radius: affected workspace coordinator sessions and their worktrees; the installed launcher iterates registered projects.

## Error Messages

```text
WARN n connected Claude sessions in the Coordinator worktree; none started, close the extras by hand
```

## Codebase Context (from `/sc:analyze`)

- VERIFIED `/usr/local/bin/coordinator-ensure:64-65,117-155`: counts connected Claude terminals in the worktree, waits 600 seconds by default, rechecks, and launches a fresh agent when none is connected. It warns rather than consolidating when more than one is connected.
- VERIFIED `src/superclaude/cli/asks/net.py:17-24,31-54`: the ask-net automation is scheduled every five minutes and created with `--fresh-session`. The description reports the installed automation has `reuseSession false` and creates new sessions in the Coordinator worktree.
- VERIFIED `src/superclaude/core/WORKER-CONTRACT.md:97-104,154-158`: the coordinator is instructed to use one project run and rebind after restart; the ask net is a recurring automation.
- Codegraph: index_state=fresh, checked_at=2026-12-15T14:51:22Z; degraded: graph:unlisted. CLI status was available but MCP lookup tools and Auggie were unavailable, so this quick pass used Read, Grep and Glob.

## Root Cause (from /sc:analyze)

INFERRED from `/usr/local/bin/coordinator-ensure:117-155` and `src/superclaude/cli/asks/net.py:31-54`: connected-terminal counting does not establish whether a saved coordinator exists, and the separate scheduled automation requests fresh sessions; together these paths can produce or count extra sessions. The exact restart and session-restore ordering remains unverified.

## Related Issues

The related-issue lookup returned no judged related rulings. The requested Coder sub-issues are listed in Acceptance Criteria. The description also names IronClaude #925 (coordinator naming) and #1210 (Sweep Engine replacing the ask net); their states and relationships were not independently judged.

## Priority

High: a documented coordinator restart and run-rebinding duty fails in the reported case, blocking reliable coordination of existing worktrees.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: `src/superclaude/cli/asks/net.py`, the relevant IronClaude coordinator CLI implementation, `src/superclaude/core/WORKER-CONTRACT.md`, and their corresponding tests and required synchronized plugin mirrors. Assumption: approximately 800 changed lines; planning must establish exact paths and size. The Coder launcher is in a different repository: one branch requires moving ensure logic into IronClaude as a `superclaude` verb called by the Coder script, or a paired Coder change. Stop and ask first if a change would leave the planned allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: `/sc:brainstorm` or `/sc:design`, then `/sc:workflow`, then `/sc:implement` with the plan path printed by workflow, then `/sc:pr-submit --monitor 3` targeting IronbellyOrg/IronClaude and base integration.

Steps, in order:

- Step 1: Design recovery of the saved coordinator identity and project run, safe consolidation of existing worktrees and sessions, and the cross-repository launcher boundary. Preserve the owner's existing sessions and worktrees.
- Step 2: Change the launcher integration and ask-net creation in `src/superclaude/cli/asks/net.py` so the two producers cannot create repeated sessions; update coordinator rules and tests to match. Handle an existing installed automation, not only newly created ones.
- Step 3: Verify the owner's specified workspace restart acceptance and arrange the three Coder sub-issues and their joint closure through the authorized issue workflow.

Drawback: safe recovery and consolidation require coordination across repositories and a real workspace restart. Rollback: revert the implementation and any paired Coder change; preserve existing sessions and run data.

## Test plan

- Tests to add or change: first add a failing automated test for a saved but disconnected coordinator surviving the grace period without a fresh launch, and a test showing repeated ask-net runs do not accumulate sessions. Cover no prior session, one created then reused, delayed restore, existing automation migration, repeated restarts, and worktree/run ownership. Assumption: a fake Orca runner can exercise these branches without restarting a real workspace.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync`.
- How a reviewer verifies:
  - [ ] `uv run pytest` passes including the new restart and automation regression tests; the pre-fix regression fails for the reported reason.
  - [ ] With the owner's participation, restart the actual workspace and verify the exact session identity, all worktree ownership and one consolidated run through the available Orca inspection commands. Assumption: the exact read-only inspection commands will be selected and verified during design.
  - [ ] `make lint` and `make verify-sync` pass, and `git diff --cached --name-only` lists only the planned allowed files.

[masked line]

## Comments

(none)

## Merged pull requests

(none)

## Commits

(none)
