# Summary: #823 [FEATURE] Issue watcher W15: Update the owner runbook to the unified design after the live test

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/823
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex, so it hands off to `/sc:design`; three owner decisions are open and the work waits on the live test (U5, U9, U11)

## What the issue asks for

Rewrite the owner runbook `docs/designs/issue-watcher-setup.md` so it describes the unified design as it actually runs, with the real captured steps, after the live test is finished. The rewrite must settle the contradiction between the manual gate in sections 14.1 and 14.2 and the automatic path in section 17, and a merged PR must be named in the live-test record. The issue is still needed. The accuracy check found two stale statements: the contradiction is now at section 14.2 line 838, not line 753, and step U2 now has a PASS. U5, U9 and U11 still wait for the Orca restart, and three owner decisions are open.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `docs/designs/issue-watcher-setup.md` | The runbook to rewrite; sections 8.5, 14.1, 14.2, 16 and 17 matter most. |
| `docs/designs/issue-watcher-live-test.md` | The live-test record; partial, with U5, U9 and U11 not run. |
| `src/superclaude/cli/issue_watch/first_run.py` | The automatic first-run check that sets `enabled` to true. |
| `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` | The 2026-11-18 owner decision on automatic switch-on (lines 106 and 107). |
| `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` | The plan: line 69 (PR E unbuilt) and line 569 (PR E gated on the design amendment). |
| `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` | The decision record. |
| Issues #717, #774, #818, #819 | Umbrella, overlapping docs refresh, and the two live-test feeders. |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/823/analysis/analyze-issue-watcher-setup.md`
