<!-- /sc:issue bug template (simple). -->

## Bug Summary

The launch-level guard blocks an agent from committing even when a human instructs it to do so in the session without `--submit`. The human should not have to perform the commit or push manually in a terminal.

## Environment (OS, version)

- OS: Not known yet
- Version: Not known yet

## Current Behavior

The session's launch-level guard refused `git commit`, saying only a launch with `--pipeline full --submit` lets the agent commit. It also blocks push and `/sc:pr-submit` below that launch level.

## Expected Behavior

`--pipeline full --submit` permits the agent to commit and push to a PR without human oversight. Without `--submit`, a human can give the go in the session for the agent to commit and push, or invoke `/sc:pr-submit`; no manual terminal action by the human should be required. Preserve the human-approval requirement and existing protected-branch and merge safeguards.

## Steps to Reproduce

1. Launch a governed session without `--submit`.
2. In the session, instruct the agent to commit; it attempts `git commit` and the guard refuses it.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium — human-directed agent commits are blocked in affected sessions.
- Blast Radius: Governed worktree, approved worktree and full sessions without `--submit`; the guard also restricts pushes and PR submission.

## Error Messages

```text
Only a launch with --pipeline full --submit lets the agent commit.
```

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/hooks/scripts/launch-level-guard.sh:46` defines the commit refusal message; lines 594–600 and 710–716 classify commit actions, and lines 800–809 deny commit, push and submit below full-submit.
- `src/superclaude/hooks/scripts/launch-level-guard.sh:186` parses prompt and tool fields; lines 202–207 check `agent_id` for prompt events only, and line 319 ignores subagent prompts. Lines 345–365 recognize only `/sc:implement` or `/task` at worktree level for implementation approval. This does not establish that a prompt came from a human: `docs/designs/sc-issue-launch-level-hook.md:187` states prompts carry no origin field and documents unverified assumptions about turn provenance. A trusted approval mechanism needs verification; prompt text alone is not proof of a human go.
- `src/superclaude/hooks/scripts/launch-level-pre-push.sh:187` separately checks actor identity and rejects protected destinations for governed actors; preserve that layer. The claim launcher installs and checks L2 (`~/.claude/skills/sc-issue-protocol/scripts/orca_worktree.py:48`).
- `tests/hooks/test_launch_level_guard.py:3878` currently asserts implementation approval never unlocks commit, push or submit; update the oracle only for the new, separately authorized behavior.
- Codegraph: index_state=fresh, access=cli, checked_at=2026-11-26T18:20:35Z; degraded: graph:unlisted. Codegraph MCP and Auggie tools were unavailable; the pass used Glob, Grep and Read. Static analysis only; no runtime reproduction was performed.

## Related Issues

- #825 — possible related issue: L1 launch-level guard does not protect integration.
- #702 — possible related issue: protect the default branch.

## Priority

High: Other work is blocked when a human-directed agent cannot commit in the affected session.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration (the repo's GitHub default branch).

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Design and verify a trusted in-session human-go or human-invoked `/sc:pr-submit` path before changing `src/superclaude/hooks/scripts/launch-level-guard.sh`; the current prompt envelope does not prove human origin. Assumption: the precise trusted approval mechanism and its scope must be established during implementation, not inferred from arbitrary prompt text.
- Step 2: Update the guard's decision grid and messages, and any necessary claim launcher, launch prompt and `docs/designs/sc-issue-launch-level-hook.md` contract, to allow the approved actions without requiring a terminal action. Retain unapproved-session restrictions, protected-branch and merge protections and the L2 pre-push boundary; keep autonomous full-submit behavior.
- Step 3: Update the guard and pre-push regression tests, and synchronize distributable mirrors using the project sync process.

## Test plan

- Tests to add or change: Extend `tests/hooks/test_launch_level_guard.py` and relevant identity and pre-push tests for explicit human go and `/sc:pr-submit`, blocked unapproved and spoofed or automated turns, all launch levels, protected destinations, merge denial and full-submit behavior. Assumption: the selected approval mechanism exposes a testable trustworthy origin signal; if it cannot, report the limitation rather than treating arbitrary text as approval.
- Regression gate: Run the full test suite, lint and sync checks: `make test`, `make lint`, `make verify-sync`.
- How a reviewer verifies: Run `uv run pytest tests/hooks/ -v`, then the regression gate; all pass, and controlled tests demonstrate the agent can commit and push a feature branch after a trusted go without manual terminal work, while unapproved actions and protected pushes remain blocked.

<!-- sc:issue:create template=issue-bug-simple -->
