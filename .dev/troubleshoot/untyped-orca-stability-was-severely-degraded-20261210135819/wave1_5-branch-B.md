# Wave 1.5 Branch B (architectural-doc lookup), returned by troubleshoot-analyst, persisted on receipt; verdicts finalized by parent below

degraded: true (Augment returned nothing relevant; Grep/Read fallback)

```json
[
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md", "summary": "Only shipped doc on the ask safety net. Line 153: ironclaude-ask-net runs every 5 minutes. Lines 155-156: created once by `superclaude asks install-net` after the owner's go. Line 157: precheck exits 0 on an unrelayed ask, unknown coverage or scan failure, 1 only on a complete empty scan. No expected sessions per day or resource budget.", "currency_verdict": "current", "reason": "no markers found; shipped in the 7.0 release range (parent)"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md", "summary": "Issue 980 decision record (2026-12-02). Section 5 (line 39) picks the */5 Orca automation with --fresh-session --model sonnet and a fail-open precheck. Line 30 timing math marks the 3-minute session start as UNVERIFIED. No expected session frequency or cost.", "currency_verdict": "current", "reason": "no markers found; written 2026-12-02, matches shipped net.py (parent)"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/merged-requirements.md", "summary": "Line 236: 'the paid agent starts only when there is something to relay'. Conflicts with lines 240-243 (exit 0 on unknown coverage, scan failure or lock contention). No sessions-per-day or host resource budget.", "currency_verdict": "current", "reason": "no markers found (parent)"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261204-issue-757-sweep-outside-session/design-spec.md", "summary": "Issue 757 follow-up design; treats ironclaude-ask-net and its precheck as existing and unchanged; all PROPOSED.", "currency_verdict": "unknown", "reason": "no markers found; proposal, not shipped (parent)"}
]
```

Parent finalization: mtimes not collected; verdicts set from header markers (none) and release-range membership; the 757 spec stays unknown because it is unshipped.
