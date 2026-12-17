# Merge Log

## Metadata
- Base: Variant 2 (tiebreaker). Executor: the brainstorm subagent (no merge-executor agent was dispatched; fallback_mode true).
- Output: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorm/ship-gate-levels/merged-requirements.md`

## Changes applied
| # | Change | Status |
|---|---|---|
| 1 | Removed `guard_ready`, `level_guard_absent`, hash pin; limit statement kept as the reason | applied |
| 2 | Second `level_gated` check after `_revalidate` | applied |
| 3 | Full Submit never open; subset test | applied |
| 4 | L2 pre-push observation before Full | applied |
| 5 | Negative run (guard absent) in OB-H2 | applied |
| 6 | Self-approval condition | applied |
| 7 | Guard facts read first-hand (grid, TURN only at W, ISSUE and GHWRITE at all levels) | applied |
| 8 | `audit.py` dropped from the files list | applied |

## Post-merge checks
- Structure: headings 1 to 7 in order. Pass.
- Cross-references: section 3 and section 6 are referenced and exist. Pass.
- New contradictions: none found. The merged text says IR-4 is the claim control and that its watcher-side effect is UNVERIFIED; both statements agree.

## Summary
8 planned, 8 applied.
