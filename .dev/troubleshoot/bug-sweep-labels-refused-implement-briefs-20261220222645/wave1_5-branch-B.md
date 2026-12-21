# Wave 1.5 Branch B (architectural-doc lookup), returned by troubleshoot-analyst, persisted by parent

All verdicts are preliminary `unknown` (the worker has no stat; the parent did not collect mtimes, so every verdict stays `unknown` and surfaces a CAUTION).

| doc_path | currency_verdict | summary (condensed from the worker's return) | reason |
|---|---|---|---|
| /home/coder/workspaces/worktrees/IronClaude/issue-1363/src/superclaude/core/WORKER-CONTRACT.md | unknown | Lines 348 and 353-362: freeze is `blocked`, or `failed` with any STOP code other than E-RESUME-NEEDED; E-NO-SOURCE, E-SOURCE-MISSING, E-LEGACY and E-PLAN-NOT-REVIEWED are exempt whether failed or (panel FAIL) blocked; E-NO-RULING and E-NO-TASKS stay frozen; an exempt record never replaces an earlier freezing record. Line 362 admits the sweep label still reads exempt rows as frozen. | no header markers found; text already names E-PLAN-NOT-REVIEWED so it is current for this issue; line 362 goes stale once the sweep is fixed (contract edits are out of scope, follow-up) |
| /home/coder/workspaces/worktrees/IronClaude/issue-1363/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md | unknown | Table E lines 924-941 restate the freeze rule with only E-RESUME-NEEDED exempt (line 929, 931); stale copy of the contract. | frontmatter status "Draft", updated_date 2026-12-08; its line citations do not match the current contract |
| /home/coder/workspaces/worktrees/IronClaude/issue-1363/docs/designs/orchestrator-mode.md | unknown | Issue 339 sweep design: `policy_of(row) -> str \| None  # "frozen" or None, independent of class (GQ-96)` at line 417; no STOP-code rule. | design-time document, Status header at line 5 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1363/docs/developer-guide/sweep-engine.md | unknown | Engine guide; fields the relay reads are listed in CONSUMED_FIELDS in sweep/contract.py (line 28), pinned by tests/sweep/test_relay_contract.py. No mention of the frozen label. | no markers; checked against tag v6.4.0 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1363/docs/developer-guide/sweep-engine-runbook.md | unknown | Host runbook for the engine cutover; background only. | no markers |
| /home/coder/workspaces/worktrees/IronClaude/issue-1363/docs/user-guide/observer.md | unknown | Observer shows policy-frozen only for replayed fixtures (lines 47, 161); marginal. | no markers |
| /home/coder/workspaces/worktrees/IronClaude/issue-1363/docs/designs/issue-closeout-coordinator-route.md | unknown | Uses "frozen plan" as a contract term (line 60); no classification rule. | line 3 marker text unread |

Worker notes: none of these docs defines the code filter classify.py applies. Not checked by the worker: docs/testing/*, src/superclaude/commands/sweep.md.
