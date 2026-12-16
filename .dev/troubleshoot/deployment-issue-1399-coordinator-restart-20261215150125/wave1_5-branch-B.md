# Wave 1.5 Branch B: architectural docs (returned by troubleshoot-analyst, persisted on receipt)

Parent currency step: mtimes not collected (several docs exist only on Coder main via augment); every verdict stays `unknown`.

```json
[
  {"doc_path": "IronbellyOrg/Coder main templates/VSCode-AIDev02/image/bin/coordinator-ensure (augment; absent from local Coder checkout)", "currency_verdict": "unknown", "reason": "no header markers; script header is the only design text", "relevant_quote": "lines 16-20 (grace 600 s, Orca may reopen the old tab, more than one connected session is logged and nothing started), line 24 (cron every 5 minutes and once at boot), lines 147-155 (re-read, then orca agent launch)"},
  {"doc_path": "/home/coder/workspaces/Coder/templates/VSCode-AIDev02/README.md", "currency_verdict": "unknown", "reason": "no markers", "relevant_quote": "README.md:51 every claude launch goes through ccsession-orca; README.md:53-56 resume options skip the name question; README.md:85-86 Orca's Claude picker starts Claude through ccsession"},
  {"doc_path": "/home/coder/workspaces/Coder/docs/operations/aidev02-operator.md", "currency_verdict": "unknown", "reason": "only an in-section Owner line at :836; local copy older than main", "relevant_quote": "main lines 3303-3306 (augment only): coordinator sleep guard, 'From code reading only; not run live.'"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-zero-setup-coder-handoff.md", "currency_verdict": "unknown", "reason": "no markers; values read 2026-11-18/20", "relevant_quote": ":11 R9 / 516: a running coordinator session, checked at boot and on every watcher run; :13 named COORD-<RepoName>; :50 restart a stopped session"},
  {"doc_path": "/home/coder/.claude/WORKER-CONTRACT.md", "currency_verdict": "unknown", "reason": "no markers; no wake-cron arming rule; :401 leaves wake-up behaviour open", "relevant_quote": ":83, :103, :130, :139, :153, :155, :401"},
  {"doc_path": "/home/coder/.claude/skills/sc-coordinator-protocol/refs/wake.md", "currency_verdict": "unknown", "reason": "placeholder", "relevant_quote": "wake.md:3 'Scaffolding: this file is a placeholder.'; wake.md:6 wake-check verbs 'not built yet'"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/user-guide/ccsession.md", "currency_verdict": "unknown", "reason": "no markers; checked against master 51f0c9a1", "relevant_quote": "ccsession.md:108 'When Orca relaunches a tab after a workspace restart, the tab reopens the session it ran instead of asking.'"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/peer-coordinator-discovery-check.md", "currency_verdict": "unknown", "reason": "table Status inconclusive; dated 2026-12-11", "relevant_quote": ":41 live_sessions() at coordinator-ensure:65 tests agentIdentity == claude and connected == true"},
  {"doc_path": "/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/peer-coordinator-reply-wakeup-check.md", "currency_verdict": "unknown", "reason": "table Status inconclusive", "relevant_quote": ":22 blocked vs idle receivers"}
]
```

Branch notes: no document describes how a coordinator arms its scheduled wake; the only duplicate guard is the 600 s grace plus ccsession.md:108 (Orca reopens a restored tab's session). Nothing covers a restore later than the grace, or a cron launch and a restored tab both connected. Coder main test-82 lines 184-188 cover "restart: no duplicate sessions (issue 552)" (augment only).

<!-- provenance: carried unchanged from /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/wave1_5-branch-B.md (prior run of the same symptom, 2026-12-15T14:11Z to 14:18Z, written by the Coordinator session). Not re-dispatched in this run; script line citations spot-checked against /usr/local/bin/coordinator-ensure on 2026-12-15T15:03Z. -->
