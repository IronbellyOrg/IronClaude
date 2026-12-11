# Wave 1.5 Branch B (architectural-doc lookup), returned by troubleshoot-analyst, persisted on receipt; verdicts finalized by parent

degraded: partial (one Augment search found only WORKER-CONTRACT.md; Grep/Read fallback)

```json
[
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md", "summary": "S14 covers 'every open worker terminal, with or without a Dispatch, including a session a person started' (:145); detected from the transcript tail (:174); ask net polls 'every open worker session' (:153); precheck exits 0 on unrelayed ask, unknown coverage or scan failure, 1 only on a complete empty scan (:157); --send relays to the Run's inbox (:157). No rule for a pending ask with no Run, and no rule on whether the relay agent's own session counts.", "currency_verdict": "current", "reason": "no markers found; shipped with the Dec 8 merges (parent)"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/orchestrator-mode.md", "summary": "Sweep reads the 'last 256 KiB' of each transcript (:319, :402); tail_complete is False for every file over 256 KiB (:461); open item 19 (:1016): byte limits are proposed, rationale due before release.", "currency_verdict": "stale", "reason": "Status: design for review, issue #339 Phase 1, written 2026-11-08 (:5); predates S14 and the ask net (parent: older than the asks code it now governs)"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/user-guide/commands.md", "summary": "Size limits including 256 KiB transcript tail are proposed values (:634).", "currency_verdict": "current", "reason": "no markers found"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261204-issue-757-sweep-outside-session/design-spec.md", "summary": "ask_coverage {complete, unknown_rows, unscanned_sources}; unknown_rows = every row with ask_coverage_unknown; complete only when both lists empty (:463-473); no exclusion of the relay agent's own transcript.", "currency_verdict": "current", "reason": "no status marker; revision 2026-12-04 (:11); implemented in sweep JSON (parent)"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md", "summary": "Issue 1142 harness: case C3 requires scan == complete in each pass (:180, :407); person-started session never an orca: row (:330); relay.py and WORKER-CONTRACT.md unchanged (:31).", "currency_verdict": "current", "reason": "Status: complete design, ready for /sc:implement on U1 (:3)"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/user-guide/observer.md", "summary": "Observer shows the relay's last complete scan (:98, :133); display only.", "currency_verdict": "current", "reason": "no markers found"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/KNOWLEDGE.md", "summary": "No content on these topics.", "currency_verdict": "current", "reason": "no markers found"}
]
```

> CAUTION: docs/designs/orchestrator-mode.md is stale per the Section 2 currency check; treat its claims as advisory, not authoritative.
