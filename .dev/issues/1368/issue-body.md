## Feature Summary

Keep the Coordinator branch up to date with main/master in every existing workspace and when a workspace is created.

## Problem Statement

The Coordinator branch needs to follow updates to main/master across workspaces.

## User Story

As a coordinator, I want the Coordinator branch kept current with main/master so that workspaces have an up-to-date branch.

## Proposed Solution

Automate a fast-forward or rebase when main/master updates, including for new workspaces. Preserve local work: if a safe fast-forward cannot apply, stop and report rather than discard changes. The choice between fast-forward and rebase, and how updates are detected across all workspaces, needs a plan.

## Acceptance Criteria

- [ ] An update to main/master is reflected in the Coordinator branch in each existing workspace, or a blocked update is reported without discarding local work.
- [ ] A new workspace gets a Coordinator branch up to date with main/master, or a blocked update is reported without discarding local work.
- [ ] Dirty files and a divergent branch are preserved when an automatic fast-forward cannot apply.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `/usr/local/bin/coordinator-ensure` describes creating the Coordinator worktree and session and leaving existing coordinators alone (lines 2-17). The scheduled job runs every five minutes (`crontab -l`); the source responsible for installing it was not verified in this pass.
- VERIFIED: `src/superclaude/commands/worktrees.md` and `scripts/worktree_cleanup.py` concern cleanup, not the requested update mechanism (command lines 13-21; script lines 7-21).
- VERIFIED: `CLAUDE.md` lines 128-135 distinguishes production `master` from `integration`, the pull-request base. The requested update target remains main/master.
- VERIFIED: Local branch is `Coordinator`; the local `origin/integration` and `origin/master` refs each have zero commits beyond HEAD at the time checked. This does not establish their remote freshness.
- Codegraph: index_state=fresh, checked_at=2026-12-14T21:04:16Z; degraded: graph:unlisted. MCP lookup tools were unavailable, so the pass used Grep, Glob and Read. Searching `src/superclaude` for `coordinator-ensure` returned no matches.

## Related Issues/PRs

- #881 (CLOSED): Related work on worktree cleanup, not keeping the Coordinator branch current.
- #702 (CLOSED): Related branch management work protecting the default branch, not updating the Coordinator branch.

## Priority

Medium: planned feature to automate branch updates across workspaces.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration (VERIFIED: `CLAUDE.md` lines 128-132). Assumption: implementation ownership may be in the workspace template rather than this repo; locate its source before changing anything.

Allowed files: initially `src/superclaude/commands/worktrees.md` and `scripts/worktree_cleanup.py` for investigation only; no implementation file has been verified as the correct owner. Assumption: estimate fewer than 200 changed lines once the owning source is identified. Stop and ask first if the change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording. In particular, do not edit the installed `/usr/local/bin/coordinator-ensure`; identify and obtain approval for its owning source first.

Commands, in order: `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Trace the source and deployment of the scheduled `coordinator-ensure` job, and identify how existing and new workspaces receive updates. Establish a safe update policy for dirty or divergent branches without changing the requested main/master target.
- Step 2: In the approved owning source, implement the smallest update mechanism for existing and new workspaces, stopping and reporting if it cannot proceed without risking local work; add tests.

Drawback: a workspace with local changes or a divergent branch may remain behind until someone resolves the obstruction. Rollback: revert the implementation change through the owning repository's normal review process.

## Test plan

- Tests to add or change: Assumption: add tests next to the owning implementation for a clean fast-forward, an existing workspace, a new workspace, a dirty worktree and a divergent branch; the clean fast-forward test must fail before the change. Identify exact test paths after locating the owner.
- Regression gate: Assumption: for changes in this repository run `uv run pytest`, `make lint`, and `make verify-sync`; if the implementation is elsewhere, identify its equivalent gates before execution.
- How a reviewer verifies:
  - [ ] Run the owning implementation's targeted test command, identified in the plan, and confirm clean branches advance while blocked updates report the problem without losing local work.
  - [ ] Run `uv run pytest`, `make lint`, and `make verify-sync` for any IronClaude changes; run `git diff --cached --name-only` and confirm only approved files are staged. For another owning repo, use its documented equivalent gates.

<!-- sc:issue:create template=issue-feature-simple -->
