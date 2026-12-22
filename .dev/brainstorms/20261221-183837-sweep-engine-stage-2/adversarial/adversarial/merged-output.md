<!-- Provenance: produced by the adversarial pipeline; Base: Variant A; merge date: 2026-12-21T19:40:16Z -->
# Issue 1347 Requirements Specification: Sweep Engine stage 2 (merged)

Issue 1347 (Sweep Engine stage 2: change watcher, wake send, quiet ticks, cron cutover and contract text). Merged from three variants (A, B, C) with A as the base. Requirement ids are `MR-01` to `MR-23`; the Trace column of section 2 maps each to the ids it came from (REQ-Ann from A, REQ-Bnn and B's conditional rows written "B REQ-Cnn" from B, "C REQ-Cnn" from C, INV-nnn from the invariant probe, NR-1 from the coordinator's noise note). Every `file:line` below was read by the variant that first cited it; the merge re-read the code lines it carried over from B (observation, pending, coord_watch module, target, sweep module, probes, classify, report, worker, state, workspace, engine cli, registry, the WC-16 test pin, runbook `:1-50` and `:85-129`). Facts that come only from the coordinator are marked UNVERIFIED.

<!-- Source: Base (original, modified) - title, id scheme and trace rule added for the merged document -->

## 1 Problem and scope

The coordinator (the standing session that runs this project's workers) used to wake itself from an in-chat recurring prompt and spend model tokens on every wake. The code that replaces it is merged: the quiet tick rule in the sweep module, the `coord_watch` watcher as the third engine module (`src/superclaude/cli/engine/registry.py:13-17`), and one allowlisted wake send (`src/superclaude/cli/coord_watch/policy.py:31-57`). As of the accuracy check (before 2026-12-21) it had never woken anyone: the runbook records the watcher as `not_seeded` on every tick after stage two went in (`docs/developer-guide/sweep-engine-runbook.md:26`), and the accuracy check found the host crontab back on the stage-one line against an empty folder (`.dev/issues/1347/accuracy-check.md:9`). On 2026-12-21 the coordinator reports the watcher seeded, a first wake delivered and the prompt retired (section 1.1, UNVERIFIED here).

<!-- Source: Base (original, modified) - dated "as of the accuracy check" so it does not contradict the 2026-12-21 facts of section 1.1 (Change 1) -->

Scope rule for this specification:

- CORE is the issue's four boxes (REQ-1347001 to 004) plus everything in the coordinator's 2026-12-21 comment on the issue: watching open questions, the inbox and open pull requests; liveness; a written no-change printing rule; a quiet chat (owner-answers.md:14). Every requirement in section 2 is CORE; there is no conditional branch.
- The owner additions of 2026-12-03 (merged-PR check, claim-without-worktree check, terminal-read timeouts FU-9, dropping the implement-finished watcher) are not CORE. They are listed in section 9, "Scope to confirm".

<!-- Source: Base (original, modified) - scope bullets replaced per Change 1; 2026-12-03 bullet replaced by a pointer per Change 25 -->

### 1.1 Recorded owner answers

The owner answered all three decisions. The words below are quoted as relayed by the coordinator in orchestration message msg_ab560ef99e43 (owner-answers.md:3, :7-9). They are settled scope, not open questions, and they are planning input, not a Ruling or an approval of any plan.

| Decision | Owner's words (as relayed) | Meaning given by the coordinator |
|---|---|---|
| (a) widen the issue | "Decision 1: yes, everything belongs in this issue" | Everything in the coordinator's 2026-12-21 comment is CORE (owner-answers.md:14, :26). |
| (b) switch the watcher on | "D2: Yes, include it, issue 725 on Coder should be done as soon as possible" | The watcher is switched on; Coder issue 725 is done by another worker (owner-answers.md:15-20). |
| (c) retire the in-chat prompt | "D3: Yes, retire it" | The prompt is already retired by the coordinator (owner-answers.md:21). |

The coordinator also relays a follow-up list: "5. yes, join the issue", "6. yes", "7. Yes retire it" (owner-answers.md:10). Which items these name is not known; see section 9.

Coordinator's report of what was done on 2026-12-21 (each fact UNVERIFIED until the matching live record of section 4 reads it):

- A hand tick with the installed 6.5.0 build seeded the watcher and delivered the first wake (inbox message msg_a18fd77f4b1d, "[SWEEP-CHANGE] 554d909ba82baca3", 100+ `new_row` lines "could not determine") (owner-answers.md:17).
- A stage-two crontab line `engine tick --root /home/coder/workspaces/IronClaude` runs every minute, log `/home/coder/.aidev/logs/engine-tick-ironclaude.log`; backup and diff in `/home/coder/.local/state/superclaude/engine/stage2-20261221/` (owner-answers.md:18).
- The in-chat recurring prompt (its cron 7fb6a11c) is retired (owner-answers.md:21).
- The coordinator asks the plan to "Design the fix for the seeding block into the plan (old finished workers must not block the first baseline) and add a test" (owner-answers.md:19). These are the coordinator's words, not quoted owner words.

<!-- Source: Owner answers (owner-answers.md:3-21) - new subsection per Change 1 -->

### 1.2 External dependencies

Coder issue 725 (the boot-time crontab writer for the engine line) is owned by another worker. This specification states the condition its result must meet (MR-09, LC9) and plans no work in the Coder repository (owner-answers.md:20; INV-027). Base A names a Coder pull request IronbellyOrg/Coder#634 (also named in the runbook, `sweep-engine-runbook.md:123`), while the coordinator names issue 725; how the two relate is UNVERIFIED and is open question 2 (section 8).

<!-- Source: Owner answers (owner-answers.md:20), invariant probe INV-027 - new subsection per Change 2 -->

### 1.3 Root cause: why the watcher stayed `not_seeded`

**RC1. What the token means.** `pending.tick` returns `not_seeded` only when the state file `watch.json` is missing, the scan was a usable observation, and `detect` did not seed (`src/superclaude/cli/coord_watch/pending.py:462-472`). `detect` seeds only a complete observation (`src/superclaude/cli/coord_watch/changes.py:182`). Confidence: high.

**RC2. What makes a scan incomplete.** `complete = not unread and not gap` (`src/superclaude/cli/coord_watch/observation.py:338`).
- *Gap*: any unscanned source whose name starts with `orca worker-list` or with one of the two ask prefixes, the project-folder source and `transcript ` (`observation.py:315-318`; prefixes at `src/superclaude/cli/sweep/report.py:91`). A worker-list call failure or Orca being unavailable (`src/superclaude/cli/sweep/probes.py:1512-1538`), or a transcript skipped because the time budget ran out (`probes.py:2397-2408`), each makes a gap. A missing project folder is `no folder` with no unscanned reason, so it is not a gap (`probes.py:2386-2388`).
- *Unread rows*: a row with an unread note, a worker-show cut by the show cap or time budget, a dispatch with an unreadable contract, or a transcript row while any transcript source is unscanned (`observation.py:242-259`).
Confidence: high.

**RC3. The recorded host cause was unread rows, not an empty root.** The stage-two row of the runbook says every tick from 02:44Z on 2026-12-15 ended `degraded` with `not_seeded` because "14 old finished workers (9 with 'contract not readable', 5 with 'exited; fenced evidence not readable')" were unread (`sweep-engine-runbook.md:26`). That line's root was the real main checkout `/home/coder/workspaces/IronClaude`, not the empty folder (`sweep-engine-runbook.md:25`; stage two only removed `--module sweep`). Confidence: high for the record; the host itself was not re-read.

**RC4. An empty root cannot produce `not_seeded`.** `process` looks up the coordinator Run before `pending.tick` runs (`src/superclaude/cli/coord_watch/module.py:104-111`). In a folder that is not a git checkout, `git remote get-url origin` fails, the lookup returns `unreadable` (`src/superclaude/cli/coord_watch/target.py:61-72`), and the tick ends `run_mismatch` with no state change (`module.py:116-127`). At the accuracy check the boot-written line also carried `--module sweep`, so the watcher did not run at all. Confidence: medium-high (git failing in a non-checkout is assumed, not run).

**RC5. PR 1563 does not remove the recorded cause.** `engine tick --workspace` calls the unchanged `run_tick` once per ready checkout (`src/superclaude/cli/engine/workspace.py:1-15`). Each project's watcher sees the same scan shape it saw under `--root`. PR 1563 fixes a different fault: a line that scans the Coder template's empty `engine-root` folder sees no project (`sweep-engine-runbook.md:100`). It is necessary, because without it no real checkout is scanned under the template line, but it does not touch the seed rule. Confidence: high.

**RC6. Issue 1443 targets the recorded cause, and it has never run live with the watcher on.** Commit `33a53d918` ("seed the watcher when settled workers or removed worktrees leave rows unread", 2026-12-18) makes `_unread_rows` drop the exited note on a row whose lifecycle is exactly `settled`, and the contract note when every unscanned contract source of that dispatch reads exactly `worktree removed: contract gone` (`observation.py:215-251`). The stage-two build was `0d1727401` (`sweep-engine-runbook.md:26`), which predates it. Still unseedable after 1443: a contract unreadable for any other reason (`outside root`, kept copy refused), a row not `settled`, a show cut by the budget, a spent transcript budget, a worker-list failure, and the known dropped-row gap (`src/superclaude/cli/sweep/classify.py:858-860`). Whether the 9 contract rows of 2026-12-15 carried exactly the worktree-gone reason: UNVERIFIED. Confidence that 1443 alone lets the host seed: medium.

<!-- Source: Variant B, Section 1.1, RC1 to RC6 - merged per Change 14 (replaces Base section 1 first bold paragraph); paths rewritten to src/superclaude/ form -->

### 1.4 Root cause: does a quiet tick refresh the stamp `engine status` reads?

**RC7. Yes, when the scan is complete.** The sweep module's `output` returns no reason when the scope is known, `ask_coverage.complete` is `True` and `latest.json` was written (`src/superclaude/cli/sweep/module.py:337-343`); the quiet path rewrites `latest.json` in place (`module.py:212-235`). The worker maps `ok` with no reason to `success` (`src/superclaude/cli/engine/worker.py:164-171`), and `finish_attempt` sets `last_complete_scan_at` on `success` only (`src/superclaude/cli/engine/state.py:259-269`). `engine status` calls a module unhealthy past 600 s (`src/superclaude/cli/engine/cli.py:25-27`, `:134-145`). No engine test drives a real quiet sweep through `run_tick`: `tests/engine/test_quiet_tick.py:3-8` uses a stand-in sweep. A degraded tick (`scope_unknown`, `coverage_incomplete`, `latest_not_written`) keeps the stamp. Confidence: high.

**Since 2026-12-21** the coordinator reports the host seeded by a hand tick (owner-answers.md:17, UNVERIFIED). The seed fix (MR-02) is still required, because a fresh state folder, or any future reset, meets the same block.

**Consequence for liveness reporting.** The stamp means "last complete scan", not "last run": a tick that runs but ends `degraded` (3 of 9 ticks on 2026-12-14, `sweep-engine-runbook.md:25`) does not move it. Every finished attempt, degraded or failed, still writes `finished_at` (`state.py:264`, `:275`), and a killed attempt leaves `running` with its `started_at` (`worker.py:135-136`). So a separate liveness file would repeat facts `state.json` already holds. The text view of `engine status` prints health, `status` and `reason_code` (`cli.py:194-198`) but not when the last attempt finished; MR-11 closes that gap. `engine status` also takes only `--root` (`cli.py:173-179`), so under `--workspace` no single command shows every project; MR-23 closes that gap.

**Other contradictions found.** (1) The pinned WC-16 sentence says the watcher wakes "only when something changed or a decision first became outstanding" (`tests/skills/test_worker_contract.py:2224`); decision kinds are muted since issue 989 (`changes.py:19-23`). (2) `sweep-engine-runbook.md:96` promises a first-tick decision `bootstrap` wake; the muting and `tests/engine/test_quiet_tick.py:292` say none is sent. (3) The engine guide says X-006 is met (`docs/developer-guide/sweep-engine.md:9`) and that it "has to be re-run" (`:170`, `:187`).

<!-- Source: Variant B, Section 1.2, RC7 and "Consequence for the liveness file" - merged per Change 14; Base (original, modified) sentences on finished_at, the killed attempt and the engine status gap kept as the bridge to MR-11 -->
<!-- Source: Base (original, modified) - "Since 2026-12-21" line appended after RC7 per Change 14 -->

## 2 Requirements

### CORE (all requirements; the owner widened the issue, section 1.1)

New test names below are tests to add, not tests that exist today. Each new test must fail before its change (section 5).

| ID | Requirement | Acceptance proof | Trace |
|---|---|---|---|
| MR-01 | D-1, one read-only host record of the watcher's seed input. It (1) confirms the `latest.json` it reads came from a cron-origin tick, not a hand tick; (2) names the state folder it read; (3) lists the `watch.json` baseline row ids absent from that cron-origin `latest.json`; (4) reports a non-empty list to the owner. It runs no tick and never resets watcher state. D-1 is an acceptance record, not a gate for any later step. | Live record D-1 in the runbook results table: date, exact command, quoted output. | REQ-A01; final resolution INV-001; INV-005; INV-002 |
| MR-02 | Fix the seeding block with a named predicate. Only a row whose worker is `settled` and proved ended by this tick's complete Run worker list may waive the unreadness caused by a missing retired contract. Outside-root contract reasons, a show cut by the show cap or the time budget, transcript rows while a transcript source is unscanned, and worker-list or ask-transcript gaps still block the first seed. A waived row is stored with its result unknown, never as `cleaned`, so a contract that becomes readable later still raises a change. Two unchanged unread observations are not proof that a worker ended. The change stays in one place (`_unread_rows` in `src/superclaude/cli/coord_watch/observation.py`, or `_seed` in `changes.py`). Fixture note (INV-014): the existing fixture holds 13 worker rows and 14 contract-source entries, so it is not an exact reproduction of the host. | `test_host_shape_seeds_through_run_tick` in `tests/engine/test_quiet_tick.py` (the 2026-12-15 shape, 14 old finished workers with the notes "contract not readable" and "exited; fenced evidence not readable", run through `run_tick` on a fresh state folder, ends `coord_watch` `success` and writes `watch.json`); `test_retired_exemption_preserves_blockers` (an `outside root` reason, a budget-cut show and an unscanned transcript source each still give `not_seeded`); a dry-seed record that runs the detector on a copy of the host's cron-origin `latest.json` in a temporary folder without touching live state; a live record that cron-origin ticks end `success`, not `not_seeded` or `run_mismatch`, with live state never reset. Commands: `uv run pytest tests/coord_watch -q` and `uv run pytest tests/engine/test_quiet_tick.py -q`, keeping `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy` (`tests/engine/test_quiet_tick.py:317-339`) green. | REQ-A02; REQ-B01; final resolution INV-026; INV-007; INV-014; owner-answers.md:19 |
| MR-03 | A quiet tick of the real sweep module ends `success` and moves `last_complete_scan_at`; a degraded one does not. Today this follows from code only: the existing engine tests use a stand-in sweep (`tests/engine/test_quiet_tick.py:3-8`), so no engine test reaches the real quiet branch. The test also covers the 1800 s publication boundary, an absent report, incomplete coverage and a failed latest write. | New test `test_a_quiet_tick_ends_success_and_moves_the_complete_scan_stamp` in `tests/engine/test_quiet_tick.py`; `uv run pytest tests/engine/test_quiet_tick.py -q`. | REQ-A03; REQ-B03; C REQ-C01; INV-012; INV-029 |
| MR-04 | The tick starts no process other than the one send template and the two read-only lookups; no model process. | Existing `test_every_process_the_ticks_start_is_the_allowed_send_and_none_is_a_model` (`tests/engine/test_quiet_tick.py:342`); `uv run pytest tests/engine -q`. | REQ-A04; REQ-B04; C REQ-C07 |
| MR-05 | A `--workspace` tick without `--module sweep` sends at most one wake per tick, only to the project whose origin matches a `COORD-<RepoName>` Run; every other project ends `run_mismatch` and sends nothing. | New test `test_a_workspace_tick_wakes_only_the_project_with_a_coordinator_run` in `tests/engine/`; `uv run pytest tests/engine -q -k workspace`. Whether such a test exists today: UNVERIFIED. | REQ-A05 |
| MR-06 | WC-16 says what the code does. The pinned sentence ends "...sends one `[SWEEP-CHANGE]` wake only when something changed or a decision first became outstanding" (`tests/skills/test_worker_contract.py:2224`). Since issue 989 the watcher emits no decision wake and no decision bootstrap (`src/superclaude/cli/coord_watch/changes.py:19-23`). The clause "or a decision first became outstanding" is removed from both files the parity test compares, and the decision display is named as `superclaude asks outstanding --if-changed`. | `uv run pytest tests/skills/test_worker_contract.py -q` with `_WC16_SENTENCES` updated. | REQ-A06; REQ-B05 |
| MR-07 | The engine guide and runbook agree on X-006 and on today's host state (section 6), and the runbook makes no decision-bootstrap promise. | `rg -n "has to be re-run\|has to be run again" docs/developer-guide/sweep-engine.md` prints no line about the wake send; a new assertion in `tests/engine/test_runbook.py` (one X-006 answer, no bootstrap promise); `uv run pytest tests/engine/test_runbook.py -q`. | REQ-A07; REQ-B06 |
| MR-08 | LC4 and LC8 each get a dated result row in the runbook table, written from real evidence by the agent that recorded it, in the same pull request as the WC-16 corrections (MR-06, MR-12, MR-22). LC4 evidence is the event id with `received`, then `handled`. | Runbook rows `LC4` and `LC8` hold a date, the exact command and the quoted outcome; reviewer reads them. | REQ-A08 (LC4, LC8 part); REQ-B08; REQ-B09 |
| MR-09 | LC9 is recorded at the next restart, by the agent that observes it, in its own change; no restart is forced for this specification. It passes only if after boot `crontab -l` shows the engine line with the workspace or root scope and `--module coord_watch`, and the watcher ends `success`; a sweep-only line fails LC9. The runbook LC9 row names the accepted risk INV-024 (section 7). | Runbook row `LC9` with date and quoted output; the LC9 row text pinned by `tests/engine/test_runbook.py`; `uv run pytest tests/engine/test_runbook.py -q`. | REQ-A08 (LC9 part); REQ-B10; final resolution INV-024; C X-011, X-012 |
| MR-10 | REQ-1347004 (chain map rows) stays met. | `rg -n "757" docs/designs/issue-watcher-chain-map.md` shows no row that names 757 as a live target. | REQ-A09; C REQ-C09 |
| MR-11 | Liveness is a view derived from `state.json`, not a second record. The `engine status` text view adds, per tick module, `last_attempt_finished_at`, its age, and `attempt_running_since` when `status` is `running`, read from `state.json`. `healthy` keeps its meaning. No writer other than the existing state writer; writing the view never moves `last_complete_scan_at`; the engine records no new heartbeat. | New tests in `tests/engine/test_cli.py` for: a degraded attempt that is recent, a killed attempt left `running`, and no record. `uv run pytest tests/engine -q`. | REQ-A20; C REQ-C12 (liveness part); X-004; X-005 |
| MR-12 | One WC-16 rule for quiet chat: on a wake whose sweep report shows no actionable change, the coordinator prints nothing in chat and ends its turn; it still records receipt and handling of the event and acknowledges it. A safety escalation (a watcher fault notice, MR-20; an unhealthy or unreadable start-up health read, MR-22) and a newly unanswered question stay visible. An unanswered question that has not changed is not printed again. | Sentence added to `_WC16_SENTENCES`; `uv run pytest tests/skills/test_worker_contract.py -q`; a live no-change-chat check recorded in the runbook. | REQ-A21; B REQ-C05; C REQ-C12 (silence part); C-018; INV-022 |
| MR-13 | Open pull requests of `IronbellyOrg/IronClaude` are their own sweep source file with their own read-only command tuple, run through a separately checked runner, because the engine allowlist has no `gh` slot. Paging is bounded and has a deadline. A failed page, failed authentication, rate limit, timeout or malformed data means unknown coverage, never `row_gone`. No merge, comment or reply rights. The watcher gets one new change kind for the source; `coord_watch/policy.py` grows only by read templates, never by a second send. | A rejected-command test, a paging test (reordered and missing pages), a partial-source test; `uv run pytest tests/sweep tests/coord_watch tests/engine -q`. | REQ-A22 (pull-request half); B REQ-C01; C REQ-C10, REQ-C11; X-009; INV-010 |
| MR-14 | Watching open questions is met by `superclaude asks outstanding --if-changed` as the single change-only decision display, by the NR-1 wake on a new row that carries an ask (MR-16), and by the no-change rule keeping newly unanswered questions visible (MR-12). The watcher does not unmute decision wakes, and no second question relay is added. | Existing decision-silence tests (`tests/engine/test_quiet_tick.py:292`, `:300`) stay green; `uv run pytest tests/engine/test_quiet_tick.py -q`. | REQ-A23; B REQ-C03; C REQ-C10; C-009 |
| MR-15 | Every engine tick, `--root` included, drops the Orca identity before the worker starts, as workspace ticks already do, so a hand tick and a cron tick scan one Run set. | `tests/engine/test_worker.py::test_root_tick_drops_orca_identity`; `uv run pytest tests/engine -q`. | REQ-A30; final resolution INV-001 |
| MR-16 | Watcher noise (NR-1): a new row classed "could not determine", or first seen in another non-actionable class, does not wake during a 600 s grace period; the actionable set wakes at once. Detail below the table. | `test_startup_actionable_transitions`, `test_unknown_599_600_and_restart`, `test_working_then_idle_silent`, `test_unread_ask_and_done`, `test_grace_vanish_and_quiet_seed` in `tests/coord_watch/test_changes.py`; `uv run pytest tests/coord_watch -q`. | REQ-A31; NR-1; final resolution NR-1; coordinator-notes.md:7-15 |
| MR-17 | Every wire argument is bounded, urgent changes first. The full event is saved by its event id before sending and kept after acceptance. Every wire argument is at most 32 KiB. The payload and body list urgent changes first (every kind other than `new_row` and `bootstrap`), then new rows, at most 50 changes in total, with omission counts per kind and a reference to the saved full event. The same limits apply to superseding events and retries. The send argv shape does not change, only its size. | `test_wire_byte_bounds_and_priority` and `test_overflow_remains_readable_after_acceptance`, plus one case with a single oversized change and one with thousands of rows; MR-04's send-template test stays green; `uv run pytest tests/coord_watch -q`. | REQ-A32; final resolution INV-016; INV-015 |
| MR-18 | A failing pull-request or inbox read never blocks the first seed; only worker-list and ask-transcript gaps do. Each added source keeps its own initialized marker; the first complete read after the seed joins the baseline silently; a failed or partial page never initializes a source and never yields `row_gone`. | `tests/coord_watch/test_changes.py::test_late_source_seeds_silently` and `::test_source_failure_does_not_block_seed`; `uv run pytest tests/coord_watch -q`. | REQ-A33; final resolution INV-020 |
| MR-19 | The inbox source is add-only (a message removed by acknowledgement is never a change); messages sent from `coord-watch` or `ask-relay` are excluded, because the wake is itself an inbox message and the watcher would otherwise watch its own output. The read is non-consuming and sits inside a checked command boundary with its own allowlist tuple. If no non-consuming read exists, the inbox source is recorded as blocked in the runbook and in `engine status`, never built on a consuming read, and never reported as complete; while blocked, the coordinator's own `check --wait` remains its inbox wake. | `tests/coord_watch/test_changes.py::test_inbox_ack_is_not_a_change` and `::test_own_wake_excluded`, an allowlist test that refuses any other argv, a test that the read never marks a message read; `uv run pytest tests/coord_watch -q`. If blocked: the runbook row and the `engine status` line that record it. | REQ-A22 (inbox half); REQ-A34; B REQ-C02; C REQ-C11; final resolution INV-021 |
| MR-20 | Self-fault notice: when the coordinator Run is known and three consecutive ticks end `not_seeded`, the watcher sends one fault notice per fault episode. The count, the episode, the notice identity and its acceptance are saved outside `watch.json` (which stays absent) before sending. An unaccepted notice is retried unchanged until accepted, across restarts. Recovery closes the episode. `run_mismatch`, a refused send and a stopped cron cannot send and fall to the start-up health read (MR-22). The notice uses the existing single send template; only its body differs. | `test_not_seeded_notice_replay_across_restart`, run through `run_tick`, with uncertain-send and recovery cases; `uv run pytest tests/coord_watch tests/engine -q`. | REQ-A35; final resolution INV-022 |
| MR-21 | The live line runs the watcher only. The first live step reads the installed line; a line without `--module coord_watch` is replaced by the watcher-only form; every ask-relay send, decision-ledger `asked` event and mirror copy already made is listed (never deleted). The runbook's stage-two form carries `--module coord_watch`. Removing `asks` from the module registry is the root fix but belongs to issue 1399. | `crontab -l` shows exactly one engine line containing `--module coord_watch`; `engine status` shows no `asks` attempt after the change; a `tests/engine/test_runbook.py` pin on the stage-two form; `uv run pytest tests/engine/test_runbook.py -q`. | REQ-A36; final resolution INV-023; C X-007, C-012 |
| MR-22 | At each session start or resume, the coordinator reads `engine status` for the recorded deployed root and state home, and reports to the owner an unreadable status or an unhealthy watcher or watcher dependency; retired modules (the ask relay) are excluded. WC-16 names this reader. A start-up read is not a recurring prompt, so the retired prompt stays retired. | `test_startup_health_uses_deployed_scope`, `test_startup_health_read_failure`, and a contract-text check in `tests/skills/test_worker_contract.py`; `uv run pytest tests/skills/test_worker_contract.py -q`. | REQ-A37; final resolution INV-028 |
| MR-23 | `engine status --workspace <folder>` prints one read-only row per project. A workspace with zero ready projects prints a fault, never an empty table that reads as all clear. A project without a coordinator Run shows `run_mismatch` as today; an "expected absence" marker waits for a stored field that records proven absence. | New tests in `tests/engine/test_cli.py` for one project, many projects and zero projects; `uv run pytest tests/engine -q`. | REQ-A38; B REQ-C04; INV-018; INV-008 |

<!-- Source: Base (original) - MR-04, MR-05, MR-06, MR-10 (base REQ-A04, A05, A06, A09) -->
<!-- Source: Base (original, modified) - MR-01 (REQ-A01 rewritten as acceptance record D-1 per Change 4); MR-03 (REQ-A03, X-003 settled and extra cases per Changes 14 and 22); MR-07 (REQ-A07 plus Variant B REQ-B06 assertion per Change 16); MR-08 and MR-09 (REQ-A08 split per Change 11) -->
<!-- Source: Variant B, Section 2, REQ-B01 and Section 5 negative cases; final resolution INV-026 - MR-02 replaces base REQ-A02 per Change 3 -->
<!-- Source: Base REQ-A20 to REQ-A23 (formerly conditional) - moved to CORE per Change 1 and rewritten per Changes 18 (MR-11), 19 (MR-12), 13 (MR-13), 20 (MR-14), 8 (MR-19) -->
<!-- Source: Variant C, Section 2, REQ-C10 and REQ-C11 - merged into MR-13 per Change 13 -->
<!-- Source: Final resolutions INV-001, NR-1, INV-016, INV-020, INV-021, INV-022, INV-023, INV-028 - new rows MR-15 to MR-22 per Changes 4 to 12 -->
<!-- Source: Variant B, Section 2, REQ-C04 (B's conditional table) - MR-23 per Change 18 -->

**Detail for MR-16 (NR-1, watcher noise).**

- Scope: rows that are new after the first seed. Existing rows and the pre-cutover rules are unchanged; the first seed stays silent.
- Wakes at once (the exact wake-worthy set): a new row whose class is "waiting on a person", "finished" or "stalled (proved)", or that carries an ask, or that carries a done report, even while the row is unread.
- Held silently: a new row classed "could not determine", and a new row first seen in another class (for example "working"), whose ordinary transitions stay silent until one of the wake-worthy events above.
- Grace period: 600 s of observation time, measured as the scan's observed-at time minus the row's first observed-at time, never wall time, because the detector reads no clock (`changes.py:3-7`). Why 600 s: the watcher runs at most every 300 s, so two further scans see the row before a decision, while the 240 s hysteresis floor would give only one; it also equals the 600 s health limit.
- Stuck row: a held row still "could not determine" at 600 s or more wakes once as `new_row`, even if unread, and not again on every tick. This keeps the rule that the watcher never loses a real change (coordinator-notes.md:15).
- Persistence: the hold marker and first-seen time survive restarts; the marker is bookkeeping, never compared as a field; a held row that vanishes before it is announced is dropped.
- Tests: `test_startup_actionable_transitions` has one case per wake-worthy class and event (waiting on a person, finished, stalled (proved), ask, done report); `test_unknown_599_600_and_restart` checks no wake at 599 s, one wake at 600 s, and the same result when the watcher restarts between the two scans; `test_grace_vanish_and_quiet_seed` checks that a vanished held row sends nothing and that a first seed with held rows sends nothing.

<!-- Source: Coordinator note (coordinator-notes.md:7-15) and final resolution NR-1 - merged per Change 5 -->

## 3 Design decisions

1. **Fix the seed block narrowly, with a named predicate (MR-02).** Only settled workers proved ended by a complete worker list may waive a missing retired contract; every gap and every other unread cause keeps blocking. Rejected: seeding past stable unread rows by loosening the completeness guard (rows unread on two observations at least `HYSTERESIS_S` apart), because two unchanged unread observations do not prove a worker ended. Rejected: waiting for an owner ruling first, which the runbook once named (`sweep-engine-runbook.md:26`); overtaken by the coordinator's relay of decision (b), "Design the fix for the seeding block into the plan ... and add a test" (owner-answers.md:19). D-1 (MR-01) stays as a read-only record, not a gate.

<!-- Source: Base (original, modified) - design decision 1 rewritten per Change 3 -->

2. **Liveness is a view derived from `state.json`, shown by `engine status` (MR-11, MR-23).** No separate liveness file holds its own health facts: `state.json` is already written before module work and after every finished attempt (`worker.py:149`, `:177-178`) and holds `started_at`, `finished_at` and `status` for every attempt. A second file would be a second source of the same truth with its own write-failure cases. Only a complete scan moves `last_complete_scan_at`, and the engine records no new heartbeat: the reader that makes a dead watcher visible is the coordinator's start-up health read (MR-22), not an engine write. The JSON view of `engine status` already holds the attempt times; only the text view omits them. Whether the derived view must also be saved to disk as a file, to match the coordinator's wording "a liveness file", is open question 5 (default: no separate file). Rejected: a liveness file touched on every run, and any file that refreshes the health stamp.

<!-- Source: Base (original, modified) - design decision 2 rewritten per Change 18 with the debate's final position (Variants A, B, C) -->

3. **New sources follow the FU-3 shape: one file, one allowlist tuple, one test per source (MR-13, MR-19).** Rejected: adding pull-request and inbox reads inside `probes.py`. That file is already the place FU-3 says to split (`docs/developer-guide/sweep-engine.md:166`), and a shared allowlist makes a later audit of "what may this tick touch" harder. The watcher stays a pure consumer of the sweep payload (`changes.py:3-7`), so a new source needs no new process in the watcher. The open-pull-request read cannot use the engine allowlist and gets its own checked runner (X-009).

<!-- Source: Base (original, modified) - design decision 3 kept, one sentence appended per Change 13 -->

4. **One send template, forever.** Rejected: a second wake template for pull requests, inbox or fault notices. The fixed `--from coord-watch` template and its test (`policy.py:25-57`) are the safety boundary that makes the tick read-only except one message. New kinds change the body text, not the argv.

<!-- Source: Base (original, modified) - "or fault notices" added so the decision covers MR-20 (Change 9 integration point) -->

5. **Fix the contract to match the code, not the reverse (MR-06).** Rejected: re-enabling decision wakes so the WC-16 sentence becomes true. That would reverse issue 989 without the owner.

<!-- Source: Base (original) -->

6. **The workspace line is the only long-term cron form.** Rejected: hand-installing `--root /home/coder/workspaces/IronClaude` as the lasting form. It works today but is lost at every boot (`sweep-engine-runbook.md:123`), and it scans one project only. The `--root` line the coordinator installed on 2026-12-21 is the interim form until Coder issue 725 ships.

<!-- Source: Base (original, modified) - "as the lasting form" and the interim sentence added so the decision does not contradict the reported 2026-12-21 --root line (section 1.1) -->

## 4 Live host steps and gates

Every host step is a runbook entry and needs a typed go. The owner gives it in chat or the coordinator relays it (`sweep-engine-runbook.md:3`). No agent writing this specification runs any of them. Steps marked REPORTED DONE were carried out by the coordinator on 2026-12-21 (UNVERIFIED here); for them this specification asks only a verification record: date, exact command, quoted output. A live check counts only with that record.

| # | Step | Gate (who types the go) | Pass check | Rollback |
|---|---|---|---|---|
| 0 | Build check of `/home/coder/.aidev/engine-venv`: `superclaude engine tick --help` lists `--workspace`; the build includes issues 989 and 1443 and PR 1563; the installed line's module set is read. | Read-only; none. | Help lists `--workspace`; the record names the build and confirms 989, 1443 and 1563; the module set of the installed line is quoted. | None needed. |
| 1 | Coder issue 725 (the boot-time crontab writer): external dependency (section 1.2). No action here. | Not a step of this specification. | None here; MR-09 (LC9) states the condition its result must meet. | None. |
| 2 | D-1 (MR-01) on the newest cron-origin scan of the real checkout. An acceptance record, not a gate for any later step. | Read-only; none. | Record holds date, command, the state folder read and quoted output; a non-empty list is reported to the owner. | None. |
| 3 | Run check: `git -C /home/coder/workspaces/IronClaude remote get-url origin` and `orca orchestration run-list --json` show exactly one `COORD-IronClaude` Run (`sweep-engine-runbook.md:94`). | Read-only; none. | Exactly one Run. | None. |
| 4 | Stage-two line, REPORTED DONE (decision (b)). Verification record plus the INV-023 correction (MR-21): read `crontab -l`; the line must carry `ORCA_CLI_COMMAND` and `--module coord_watch`; replace it if not, and list every ask-relay send, ledger `asked` event and mirror copy already made. | Decision (b) answered yes (section 1.1); the coordinator, who installed the line, makes the replacement; no agent of this specification touches the crontab. | One engine line with `--module coord_watch`; cron-origin ticks (from the cron log, not a hand tick) end `coord_watch` `success`; `watch.json` exists; no `asks` attempt after the change. | Restore the line from the coordinator's backup in `/home/coder/.local/state/superclaude/engine/stage2-20261221/` (owner-answers.md:18); the coordinator's own pass is the live rule again (`sweep-engine-runbook.md:119`). |
| 5 | LC3 on the installed line: quiet ticks keep one fingerprint. | Covered by decision (b). | Equal fingerprints across a 30-minute window. | As step 4. |
| 6 | LC4, REPORTED DONE (first wake msg_a18fd77f4b1d, owner-answers.md:17). Verification record for MR-08. | Covered by decision (b). | The event id with `received` and then `handled` from the coordinator's records, in the runbook LC4 row. | None; a record only. |
| 7 | LC8, REPORTED DONE (decision (c), cron 7fb6a11c retired, owner-answers.md:21). Verification record for MR-08: the coordinator re-reads its scheduled tasks and none is left (`sweep-engine-runbook.md:127`). | Decision (c) answered yes (section 1.1). | Re-read shows no recurring prompt; the next quiet hour shows no chat lines. I5 ("LC8 never before LC4") is checked against the two recorded times; if retirement came first, the record says so plainly and points to the accepted risk INV-024 and the start-up read (MR-22). | The coordinator re-creates its prompt. |
| 8 | LC9 at the next restart (MR-09). Recorded at the next restart, never forced for this specification. | No go; it is an observation. | After boot, `crontab -l` shows the engine line with the workspace or root scope and `--module coord_watch`, and the watcher ends `success`; a sweep-only line fails LC9. | Hand reinstall of the watcher-only line from the backup (route B, `sweep-engine-runbook.md:123`). |

X-006 for the wake send is met (`sweep-engine-runbook.md:24`); it is not re-run. The ask-send X-006 (`--from ask-relay`) belongs to issue 1399 and is not a gate here.

<!-- Source: Base (original, modified) - section 4 table restructured per Change 21 (owner answers, INV-009, INV-023); step 1 per Change 2; step 2 per Change 4; step 4 per Change 10; step 8 per Change 11; X-006 sentence kept -->

## 5 Test and verification plan

- Suites, run in this order, each must pass before the next: `uv run pytest tests/coord_watch -q`, `uv run pytest tests/engine -q`, `uv run pytest tests/sweep -q`, `uv run pytest tests/skills/test_worker_contract.py -q`.
- New tests: MR-02 (seed predicate and its negative cases), MR-03 (quiet tick moves the stamp, with the 1800 s boundary, an absent report, incomplete coverage and a failed latest write), MR-05 (workspace wakes one project), MR-11 (liveness view), MR-13 (pull-request source), MR-15 to MR-23 (identity drop, NR-1, wire bounds, late sources, inbox, fault notice, watcher-only line, start-up read, workspace status), the MR-12 contract pin, and the runbook pins in `tests/engine/test_runbook.py` (MR-07, MR-09, MR-21). Each new test must fail before its change.
- Regression pins for built delivery (kept as pins, not new requirements): wake subject and first body line, payload version 1 fields, event id, save-before-send, crash before and after each write and send, refusal and uncertainty handling, the 50-obligation bound; each pinned by an existing or new test in `tests/coord_watch`.
- Live records, each in the runbook results table with a date, the exact command and the observed output quoted: D-1, step 0, step 4, LC3, LC4, LC8, LC9, the dry seed and cron-origin `success` of MR-02, the no-change chat check of MR-12.
- Out of the test plan: no test may start a real `orca orchestration send`; new tests use the existing lab of `tests/engine/test_quiet_tick.py`, which records calls (`lab.calls()`, `:192`) instead of sending.

<!-- Source: Base (original, modified) - bullets replaced per Change 22 (Variants B and C: fail-before rule, extra quiet cases); regression-pin bullet added per Change 15 (Variant C, REQ-C03 to C06) -->

## 6 Documentation and contract changes

| File | Change |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` (WC-16) and `docs/designs/orchestrator-mode.md` (the parity file, `tests/skills/test_worker_contract.py:2218`) | Remove "or a decision first became outstanding" (MR-06). Add the no-change printing rule with its visible escalations (MR-12). Name the start-up health reader (MR-22). Then `make sync-dev`; stage only the `src/` side. |
| `tests/skills/test_worker_contract.py` | Update `_WC16_SENTENCES` (`:2220-2227`) to the new text; add the contract-text check for the start-up reader (MR-22). |
| `docs/developer-guide/sweep-engine.md` | `:170`: replace "its live check (X-006) failed ... the check has to be re-run" with "met on 2026-12-14 at 23:53Z on the re-run with `--from coord-watch` (runbook)". `:187`: same correction, keeping the sentence that the ask-send check is unrun and belongs to issue 1399. `:7` and `:9`: they say stage two "runs on the host tick" since 2026-12-15; the accuracy check found the stage-one line against an empty folder, so state the date of each fact instead of "since". |
| `docs/developer-guide/sweep-engine-runbook.md` | New rows: D-1, the step 0 build record, the step 4 stage-two verification record, LC4, LC8, LC9 (naming the accepted risk INV-024). Update the "Wake enabled" row's finding with D-1's result. The stage-two form (`:88-92`) carries `--module coord_watch` (MR-21). Remove the decision-bootstrap sentence at `:96`. At `:100` replace "while it reports `success`" with "`degraded` with `scope_unknown` if PR 1563's reason applies to that folder" (UNVERIFIED for the host). Pinned by `tests/engine/test_runbook.py` (MR-07, MR-09, MR-21). |

<!-- Source: Base (original, modified) - WC-16 row: conditional clause replaced per Change 19, start-up reader added per Change 12; runbook row extended per Changes 10, 11, 16 (Variant B, Section 6 text for :96 and :100) -->

**REQ-1347003 (contract wording in the cutover pull request).** The wording landed in PR 1358, before the cutover, so the box cannot be met as written. The pull request that records LC4 and LC8 in the runbook (MR-08) also carries the real WC-16 corrections: MR-06 (the decision clause), MR-12 (the no-change rule) and MR-22 (the start-up read). That puts real contract wording in the same pull request as the cutover record. A cosmetic re-landing is never used. Restating the issue box is a GitHub write that needs the owner's go; one issue comment after that go says how the box was met. Whether acceptance may credit PR 1358 is open question 3.

<!-- Source: Base (original, modified) - paragraph rewritten per Change 17 (Variants A, B, C agree on a real correction) -->

**The X-006 contradiction.** The runbook (`:24`) is the dated record and wins; the guide's `:170` and `:187` are older text that was not updated after PR 1372. The fix is in the guide only.

<!-- Source: Base (original) -->

## 7 Risks and invariants

State variables: `watch.json` (missing, ok, invalid, recovering) per project root; `state.json` per module with `status`, `started_at`, `finished_at`, `last_complete_scan_at`; `publish.json` (fingerprint, published_at, report_path) in the sweep's state folder (`src/superclaude/cli/sweep/module.py:150-186`); the crontab line (stage one, stage two, workspace).

<!-- Source: Base (original) -->

Invariants:

- I1: at most one wake per tick per project, and only through `WATCH_SEND`. A tick that ends `not_seeded` sends no wake, so the fault notice (MR-20) keeps the limit of one send per tick per project.
- I2: no seed from an incomplete observation (`observation.py:338` with `pending.py:467-472`), except the INV-026 waiver for settled rows proved ended by a complete worker list (MR-02); gaps always block.
- I3: `last_complete_scan_at` moves only on `success` (`state.py:253-268`).
- I4: a quiet tick writes no new report pair; it publishes again when the last pair is 1800 s old or more (`module.py:153`, `:207`).
- I5: LC8 never before LC4. Step 7 checks it against the recorded times.
- I6: a new row wakes at most once for its first-sight episode, and never later than 600 s of observation time after it was first seen (MR-16).
- I7: no step resets `watch.json`, the pending slot or retained obligations to make health green.

<!-- Source: Base (original, modified) - I1 clause per Change 9; I2 rewritten per Change 3; I5 pointer per Change 21; I6 added per Change 5; I7 added per Change 15 (Variant C, Section 7) -->

Guard conditions and boundaries:

- Health flaps. `HEALTH_STALE_S` is 600 s, and the 2026-12-14 sweep used 81 to 92 s of a 90 s budget with three of nine ticks degraded (`sweep-engine-runbook.md:25`). On the workspace line each project gets at most 205 s and a project with under 55 s left is deferred (`sweep-engine-runbook.md:100`). With many checkouts, IronClaude may be scanned less often than every 600 s and look unhealthy while alive. MR-11 separates the two facts; the scan time with 25 or more worktrees is not measured (`sweep-engine-runbook.md:115`).
- The workspace scan writes `.dev/sweeps/` into every checkout it scans, foreign repositories included (`sweep-engine-runbook.md:115`).
- A hand-installed line is lost at boot until Coder issue 725 ships (`sweep-engine-runbook.md:123`).
- A first seed sends nothing (issue 989); the host build must include issue 989, checked in step 0.
- An inbox read that marks messages read would change the coordinator's state. Only a non-consuming read is allowed, pinned by test (MR-19).
- Wire bounds: 32 KiB per argument, 50 changes per event, 20 body lines (the existing body cap) (MR-17).
- NR-1 grace period: 600 s of observation time, not wall time (MR-16).

<!-- Source: Base (original, modified) - hand-installed line bullet per Change 2; bootstrap bullet replaced per Change 16 (Variant B); inbox bullet turned CORE per Changes 1 and 8; wire-bound and grace-period boundaries appended per Changes 6 and 5 -->

Stated risks:

- A worker that starts and ends inside 600 s without a done report never wakes the coordinator (MR-16).
- An item that appears while its source is down at first read is taken into the baseline silently (MR-18).
- The build may end with the inbox source recorded blocked, if no non-consuming read exists (MR-19, open question 1).
- A cron stop between two start-up health reads is not noticed until the next read (MR-22); this is a residual risk.

<!-- Source: Final resolutions NR-1, INV-020, INV-021, INV-028 - stated risks appended per Changes 5, 7, 8, 12 -->

Accepted risks:

- INV-024, accepted: until Coder issue 725 ships, a reboot drops the hand-installed line and nothing wakes the coordinator. Mitigation: the start-up health read (MR-22), because a reboot is when the coordinator session restarts. The runbook LC9 row records this risk (MR-09).

<!-- Source: Final resolution INV-024 (ACCEPT-RISK) - accepted-risk list added per Change 11 -->

Probe findings and where they are handled (the twelve MEDIUM findings the invariant probe left unaddressed; no new requirement is invented for the recorded risks):

| Finding | What it says | Handling |
|---|---|---|
| INV-002 | State home and root key may differ between hand, cron and workspace ticks. | Recorded risk; D-1 (MR-01) records the state folder it read. |
| INV-004 | A pending event that can never be accepted blocks newer facts. | Recorded risk; partly reduced by the size bound (MR-17). |
| INV-005 | D-1 may read a hand-tick `latest.json`. | Handled by MR-01. |
| INV-007 | The seed fix needs a named predicate. | Handled by MR-02. |
| INV-008 | `run_mismatch` detail is not stored. | Handled by MR-23 (marker deferred until a stored field exists). |
| INV-009 | Hand and cron environments differ. | Handled by section 4 step 4. |
| INV-011 | The 600 s health limit against a 300 s cadence flaps on one degraded cycle. | Recorded risk; MR-11 shows the attempt facts beside `healthy`. |
| INV-013 | The per-project budget on a workspace line may push a project past 600 s. | Recorded risk; measure the scan time before any move to a workspace line (it is unmeasured today, `sweep-engine-runbook.md:115`). |
| INV-017 | A scan with zero Runs seeds an empty baseline. | Recorded risk. |
| INV-018 | Zero ready projects reads as all clear. | Handled by MR-23. |
| INV-019 | A second `COORD-IronClaude` Run makes every tick `run_mismatch`. | Recorded risk; the start-up read (MR-22) reports the unhealthy watcher. |
| INV-027 | The Coder change is another repository's work. | Handled by section 1.2. |

<!-- Source: Invariant probe (invariant-probe.md:8-33) - table appended per Change 23 -->

## 8 Open questions

The owner's decisions (a), (b) and (c) are answered (section 1.1) and are not reopened here.

1. Does Orca offer a non-consuming inbox read that a checked command boundary can allow? If not, the inbox source is recorded blocked (MR-19).
2. How do Coder issue 725 and Coder pull request #634 relate, and does the shipped boot writer keep `--module coord_watch` (section 1.2, MR-09)?
3. May acceptance of REQ-1347003 credit PR 1358 (section 6)?
4. Should any project besides the coordinator's run the watcher on a workspace line?
5. Must the liveness view also be saved as a file to match the coordinator's wording "a liveness file" (MR-11, design decision 2)? Default: no separate file.
6. Does the installed host build hold issues 989 and 1443 and PR 1563? Step 0 answers it.
7. Which follow-up items do the relayed answers "5. yes, join the issue", "6. yes", "7. Yes retire it" refer to (section 9)?

<!-- Source: Base (original, modified) - list replaced per Change 24 (base questions 1 to 6 answered or moved; base question 7 kept as question 6) -->

## 9 Scope to confirm

The coordinator relayed this follow-up list from the owner: "5. yes, join the issue", "6. yes", "7. Yes retire it" (owner-answers.md:10). That follow-up list was not shown to the brainstorm, so which items 5, 6 and 7 name is UNVERIFIED. The mapping of items 5, 6 and 7 to the four additions below is not known, and this specification does not guess it.

The owner additions of 2026-12-03, each planned as the last phase, optional until the coordinator confirms the mapping:

1. A merged-pull-request check.
2. A claim-without-worktree check.
3. Terminal-read timeouts (follow-up FU-9).
4. Dropping the implement-finished watcher.

No requirement rows, tests or live steps are written for them until the coordinator confirms the mapping.

<!-- Source: Owner answers (owner-answers.md:10); Variants A, B, C (each kept the 2026-12-03 additions out of CORE) - new section per Change 25 -->
