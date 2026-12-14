---
topic: "Issue 985: settle the handoff of a claim the watcher did not make"
domain: architecture
strategy: systematic
depth: standard
handoff_target: none
mode: unattended, reduced (see merged-requirements.md, Method)
---

# Seed Brief

## Problem Statement
Wave 8 of /sc:issue --claim writes a ready handoff for worktree and full levels. The coordinator adopts it only when the watcher has a `claimed` entry (WORKER-CONTRACT H3). A manual claim has no such entry, so nobody starts the agent, a person cannot settle a ready handoff (`settle-not-allowed`), the legacy `launch` does not settle it, and every later claim of the issue gets `handoff-open`.

## Known Context (read at PR #968 head 4dcecd0ad; origin/integration has no handoff.py)
- handoff.py create(): any record not `settled` blocks creation (rule L). `_check_move`: handed-off to settled allowed only when outcome != ready.
- claim.md Wave 8: failed worktree writes outcome failed, "a person settles it". Manual-claim text says the handoff stays open until the owner decides.
- WORKER-CONTRACT H2: failed or blocked handoffs are reported, start nothing, person closes with `handoff-mark --to settled`.
- H6 adoption row is keyed by issue and stage; H4 blocks on a foreign agent; start intent is an exclusive file; legacy launch has its own already_launched guard in worktree.json.

## Constraints
- A worker is never started twice. Only the coordinator writes approvals.
- Nothing may be staged, committed or posted by this run.

## Success Criteria
- A manual claim leaves nothing a later claim trips on, or leaves one thing a person closes in one command.
- No new path that can start an agent.

## Open Questions
- How does the claim know the watcher did not make it (UNVERIFIED: how the watcher calls the claim, and whether `claimed` is written before the claim runs)?
