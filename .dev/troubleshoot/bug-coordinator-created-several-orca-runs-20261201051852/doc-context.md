# Documentation Context Card

Branches were run inline by the orchestrator (no sub-agents), from files already read in this run.

## Release context
None found (not searched beyond the issue's own analysis).

## Architectural docs consulted
- /home/coder/workspaces/worktrees/IronClaude/issue-755/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md lines 1430 and 1667: Orca's `run-create` has no worker check, so any session with an active Dispatch can create a Run. Currency: unknown (mtime not captured).
- /home/coder/workspaces/worktrees/IronClaude/issue-755/docs/user-guide/observer.md line 65: the observer reads one named Run and never runs `run-use`.
- /home/coder/workspaces/worktrees/IronClaude/issue-755/docs/user-guide/run-ledger.md: the ledger lists every Run, reads no messages.

## Restrictions / decisions that constrain the fix
- `src/superclaude/core/WORKER-CONTRACT.md` is the one installed coordinator rule file; it is the place for a Run rule (lines 106 and 219 are the only "Run inbox" wording).
- WC-6, WC-13: workers never create Runs or Tasks; the coordinator owns them.
- Repo rule: never hardcode `src/superclaude/` paths in installed primitives.
- Owner decision on the three existing Runs is not recorded in the repo (the issue says it is the owner's).

## Re-frame signals
- The issue is a missing-rule defect, not a code defect: no code in this repo calls `run-create` or `run-use`.
