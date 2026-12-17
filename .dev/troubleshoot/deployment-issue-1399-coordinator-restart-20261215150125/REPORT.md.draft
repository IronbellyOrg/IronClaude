# Troubleshoot Report

**Target**: Issue #1399: after a workspace restart the coordinator session is not resumed and coordinator sessions multiply (coordinator-ensure launches a fresh session; the ironclaude-ask-net automation starts a new session every 5 minutes). Owner acceptance: restart this workspace and have the same coordinator session resumed, owning all worktrees, everything consolidated under its Orca run.
**Type**: deployment
**Tier reached**: 2
**Confidence**: 0.50 (calibrated; the chosen base card, tier2-root-cause-analyst-calibration.md. The other cards: Tier 1 0.30, devops-architect 0.50, system-architect 0.30)
**Status**: partial <!-- Merged status: failed > blocked > partial > success. Contributions to partial: the Wave 4 sanity review returned FAIL with five blocking findings on the merged fix (Wave 4 error handling: STOP at Wave 5 with partial); relevant core discriminator rows are still pending; calibrated confidence is at the 0.50 floor. -->
**Escalation reason**: forced_by_depth_deep
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/doc-context.md
**Duration**: 3286
**Date**: 2026-12-15T15:56:11Z

---

> ⚠ **Diagnosability Caveat**: Your hypothesis depth was constrained by insufficient evidence. See
> Diagnosability Context and pending evidence in Next Steps below. Execution remains subject to
> capability, authorization, transport and round-cap restrictions.

## Summary

The restart problem has three causes that line up with the owner's three demands, and the proposed fix is not yet safe to execute. The script `/usr/local/bin/coordinator-ensure` can only wait 600 s and then start a new session (it cannot resume one), it only logs a warning when many sessions are connected, and Orca replays old saved tabs hours after a restart; nothing in this repository or in Orca's command line puts all worktrees under one Run. The sanity review of the merged fix returned FAIL with five blocking findings (the second creation path at line 102 is ungated, the owner check does not match the owner's acceptance, the rule for "the standing session is connected" is not stated, the fail-closed rule has no test on the script side, and the 2026-12-13 test has the wrong shape), so the status is partial and the remediation chain is not offered. No live Orca command could be run in this session, so the Orca restore trigger and the ask-net automation's contribution stay unobserved.

## Documentation Context

- **Relevant refs**: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` (R38), `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`, `docs/user-guide/ccsession.md`, `/usr/local/bin/coordinator-ensure` header, `src/superclaude/core/WORKER-CONTRACT.md`
- **Documented behavior**: one standing coordinator per project; Orca is expected to reopen the old tab within the 600 s wait; extras are only logged ("close the extras by hand"); after a restart the coordinator rebinds with `run-current` and `run-use`
- **Restrictions honored**: no automatic close of tabs; the coordinator does not use the terminal close command except under the closure clause (`src/superclaude/core/WORKER-CONTRACT.md:463`); one Run per project (`:101`)
- **Restrictions overridden**: None. The documented "reopens within the wait" assumption is contradicted by the log (conflicts), and the proposed fix leaves the code and docs to be changed together in the implementation
- **Card path**: .dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/doc-context.md (carried unchanged from the earlier run of the same symptom; its `WORKER-CONTRACT.md` line numbers are from the installed copy: this repo's copy reads the same rules at :330 and :463)

## Diagnosis

**Root cause**: Three gaps in one restart path. (1) The script cannot resume: after 600 s with no connected terminal it runs `orca agent launch ... --prompt`, and a launch that carries a prompt never reopens a saved session, so it creates a fresh one (observed on 2026-12-13 at 20:40:02Z, session 2471fb62). (2) Nothing identifies or limits sessions: the script counts connected Claude terminals by worktree only and only logs a warning, while Orca replays old saved tabs hours after a restart (observed: of the 22 connected terminals of 2026-12-14T16:40, one came from the script, the other 21 were tabs created on earlier days and replayed at 22:41, 00:32, 01:53 and 16:39). (3) Ownership of all worktrees under one Run has no mechanism: no code in this repo does it and the Orca command line lists no verb that attaches a worktree to a Run.

**Cause class**: Missing capability (no resume path, no stored identity of the standing session, no ownership step), observed in source and logs. A race between the fixed 600 s grace and Orca's replay of saved tabs is inferred, not observed: the replay's trigger and timing were not captured.

**Detailed explanation**: The 2026-12-13 restart at 20:25 left nothing connected for the whole grace; the script launched a new session at 20:40:02Z (the daemon created the tab in the same second). Old tabs then came back with no script line and no startup event: 17 creations in 16:39:14 to 16:39:17 for tab ids first created between 2026-11-30 and 2026-12-13, and five earlier creations, which reconcile to the 22 of the log (the independent recount by the calibrator found 17 + 5 = 22). Each launch by the script adds a tab to the saved set that Orca replays later, so the script feeds the pile it then only warns about. Evidence for the cause of the replay timing is weak: the admission records read `user-resume`, which hints at a person-triggered restore, but this is recalled and unobserved (behaviour-definition rows 3 to 5), and no trigger was found in the trace search (observation-addendum.md O15, inconclusive). The ask-net automation (`net.py:44`, `--fresh-session`) is not shown to have contributed: the job is `enabled: false` here and no tab was created at an automation time in the range read. About 14 of the 22 terminals left no session file, and `serve-43ef958f` is tied to the Coordinator worktree only by arithmetic; these are named gaps, not findings. Calibrated confidence is 0.50: the evidence for items (1) and (3) comes from source and logs read in this run; the replay mechanism and the rest are inferred.

## Evidence

1. `/usr/local/bin/coordinator-ensure:155` — `  out=$("${ORCA}" agent launch --agent claude --worktree "id:${wid}" --surface terminal --prompt "${prompt}" --json 2>&1)` (the only recovery launch carries a prompt)
2. `src/superclaude/skills/ccsession-tag/ccsession-orca:171` — `      *) plain=0 ;;` (inside the loop at :166-173; any positional argument, such as a prompt, switches the reopen off; only `plain=1` calls the reopen at :175-176)
3. `src/superclaude/skills/ccsession-tag/ccsession:828` — `  [ -n "$handle" ] && [ "$handle" != "$ORCA_TERMINAL_HANDLE" ] || return 1` (a reopen needs a recorded handle that differs from the live one, so it only serves a tab Orca relaunches, not a new launch)
4. `/home/coder/.aidev/logs/coordinator-ensure.log:369` — `2026-12-13T20:40:02Z coordinator-ensure: IronClaude: no running coordinator session; starting one`
5. `/home/coder/.config/orca/logs/daemon.log:10578` — `{"src":"daemon","ts":"2026-12-13T20:40:02.619Z","pid":31473,"event":"session-created","sessionId":"de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/Coordinator@@c4bce4dd"}` (the tab of the script's launch, created in the same second as item 4; the session file 2471fb62 starts at 20:40:43Z, `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/tier1-observation.md:83`)
6. `/home/coder/.config/orca/logs/daemon.log:10619` — `{"src":"daemon","ts":"2026-12-14T16:39:14.560Z","pid":1914957,"event":"session-created","sessionId":"de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/Coordinator@@cff7dfc1"}` (a tab created at 16:39:14 with no matching "starting one" line: the only launches after the restart are lines 369 to 373 of the script log, items 4 and O16 of `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/observation-addendum-2.md`)
7. `/usr/local/bin/coordinator-ensure:65` — `live_sessions() { jq -r --arg w "$1" '[.result.terminals[] | select(.worktreeId == $w and .agentIdentity == "claude" and .connected == true)] | length' <<<"$2"; }` (counts any connected Claude terminal of the worktree; saved but unconnected tabs are invisible)
8. `/usr/local/bin/coordinator-ensure:125` — `    [ "${n}" -le 1 ] || log "${name}: WARN ${n} connected Claude sessions in the Coordinator worktree; none started, close the extras by hand"` (more than one session is only logged)
9. `/usr/local/bin/coordinator-ensure:140` — `    if [ $((now - since)) -lt "${COORD_GRACE_SECS:-600}" ]; then` (the fixed 600 s wait)
10. `src/superclaude/skills/ccsession-tag/ccsession:780` — `  # reopen it, and tabs whose conversation no longer exists are forgotten.` (tab records are pruned when the conversation is gone or the session moves to another tab, not when a tab is closed, so records are history, not a list of live coordinators; pruning is in `orca_tab_prune`, `ccsession:744-773`, and runs at most every 10 minutes)
11. `src/superclaude/cli/asks/net.py:44` — `        "--fresh-session",` (the ask-net automation asks Orca for a new session on each run; the job is switched off here: `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/tier1-observation.md:99`)
12. `src/superclaude/core/WORKER-CONTRACT.md:101` — `- One Run per project is the policy; the coordinator reuses that Run for every worker, dispatch and Task.` (the rule has no step that puts every worktree under the Run; the Orca command line has no such verb: `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/tier1-observation.md:100`)
13. `/usr/local/bin/aidev-startup:198` — `    ( COORD_WAIT_SECS=600 nohup /usr/bin/flock -n "${aidev_coord_lock}" "${aidev_coord_bin}" </dev/null >>"${aidev_coord_log}" 2>&1 & ) || true` (the boot run takes the same lock as the cron line at `:191`, so the two cannot overlap)
14. `/home/coder/.local/state/ccsession/orca-tabs/7b22267d-b54f-4f4f-8172-cd48cda2424d+ba84e4bd-d44f-4b8c-9e15-971352928292:1` — `2471fb62-497b-40bb-8f15-efa296348b43` (a tab record for the standing session exists and names the Coordinator worktree folder on line 2: `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/observation-addendum.md`, O14; 207 output lines matched that folder, so the folder alone does not identify the session)

## Proposed Fix

The proposal below is conditional: it is the merged fix of the adversarial debate (`.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/adversarial/merged-output.md`), and the sanity review found five blocking defects in it that must be repaired before anyone plans or runs it (see Next Steps).

Change: replace the script's timed launch (`coordinator-ensure:117-157`) with a call to one new `superclaude` verb, built on variant 3's per-project standing record. The verb answers `keep` (with the extras list when more than one terminal is connected), `wait` (a record exists and nothing is connected: never launch, log every run, alert after a bound), `ambiguous` (several candidates and no record: a person names the standing session once), `unknown` (an unreadable Orca answer: launch nothing) or `create` (no record, no coordinator tab, no saved conversation or tab record for the folder, no launch marker; the marker is written before the launch under the existing lock). Tab records and saved conversations only block `create`; they never identify the standing session. The verb never closes a tab. Ownership of all worktrees is a separate card (levels L0 report, L1 `run-current` then `run-use`, L2 takeover with the owner's go, L3 attach without a new agent: not possible with today's Orca CLI, an owner decision). The ask-net automation stays out of this fix (finish the Sweep Engine cutover, or recreate the job with `--reuse-session`).

**Files to change**:
- a new module under `src/superclaude/cli/` and its command registration (names chosen at implementation; the module is not yet located)
- tests under `tests/cli/` (new)
- `templates/VSCode-AIDev02/image/bin/coordinator-ensure` in the Coder repo (a paired change outside this repo; Coder issues 516, 531 and 552 are sub-issues to close together)

**Test to verify**:
- new tests for each answer, the "create once, then `wait`" sequence, an unparseable Orca answer yielding no launch, and the 2026-12-13 shape corrected to "no record, nothing connected, saved evidence present gives `wait`/`ambiguous`, never `create`"
- a Coder-side shell test with a stub verb for the missing-verb and non-zero-exit cases (blocking finding B4)
- owner check: after the owner has closed the extra tabs and recorded 2471fb62 as the standing session, restart the workspace and see that session reconnected as the one coordinator terminal

**Apply with**: the remediation chain is not offered for this report (status partial). After the five blocking findings are repaired in the merged proposal, re-run `/sc:troubleshoot` with `--fix` on the same issue summary.

## Alternative Fixes Considered

- **Fix 1: devops-architect (variant 1)** — pins the standing session from a record-matched single connected terminal and treats a tab record as "a previous coordinator exists" (calibrated 0.50). Rejected as the base: tab records survive closed tabs, so they cannot identify the standing session; its `unknown` verdict, durable block on `create`, absolute-path call and completion check were folded into the merged fix.
- **Fix 2: system-architect (variant 2)** — one verb with `session`, `standing_id` and a measured `owned` list plus ownership levels L0 to L3 (calibrated 0.30). Rejected as the base: `create` is allowed while no id exists and the id is set only when a connected coordinator is seen, so a launch never seen connected can be repeated; its ownership levels, Run discovery, extras report and ask-net plan were folded in. It had the highest combined score (0.8405 against 0.8238 for variant 3), and variant 3 was selected by the debate-points tiebreaker (5 against 2).
- **Fix 3: root-cause-analyst (variant 3)** — the base (calibrated 0.50).
- **Tier 1 card** — a verb answering `keep / extras / resume / create` (calibrated 0.30). Rejected: `resume` has no verified launch path, so it was replaced by `wait`.
- **Lengthen the 600 s grace** — rejected: restores arrived 2 to 20 hours late.

## Risk + Rollback

- **Likelihood of regression**: medium in the launch decision of the paired Coder script (a missing or old verb means no coordinator is started until it is installed; a stale record or marker blocks creation).
- **Test coverage of the changed code**: none yet (the code does not exist); the five blocking findings include gaps in the planned tests.
- **Rollback**: remove the call to the verb in the script and restore the old block at `:117-157`; the person-run clear command removes a record or a spent marker.

## Follow-up tasks

- Ownership of all worktrees under one Run, as its own card, with the owner's decision on level L3. Suggested type: `refactor`.
- Make the script's coordinator title test match the live title `COORD-Ironclaude-2` (it looks for `COORD-IronClaude`, case-sensitive, `coordinator-ensure:71-74`). Suggested type: `bug`.
- Decide what the early return at `coordinator-ensure:113` does for a project whose Coordinator branch Orca renamed (exit 1 every run for `orchestrator-sandbox`). Suggested type: `bug`.

## Grounding Gaps

- No live Orca command could be run in this session (the launch guard blocks any command that names Orca), so every Orca fact is from earlier captured artifacts (2026-12-15T14:09Z to 14:55Z) and from the logs read in this run: the restore trigger, the ask-net run record, the `agent launch` argument options and the terminal-list fields are unobserved.
- Wave 1.5 and Wave 1.6 results were carried unchanged from the earlier run of the same symptom and were not re-dispatched (their provenance footers say so; the script's line citations were re-checked here).
- Contradiction marker: `wave1_6-branch-B.md` says 13 Coordinator terminals were created in the 16:39 burst; `tier2-root-cause-analyst-hypothesis.md` E1 and its calibration (Notes) count 17 (5 earlier + 17 = 22). The independent recount supports 17; both versions are kept.
- Counts reported by advocates and not re-read by the parent: 301 saved session files in the Coordinator project folder; the 206 tab records were counted again as 207 output lines (observation-addendum.md O14).
- The ironflow-gd workspace (the owner's screenshot) is not reachable: its symptoms are from the issue text only.
- The Coder repo was not read apart from the template hash match recorded in the earlier run (`tier1-observation.md` O3); the Coder test with the fake Orca was not read.
- Diagnosability verdict: insufficient (row S5): the script logs counts, not terminal identities or launch results; the 3-W coverage is When partial, Where partial, Why no.
- Calibration notes carried: the calibrator found `WORKER-CONTRACT.md:326` is not the terminal-close rule in this repo (the closure clause is at :463); the "301 session files" figure is not in `tier1-observation.md` O10.
- The two advocates for variants 2 and 3 accepted the diff analysis' claim that the boot run is not under the lock; the parent checked it and it is wrong (`/usr/local/bin/aidev-startup:188-198`).

## Next Steps

Pending evidence rows of `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/diagnosability-tasklist.md` (none was executed; each is read-only unless stated; artifact-only access in this session; unknown re-run permission is not consent):

- Core P1-exact: pending (mutating, needs the owner's go on a disposable workspace); predictions: value-if-true "new session id" (the source predicts this), value-if-false "saved session id"; outcome: consistent, refuted or inconclusive on session id equality; missing observation: a launch with a prompt on a worktree that has a saved tab.
- Core P1-ref: pending (mutating); the same call without `--prompt`; true "saved session id", false "new session id".
- Core P2-exact and P2-ref: pending (parent grep of the two log files for "creating the Coordinator worktree"); expected 0 lines; more than 0 refutes the claim that P2 did not fire.
- Core P3-exact: pending (the Orca automation run record near 2026-12-13T20:26:28Z is unread; could-not-run: artifact-only); true "at least one new terminal at 20:26:28Z", false "none".
- Core P3-ref: pending (mutating, disposable job with `--reuse-session`); true "one terminal", false "two terminals".
- Core CONTROL: observed (the log shows count 1 from 2026-12-14T21:25 after the extras were closed by hand); consistent for the quiet period only.
- Core TAB-REC: partly observed (lines 1 and 2 of the record for 2471fb62 match; line 3 could not be compared with the live handle, so the row is unobserved as a whole): `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/observation-addendum.md` O14.
- Core TL-all: pending (needs the Orca terminal list in the first 10 minutes after a restart); true "the script can see saved tabs", false "it is blind to them".
- Core M1-TRIGGER: pending (the trace search found no match for the four restore time prefixes, inconclusive, O15); true "restore follows a person's action", false "it is timer-driven"; the fix does not depend on the answer.
- Core CMD-LEN: pending (the daemon log keeps only the command length).
- Optional AL-ARGS and SC-PATH (informational): pending (need the Orca help text and a shell under a clean PATH). Optional M1: pending.
- Enabling Task 1 (capture terminal identities from the cron line into a JSON-lines file next to the log) and Task 2 (keep the launch result): not applied; verification: after two cron runs the file has two lines; rollback: remove the line.

Status partial, so no automatic rerun, fix or bypass is recommended beyond this:

- Repair the merged proposal for the five blocking findings, then re-run `/sc:troubleshoot` with `--fix`: B1 gate the worktree-create path at `coordinator-ensure:102` as well; B2 make the owner check name the manual step (closing the extra tabs and recording the standing session) and ask the owner to accept the narrowed acceptance; B3 state how "the standing session is connected" is matched and mark it unverified; B4 add a Coder-side stub-verb test or list it as a follow-up; B5 correct the 2026-12-13 test shape and define the expected answers.
- Owner decisions that remain open: the alert bound while waiting, whether a failed launch keeps the creation marker spent, and level L3 of the ownership card.

## Audit

- **Hypothesis cards**: `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/tier1-hypothesis.md`, `tier2-devops-architect-hypothesis.md`, `tier2-system-architect-hypothesis.md`, `tier2-root-cause-analyst-hypothesis.md` (calibrations beside each: `*-calibration.md`)
- **Adversarial artifacts** (Tier 2 only): `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/adversarial/adversarial/` (diff-analysis.md, debate-transcript.md, base-selection.md, refactor-plan.md, merge-log.md, scoring-record.json, validated-scoring.json); merged fix: `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/adversarial/merged-output.md`
- **Self-review** (Tier 2 only): FAIL, 5 blocking and 5 minor findings: `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/adversarial/self-review.md`
- **Task file** (Tier 3 only): none
- **Audit log**: `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/audit.log`

## Pipeline Hardening Closure

**Applicable**: true
**Closure verdict**: blocked
**Waiver status**: latched
**Backtest status**: not_run
**Off-path review**: required

**Wave statuses**:

- **HC0 Applicability + Boundary Scan**: PASS — the change adds a subprocess boundary and persisted state to an existing one
- **HC1 Runtime-Entrypoint Verification**: N/A — planned witnesses only; no fix exists and a real restart is the owner's decision
- **HC2 Contract Enumeration**: PASS — 13 rows classified, sibling sweep done, Coder repo only partly read
- **HC3 Unmask + Sweep**: N/A — K_true 3, K_swept 0; fixtures go into the implementation
- **HC4 Effective-Input Proof**: N/A — no indirect review selector in the change
- **HC5 Off-Path Reviewer + Waiver**: FAIL — off-path review is required and not yet performed

**Evidence cards**:

- Runtime-entrypoint card: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/hardening/runtime-entrypoint-card.md
- Contract ledger: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/hardening/contract-ledger.md
- Unmask/sweep card: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/hardening/unmask-sweep.md
- Effective-input card: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/hardening/effective-input-card.md

**Known escapes caught**: None claimed

**Closure blockers**:

- NOT PROVEN — failed hardening wave: HC5
- NOT PROVEN — mandatory runtime proof waived or absent
