# Wave 1.5 Branch A: release-doc lookup (returned by troubleshoot-analyst, persisted on receipt)

degraded: false (one augment call on IronbellyOrg/Coder main, then local Read/Grep)

```json
[
  {"hit": true, "artifact_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md",
   "scope_summary": "Owner requirements ledger for the zero-setup issue watcher. Row R38: one standing coordinator per project, COORD-<RepoName>, in the Coordinator worktree (Coder 516). Target state only; nothing on duplicate prevention after a restart.",
   "relevant_quote": "requirements.md:64: \"(C) One standing coordinator per project, `COORD-<RepoName>` in the `Coordinator` worktree (Coder issue 516); ...\""},
  {"hit": true, "artifact_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md",
   "scope_summary": "Compares two coordinator designs; Coder 516 keeps one standing coordinator per project via the template.",
   "relevant_quote": "design-comparison-655.md:25 and :51 (Coder 516 ensures branch, worktree and session; 'start the session if down' could move into the dispatcher)."},
  {"hit": true, "artifact_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md",
   "scope_summary": "Gap 16 records Coder 516, 531, 552 and PR 553 together: 531 (open) asks to resume the saved conversation instead of starting fresh; PR 553 (merged 2026-11-27) makes two or more connected sessions a log warning only; how coordinator-ensure tells the coordinator from a claim tab is unresolved.",
   "relevant_quote": "gap-coverage-761.md:103, :235, :1868, :1869, :1874-1876 (quoted by the branch; see the agent's return)."},
  {"hit": true, "artifact_path": "IronbellyOrg/Coder main: templates/VSCode-AIDev02/image/bin/coordinator-ensure (augment only; the local Coder checkout lacks it)",
   "scope_summary": "Header comment: launch only after COORD_GRACE_SECS=600 because Orca may reopen the old tab; re-read terminal list before launch; more than one connected session is logged as a warning and nothing is started; never closes duplicates.",
   "relevant_quote": "coordinator-ensure:17-20 (same text as /usr/local/bin/coordinator-ensure:16-20)."},
  {"hit": true, "artifact_path": "IronbellyOrg/Coder main: .github/contract-tests/test-82-coordinator-ensure.sh (augment only)",
   "scope_summary": "Contract test with a FAKE orca: creates what is missing once, a second run makes no create/launch call. Never exercises Orca's real tab restore after a restart.",
   "relevant_quote": "test-82-coordinator-ensure.sh:2-7"}
]
```

Branch notes: no PRD/TDD/release note for coordinator-ensure exists in the Coder repo; the local checkout /home/coder/workspaces/Coder is behind pushed main (script and test absent locally). Coder 516/531/552 bodies and PR 525/553 diffs not read by the branch (no network).

<!-- provenance: carried unchanged from /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/wave1_5-branch-A.md (prior run of the same symptom, 2026-12-15T14:11Z to 14:18Z, written by the Coordinator session). Not re-dispatched in this run; script line citations spot-checked against /usr/local/bin/coordinator-ensure on 2026-12-15T15:03Z. -->
