# Issue 985: settling the handoff of a manual claim (brainstorm summary)

Read at PR #968 head 4dcecd0ad (origin/integration has no handoff.py yet). This was a single-pass run, not a debated one: the adversarial step was not run, and no Opus model was used.

## Recommended way
Two parts, plus one optional backstop.
1. When the claim finds no watcher `claimed` entry, Wave 8 writes the handoff as `blocked` with the closed reason `manual-claim`, not `ready`. The coordinator already reports blocked handoffs and starts nothing for them, so no path can start an agent from it.
2. The legacy `launch` command, run by a person, settles that blocked handoff once the agent is launched. The settle uses the existing mark path, which already allows a person to close a blocked or failed handoff. Later claims then stop meeting `handoff-open`.
3. Optional backstop: let a person settle a `ready` handoff, from state `handed-off` only, with a closed reason. This covers records already written ready and a wrong guess about who made the claim.

Why this holds the safety rules: a blocked handoff can never reach the coordinator's start steps (H5 to H9), so a worker is still started only by the one start-intent file and the adoption row, or by the legacy launch with its own already-launched refusal. Settling is not an approval, so only the coordinator still writes approvals. The backstop is under the folder lock with a revision check, and the coordinator's later move to start-reserved from settled is refused as a backward move.

## Rejected
- (a) No handoff for manual claims: same detection risk, loses the audit record, and a wrong guess on a watcher claim silently starts nothing.
- (b) Person settle alone: every manual claim needs a second command, and it needs new state machine code.
- (c) Coordinator adopts on next wake: skips the watcher grant evidence that H3 reads, and a manual launch plus an adoption could double start, saved only by the foreign-agent count.
- (d) Expiry: acts on elapsed time, not facts. A coordinator that is down keeps records by design and could return to a handoff a timer just settled.

## Open owner decisions
1. Include the backstop (settle a ready handoff by hand)?
   - Yes: records already written ready can be closed with one command.
   - No: fewer changes, those records need a one-time hand edit.
2. What marks a claim as manual?
   - Watcher store has no `claimed` entry for the issue (read only): simple, but the order of writes versus the claim is UNVERIFIED.
   - An explicit flag the watcher passes when it calls the claim: exact, but changes the watcher call (UNVERIFIED how it calls).
3. If the store cannot be read, what then?
   - Write ready as today and warn: keeps the current gap.
   - Write blocked: nothing is ever started silently, but a watcher claim needs a person.
4. Should a settled manual handoff get a Task or closeout entry?
   - No: closeout ends the task item as not_reached, which is already allowed.
   - Yes: needs a new record type, not recommended.

## Not read (UNVERIFIED)
The watcher code that calls the claim; the handoff validator rules for a blocked record that carries a path; the launch code after line 1990 of orca_worktree.py; behaviour on the live Orca.

## Files a plan would touch (full paths from the repo root, after PR #968 merges)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-issue-protocol/refs/claim.md
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-issue-protocol/SKILL.md
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/handoff.py and cli.py (backstop only)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md (H2 line)
- tests under tests/issue_pipeline/ (handoff, CLI, concurrency, a new launch-settles test) and the plugins mirror via make sync-dev

## Next commands
1. Owner answers decisions 1 to 3 in chat.
2. Wait for PR #968 to merge into integration (the files above do not exist there yet).
3. /sc:workflow @/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261201-settle-manual-claim-handoff/merged-requirements.md
4. /sc:implement the plan, then /sc:pr-submit --monitor 3.

Full reasoning: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261201-settle-manual-claim-handoff/merged-requirements.md
