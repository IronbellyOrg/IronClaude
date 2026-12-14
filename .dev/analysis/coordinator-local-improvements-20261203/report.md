# Coordinator local improvements compared with the framework (2026-12-03)

Codegraph: index_state=fresh, checked_at=2026-12-03T13:55:43Z; degraded: none (integration read with `git show origin/integration:<path>` after `git fetch origin`; origin/integration head 27e91dc2d).

Written by the coordinator from the analysis agent's returned report (the harness refused the agent's own file write). WORKER-CONTRACT.md and HOW-WE-WORK.md line numbers refer to origin/integration.

## Summary

45 local items reviewed: 7 monitors and the cron sweep, 6 helper script rows, 2 hook rows, 21 memory rows (36 files grouped) and 9 conversation-only practices.

| Status | Count |
|---|---|
| COVERED (merged) | 8 |
| IN PR | 0 (open PR 1124 holds placeholders; two contradict local owner rules) |
| PLANNED (open issue) | 8 |
| PARTLY | 15 |
| LOCAL ONLY | 14 |

Main points:
1. Every monitor, the 11-minute sweep and every helper script lives in this session or in /tmp. A fresh or resumed coordinator has none of them. Issue 757 plans the fix; nothing built.
2. The framework's own ask net (`ironclaude-ask-net` Orca automation and `superclaude asks`) is merged on integration but not deployed in this workspace.
3. Seven owner standing orders that widen the coordinator's authority exist only in one memory folder. Open PR 1124 is about to encode the opposite for two of them.
4. The local post-merge cleanup (closeout, copy to the Coordinator checkout, `orca worktree rm --force`) skips the merged route `/sc:worktrees archive` then `retire --apply`.

## Inventory

### Monitors, cron and scripts

| # | Item | Where | Status | Evidence |
|---|---|---|---|---|
| M1 | Screen ask watcher | /tmp/coord-screen-watch.sh | PARTLY | Framework detects asks from transcripts only (WORKER-CONTRACT.md 139-145, `src/superclaude/cli/sweep/asks.py`); unmarked approval waits not covered. Related 1142. |
| M2 | Chain PR watcher | /tmp/coord-chain-watch.sh | PARTLY | Merge check per wake only for launched agents (WORKER-CONTRACT.md 432-433); no failing-check alert. Related 716 C16. |
| M3 | Implement-finished watcher | /tmp/coord-implement-watch.sh | LOCAL ONLY | Completion only through result.md (WORKER-CONTRACT.md 430). |
| M4 | Claim-without-worktree watcher | /tmp/coord-claim-watch.sh | PARTLY | Duty written (WORKER-CONTRACT.md 405); no detector. Issues 985, 770. |
| M5 | Inline Orca inbox monitor | session Monitor, /tmp/coord-seen-ids*.txt (76 files) | PLANNED | Rule covered (WORKER-CONTRACT.md 124, 345, 352); mechanism is issue 757. |
| M6 | Merged-PR monitor | inline, /tmp/coord-merge-seen | PARTLY | `branch-landed.sh` per wake (WORKER-CONTRACT.md 433). Issue 771. |
| M7 | 11-minute cron sweep | CronCreate, session only | PLANNED | WC-16 says "not a scheduler" (WORKER-CONTRACT.md 345). Issue 757. |
| H1 | Next-steps chain builder | /tmp/fu/mk-steps.sh | LOCAL ONLY | No `reflect --mode pre` step in sc-issue-protocol. Issue 1147. |
| H2 | Worktree backup before removal | /tmp/fu/backup-wt.sh | PARTLY | Merged route is `/sc:worktrees archive` then `retire --apply` (WORKER-CONTRACT.md 436; HOW-WE-WORK.md 365). |
| H3 | Terminal classifier | /tmp/fu/session-scan.sh | PARTLY | `/sc:sweep` classifies from transcripts (WORKER-CONTRACT.md 160, 169). |
| H4 | Worktree scan | /tmp/fu/wt-scan.sh | COVERED | `/sc:worktrees list`, `/sc:sweep`. |
| H5 | Open-PR readiness scan | /tmp/fu/pr-merge-scan.sh | PLANNED | 716 C16, C17. |
| H6 | One-off tools | /tmp/fu/issue-matrix.sh, check-edits.sh, gq1-probe.sh, retire-when-l07-l08-done.sh, watch-1103-plan.sh | LOCAL ONLY | Single-task tools; no roll-up. |

### Hooks

| # | Item | Status | Evidence |
|---|---|---|---|
| K1 | 18 installed hooks in /home/coder/.claude/hooks/ | COVERED | 17 match integration. `launch-level-guard.sh` is older locally (v2 vs v3). `estimate-agent-guard.sh` and `worker-stop-guard.sh` not installed. |
| K2 | session-init.sh | LOCAL ONLY | Legacy upstream banner; candidate for removal. |

### Memory (paraphrased)

| # | Item | Status | Evidence |
|---|---|---|---|
| R1 | Send /sc:implement once a plan passes review | PARTLY | Issue 957. CONFLICTS with WC-17 (61) and PR 1124 refs/plan-approval.md. |
| R2 | Tell finished workers to run /sc:pr-submit | PARTLY | Only Full Submit agent exception (300); HOW-WE-WORK.md 374; PR 1124 refs/pull-request.md says the opposite. |
| R3 | No confirm for small low-risk steps | PLANNED | Issue 1140. |
| R4 | Coordinator commits for guarded workers | LOCAL ONLY | WORKER-CONTRACT.md 297, 301 do not cover it. |
| R5 | Chain merge order by risk | LOCAL ONLY | Issue 777 maps chains, no merge-order rule. |
| R6 | Claim stage when no plan | PARTLY | 441; issue 1083, PR 1107. |
| R7 | Confirmation three channels | PLANNED | Issue 1078. |
| R8 | Own project terminals only | COVERED | WC-19 (347-360). |
| R9 | Never stop polling | COVERED | WC-16; persistence in 757. |
| R10 | Decision ledger only | PLANNED | 757, 716 C13. |
| R11 | Rebind after resume | COVERED | 96-100; 716 C5. |
| R12 | Verify worker resume on screen | PARTLY | A1b to A3 (175-177), S12 (169); proxy-port probe local. |
| R13 | pr-submit: check PR open before push | LOCAL ONLY | `src/superclaude/pr_submit/fsm.py` 620-644 has no state check. |
| R14 | Implement reviewer prompt rule | LOCAL ONLY (UNVERIFIED) | No quoted-heredoc rule found. |
| R15 | Live model runs in a plan approved | LOCAL ONLY | CONFLICTS with WC-9 (42), 297, 463. |
| R16 | Approvals through chat, never files | PARTLY | Issue 1078; no written rule found (UNVERIFIED). |
| R17 | Acknowledge once; full absolute paths | LOCAL ONLY | Not in core. |
| R18 | Rebase on master before PR | LOCAL ONLY (stale) | Contradicts CLAUDE.md (rebase onto origin/integration). Retire. |
| R19 | Never touch upstream; Orca worktree paths | COVERED | CLAUDE.md; HOW-WE-WORK.md. |
| R20 | Model rules | PLANNED | 915, 916, 927. |
| R21 | Decision records | PLANNED | 727, 917/1041, 716, 717, 574/575, 769, 819. |

### Conversation-only practices

| # | Practice | Status | Evidence |
|---|---|---|---|
| P1 | Relay asks with answer lines | PARTLY | `[ASK-RELAY]` (141); 1142. |
| P2 | Never answer a worker's permission prompt | COVERED | S4 (160). |
| P3 | Never force push for a worker | PARTLY | 301; no explicit ban; 1140. |
| P4 | Closeout after merge then backup and `orca worktree rm --force` | PARTLY (diverges) | 431-436; HOW-WE-WORK.md 365; 771. |
| P5-P7 | Same as R1, R2, R3 | see above | |
| P8 | Filter fake asks from paid tests | LOCAL ONLY | 145; 1118, 1142. |
| P9 | `timeout 8` on every terminal read | LOCAL ONLY | none in src (UNVERIFIED for sweep probes). |
| P10 | Baseline then new asks only | COVERED | 143. |
| P11 | Ignore merge-caused IMPLEMENT-DONE | LOCAL ONLY | with M3. |
| P12 | Verify delivery after `orca terminal send` | PARTLY | 175-177. |

## Findings by severity

High:
1. Every watch dies with the session (5 monitors re-armed by hand every 30 minutes, session-only cron, scripts in /tmp). Planned fix: 757.
2. The merged ask safety net is not running here: installed `superclaude` 6.1.0 has no `asks` command, no `ironclaude-ask-net` automation, hooks lag integration.
3. Authority-widening owner rules (R1, R2, R3, R4, R5, R6, R15) live only in one memory folder; PR 1124 is about to merge the opposite for R1 and R2; R15 contradicts WC-9.
4. Post-merge cleanup skips the merged checks (person's yes, pin and Lessons checks, evidence-repository archive).

Medium:
5. `/sc:pr-submit` does not check the PR is still open before a push (fsm.py 620-644).
6. Ask detection needs the `DECISION NEEDED:` marker; unmarked waits missed; paid tests print fake asks.
7. The review-before-implement gate lives only in /tmp/fu/mk-steps.sh; issue 1147 shows FAIL plans merged three times.
8. Terminal reads without a timeout can hang a scan (framework UNVERIFIED).

Low:
9. Owner communication rules only in memory.
10. Legacy session-init.sh banner.
11. Stale rebase-on-master memory.

## Roll-up list

| # | Proposed issue | What to build | Where | Done when | Priority | Could join |
|---|---|---|---|---|---|---|
| U1 | Coordinator watches survive the session | Move screen-ask, chain-PR, implement-finished, merged-PR and claim-without-worktree checks into the outside, model-free scheduled job; timeout every terminal read; baseline per worktree with a quiet period; ignore merge-arrived packages; deploy the ask net | `src/superclaude/cli/sweep/`, `src/superclaude/cli/asks/net.py`, WC-16 | No duty depends on a session Monitor or CronCreate; watches fire after a restart; `superclaude asks net-status` shows the job | High | 757 |
| U2 | Write the owner's standing coordinator orders into the contract | Rules for R1, R2, R4, R15 (reconciled with WC-9), R5, R6; correct PR 1124 waves 3, 4, 6 before merge | WORKER-CONTRACT.md section 4; sc-coordinator-protocol refs (PR 1124); HOW-WE-WORK.md 374 | Each order written with its date; PR 1124 refs agree; a rule test pins each | High | 957, 716 C12/C15, comment on PR 1124 |
| U3 | One post-merge finish route | Pick the merged route or the local one; retire or codify backup-wt.sh and `rm --force` with the same safety checks | WORKER-CONTRACT.md 431-436; HOW-WE-WORK.md 365; `/sc:worktrees` | Practice matches the written route; no removal without an archive VERIFIED line | High | 771 |
| U4 | pr-submit checks the PR is open before every push | Require `state == OPEN` and the head branch; poll once more for a late Codex finding | `src/superclaude/pr_submit/fsm.py`; sc-pr-submit-protocol Wave 6 | A merged-PR fixture halts before the push | Medium | new (1047 nearby) |
| U5 | Plan review gate in the claim's next-steps chain | `/sc:reflect --mode pre` before `/sc:implement`, 2 fix rounds, then DECISION NEEDED; FAIL never goes to a PR | sc-issue-protocol templates | Generated next-steps holds the gate; FAIL stops before commit | Medium | 1147 |
| U6 | Ask detection gaps | Unmarked approval waits count as asks (or skills print the marker); exclude test-harness sessions; answer-line relay format | `src/superclaude/cli/sweep/asks.py`, WC-20, skills that wait | A plan-approval wait is relayed within 10 minutes; a paid-suite session is not | Medium | 1142 |
| U7 | Check delivery after every terminal send | Read the screen after each send; probe the proxy port on ECONNREFUSED | WORKER-CONTRACT.md ack timeline; 716 C12 | Rule and test exist | Medium | 716 C12 |
| U8 | Chain PR readiness and failing-check alerts | Checks, threads, bot freshness, forbidden paths, failing-check alert | 716 C16/C17 merge gate | Merge-gate output shows these | Low | 716 C16/C17 |
| U9 | Owner communication rules in core | Acknowledge once; full absolute paths; never ask the owner to write approvals into files | `src/superclaude/core/RULES.md` or the output style | Rules in core and installed | Low | 1078, new small issue |
| U10 | Workspace hygiene | Remove session-init.sh; retire stale rebase memory; update workspace so `superclaude asks` and latest hooks are installed | workspace, Coder template | `asks net-status` runs; hooks match integration | Low | Coder template update |

## Method and limits

Read every monitor and /tmp/fu script, all 36 memory files, the settings.json hook registrations and every hook file (byte-compared with integration); integration via `git show`/`git grep`; 8 open PRs and issues 716, 717, 718, 757, 771, 774, 777, 957, 985, 1078, 1140, 1142, 1147. UNVERIFIED: the inline merged-PR monitor content, any standing order for the local closeout route, sweep probe timeouts, R14.
