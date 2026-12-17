# Analyze report: src/superclaude/cli (focus architecture, depth quick, unattended)

Date 2026-11-24. Target: /home/coder/workspaces/worktrees/IronClaude/Analyze716/src/superclaude/cli. Purpose: check master against issues #800 (C19), #801 (C20), #802 (C21).
Codegraph: index_state=fresh, checked_at=2026-11-24T21:05:47Z; degraded: none (no graph lookup was needed: the question was whether named symbols exist, answered by Grep).

## Architecture facts (verified by Grep/Read)

| Area | State on master | Evidence |
|---|---|---|
| Coordinator skill (`sc-coordinator-protocol`) | absent | no match under src/superclaude/skills |
| Coordinator or orchestrator CLI verb group | absent; only a caller expects `superclaude orchestrator report-entry` | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037,1042 |
| `refuse(argv)` | absent | no match in src/ (only unrelated `_refuse` in issue_watch/record.py:451) |
| `worker-release`, `worker-retain`, `--terminal-state` callers | none; sweep and observer only read the state | cli/sweep/classify.py:491, cli/observe/view.py:133 |
| Runtime dash or secret scan on written text | none | no match in src/superclaude/cli; only doc-level dash tests in tests/commands/test_worktrees_command.py:158 |
| Closest guard on commands | launch-level guard hook for launched sessions | src/superclaude/hooks/scripts/launch-level-guard.sh:455 |
| Worker rules the coordinator follows | prose only | src/superclaude/core/WORKER-CONTRACT.md:94, :183-191, :238 |

## Findings

| Sev | Finding | Recommendation |
|---|---|---|
| Medium | All three items extend a coordinator layer that is not on master (plan stage S13 onward), so none can be built alone. | Build after the skeleton (#782, #787) or write the duties into WORKER-CONTRACT.md first. |
| Medium | Verb group naming is inconsistent: `orchestrator` in settle.sh:1037, `coordinator` in SPEC.md:228. | Pick one before any test is written. |
| Medium | C21's secret rule conflicts with the plan's fail-open logging rule (QG2/OD-4 keeps the original match in the log). | Mask always, log never. |
| Low | C20 repeats one rule twice (S09-F10 and S10-F47) and allows `rm` where the plan forbids it for cleanup. | Drop the allow half. |
| Low | C19's done-when ignores `release_pending` and `release_unknown`. | Add both. |

Per-issue findings: /home/coder/workspaces/worktrees/IronClaude/Analyze716/.dev/issuecleanup/a716/7/800/findings.md, /801/findings.md, /802/findings.md. Nothing was modified in source. Not verified: live Orca behaviour of `worker-release` (help only), the plan's escalation row numbers.
