# Documentation Context Card (run 3, issue 468)

## Release context

CHANGELOG.md:177 records WC-16 (coordinator runs /sc:sweep beside the liveness sweep, at most once every 5 minutes). CHANGELOG.md:184 records the one narrow pragmatic exception (after a successful /sc:sweep a coordinator prints counts and report path without the DONE / NEXT table). CHANGELOG.md:366 says tests/skills/test_review_severity_rule.py checks S1-S5 against pragmatic.md. No release doc covers heartbeat-only coalescing or a decision ledger. (Branch A, confidence 0.35.)

## Architectural docs consulted

- /home/coder/workspaces/worktrees/IronClaude/issue-468/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md: current (same git commit 92337992f, 2026-11-29, as the contract). Describes the nine-type wait (:586, :798, :812), whole-FIFO-batch handling, run-notes before ack, 5-minute heartbeat default. Silent on coalescing, ledger, tables.
- /home/coder/workspaces/worktrees/IronClaude/issue-468/docs/designs/orchestrator-mode.md: currency unknown. Design source of WC-16 and the wake/sweep rules.
- /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/brainstorms/20261107-190223-orchestrator-v2-worker-liveness/adversarial/merged-output.md: stale, background only.
- /home/coder/workspaces/worktrees/IronClaude/issue-468/docs/designs/issue-pipeline-fu1.md: currency unknown; relevant only if a fix filters by message type (an `ask` reply is stored as type `status`).
- CAUTION: three of four are unknown or stale; treat as context, not constraint.

## Restrictions / decisions that constrain the fix

(From Branch C, all paths under /home/coder/workspaces/worktrees/IronClaude/issue-468/.)
1. src/superclaude/output-styles/pragmatic.md:22-26 is one bullet plus four sub-bullets (pinned by tests/commands/test_sweep_command.py:552). "The only exception is the sweep chat-summary exception" is pinned (:559). The qualifier "Except for the sweep chat-summary exception above," appears exactly 6 times (:622; sites at pragmatic.md:62, 67, 69, 78, 89, 106). A second exemption therefore needs a coordinated edit to pragmatic.md and those tests, or placement outside lines 22-26 with all six qualified sites updated.
2. pragmatic.md:25 "There is no general exemption for coordinators ..." is pinned identically in the sc-sweep-protocol SKILL.md (test_sweep_command.py:385). The new exemption must be narrow, named and presentation-only (pragmatic.md:26), not inferred from peer or notification text (pragmatic.md:24), and must keep failures, blockers and decision-type messages on the ordinary table.
3. Contract rules that stay: nine-type wait with heartbeat in --types (WORKER-CONTRACT.md:104, pinned test_worker_contract.py:202); FIFO replay until --ack (:106); one run-notes line per message ID before --ack (:107); unknown types to S11 and shown (:108); worker_done, question, escalation, handoff, merge_ready always shown (:109, :111); heartbeat updates the record and is never a stall proof (:111, :46, :66); sweep at most once every 5 minutes (:113); WC-16 re-arm and escalation list (:307).
4. test_worker_contract.py:918-933 repo-setup gate: new contract lines must avoid code spans starting with make, uv, sh, or ./ and the flags --setup run, --run-hooks, --setup inherit.
5. Edit only src/superclaude (never .claude/); `make sync-dev` and `make verify-sync`; no plugin mirror for these two files; installed path of pragmatic.md under output-styles is UNVERIFIED.
6. Owner memory "Orchestration decision ledger only" (/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/orchestration-decision-ledger-only.md, dated 2026-11-09, read this run): for automated orchestration checks print only outstanding user decisions; no DONE / NEXT table on routine heartbeat, timeout or status turns. That scope (heartbeat, timeout, status update) is broader than this run's owner decision (routine = heartbeat-only, no decision). Flagged as a decision for the owner in the plan.

## Re-frame signals

- The printed-table noise is the documented behavior of the style (pragmatic.md:22), so a fix to it is a style change, not a bug fix in the contract; the owner has approved planning that change.
- The pointer-prompt part is a different mechanism (Orca writes it only while no armed wait covers the type) and is reachable only by a contract rule that keeps the wait armed.
- The ledger is a separate feature; the repo's question store never closes anything (src/superclaude/cli/observe/questions.py:1-8, per run 2).
