# Wave 1.5 Branch A (release-doc), run 3, persisted by the orchestrator on receipt

```json
{
  "release_slug": "CHANGELOG.md [6.0.0] - 2026-11-18, which holds the WC-16 and pragmatic-exception entries. No .dev/releases/ artifact scopes the target.",
  "artifact_paths": [
    "/home/coder/workspaces/worktrees/IronClaude/issue-468/CHANGELOG.md",
    "/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md",
    "/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/output-styles/pragmatic.md"
  ],
  "summary": "CHANGELOG.md line 177 records WC-16: the coordinator runs /sc:sweep beside the existing liveness sweep, at most once every 5 minutes. CHANGELOG.md line 184 records one narrow pragmatic output-style exception: after a successful /sc:sweep, a session with an explicit coordinator assignment prints the session counts and report path without the DONE / NEXT table. Every other reply, failure and worker keeps the table. No release doc covers the wait rule at WORKER-CONTRACT.md:102-117. The 9-type wait that includes heartbeat is at WORKER-CONTRACT.md:104. No release doc mentions coalescing heartbeat-only deliveries or an outstanding-decision ledger. The CHANGELOG [Unreleased] section (starting line 5) had no match for coalesc, decision ledger, noisy, notification, or --wait. Searching .dev/releases/ matched 52 files, all under current/v6.0.0, current/v5.0.0, backlog or archive, none about this wait rule. Related backlog items not opened: .dev/releases/backlog/issue-watcher-zero-setup/requirements.md and its amendment-r36 file.",
  "confidence": 0.35
}
```

Worker's verification notes against run 2: confirmed CHANGELOG.md:177 and the absence of release docs on coalescing or a ledger; confirmed WORKER-CONTRACT.md:104 (9-type wait) and :113 (sweep). NEW: CHANGELOG.md:184 (the narrow pragmatic exception after /sc:sweep); CHANGELOG.md:366 says tests/skills/test_review_severity_rule.py checks S1-S5 against pragmatic.md, so any pragmatic.md change must run that test. Not re-read this run: technical-reference line 586, WORKER-CONTRACT.md:100 and :106.
