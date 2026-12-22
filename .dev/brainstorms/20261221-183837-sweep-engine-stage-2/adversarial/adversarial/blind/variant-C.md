# Variant C: Requirements Specification

## 1 Problem and scope

The coordinator is the standing session that supervises this project's workers. Its recurring chat prompt wakes it even when nothing changed. The Sweep Engine moves these checks to a scheduled process and sends a wake only for a meaningful change.

CORE covers issue 1347's four acceptance boxes: cron cutover, the existing watcher and quiet reports, read-only checks with one permitted wake-send form, and contract wording plus chain-map pointers. It is primarily verification and deployment, not a replacement watcher.

The owner has three unanswered decisions. Scope expansion (decision A) adds questions, inbox, open pull requests, a liveness file and a written no-change output rule. If declined, those additions remain outside this issue. Separately, only the owner can enable sending with `go wake`, then retire the chat prompt after a proven handled wake. Declining either leaves live completion blocked, not silently waived.

Current host state, installed build, cron contents and restart persistence are UNVERIFIED in this run. The repository runbook contains historical evidence, not a fresh host inspection. No tests or live actions were run.

## 2 Requirements

### CORE

**Quiet publication (REQ-C01).** An unchanged fingerprint, an existing report in the default folder, and publication age below 1800 seconds produce no new report pair. Refresh `latest.json` with this tick's scan, retaining the earlier report path. Missing reports, changed fingerprints or the age limit require publication, without themselves causing a wake. No tick calls a model. **Proof:** Engine suite, real-publication checks and six-quiet-ticks live check (LC3).

**Valid first baseline (REQ-C02).** Seed only a complete, correctly scoped observation with a uniquely identified coordinator Run. Ordinary first seeding sends nothing; recovery sends a capped full-state event. Missing or unread evidence cannot be called an empty successful scan. Preserve invalid state for owner-approved recovery. **Proof:** Watcher suite and live baseline check, recording root, target Run, unread rows, source gaps and seed result.

**Wake format (REQ-C03).** Preserve status messages with subject `Sweep change <event_id>` and first body line `[SWEEP-CHANGE] <event_id>`. Payload version 1 contains `source=coord-watch`, `run`, `epoch`, `seq`, `event_id`, sorted `kinds`, `changes`, `coverage.complete` and `snapshot_observed_at`. A replacement carries `supersedes`; uncertain delivery adds `duplicate_possible=true`. The body shows at most 20 change lines plus a remaining-count line; it does not replace the structured changes. **Proof:** Watcher delivery and send checks.

**Durable delivery (REQ-C04).** Preserve the existing event identifier: the first 16 hexadecimal characters of the SHA-256 of canonical JSON containing root, Run, epoch, sequence and changes. Save the pending event before sending; failed storage means no send. Retry pending work first with its original identifier and target. Acceptance advances the baseline and sequence and clears pending obligations. New facts wait until the next tick after an accepted resend. **Proof:** Watcher delivery checks, including crashes before and after every write and send.

**Failure and duplicate handling (REQ-C05).** Accept only exit zero with boolean `ok=true`. Explicit `ok=false` is refusal; two consecutive refusals report `send_refused`. Timeout, unreadable output, missing boolean or conflicting exit status report uncertainty and retain pending work. Insufficient time starts no send and creates no new duplicate risk. After a failed resend, combine new changes with retained obligations, name the superseded event, and never discard obligations at the degradation threshold of 50. **Proof:** Watcher delivery and send checks.

**Safe consumption (REQ-C06).** Validate source, known version and destination Run, not sender spelling. Record receipt before acknowledging the inbox; record handling only after current-state processing succeeds. Resume received-but-unhandled events. A handled duplicate is logged and acknowledged without repeating actions. Supersession covers earlier work only after retained obligations are processed. Outward actions need stable action keys and durable receipts; uncertain destinations are never promised exactly-once effects. **Proof:** contract suite and handled-wake live check (LC4), including duplicate replay.

**One send boundary (REQ-C07).** Retain one permitted send form: `orchestration send`, destination `run:<id>`, type `status`, subject, body, payload, fixed `--from coord-watch`, and `--json`. The watcher's only existing lookup forms are Run listing and reading the checkout's origin remote. Reject any extra command or argument before starting a process. Sweeping may write its own reports and state, but never alter worker work, acknowledge inbox items or launch workers. **Proof:** Engine policy checks, zero-invocation checks and call-site inventory.

**Cutover completion (REQ-C08).** Preserve the recorded outside-session send result (X-006), prove a complete baseline and LC4, then obtain the owner's separate retirement go. Verify cron persistence at restart (LC9). Record actual results, not merely installed code. **Proof:** named live checks in section 4.

**Contract and traceability (REQ-C09).** Retain the coordinator-loop and supervision rules, resolve the same-pull-request wording honestly, and retain issue 1347 as the chain-map target. **Proof:** contract suite and named document traceability check. Current chain-map contents are UNVERIFIED here; only the issue summary's report was read.

### CONDITIONAL-ON-DECISION-A

**Additional observations (REQ-C10).** If approved, add changes in outstanding questions, this Run's inbox and this repository's open pull requests to the same change pipeline. Define stable item identity, watched fields, first-scan behavior and complete-list evidence for each. Question changes must reconcile the existing decision-wake mute, not create a second owner-visible question relay. **Proof:** new source fixtures for first scan, unchanged and changed items, followed by the three-source live check.

**Narrow reads (REQ-C11).** Add explicit read-only policy entries for repository-pinned pull-request listing and Run-pinned inbox peeking, with bounded pagination and deadlines. No acknowledge, merge, comment or reply rights. Failed authentication, rate limits, timeout, malformed data or an unfinished page sequence mean unknown coverage, never disappearance. Exclude watcher-originated inbox wakes from change detection to prevent a feedback loop. **Proof:** rejected-command, pagination, partial-source and self-wake fixtures.

**Liveness and silence (REQ-C12).** If approved, publish a separate atomic liveness record distinguishing attempt time, completion time and outcome, even for quiet or degraded runs. It must not refresh complete-scan health on failure. A woken turn finding no actionable change prints nothing, while still recording and acknowledging valid events. Safety escalations and unanswered questions remain visible. **Proof:** quiet/degraded/crashed-run fixtures, stale-record check and live no-change-chat check.

## 3 Design decisions

1. **Reuse the durable pending slot.** Reject a new queue or exactly-once transport promise. The existing pending-delivery implementation, `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/pending.py`, already handles retries, supersession and uncertain delivery.
2. **Keep completeness as the seed guard.** Reject manually fabricating a baseline. `not_seeded` means readable but incomplete input while watcher state is missing. The historical runbook identifies 14 old finished workers with unread contracts or exit evidence, not simply an empty root. Today's code has a narrow settled-and-removed-worktree exemption. An empty cron root is a separate scope defect; workspace discovery alone does not prove the old unread rows are resolved. Current cause remains UNVERIFIED until the live baseline check.
3. **Use existing success health in CORE.** Reject adding a second heartbeat without scope approval. A quiet sweep does refresh the complete-scan stamp when scope is known, coverage complete and latest publication succeeds. Quiet output has no failure reason, the worker records success, and the state writer advances the stamp. Quiet publication is not inherently degraded. The verified output and stamp logic are in `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/sweep/module.py` and `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/state.py`.
4. **Own new reads at their source.** Reject giving the sender broad command access. Preserve the send policy in `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/policy.py`. Conditional inbox reads need a narrow peek policy; pull-request reads need a separately checked runner because the engine's existing policy contract has only Orca and git fields. Give each new source its own file, read tuple and rejection tests, rather than broadening the send runner. Exact new API forms are UNVERIFIED until checked.

## 4 Live host steps and gates

The operator records evidence; the owner gives each live go in chat. A coordinator may relay the owner's exact words but cannot invent approval.

1. Record the scope answer without treating it as deployment approval. Retain the historical outside-session send pass (X-006, 2026-12-14 23:53Z). A repeat requires `go X-006`, uses a scratch Run and restores only the temporary cron change. The ask-relay send check belongs to issue 1399.
2. Install a workspace-capable build before the separate Coder template change. The boot writer must check command help, select workspace scanning when supported, otherwise retain its old fallback. Template implementation and deployment are UNVERIFIED here. Preserve all unrelated cron entries and retain rollback evidence.
3. With `go cron`, use the workspace stage-one form below. Resolve all bracketed paths on the host, confirm intended project inclusion and exclusions, ledger freshness and per-project health. Never infer workspace health from the obsolete empty root.

```text
* * * * * ORCA_CLI_COMMAND=<absolute-orca> <absolute-engine-command> engine tick --module sweep --workspace <absolute-workspace> >> <absolute-log> 2>&1
```

4. Before `go wake`, inspect input completeness and unique coordinator targeting without running a sending tick. After that owner go, enable the watcher and verify silent seeding. Removing the module selection also enables the ask relay, whose separate send gate is not cleared here. A watcher-only selection, `--module coord_watch`, includes its sweep dependency without enabling that relay.
5. Repeat six-quiet-ticks evidence (LC3). Make a controlled real change and prove its wake reached and was handled by the coordinator (LC4), including durable event records. Seeding alone cannot satisfy this check.
6. Only after LC3 and LC4, the owner separately authorizes prompt retirement (LC8). The coordinator removes its own recurring prompt and rereads scheduled tasks to prove absence.
7. At the next owner-authorized restart, inspect the installed cron line and subsequent per-project health (LC9). Do not restart just for this specification. Verify that boot preserves the approved module selection as well as workspace scope. A template that always reinstates sweep-only still fails stage-two persistence. Failed persistence requires restoring a wake fallback before claiming retirement complete.

## 5 Test and verification plan

These are future acceptance commands, not reported passes.

- Engine suite: `uv run pytest /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/tests/engine -q`
- Watcher suite: `uv run pytest /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/tests/coord_watch -q`
- Contract suite: `uv run pytest /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/tests/skills/test_worker_contract.py -q`

Add a real-publication-to-status case: unchanged input reuses the report, refreshes latest data and complete-scan health, and sends nothing. Existing engine quiet tests use a sweep stand-in, so they alone cannot prove this chain. Cover the 1800-second boundary, absent report, incomplete coverage and failed latest write. Policy checks must reject mutations before process startup. Replay delivery after accepted-send crashes and coordinator resume. Conditional fixtures must cover reordered pages, missing pages, foreign Runs, self-wakes and permission failures. Record live checks separately with build, scope, times and observed outcomes.

## 6 Documentation and contract changes

Update these exact targets in the cutover change:

- `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/docs/developer-guide/sweep-engine.md`: remove the stale wake-check rerun demand in the follow-up table and open-items section. The wake check already passed; distinguish the unrun ask-relay check. Describe success stamps and separate built behavior from dated host results.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/docs/developer-guide/sweep-engine-runbook.md`: retain historical results, add fresh baseline, handled-wake, retirement and persistence evidence; correct the claim that ordinary seeding wakes outstanding decisions. Document workspace scope, module selection, boot rewrite and rollback without deleting state.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/core/WORKER-CONTRACT.md`: preserve receipt/handling rules. Reconcile the obsolete promise of waking when a decision first becomes outstanding with the implemented mute. Add the no-change print rule only if scope expansion is approved.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/tests/skills/test_worker_contract.py`: update pinned sentences and their design counterpart together. The test names `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/docs/designs/orchestrator-mode.md`; its current contents are UNVERIFIED here.

The same-pull-request requirement (REQ-1347003) cannot retroactively be true: the recorded contract change preceded cutover. Seek an explicit acceptance clarification crediting that earlier change plus the cutover evidence. If literal wording is retained, include a meaningful contract reconciliation above in the cutover pull request; never use a cosmetic edit to claim compliance. The document traceability check must also inspect `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/docs/designs/issue-watcher-chain-map.md` for the two issue pointers.

## 7 Risks and invariants

The durable state is root, target Run, epoch, sequence, seed flag, baseline, confirmation candidates, pending event, retained obligations and refusal count. One tick lock protects its atomic writes. Never reset these to make health green.

Unread input cannot prove deletion. Changed classifications require distinct observations at least 240 seconds apart; a new row can wake immediately. Quiet reports and silence do not prove health. Skipped overlap and not-due results must not masquerade as successful scans. A conditional liveness file must reveal failure without concealing stale complete coverage.

Inbox acknowledgements remain the coordinator's responsibility. A Run-scoped inbox read can still create wake loops unless internal messages are excluded. Pull-request listing can conceal removals through permissions or pagination failures. Project boundaries, deadline budgets and unknown coverage must survive every added source. Workspace scanning and generated reports do not grant authority to read or relay another project's sessions.

## 8 Open questions

- Does the owner include the field-report expansion, or keep CORE only? This specification makes neither choice.
- Does the owner give `go wake`, and later the separate prompt-retirement go?
- Will acceptance credit the earlier contract pull request, or require substantive wording in the cutover change?
- If question watching is approved, which changes may wake without duplicating the decision display?
- Which deployed boot-template revision preserves approved sending across restart?
- Merged-pull-request checks, claims without worktrees, terminal-read timeouts and removing the implement-finished watcher remain outside CORE pending explicit scope assignment.
