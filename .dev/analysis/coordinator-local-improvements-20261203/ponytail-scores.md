# Ponytail review of the roll-up list (2026-12-03)

Source: report.md in this folder. Scores 1 to 5: Cost (build hours, 1 = under 2 h, 5 = over 40 h), Complexity (moving parts), Overhead (ongoing runtime or upkeep), Value (harm prevented or owner time saved). Priority = Value x 2 minus (Cost + Complexity + Overhead) / 3, rounded.

| # | Item | Cost | Cplx | Ovhd | Value | Priority | Verdict | Smallest version |
|---|---|---|---|---|---|---|---|---|
| U2 | Owner standing orders into the contract | 1 | 1 | 1 | 5 | 9 | keep, now | One dated "Owner standing orders" list in WORKER-CONTRACT.md section 4 (R1, R2, R4, R5, R6, R15 reconciled with WC-9) plus one pin test; post a comment on PR 1124 so waves 3, 4 and 6 do not merge the opposite. Text only. |
| U10 | Workspace hygiene | 1 | 1 | 1 | 4 | 7 | keep, ops task (no issue) | Update the workspace so `superclaude asks` and the current hooks are installed (that alone deploys the merged ask net), delete session-init.sh, retire the stale rebase memory. |
| U4 | pr-submit checks the PR is open | 1 | 1 | 1 | 3 | 5 | keep, small new issue | One `state == OPEN` check before each push in `pr_submit/fsm.py`, one test. Drop the extra late-Codex poll (the monitor already re-polls). |
| U5 | Plan review gate in next-steps | 1 | 2 | 1 | 5 | 8 | merge into 1147 | Do not file; the 1147 troubleshoot proposal must include it. |
| U6 | Ask detection gaps | 2 | 2 | 1 | 4 | 6 | merge into 1142, shrink | Make waiting skills print the existing `DECISION NEEDED:` marker instead of teaching the detector free text; mark test-harness sessions by title so the sweep skips them. No new heuristics. |
| U1 | Watches survive the session | 4 | 4 | 3 | 5 | 6 | merge into 757, shrink | U10 deploys the ask net (covers M1, M5). Add only two checks to the existing outside sweep job: merged-PR (M6) and claim-without-worktree (M4). Drop M3 implement-finished and P11: a finished build shows up as a PR opening, which the chain check already sees. Fold M2 into the merged-PR check. |
| U7 | Verify delivery after every send | 1 | 1 | 1 | 3 | 5 | merge into 716 C12, shrink | One contract line: every send uses `--wait-submit`, and a "not observed" result is followed by one screen read. No new code. |
| U3 | One post-merge finish route | 1 | 1 | 1 | 3 | 5 | drop the build, change practice | The route already exists (`/sc:worktrees archive` then `retire --apply`). The coordinator switches to it and deletes /tmp/fu/backup-wt.sh. Nothing to build. |
| U8 | Chain PR readiness and failing checks | 3 | 3 | 2 | 2 | 1 | drop (already planned) | 716 C16 and C17 cover it; no separate issue. |
| U9 | Owner communication rules in core | 1 | 1 | 1 | 1 | 1 | drop | Personal preferences already enforced by the output style (paths) and memory (acknowledge once); not framework rules. |

## Net result

- File 1 new issue: U4.
- Act now with no issue: U2 (contract text plus a comment on PR 1124), U10 (ops), U3 (practice change).
- Add to existing issues: U1 to 757, U5 to 1147, U6 to 1142, U7 to 716 C12.
- Drop: U8, U9.

Skipped or not checked: costs are estimates from the report's evidence, not from reading each target file; whether 757's design already plans the two extra checks was not re-read.
