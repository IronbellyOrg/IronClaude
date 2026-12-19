# Issue 950 full hand-off context (resume brief)

Written 2026-12-03 by a read-only research agent. Repo IronbellyOrg/IronClaude, always `--repo IronbellyOrg/IronClaude` on gh. Coordinator root: /home/coder/workspaces/worktrees/IronClaude/Coordinator

Issue: https://github.com/IronbellyOrg/IronClaude/issues/950
Title: [FEATURE] A Stop hook for workers that blocks ending a turn without worker_done or ask, so every worker works through its coordinator
State: OPEN, label enhancement, created 2026-11-30T19:38:01Z by ironbelly. Priority Medium, complexity complex, estimate 24 hours.

## 1. Issue body in short

Add a worker-scoped Stop hook that applies only to a positively identified, active, dispatched top-level worker. When it ends a turn without `worker_done` or a pending `ask`, the hook blocks with a short instruction to continue or report to its coordinator. It must allow the contract exceptions (S6 handoff, `consumer_fenced`, settled worker, pending ask), fail open when identity or state is uncertain, avoid loops and spam, keep the launch-level guard and the user-level Orca Stop hook working, and roll out log-only first with a kill switch. The issue says the mechanism to verify dispatch and delivery state "remains to be established" and that a prompt string or shared Orca environment alone is not proof.

Risk table (8 rows): legitimate end blocked; infinite block loop (respect `stop_hook_active`); spam and heartbeat noise; wrong session blocked; dead or exhausted worker (hook is no recovery); hook failure (fail open); existing hooks conflict; unsafe rollout (log-only first, kill switch). Alternative: coordinator-side idle sweep (S3) complements it.

Acceptance criteria (5):
1. An identified active worker ending improperly is blocked with a concise coordinator-directed instruction; valid completion, pending ask, fencing and S6 handoff are permitted.
2. Person sessions, coordinators, subagents, settled workers and uncertain identity or state are not blocked.
3. Reentrant Stop calls and repeated incidents cannot loop or create unbounded context or heartbeat spam.
4. Crash, timeout, missing CLI and unreadable state fail open; existing guards and Stop hooks keep working.
5. Log-only rollout precedes enforcement, with a tested kill switch and coverage of the risk cases.

Out of scope: replacing coordinator-side liveness supervision; the hook synthesizing `worker_done`.

Fix approach (issue): /sc:workflow to plan, /sc:implement, /sc:pr-submit --monitor 3. Step 3 assumption: if no trustworthy binding and state source can be found, leave enforcement off and report the gap.

Test plan (issue): focused hook tests per acceptance criterion (repeated Stop, S6, fencing, completed or asking workers, nonworkers, missing deps, timeout, kill switch); extend tests/cli/test_install_hooks.py for additive coexistence and idempotence; `uv run pytest`, `make lint`, `make verify-sync`; a controlled log-only then enforce live check with a disposable supervised worker and coordinator, or record it as not run.

Related issues named: #772 (watcher stage flow), #770 (watcher hands claims to coordinator), #716 (coordinator release features), #339 (orchestrator within a worktree), #431 (weak liveness signals for quiet workers), #465 (verifier report delivery failure and bounded recovery). Named in the design files: #901 (coordinator pokes agents stuck on API errors; relevant to the StopFailure companion), #942 (idle classifier D1 to D8, prompt suggestions off in workers), #949 (nonce binding, unmerged; a possible future identity source, also edits WORKER-CONTRACT.md).

## 2. Comments in order (5)

1. 2026-11-30T19:59:57Z ironbelly, accuracy check, verdict "current". https://github.com/IronbellyOrg/IronClaude/issues/950#issuecomment-7290252745
   Checked against origin/integration 02076ed80. Findings: no framework Stop entry in hooks.json; user-level Orca Stop hook exists at ~/.claude/settings.json:99; launch-level guard fails closed only for claim-launched sessions bound by session_id; the contract has no machine-readable worker identity (only the launch-level store keyed by session_id); WC-14 is WORKER-CONTRACT.md:64. Two citation drifts (install_hooks.py:82-88 and :14-15). Claude Code docs read: Stop input has `stop_hook_active` and `last_assistant_message`; block by JSON `decision: "block"` plus `reason`, or exit code 2; 8-consecutive-continuation cap; SubagentStop carries `agent_id`. No live test run.
2. 2026-11-30T19:59:59Z ironbelly, claim comment (claimed by @ironbelly, ClickUp skipped no_token, summary, files in .dev/issues/950/). https://github.com/IronbellyOrg/IronClaude/issues/950#issuecomment-7290253396
3. 2026-11-30T20:02:28Z ironbelly, Addendum 1 (the issue 468 stall). https://github.com/IronbellyOrg/IronClaude/issues/950#issuecomment-7290313199 Quoted exactly:
   "**Changes this issue needs**
   1. Replace "a pending ask is permitted" with: a pending ask is permitted only while its command is still running (no Stop event happens then). At a Stop event with a pending ask, block and name the resume command with the message id.
   2. Add a second gap that no Stop hook can close: delivery of an answer to an idle worker. Add a coordinator-side check after every reply: read the worker's screen within a minute and confirm it is working; if it is idle, type the answer in (the L2 nudge of the liveness table). The sweep should flag a worker that is idle while one of its asks has an answer it has not acknowledged.
   3. Add acceptance criteria: (a) a worker whose `ask` timed out and who tries to stop is blocked once, with the resume command; (b) a reply to an idle worker is followed by a screen check and, if needed, a nudge, within one wake."
   What happened (468 worker, dispatch ctx_9f9d8b940dcd, messages msg_881c83dd4a41 and msg_4359be70cfb7): `ask` returned "ask timeout; question is still pending ... Resume waiting; do not ask again" after about 590 s; the worker did not resume and ended its turn; the coordinator reply came about 22 minutes later into the inbox; the idle worker did not read it for about 7 more minutes. Related: three workers reported in plain text on screen instead of via ask or worker_done. Evidence: `.dev/handoff/issue-468/handoff.md` section 9.
4. 2026-12-01T04:46:09Z ironbelly, closeout of PR #965, verdict not_done, issue stays open. https://github.com/IronbellyOrg/IronClaude/issues/950#issuecomment-7301079891
5. 2026-12-01T07:23:56Z ironbelly, closeout of PR #981, verdict not_done, issue stays open. https://github.com/IronbellyOrg/IronClaude/issues/950#issuecomment-7304007708
   Remaining per that comment: blocking behaviour (not built); identity and delivery checks, the cap_reached row writer, the sweep read and the enforce mode are not built.

There are no owner comments on the issue thread. Owner decisions live in chat and in the local files (sections 5 and 6). "Addendum 2" in the task wording is items 2 and 3(b) inside comment 3; there is no separate second addendum comment (the second addendum is the local file design-addendum-answer4.md, about the cap row, see section 5).

## 3. Merged pull requests

### PR 981 (W1, log-only skeleton), merged 2026-12-01T07:18:32Z, commit 1df36c3c1418f19bb0dc55432ce406b7b54aacc6, base integration, head ironbelly/issue-950
Title: feat(hooks): log-only worker-stop guard skeleton (issue 950, W1). Files:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/worker-stop-guard.sh (new): never blocks, never calls Orca, stdout empty, exit 0 always (EXIT trap); exits at once if ORCA_TERMINAL_HANDLE is empty; mode resolver off, log, enforce (env SUPERCLAUDE_WORKER_STOP_GUARD and mode file ~/.claude/state/worker-stop/mode; file `off` beats env; empty env counts as unset; invalid value means log); appends decision-log rows (log rotation hardened over several review fixes, last "never rename or copy the live log; start the next numbered file instead"). Every logged row is allow because W1 has no identity or delivery resolver.
- src/superclaude/hooks/hooks.json: new `Stop` entry, command ~/.claude/hooks/worker-stop-guard.sh, timeout 5.
- src/superclaude/cli/install_hooks.py: script added to the installed script list.
- tests/hooks/test_worker_stop_guard.py and tests/hooks/test_worker_stop_guard_registration.py (new); tests/cli/test_install_hooks.py and tests/cli/test_verify_sync_hooks.py (updated, including the old `settings["hooks"]["Stop"] == [user_stop]` assertion).
- Plan package .dev/tasks/done/TASK-WF-planWorkPackageW-20261201-051229 (plan-sha256 9e4ac66be3d65c635ee4de5f5ef4a698a4266ada818351580793fa31b6067b49) and an archived earlier one -045225.
Open points recorded in the PR: whether the hook also belongs in the plugins mirror; whether a per-eval HOME inherits ORCA_TERMINAL_HANDLE; W1 logs allow rows only. Not verified: Augment and Codex review behaviour on draft or ready PRs (release gates G4, G5).
Owner answers on PR 981: empty SUPERCLAUDE_WORKER_STOP_GUARD counts as unset; one more fix pass on lock recovery and the lost-row race in log rotation (2 more review rounds, scope stays W1's seven files, no merge, no force push).

### PR 965 (W9, contract row), merged 2026-12-01T04:01:14Z, commit 358341a7af219a9b892eaa2d6e4e9b29c85ef892
Title: feat(contract): S13 hook cap reached row and sweep sentence (issue 950, W9). Files:
- src/superclaude/core/WORKER-CONTRACT.md: new S13 row "hook cap reached" (a sweep row with rule `cap_reached` triggers one read-only L1 probe, repeated only after 15 minutes or a semantic change, never proof of a stall, never L2 to L4) plus one sentence in the sweep paragraph.
- tests/skills/test_worker_contract.py (pinned test group, 816 contract tests passed).
- Plan package .dev/tasks/done/TASK-WF-planWorkPackageW-20261201-004017 (plan-sha256 f6a6d1e4180ce5142c79031103875cf5b835f40363486f52b1af95c037e16ece).
Only the rule exists: no writer produces a cap_reached row and the sweep does not read one yet.

## 4. Branch state

- `git branch -a --list '*950*' '*stop-guard*'` shows only `remotes/origin/ironbelly/issue-950` (no local branch, no stop-guard branch). Last commit 73ee3ffdb 2026-12-01 07:03:26 "fix(hooks): never rename or copy the live log; start the next numbered file instead (issue 950, review)". `git log origin/integration..origin/ironbelly/issue-950` is empty and the branch is an ancestor of origin/integration: no unmerged work.
- On origin/integration the hook files exist: worker-stop-guard.sh, tests/hooks/test_worker_stop_guard.py, tests/hooks/test_worker_stop_guard_registration.py.
- The worktree /home/coder/workspaces/worktrees/IronClaude/issue-950 no longer exists (removed 2026-12-02); `git worktree list` has no 950 entry.
- Plan packages for 950 on origin/integration under .dev/tasks/done: TASK-WF-planWorkPackageW-20261201-004017 (W9) and -051229 (W1), plus archive -045225. Ignore names like TASK-WF-implementIssue10-20261202-095012: "950" is only part of a timestamp. No plan exists for W0, W2 to W8. The Coordinator worktree has no 950 plan under .dev/tasks.

## 5. Local files under /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/950/

Top level:
- issue-body.md, description.md, draft-notes.md, flags.md, scout-create.md, scout.md, complexity-field.json, clickup.json, recommend.md: issue creation inputs.
- accuracy-check.md (copy of comment 1), claim-comment.md (comment 2), addendum-468-case.md (comment 3, Addendum 1).
- issue-summary.md, next-steps.md: claim output; next step was `/sc:brainstorm ... --handoff design`.
- worktree.json: the removed worktree path.
- owner-grant.md: ledger of owner chat grants (summarised in section 3 and below).
worker-spec/ (brainstorm, 2026-11-30): merged-requirements.md (35 KB: identity rules, allow rules E1 to E9, block causes B1 and B2, mode table, rollout phases P1 and P2, owner decisions 1 to 6), seed-brief.md, enrichment/codebase-context.md, nested/adversarial-1/ (3 variants, debate, probe resolution, merged-output), handoff/1-sc-brainstorm.md, return-contract.yaml.
worker-design/ (design, 2026-11-30): design-report.md (components K1 to K11, control flow, data model, scenarios, work packages W0 to W7, traceability, decisions; status "complete as a design; not approved"); design-addendum-answer4.md (revised answer 4: cap_reached row in the hook state folder, sweep read in src/superclaude/cli/sweep/, contract row S13, tests, work packages W8, W9, W10, StopFailure plan); handoff/1-sc-design.md; return-contract.yaml.
worker-plan-w9/ and worker-plan-w1/: reflect and adversarial review artifacts for the two plans (REPORT.md, cards, audit.log, return-contract.yaml, handoff/1-sc-workflow.md).

Owner grants (owner-grant.md, all in chat, 2026-12-01): "950 yes" plan W9; approve W9 plan and implement; "yes" PR for W9; "yes" plan W1 (hook stays log-only, owner alone flips to enforce; W4, W8, the retry hook, answer 5's allow row and W10 are NOT in the grant; standing grant lets a clean plan go to /sc:implement); "yes" PR for W1; the two PR 981 answers. Merging is never granted.

## 6. Owner decisions (chat, 2026-11-30, in worker-spec/merged-requirements.md around lines 386 to 400)

1. Who flips to enforce: "I do, and after we test it here for a day in a variety of engineered tests intended ensure it maintains it's objectives after at least 35 messages". The owner alone flips; at least one day of log-only use here plus engineered long-session tests (35 or more messages) first. The design must define those tests.
2. Worker marker or unchanged contract: "Unchanged". No worker-written marker; identity and delivery come from the transcript and the Orca row.
3. StopFailure companion hook: "Yes - this hook should trigger a 'retry' message to be sent to the work within 60 seconds after the final retry has expired. and then every 5 minutes after that". Still needs: what a StopFailure hook can do (UNVERIFIED), an end condition, and who owns the retry between this hook and issue 901.
4. Cap-reached signal: first "yes" (direct send), then revised: "go with the lower-risk variant: the hook writes a 'cap reached' row in its own state folder, and the coordinator's sweep reads it". Row at ~/.claude/state/worker-stop/dispatch/<dispatch_id>/cap_reached.json, once per dispatch; the hook never calls Orca. Direct send is a later step, only after P2 shows Orca works from inside a hook, and with the owner's go.
5. Exception or marker for a coordinator-ordered stop that is not `consumer_fenced`: "yes" (allow row E9 and a coordinator-written marker; file, writer, verification and expiry still to design).
6. File `off` beats env `enforce`: "Confirmed".
Also: worker sessions get prompt suggestions turned off by a worker-only settings file (issue 942); do not rely on it in the idle test.

## 7. Done and not done

DONE (evidence):
- Contract row S13 and sweep sentence: PR 965, commit 358341a.
- Log-only skeleton W1: PR 981, commit 1df36c3 (script, Stop registration, installer entry, mode resolver with the kill switch via file `off`, fail-open exit trap, sessions without a handle write nothing, log rotation, installer and registration tests).
- Requirements spec, design report and addendum (designs only, not approved as a whole).

NOT DONE:
1. Identity and state source: K4 and K5 (Orca terminal handle plus current preamble in the transcript plus the Orca row via `dispatch-show` and `worker-list`, all must agree). No machine-readable worker identity exists in the contract; W1 logs allow with unknown signals. W0 fixture capture (preamble wording, transcript shapes, whether the final worker_done is in the transcript when Stop fires) not done.
2. Delivery resolver K6 and exception rules E5 to E8 (settled, fenced, S6, cap), and E9 (coordinator-ordered stop marker; owner said yes).
3. Block message with the resume command and message id (Addendum 1); block causes B1 (no worker_done) and B2 (abandoned ask after timeout); emitter K11 as `decision: "block"` JSON.
4. `stop_hook_active` handling, per-incident cap (2 blocks per dispatch), state store K9 with lock and reserve-before-emit. UNVERIFIED whether the skeleton reads `stop_hook_active`.
5. cap_reached row writer (`mark_cap`, extension of W4) and the sweep read (W8): `CapRow` and model fields, `_cap_rows` in src/superclaude/cli/sweep/ (probes.py, models.py, classify.py, report.py, commands.py), trust checks, rule `cap_reached`, tests under tests/sweep/. The sweep is the Python package src/superclaude/cli/sweep/; sc-sweep-protocol/SKILL.md only runs it.
6. Enforce mode (owner only flips, after a day of log-only and 35-message engineered tests).
7. Focused hook behaviour tests for every acceptance criterion and installer coexistence tests (merged user and project settings beside the Orca Stop hook).
8. Live log-only then enforce check with a disposable worker and coordinator (design W6, the P2 live matrix: positive control, negative controls, ask timeout and resume, S6, sweep during a block, parallel Orca Stop hook). Not run; needs the owner's cost approval.
9. Addendum 1 acceptance (a): a worker whose ask timed out is blocked once with the resume command. Not built.
10. Addendum 1 item 2 and 3(b) (design W7, section 9.1): coordinator screen check within 60 s after each reply, L2 nudge if idle, sweep flag for an idle worker with an unacknowledged answer. Needs contract wording changes (WORKER-CONTRACT.md "Answers and acks" A1 to A4 and the S5 row), a sweep change and the owner's go. Nothing built.
11. StopFailure companion retry hook (owner answer 3) and W10 direct send: not planned, not in any grant.
12. Open W1 questions: whether the hook belongs in the plugins mirror (plugins/superclaude/); whether per-eval HOME inherits ORCA_TERMINAL_HANDLE (src/superclaude/cli/eval/hook_adapter.py deploys hooks into eval HOMEs).

Design work-package order: W0 fixtures, W2 identity, W3 delivery and E5 to E7, W4 state, cap, blocks, emitter and cap row, W8 sweep read, W5 full installer and verify-sync tests, W6 live matrix, W7 answer-delivery item, then StopFailure and W10. Each needs its own plan and grant (earlier grants excluded W4, W8, the retry hook, E9 and W10).

## 8. Files to touch

All under /home/coder/workspaces/worktrees/IronClaude/Coordinator (or the new worktree):
- src/superclaude/hooks/scripts/worker-stop-guard.sh (identity, delivery, exceptions, block emit, state, cap row)
- src/superclaude/hooks/hooks.json (Stop entry exists; change only for timeout or a StopFailure entry)
- src/superclaude/cli/install_hooks.py (script list, additive merge)
- src/superclaude/cli/sweep/ probes.py, models.py, classify.py, report.py, commands.py (cap row read)
- src/superclaude/core/WORKER-CONTRACT.md (Addendum 2 wording, E9 marker, A1 to A4, S5 row)
- tests/hooks/test_worker_stop_guard.py, tests/hooks/test_worker_stop_guard_registration.py, tests/hooks/fixtures/ (new), tests/cli/test_install_hooks.py, tests/cli/test_verify_sync_hooks.py, tests/sweep/, tests/skills/test_worker_contract.py
- plugins/superclaude/ mirror (undecided)

## 9. Blockers and open decisions

- No trustworthy worker identity and dispatch binding source is established. The design relies on handle plus preamble plus Orca row, all unverified from inside a hook shell (PATH, environment, transcript completeness). The issue says that if none is found, leave enforcement off and report the gap. Issue 949's nonce binding (unmerged) could become another resolver.
- Enforce needs the owner's own go after the log-only day and 35-message engineered tests.
- The live check needs cost approval (disposable supervised worker and coordinator); per the owner's rule a live run that is part of an approved plan needs no separate cost go, but flipping to enforce still needs a card.
- Each remaining work package needs its own plan and grant.
- Overlap with issue 949 on WORKER-CONTRACT.md; with issue 901 on the StopFailure retry owner.
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/relevance/950.md does not exist. The classify file /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/classify/950.md says: progress partly_merged, size L, kinds code, tests, docs, live_evidence, owner_decision; criteria 1, 6 and 7 not delivered; 2 to 5 partly (true only because the hook never blocks); live check needed; next action "continue the work-package plan for issue 950 after W1 and W9; first settle the identity source, then build enforce mode behind the kill switch".

## 10. Archived leftovers

The issue-950 worktree backup is /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/archive/worktree-backups/issue-950/ and holds only uv.lock (470 KB, dated 2026-11-30). Nothing else was kept. Nothing for 950 is in worktree-leftovers-20261201 or worktree-leftovers-20261202. All 950 work product is in the merged PRs and in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/950/.

## 11. Constraints for the resuming agent

- Edit src/superclaude/ then run `make sync-dev`; never stage .claude/ mirrors (only .claude/settings.json is tracked); run `make verify-sync` before commit.
- UV only (`uv run pytest tests/hooks tests/cli tests/sweep tests/skills/test_worker_contract.py`, `make lint`). Two ruff-module tests failed in this environment on earlier 950 branches.
- Feature branch from integration, rebase onto origin/integration before push. Create a worktree only via `orca worktree create --agent` at Orca's default location; no Orca link flags (--issue, --pr); never touch SuperClaude upstream.
- PR only through `/sc:pr-submit --monitor 3` on IronbellyOrg/IronClaude after a scope check; never merge; no force push. `.dev/tasks` always staged.
- No GitHub write without the owner's own go in chat. A worker's question to the owner goes through the `DECISION NEEDED:` convention to the coordinator, never a file.
- The hook stays log-only until the owner flips it. It must not send Orca messages or heartbeats (direct send is a later gated step).
- Start with a /sc:workflow plan for the next package (likely W0 plus W2 identity), under the standing grant rules.
