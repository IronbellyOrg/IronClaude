# Refactoring Plan: Merge into Base (Variant A)

## Overview
- Base: Variant A (the architect requirements specification for issue 1347, Sweep Engine stage 2), `blind/variant-A.md`.
- Incorporating strengths from: Variant B (`blind/variant-B.md`) and Variant C (`blind/variant-C.md`), plus the debate's final resolutions (`debate/final-resolutions.txt`), the owner answers relayed by the coordinator (`../../owner-answers.md`) and the coordinator's noise note (`../../coordinator-notes.md`).
- Planned changes: 25 (numbered 1 to 25 across Parts 1 to 8).
- Rejected changes: 11 (section "Changes NOT Being Made").
- Risk level: Medium overall. Most changes add rows to A's existing tables. The two changes that replace base text carry the most risk: Change 3 (the seed fix) reverses A's "diagnose first, wait for a ruling" stance, and Change 21 turns planned live steps into verification records.

Rules for the merge executor, for every change below:
- Keep A's form: each requirement is one table row with an ID, the requirement, and an acceptance proof that names a test or a command (base-selection.md:158; debate S-001 A 3/3).
- Requirement IDs: kept CORE rows keep their numbers; former conditional rows REQ-A20 to REQ-A23 keep their numbers and move to CORE; new rows start at REQ-A30 and run in the order of the changes below.
- Proposed test names come from the debate's resolution lines; they are tests to add, not tests that exist (round3-C.md:9).
- Host facts that come only from the coordinator stay marked UNVERIFIED (owner-answers.md:15, :29).
- No model names anywhere in the merged file; variants are named A, B, C only.

## Planned Changes

### Part 1: Owner answers and scope

### Change 1: Record the owner answers and drop the conditional branch (from the owner answers)
- **Source**: `owner-answers.md:7-10` (quoted words) and `:14-21` (the coordinator's meaning).
- **Target**: Base section 1 scope bullets (`variant-A.md:9-13`), the section 2 headings (`variant-A.md:21`, `:35`), section 8 open questions 1, 2, 3 and 5 (`variant-A.md:113-115`, `:117`) (restructure).
- **Rationale**: The owner answered all three decisions. Quoted as relayed: "Decision 1: yes, everything belongs in this issue"; "D2: Yes, include it, issue 725 on Coder should be done as soon as possible"; "D3: Yes, retire it" (owner-answers.md:7-9). The coordinator states that requirements that were CONDITIONAL-ON-DECISION-A are now CORE (owner-answers.md:26); base-selection.md:158 says the same.
- **Integration point**:
  1. Replace the three scope bullets with: CORE = the issue's four boxes plus everything in the coordinator's 2026-12-21 comment (watching open questions, the inbox and open pull requests; liveness; a written no-change printing rule; a quiet chat), per owner-answers.md:14. The 2026-12-03 additions are not CORE; point to the section "Scope to confirm" (Change 25).
  2. Delete the heading "CONDITIONAL-ON-DECISION-A (only if the owner widens the issue)" and the qualifier "(holds whatever the owner answers on decision a)". Move rows REQ-A20 to REQ-A23 into the CORE table as rewritten by Changes 18 (REQ-A20), 19 (REQ-A21), 8 and 13 (REQ-A22, split into inbox and pull requests) and 20 (REQ-A23).
  3. Add a subsection "1.1 Recorded owner answers": the three quoted lines, the source (orchestration message msg_ab560ef99e43, relayed by the coordinator, owner-answers.md:3), and the coordinator's report that decisions (b) and (c) were carried out on 2026-12-21: a hand tick with the installed 6.5.0 build seeded the watcher and delivered the first wake (msg_a18fd77f4b1d, 100+ `new_row` lines "could not determine"); a stage-two line `engine tick --root /home/coder/workspaces/IronClaude` runs every minute; the in-chat prompt (its cron 7fb6a11c) is retired (owner-answers.md:16-21). Each fact is marked UNVERIFIED until a live record (Change 21) reads it.
  4. Remove open questions 1, 2, 3 and 5 from section 8 (Change 24 writes the new list). Keep the decisions as recorded answers, not as branches.
  5. Replace every remaining "CONDITIONAL" mention in sections 5, 6 and 7 (`variant-A.md:73-74`, `:82`, `:109`) with plain CORE text.
- **Risk**: Low. Text move plus a quoted record; no new behaviour.

### Change 2: Coder issue 725 is an external dependency, not a task (from the owner answers)
- **Source**: `owner-answers.md:8`, `:20`; invariant-probe.md:33 (INV-027, MEDIUM).
- **Target**: Base section 4 step 1 (`variant-A.md:60`) and the section 7 boundary on the hand-installed line (`variant-A.md:107`) (replace).
- **Rationale**: The coordinator says "Coder issue 725 (workspace cron line) is done by another worker, not by this plan" (owner-answers.md:20). INV-027 says this plan cannot make a change in another repository true by itself.
- **Integration point**: Add subsection "1.2 External dependencies" after Change 1's subsection: "Coder issue 725 (the boot-time crontab writer for the engine line) is owned by another worker. This specification states the condition its result must meet (Change 11) and plans no work in the Coder repository." Base step 1 becomes a dependency row with no action. Record that A names a Coder pull request #634 (`variant-A.md:60`) while the owner names issue 725; how the two relate is UNVERIFIED and goes to open questions (Change 24).
- **Risk**: Low. Narrows scope; no behaviour.

### Part 2: Seeding block

### Change 3: Fix the seeding block with a test, replacing "diagnose first, change after a ruling" (from final resolution INV-026, Variant B, owner answers)
- **Source**: final-resolutions.txt:8 (INV-026); `variant-B.md:42` (REQ-B01, host-shaped seed test through the real `run_tick`) and `variant-B.md:96` (negative cases); round3-B.md:28-32 (offline proof, unknown result never `cleaned`); round3-C.md:21 (preserve the existing unread safeguards); owner-answers.md:19, :27.
- **Target**: Base rows REQ-A01 and REQ-A02 (`variant-A.md:25-26`), design decision 1 (`variant-A.md:46`), invariant I2 (`variant-A.md:98`) (replace).
- **Rationale**: The coordinator relays: "Design the fix for the seeding block into the plan (old finished workers must not block the first baseline) and add a test" (owner-answers.md:19), and states the seed question "is no longer 'diagnose first and wait for a ruling': a fix is wanted, with a test" (owner-answers.md:27). A conceded X-001 in round 3: "the seed fix is CORE, not an owner-ruling branch. REQ-A02's branch is gone" (round3-A.md:38). INV-026 (HIGH) showed a unit test alone does not prove the fix decides the cron line (invariant-probe.md:32). INV-007 (MEDIUM) showed the fix needs a named predicate, not "narrow fix" (invariant-probe.md:13).
- **Integration point**: Replace REQ-A02 with one CORE row (keep the ID REQ-A02):
  - Requirement: only a row whose worker is `settled` and proved ended by this tick's complete Run worker list may waive the unreadness caused by a missing retired contract. Outside-root contract reasons, a show cut by the show cap or the time budget, transcript rows while a transcript source is unscanned, and worker-list or ask-transcript gaps still block the first seed. A waived row is stored with its result unknown, never as `cleaned`, so a contract that becomes readable later still raises a change (final-resolutions.txt:8; round3-B.md:32). Two unchanged unread observations are not proof that a worker ended (round3-A.md:27).
  - Acceptance proof: `test_host_shape_seeds_through_run_tick` (an engine test built from the 2026-12-15 shape, the 14 old finished workers with their real notes "contract not readable" and "exited; fenced evidence not readable", run through `run_tick` on a fresh state folder, ends `coord_watch` `success` and writes `watch.json`); `test_retired_exemption_preserves_blockers` (B's negative cases: an `outside root` reason, a budget-cut show and an unscanned transcript source each still give `not_seeded`, `variant-B.md:96`); a dry seed that runs the detector on a copy of the host's cron-origin `latest.json` in a temporary folder without touching live state (round3-B.md:30); the live check is only that cron-origin ticks end `success`, not `not_seeded` or `run_mismatch`, with live state never reset (round3-B.md:28-31). Commands: `uv run pytest tests/coord_watch -q`, `uv run pytest tests/engine/test_quiet_tick.py -q`, keeping the existing never-complete test green (A's proof text at `variant-A.md:26` keeps that test name).
  - Note the fixture gap from INV-014: the existing fixture holds 13 worker rows and 14 contract-source entries, so it is not an exact reproduction (invariant-probe.md:20).
  - Delete REQ-A01 as a gate; its read moves to Change 4 as an acceptance record.
  - Rewrite design decision 1 as "Fix the seed block narrowly, with a named predicate". Rejected alternatives: seeding past stable unread rows by loosening the completeness guard (see "Changes NOT Being Made"), and waiting for a ruling (overtaken by owner-answers.md:19).
  - Rewrite I2 as: "no seed from an incomplete observation, except the INV-026 waiver for settled rows proved ended by a complete worker list; gaps always block".
- **Risk**: High. This is the one change to code behaviour in the seed path; a predicate that is too wide seeds over a real unread worker. Mitigated by the negative-case test and by keeping every gap as a blocker.

### Change 4: One scan scope for hand and cron ticks; D-1 becomes an acceptance record (from final resolution INV-001)
- **Source**: final-resolutions.txt:1 (INV-001); round3-B.md:8 and :14 (the watcher state stores no Run set, so D-1 lists baseline row ids instead); invariant-probe.md:7 (INV-001, HIGH) and :11 (INV-005, MEDIUM).
- **Target**: Base row REQ-A01 (`variant-A.md:25`), live step 2 (`variant-A.md:61`) (replace); new CORE row REQ-A30.
- **Rationale**: A hand tick under `--root` keeps the caller's Orca identity and binds the scan to one Run, while cron falls back to ledger Runs, so a hand-seeded baseline may not match later cron scans (invariant-probe.md:7). The coordinator reports a hand tick seeded the host (owner-answers.md:17). INV-005 adds that `latest.json` is overwritten by any tick, so D-1 must check the file came from a cron-origin tick before counting rows (invariant-probe.md:11).
- **Integration point**:
  - New row REQ-A30: every engine tick, `--root` included, drops the Orca identity before the worker starts, as workspace ticks already do. Proof: `tests/engine/test_worker.py::test_root_tick_drops_orca_identity`; `uv run pytest tests/engine -q`.
  - D-1 (kept from A, now an acceptance record, not a gate): a read-only host record that (1) confirms the `latest.json` it reads came from a cron-origin tick, (2) lists the `watch.json` baseline row ids absent from that cron-origin `latest.json`, and (3) reports a non-empty list to the owner. It never resets watcher state (final-resolutions.txt:1; round3-C.md:14 "Never erase the delivered baseline"). Recorded in the runbook results table with date, command and quoted output.
- **Risk**: Medium. The identity drop changes which Runs a hand `--root` tick scans; a person using a hand tick to look at one Run would see the ledger set instead. That is the intended single scope.

### Part 3: Watcher noise (NR-1)

### Change 5: New rows classed "could not determine" do not wake during a grace period (from the coordinator note and final resolution NR-1)
- **Source**: coordinator-notes.md:7-15; final-resolutions.txt:10 (NR-1); round3-A.md:31 (600 s and its reasons); round3-B.md:36-42 (scope, stuck row, observation time, bookkeeping); round3-C.md:23 (rows first seen as working, persisted timer, wake once).
- **Target**: Base section 2, new CORE row REQ-A31; section 7 invariants (append I6) and boundary list (append) (append).
- **Rationale**: Since the watcher went live, "every newly started worker transcript arrives as a `[SWEEP-CHANGE]` `new_row` classed 'could not determine' (seq 25, 26, 27 within ten minutes)" (coordinator-notes.md:7, a coordinator host fact, UNVERIFIED). The note asks for a grace period, the exact wake-worthy transitions, a test per transition, a no-wake test inside the grace period and a boundary test (coordinator-notes.md:14). All three advocates resolved it as FIX (final-resolutions.txt:10). A built precedent exists: a new row first seen in a terminal ask is stored silently and announced later (round3-A.md:9).
- **Integration point**: New row REQ-A31, written as:
  - Scope: rows that are new after the first seed. Existing rows and the pre-cutover rules are unchanged; the first seed stays silent (final-resolutions.txt:10).
  - Wakes at once (the exact wake-worthy set): a new row whose class is "waiting on a person", "finished" or "stalled (proved)", or that carries an ask, or that carries a done report, even while the row is unread (final-resolutions.txt:10; round3-C.md:23).
  - Held silently: a new row classed "could not determine", and a new row first seen in another class (for example "working"), whose ordinary transitions stay silent until one of the wake-worthy events above (round3-C.md:23; final-resolutions.txt:10 "Newly introduced rows stay silent except ...").
  - Grace period: 600 s of observation time, measured as the scan's observed-at time minus the row's first observed-at time, never wall time, because the detector reads no clock (round3-B.md:40). Why 600 s: the watcher runs at most every 300 s, so two further scans see the row before a decision, while the 240 s hysteresis floor would give only one (round3-B.md:36); it also equals the 600 s health limit (round3-A.md:31).
  - Stuck row: a held row still "could not determine" at 600 s or more wakes once as `new_row`, even if unread, and not again on every tick (round3-B.md:39; round3-C.md:23). This keeps the rule that the watcher never loses a real change (coordinator-notes.md:15).
  - Persistence: the hold marker and first-seen time survive restarts; the marker is bookkeeping, never compared as a field; a held row that vanishes before it is announced is dropped (round3-B.md:41; final-resolutions.txt:10).
  - Acceptance proof (test names from final-resolutions.txt:10, in `tests/coord_watch/test_changes.py`): `test_startup_actionable_transitions` (one case per wake-worthy class and event: waiting on a person, finished, stalled (proved), ask, done report); `test_unknown_599_600_and_restart` (no wake at 599 s, one wake at 600 s, and the same result when the watcher restarts between the two scans); `test_working_then_idle_silent`; `test_unread_ask_and_done`; `test_grace_vanish_and_quiet_seed` (a vanished held row sends nothing; a first seed with held rows sends nothing). Command: `uv run pytest tests/coord_watch -q`.
  - New invariant I6: a new row wakes at most once for its first-sight episode, and never later than 600 s of observation time after it was first seen.
  - Stated risk in section 7: a worker that starts and ends inside 600 s without a done report never wakes (round3-B.md:41).
- **Risk**: Medium. A wrong boundary either keeps the noise or hides a stuck worker. The 599/600 s pair and the restart case pin both edges.

### Part 4: One requirement per final resolution

### Change 6: Bound every wire argument, urgent changes first (from final resolution INV-016)
- **Source**: final-resolutions.txt:2; round3-B.md:5-6, :16 (urgent changes hidden behind "and N more"; fill by priority); round3-C.md:7, :15 (one change alone over 200,000 bytes; bound bytes, not only count).
- **Target**: Base section 2, new CORE row REQ-A32; section 7 boundary list (append).
- **Rationale**: INV-016 (HIGH): the whole change list rides in one `--payload` argument; a large burst can make the send fail as uncertain on every tick and wedge the watcher (invariant-probe.md:22). The host's first wake already held 100+ rows (owner-answers.md:17). A count cap alone is not a size limit (round3-C.md:7).
- **Integration point**: Row REQ-A32: the full event is saved by its event id before sending and kept after acceptance. Every wire argument is at most 32 KiB. The payload and body list urgent changes first (every kind other than `new_row` and `bootstrap`), then new rows, at most 50 changes in total, with omission counts per kind and a reference to the saved full event. The same limits apply to superseding events and retries. Proof: `test_wire_byte_bounds_and_priority` and `test_overflow_remains_readable_after_acceptance`, plus one case with a single oversized change and one with thousands of rows (round3-C.md:15); `uv run pytest tests/coord_watch -q`. Boundary added to section 7: 32 KiB per argument, 50 changes, 20 body lines (the existing body cap, invariant-probe.md:21).
- **Risk**: Medium. Touches the send path; the existing send-template test (REQ-A04) must stay green, and the argv shape must not change, only its size.

### Change 7: A failing pull-request or inbox read never blocks the first seed (from final resolution INV-020)
- **Source**: final-resolutions.txt:3; round3-C.md:16 (per-source initialized marker; partial pages never initialize); round3-B.md:18 (stated risk).
- **Target**: Base section 2, new CORE row REQ-A33; section 7 risks (append).
- **Rationale**: INV-020 (HIGH): if a new source's failure counts as incomplete, a missing `gh` or Orca read in the bare cron environment blocks the first seed again; if not, the first good read announces every open item as new (invariant-probe.md:26).
- **Integration point**: Row REQ-A33: only worker-list and ask-transcript gaps block the first seed. A pull-request or inbox read failure does not. Each added source keeps its own initialized marker; the first complete read after the seed joins the baseline silently; a failed or partial page never initializes a source and never yields `row_gone`. Proof: `tests/coord_watch/test_changes.py::test_late_source_seeds_silently` and `::test_source_failure_does_not_block_seed`. Stated risk in section 7: an item that appears while its source is down at first read is taken in silently (round3-B.md:18; round3-C.md:16).
- **Risk**: Low. Additive; it keeps today's blocking set unchanged.

### Change 8: Inbox source is add-only, non-consuming, and excludes the watcher's own wakes; blocked if no such read exists (from final resolution INV-021, Variants B and C)
- **Source**: final-resolutions.txt:4; round3-A.md:8, :19 (the repo's observer bans `inbox` and `--peek` in every Orca call); round3-B.md:10; `variant-C.md:39` (exclude watcher-originated wakes); `variant-B.md:68` (the self-wake argument).
- **Target**: Base row REQ-A22 (`variant-A.md:41`), inbox half (replace); new CORE row REQ-A34; open questions (append).
- **Rationale**: The owner put the inbox in scope (owner-answers.md:14), so the round 2 consensus row X-006 = B (no inbox source) is void; A and B withdrew it in round 3 (round3-A.md:19, round3-B.md:20). B's argument stays as the reason for the guard: the wake is itself an inbox message, so "the watcher would watch its own output" (`variant-B.md:68`). INV-021 (HIGH) adds that the coordinator's own acknowledgements shrink the inbox and could look like a change (invariant-probe.md:27).
- **Integration point**: Row REQ-A34: the inbox source is add-only (a message removed by acknowledgement is never a change); messages sent from `coord-watch` or `ask-relay` are excluded; the read is non-consuming and sits inside a checked command boundary with its own allowlist tuple. If no non-consuming read exists, the inbox source is recorded as blocked in the runbook and in `engine status`, never built on a consuming read, and never reported as complete (round3-C.md:17). Proof: `tests/coord_watch/test_changes.py::test_inbox_ack_is_not_a_change` and `::test_own_wake_excluded`, plus an allowlist test that refuses any other argv. Open question added (Change 24): does Orca offer a non-consuming inbox read that a checked boundary can allow? Until answered, the inbox source is recorded blocked; while blocked, the coordinator's own `check --wait` remains its inbox wake (`variant-B.md:58`, B's REQ-C02 statement, kept as the fallback text).
- **Risk**: Medium. The build may end with this source blocked; the plan states that outcome openly instead of hiding it.

### Change 9: Self-fault notice after three `not_seeded` ticks (from final resolution INV-022)
- **Source**: final-resolutions.txt:5; round3-B.md:7, :22 (no state file exists to count in; store outside `watch.json`); round3-C.md:18 (persist the episode and notice before sending; retry the unchanged identity).
- **Target**: Base section 2, new CORE row REQ-A35; invariant I1 (`variant-A.md:97`) (append a clause).
- **Rationale**: INV-022 (HIGH): the watcher's own failures are exactly the states in which it sends nothing, and with the in-chat prompt retired the coordinator is silent when the watcher is broken (invariant-probe.md:28).
- **Integration point**: Row REQ-A35: when the coordinator Run is known and three consecutive ticks end `not_seeded`, the watcher sends one fault notice per fault episode. The count, the episode, the notice identity and its acceptance are saved outside `watch.json` (which stays absent) before sending. An unaccepted notice is retried unchanged until accepted, across restarts. Recovery closes the episode. `run_mismatch`, a refused send and a stopped cron cannot send and fall to the start-up health read (Change 12). The notice uses the existing single send template; only its body differs (A's design decision 4, `variant-A.md:49`). Proof: `test_not_seeded_notice_replay_across_restart`, run through `run_tick`, with uncertain-send and recovery cases. I1 gains: "a tick that ends `not_seeded` sends no wake, so the notice keeps the limit of one send per tick per project".
- **Risk**: Medium. Adds a second reason to send through the one template; a counting error could send repeated notices. The per-episode identity and the restart case pin it.

### Change 10: The live line must run the watcher only (from final resolution INV-023, Variant C)
- **Source**: final-resolutions.txt:6; `variant-C.md:62` (`--module coord_watch` runs the watcher and its sweep need without the ask relay); diff-analysis.md:82 (X-007 settled for C); round3-B.md:9, :24 (the relay also writes ledger `asked` events and mirror copies; pin the runbook form).
- **Target**: Base live step 4 (`variant-A.md:63`) (replace); new CORE row REQ-A36; section 6 runbook row (append).
- **Rationale**: INV-023 (HIGH): the reported live line `engine tick --root ...` has no module flag, so it runs every registered module, including the ask relay whose send check is unrun (invariant-probe.md:29). Consensus X-007 = C 3/3 and C-012 = C 3/3 (consensus.tsv:48, :22).
- **Integration point**: Row REQ-A36: the first live step reads the installed line; a line without `--module coord_watch` is replaced by the watcher-only form; every ask-relay send, decision-ledger `asked` event and mirror copy already made is listed (never deleted). The runbook's stage-two form carries `--module coord_watch`. Proof: `crontab -l` shows exactly one engine line containing `--module coord_watch`; `engine status` shows no `asks` attempt after the change; a `tests/engine/test_runbook.py` pin on the stage-two form. Note in the row: removing `asks` from the module registry is the root fix but belongs to issue 1399 (round3-B.md:24).
- **Risk**: Medium. A host crontab edit; rollback is putting back the backed-up line from the coordinator's backup folder (owner-answers.md:18).

### Change 11: Reboot gap accepted as a risk; LC9 pass condition includes the module selection (from final resolution INV-024, Variant C X-012, X-011)
- **Source**: final-resolutions.txt:7 (ACCEPT-RISK); `variant-C.md:65` (the boot writer must keep the module selection); diff-analysis.md:86-87 (X-012 and X-011 settled for C).
- **Target**: Base row REQ-A08 (`variant-A.md:32`), live step 8 (`variant-A.md:67`), section 7 risks (replace and append).
- **Rationale**: The owner retired the prompt and gave the boot line to Coder 725; until that ships a reboot silences the watcher (final-resolutions.txt:7). Consensus X-012 = C 3/3: a boot writer that reinstates the sweep-only line still fails stage-two persistence (consensus.tsv:53; diff-analysis.md:86). X-011 = C 3/3: LC9 cannot sit in a pull request before the restart happens (consensus.tsv:52; diff-analysis.md:87).
- **Integration point**:
  - Section 7 gains an "Accepted risks" list with one entry: "INV-024, accepted: until Coder issue 725 ships, a reboot drops the hand-installed line and nothing wakes the coordinator. Mitigation: the start-up health read (Change 12), because a reboot is when the coordinator session restarts (round3-A.md:25)."
  - REQ-A08 is split: LC4 and LC8 rows go in the pull request that carries the contract correction; LC9 is recorded at the next restart, by the agent that observes it, in its own change.
  - LC9 pass check (step 8) becomes: after boot, `crontab -l` shows the engine line with the workspace or root scope and `--module coord_watch`, and the watcher ends `success`; a sweep-only line fails LC9. The runbook LC9 row text naming this risk is pinned by `tests/engine/test_runbook.py`.
- **Risk**: Low. Documentation and a pin; the risk itself stays open by design.

### Change 12: The coordinator reads engine health at every start or resume (from final resolution INV-028)
- **Source**: final-resolutions.txt:9; round3-C.md:22 (point the reader at the deployed root and state home; failed reads are faults; exclude the retired sender); round3-B.md:34 (a stopped cron shows as a stamp older than 600 s).
- **Target**: Base section 2, new CORE row REQ-A37; section 6 contract row for WC-16 (append).
- **Rationale**: INV-028 (HIGH): every liveness view is a pull view written by the tick that has stopped, and its reader, the in-chat prompt, is retired (invariant-probe.md:34). A start-up read is not a recurring prompt, so the retired prompt stays retired (round3-A.md:29).
- **Integration point**: Row REQ-A37: at each session start or resume, the coordinator reads `engine status` for the recorded deployed root and state home, and reports to the owner an unreadable status or an unhealthy watcher or watcher dependency; retired modules (the ask relay) are excluded. The contract text names this reader. A cron stop between two reads is a recorded residual risk in section 7. Proof: `test_startup_health_uses_deployed_scope`, `test_startup_health_read_failure`, and a contract-text check in `tests/skills/test_worker_contract.py`.
- **Risk**: Low. A contract sentence plus one read; no engine change.

### Part 5: Strengths taken from Variants B and C

### Change 13: Open pull requests read through a separately checked runner; failures mean unknown coverage (from Variant C, X-009)
- **Source**: `variant-C.md:39` (narrow reads, bounded paging, failures mean unknown coverage) and `variant-C.md:48` (pull-request reads need a separately checked runner); diff-analysis.md:84 (X-009 settled for C: the engine allowlist has only Orca and git template fields, no `gh` slot); base-selection.md:170.
- **Target**: Base row REQ-A22 (`variant-A.md:41`), pull-request half (replace, now CORE as REQ-A22); design decision 3 (`variant-A.md:48`) (append a sentence).
- **Rationale**: Consensus X-009 = C 3/3 (consensus.tsv:50). INV-010 (ADDRESSED) confirms page, auth and rate-limit failures must never read as a disappeared item (invariant-probe.md:16).
- **Integration point**: REQ-A22 becomes the pull-request source only: open pull requests of `IronbellyOrg/IronClaude` are their own sweep source file with their own read-only command tuple, run through a separately checked runner, because the engine allowlist has no `gh` slot. Paging is bounded and has a deadline. A failed page, failed authentication, rate limit, timeout or malformed data means unknown coverage, never `row_gone`. No merge, comment or reply rights. Proof: a rejected-command test, a paging test (reordered and missing pages), a partial-source test, and `uv run pytest tests/sweep tests/coord_watch tests/engine -q`. Design decision 3 gains: "the open-pull-request read cannot use the engine allowlist and gets its own checked runner (X-009)".
- **Risk**: Medium. A new external read; its runner is new code and needs its own refusal test.

### Change 14: Replace A's cause paragraph with B's cause chain RC1 to RC7 (from Variant B, C-001, X-002)
- **Source**: `variant-B.md:11-34` (RC1 to RC7 and "Consequence for the liveness file"); base-selection.md:174.
- **Target**: Base section 1, the two bold paragraphs (`variant-A.md:15-17`) (replace, keeping A's last sentence on what `engine status` reports as the bridge to Change 18).
- **Rationale**: Consensus C-001 = B 2/3, X-002 = B 2/3 (consensus.tsv:11, :43): the recorded cause was 14 unread finished workers on the real checkout, not an empty root; issue 1443 targets that cause but never ran live with the watcher. Settled by code per diff-analysis.md:77.
- **Integration point**: Insert B's RC1 to RC7 with their confidence labels, rewritten in A's `<pkg>`-free path style (A writes `src/superclaude/...`). Append one line after RC7: "Since 2026-12-21 the coordinator reports the host seeded by a hand tick (owner-answers.md:17, UNVERIFIED); the seed fix (REQ-A02) is still required because a fresh state folder, or any future reset, meets the same block." Keep A's quiet-tick paragraph's conclusion: quiet ticks move the stamp when the scan is complete (REQ-A03 stays; X-003 settled that no engine test reaches the real quiet branch, diff-analysis.md:78).
- **Risk**: Low. Explanatory text; the requirements do not depend on its wording.

### Change 15: Pin the built wake format and delivery as regression tests; never reset durable state (from Variant C, C-013, U-020, U-024)
- **Source**: `variant-C.md:21-27` (REQ-C03 to C06), `variant-C.md:90` ("Never reset these to make health green"); base-selection.md:172-173.
- **Target**: Base section 5 test plan (append); section 7 invariants (append I7).
- **Rationale**: Consensus C-013 = A 2/3 (consensus.tsv:23): delivery is built and stays in code, so C's rules are kept as regression pins, not new requirements (invariant-probe.md:9, INV-003 ADDRESSED; :21, INV-015 ADDRESSED). Never resetting state is now required by INV-001 and INV-026 as well (final-resolutions.txt:1, :8).
- **Integration point**: Section 5 gains a "Regression pins" bullet: wake subject and first body line, payload version 1 fields, event id, save-before-send, crash before and after each write and send, refusal and uncertainty handling, 50-obligation bound; each pinned by an existing or new test in `tests/coord_watch`. New invariant I7: "No step resets `watch.json`, the pending slot or retained obligations to make health green."
- **Risk**: Low. Tests of built behaviour.

### Change 16: Correct the stale runbook and guide sentences (from Variant B, C-007, X-008, C-006)
- **Source**: `variant-B.md:103` (runbook :96 decision-bootstrap sentence; runbook :100 "while it reports `success`"); `variant-B.md:47` (REQ-B06, assertion in `tests/engine/test_runbook.py`); diff-analysis.md:83 (X-008 settled for B and C).
- **Target**: Base section 6 runbook row (`variant-A.md:85`) and REQ-A07 (`variant-A.md:31`) (append); base boundary bullet on the bootstrap wake (`variant-A.md:108`) (replace).
- **Rationale**: Consensus C-007 = B 3/3, X-008 = B 2/3, C-006 = MERGE 3/3 (consensus.tsv:17, :49, :16). The first seed sends no decision bootstrap since issue 989; the runbook still promises one.
- **Integration point**: Section 6 runbook row gains: remove the decision-bootstrap sentence at runbook :96; at runbook :100 replace "while it reports `success`" with B's text, marked UNVERIFIED for the host (`variant-B.md:103`). REQ-A07's proof gains B's assertion in `tests/engine/test_runbook.py` (one X-006 answer, no bootstrap promise), next to A's `rg` check. Replace A's boundary bullet at `variant-A.md:108` with: "A first seed sends nothing (issue 989); the host build must include issue 989, checked in step 0."
- **Risk**: Low. Documentation plus one pin.

### Change 17: Meet REQ-1347003 with a real WC-16 correction in the cutover-record pull request (all variants, C-005, X-010)
- **Source**: `variant-A.md:87` (A's resolution), `variant-B.md:70`, `variant-C.md:86`; base-selection.md:179.
- **Target**: Base section 6, the paragraph "The REQ-1347003 same-pull-request tension" (`variant-A.md:87`) (replace).
- **Rationale**: Consensus C-005 = MERGE 3/3 and X-010 = A 2/3 (consensus.tsv:15, :51). The cutover itself is now reported done by the coordinator (owner-answers.md:18, :21), so the pull request that matters is the one that records the cutover.
- **Integration point**: Rewrite the paragraph: the pull request that records LC4 and LC8 in the runbook also carries the real WC-16 corrections (REQ-A06, the no-change rule REQ-A21, the start-up read REQ-A37). A cosmetic re-landing is never used. Restating the issue box is a GitHub write that needs the owner's go; one issue comment after that go says how the box was met. The open question "may acceptance credit PR 1358?" stays (round3-A.md:46).
- **Risk**: Low.

### Part 6: Liveness and the no-change printing rule

### Change 18: Liveness is a view derived from `state.json`, shown by `engine status`, with one row per project (from Variant A REQ-A20, Variant B, debate on C-003 and INV-028)
- **Source**: `variant-A.md:39` (REQ-A20) and `:47` (design decision 2); `variant-B.md:60` (REQ-C04, `engine status --workspace` rows); diff-analysis.md:79-80 (X-004, X-005 settled); round3-A.md:37, :42-43; round3-B.md:48, :53; round3-C.md:26; round2-B.md:77; invariant-probe.md:24 (INV-018, MEDIUM).
- **Target**: Base row REQ-A20 (now CORE) and design decision 2 (replace); new CORE row REQ-A38.
- **Rationale, the debate's exact final position**:
  - No separate liveness file that holds its own health facts. A second file repeats `state.json`, which already holds `started_at`, `finished_at` and `status` for every attempt (diff-analysis.md:80; consensus X-005 = A 2/3, consensus.tsv:46).
  - The owner's scope includes the coordinator's "liveness" item (owner-answers.md:14). In round 3, A conceded X-005 "to C's derived liveness view ... It is written from `state.json`, never as a second source of health truth, and INV-028 names its reader" (round3-A.md:37). C kept "derived liveness reporting. Writing that view never advances complete-scan health" (round3-C.md:26). B's last stated position is "No second file; show state.json facts in text view" (round2-B.md:77); in round 3 it disputes only a file that moves the health stamp (round3-B.md:53). All three agree: only a complete scan moves `last_complete_scan_at`.
  - Heartbeat: no resolution line adds one. The INV-028 resolution adds a reader (the start-up read, Change 12), not an engine heartbeat, and records a cron stop between reads as an accepted residual risk (final-resolutions.txt:9). So the engine records no new heartbeat.
  - The JSON view of `engine status` already holds the attempt times; only the text view omits them (diff-analysis.md:79).
  - Whether the derived view must also be saved to disk as a file, to match the coordinator's wording "a liveness file", is not settled by any resolution line. The merge follows the default "no separate file" and lists this as an open question (Change 24).
- **Integration point**:
  - REQ-A20 (CORE): `engine status` text view adds, per module, `last_attempt_finished_at`, its age, and `attempt_running_since` when `status` is `running`, read from `state.json`. `healthy` keeps its meaning. No writer other than the existing state writer. Proof as in A (degraded recent attempt, killed attempt left `running`, no record), `uv run pytest tests/engine -q`.
  - REQ-A38 (CORE, from B): `engine status --workspace <folder>` prints one read-only row per project. A workspace with zero ready projects prints a fault, never an empty table that reads as all clear (INV-018). A project without a coordinator Run shows `run_mismatch` as today; an "expected absence" marker waits for a stored field that records proven absence (INV-008; A and B conceded this in round 3, round3-A.md:42, round3-B.md:48). Proof: new tests in `tests/engine/test_cli.py` for one project, many projects and zero projects.
  - Design decision 2 is rewritten with the position above and keeps A's rejection of a second source of truth.
- **Risk**: Low. Display changes on a read-only command.

### Change 19: The no-change printing rule goes into WC-16, with escalations and unanswered questions kept visible (from Variant A REQ-A21, Variant C, C-018, INV-022)
- **Source**: `variant-A.md:40` (REQ-A21); `variant-C.md:41` ("Safety escalations and unanswered questions remain visible"); round2-C.md:25 (persistent unanswered questions must not repeat unchanged chatter); consensus C-018 = MERGE 3/3 (consensus.tsv:28); invariant-probe.md:28 (INV-022).
- **Target**: Base row REQ-A21 (now CORE) (replace); section 6 contract row (`variant-A.md:82`) (replace the CONDITIONAL clause).
- **Rationale**: The owner's scope includes "a written no-change printing rule; a quiet chat" (owner-answers.md:14). INV-022 showed a bare "print nothing" rule can hide the watcher's own faults (invariant-probe.md:28).
- **Integration point**: REQ-A21 text: "On a wake whose sweep report shows no actionable change, the coordinator prints nothing in chat and ends its turn; it still records receipt and handling of the event and acknowledges it. A safety escalation (a watcher fault notice, REQ-A35; an unhealthy or unreadable start-up health read, REQ-A37) and a newly unanswered question stay visible. An unanswered question that has not changed is not printed again." Pinned in `_WC16_SENTENCES`; proof `uv run pytest tests/skills/test_worker_contract.py -q`, plus a live no-change-chat check recorded in the runbook (`variant-C.md:41`).
- **Risk**: Low. Contract text with a parity test; the risk is wording drift between the contract and the design file, which the parity test catches.

### Part 7: Base structure kept, live steps updated

Kept from A unchanged in form (base-selection.md:156-162): the requirement tables with an acceptance proof per row; REQ-A03, REQ-A04, REQ-A05, REQ-A06, REQ-A07 and REQ-A09 (chain-map rows, REQ-1347004); the live-step table with gate, pass check and rollback; invariants I1 to I5 (I2 rewritten by Change 3, I1 extended by Change 9); the boundary list; design decisions 3 to 6 (decision 3 extended by Change 13).

### Change 20: "Watch open questions" keeps the one change-only decision display (from Variant A REQ-A23, C-009)
- **Source**: `variant-A.md:42` (REQ-A23) and `:117` (open question 5); `variant-C.md:37` (reconcile with the mute, no second relay); consensus C-009 = A 2/3 (consensus.tsv:19).
- **Target**: Base row REQ-A23 (now CORE) (replace the "needs its own owner ruling" sentence).
- **Rationale**: The owner put "watching open questions" in scope (owner-answers.md:14) but no quoted owner word asks to undo issue 989's mute. The debate kept `superclaude asks outstanding --if-changed` as the single change-only decision display (base-selection.md:162).
- **Integration point**: REQ-A23 text: "Watching open questions is met by `superclaude asks outstanding --if-changed` as the single change-only decision display, by NR-1's wake on a new row that carries an ask (REQ-A31), and by the no-change rule keeping newly unanswered questions visible (REQ-A21). The watcher does not unmute decision wakes, and no second question relay is added." Proof unchanged: the decision-silence tests stay green. Delete A's open question 5.
- **Risk**: Low. If the coordinator meant unmuting, that is a reversal of issue 989 and stays rejected until the owner says so in words.

### Change 21: Update the live-step table for what the owner answers made true (from Variant A section 4, owner answers, INV-023, INV-024)
- **Source**: `variant-A.md:53-69`; owner-answers.md:15-21, :28; round3-A.md:44 and round3-B.md:49 (step 0 also checks issues 989, 1443, PR 1563 and the installed module set); `variant-B.md:49` (LC4 evidence is `received` then `handled`); invariant-probe.md:15 (INV-009).
- **Target**: Base section 4 table and its intro (`variant-A.md:55-69`) (restructure, keeping the five columns).
- **Rationale**: The coordinator reports steps (b) and (c) done; "LC4 and LC8 runbook rows still have to be written from real evidence" (owner-answers.md:28). INV-009 (MEDIUM): a green status after a hand tick does not prove the cron line works, and the reported line is quoted without the `ORCA_CLI_COMMAND` prefix (invariant-probe.md:15).
- **Integration point**: Intro gains: "Steps marked REPORTED DONE were carried out by the coordinator on 2026-12-21 (UNVERIFIED here); for them this specification asks only a verification record: date, exact command, quoted output." Rows:
  - 0 Build check: help lists `--workspace`; the build includes issues 989 and 1443 and PR 1563; the installed line's module set is read. Gate: read-only. Rollback: none.
  - 1 Coder issue 725: external dependency (Change 2). No action here.
  - 2 D-1: acceptance record (Change 4). Gate: read-only. Not a gate for any later step.
  - 3 Run check: exactly one `COORD-IronClaude` Run. Gate: read-only.
  - 4 Stage-two line, REPORTED DONE (decision (b)). Verification record plus the INV-023 correction: read `crontab -l`; the line must carry `ORCA_CLI_COMMAND` and `--module coord_watch`; replace it if not (Change 10). Gate: decision (b) answered yes; the coordinator, who installed the line, makes the replacement; no agent of this specification touches the crontab. Pass check: one engine line with `--module coord_watch`; cron-origin ticks (from the cron log, not a hand tick) end `coord_watch` `success`; no `asks` attempt after the change. Rollback: restore the line from the coordinator's backup in `/home/coder/.local/state/superclaude/engine/stage2-20261221/` (owner-answers.md:18).
  - 5 LC3 on the installed line: quiet ticks keep one fingerprint over 30 minutes. Gate: covered by (b).
  - 6 LC4, REPORTED DONE (first wake msg_a18fd77f4b1d, owner-answers.md:17). Verification record: the event id with `received` and `handled` from the coordinator's records.
  - 7 LC8, REPORTED DONE (decision (c), cron 7fb6a11c retired, owner-answers.md:21). Verification record: the coordinator re-reads its scheduled tasks and none is left. I5 ("LC8 never before LC4") is checked against the two recorded times; if retirement came first, the record says so plainly and points to the accepted risk INV-024 and the start-up read (Changes 11 and 12).
  - 8 LC9: as rewritten by Change 11 (module selection must survive boot; recorded at the next restart, never forced for this specification).
  - Keep A's sentence on X-006 (`variant-A.md:69`).
- **Risk**: Medium. Turning planned steps into records can hide a step that was never really done; the "quoted output" rule and the UNVERIFIED marker guard against that.

### Change 22: Update the test and verification plan (from Variant A section 5, Variants B and C)
- **Source**: `variant-A.md:71-76`; `variant-B.md:95` (each new test must fail before its change); `variant-C.md:75` (1800 s boundary, absent report, incomplete coverage, failed latest write); consensus C-015 = MERGE 3/3 (consensus.tsv:25).
- **Target**: Base section 5 (replace the bullets, keep the order rule).
- **Integration point**: Suites in order, each must pass before the next: `uv run pytest tests/coord_watch -q`, `uv run pytest tests/engine -q`, `uv run pytest tests/sweep -q` (now CORE), `uv run pytest tests/skills/test_worker_contract.py -q`. New tests: REQ-A02 (Change 3), REQ-A03, REQ-A05, REQ-A20, REQ-A22 (Change 13), REQ-A30 to REQ-A38 (Changes 4 to 12 and 18), REQ-A21 contract pin, runbook pins in `tests/engine/test_runbook.py` (Changes 10, 11, 16). Each new test must fail before its change. REQ-A03 also covers the 1800 s boundary, an absent report, incomplete coverage and a failed latest write. Live records: D-1, step 0, step 4, LC3, LC4, LC8, LC9, the no-change chat check. Keep A's rule that no test starts a real send.
- **Risk**: Low.

### Change 23: Record the twelve MEDIUM unaddressed probe findings in section 7 (from the invariant probe)
- **Source**: invariant-probe.md:8, :10, :11, :13, :14, :15, :17, :19, :23, :24, :25, :33.
- **Target**: Base section 7 "Guard conditions and boundaries" (`variant-A.md:103-109`) (append a table).
- **Rationale**: Twelve MEDIUM rows stayed UNADDRESSED (invariant-probe.md:40). Five are handled by changes above; the rest are recorded as known risks so the merged file does not silently drop them. No new requirement is invented for them.
- **Integration point**: A table "Probe findings and where they are handled":
  - INV-002 state home and root key may differ between hand, cron and workspace ticks: recorded risk; D-1 records the state folder it read.
  - INV-004 a pending event that can never be accepted blocks newer facts: recorded risk; partly reduced by the size bound (Change 6).
  - INV-005 D-1 may read a hand-tick `latest.json`: handled by Change 4.
  - INV-007 the seed fix needs a named predicate: handled by Change 3.
  - INV-008 `run_mismatch` detail is not stored: handled by Change 18 (marker deferred).
  - INV-009 hand and cron environments differ: handled by Change 21 step 4.
  - INV-011 the 600 s health limit against a 300 s cadence flaps on one degraded cycle: recorded risk; REQ-A20 shows the attempt facts beside `healthy`.
  - INV-013 per-project budget on a workspace line may push a project past 600 s: recorded risk; measure the scan time before any move to a workspace line (A's own note that it is unmeasured, `variant-A.md:105`).
  - INV-017 a scan with zero Runs seeds an empty baseline: recorded risk.
  - INV-018 zero ready projects reads as all clear: handled by Change 18.
  - INV-019 a second `COORD-IronClaude` Run makes every tick `run_mismatch`: recorded risk; the start-up read (Change 12) reports the unhealthy watcher.
  - INV-027 the Coder change is another repository's work: handled by Change 2.
- **Risk**: Low. Documentation only.

### Change 24: Rewrite the open questions (from Variant A section 8, debate)
- **Source**: `variant-A.md:111-119`; round3-A.md:46; `variant-B.md:130`; `variant-C.md:102`.
- **Target**: Base section 8 (replace).
- **Integration point**: Delete A's questions 1 to 6 (answered by the owner, by Change 3, or moved to Change 25). New list:
  1. Does Orca offer a non-consuming inbox read that a checked command boundary can allow? If not, the inbox source is recorded blocked (Change 8).
  2. How do Coder issue 725 and Coder pull request #634 relate, and does the shipped boot writer keep `--module coord_watch` (Changes 2 and 11)?
  3. May acceptance of REQ-1347003 credit PR 1358 (Change 17)?
  4. Should any project besides the coordinator's run the watcher on a workspace line?
  5. Must the liveness view also be saved as a file to match the coordinator's wording (Change 18)? Default: no separate file.
  6. Does the installed host build hold issues 989 and 1443 and PR 1563? Step 0 answers it.
  7. Which follow-up items do the relayed answers "5. yes, join the issue", "6. yes", "7. Yes retire it" refer to (Change 25)?
- **Risk**: Low.

### Part 8: Scope to confirm (2026-12-03 additions)

### Change 25: A separate "Scope to confirm" section for the 2026-12-03 owner additions (from the owner answers, Variants A, B, C)
- **Source**: owner-answers.md:10 (relayed follow-up words); `variant-A.md:13` and `:118`; `variant-B.md:131`; `variant-C.md:103`; seed-brief.md:60.
- **Target**: Base, new section 9 "Scope to confirm", placed after section 8 (insert); base scope bullet at `variant-A.md:13` (replace with a pointer).
- **Rationale**: The coordinator relayed "Follow-up list: '5. yes, join the issue', '6. yes', '7. Yes retire it'" (owner-answers.md:10). That follow-up list was not shown to the brainstorm, so which items 5, 6 and 7 name is UNVERIFIED. All three variants kept the 2026-12-03 additions out of CORE pending an explicit scope answer (`variant-A.md:118`, `variant-B.md:131`, `variant-C.md:103`).
- **Integration point**: Section 9 lists the four additions as planned work, each with the default "planned as the last phase, optional until the coordinator confirms the mapping":
  1. A merged-pull-request check.
  2. A claim-without-worktree check.
  3. Terminal-read timeouts (follow-up FU-9).
  4. Dropping the implement-finished watcher.
  The section quotes the relayed words above and states plainly that the mapping of items 5, 6 and 7 to these four additions is not known. No requirement rows, tests or live steps are written for them until the coordinator confirms the mapping. The merge executor must not guess the mapping.
- **Risk**: Low. Holds scope open without inventing it.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base or Rejected Approach | Rationale for the merged position |
|------------|-------------------|---------------------------|
| X-005, C-003 | Variant C's separate atomic liveness file (`variant-C.md:41`) as its own record of health | A second file repeats `state.json` (diff-analysis.md:80; consensus X-005 = A 2/3, consensus.tsv:46). The debate's final position is a view derived from `state.json` that never moves the health stamp (round3-A.md:37, round3-B.md:53, round3-C.md:26). Change 18. |
| X-005 | A liveness file that refreshes `last_complete_scan_at` | All three reject it: only a complete scan moves the stamp (round3-A.md:43, round3-B.md:53, round3-C.md:26). |
| X-001 | A's REQ-A02 rule: seed past rows unread on two observations at least the hysteresis floor apart (`variant-A.md:26`), that is, loosening the completeness guard | Two unchanged unread observations do not prove a worker ended (round3-A.md:27); A conceded the branch (round3-A.md:38). The fix is INV-026's named predicate (final-resolutions.txt:8). Change 3. |
| X-001 | Waiting for an owner ruling before any seed fix (A's design decision 1, `variant-A.md:46`) | Overtaken: "Design the fix for the seeding block into the plan ... and add a test" (owner-answers.md:19). |
| C-010 | A second send template for pull requests, inbox or fault notices | A's design decision 4, "One send template, forever" (`variant-A.md:49`), kept by base-selection.md:162. New kinds change the body, not the command. |
| C-008, C-009 | Re-enabling decision wakes so WC-16 or "watch open questions" becomes true | Reverses issue 989 without the owner's words (`variant-A.md:50`; consensus C-008 = A 3/3, C-009 = A 2/3, consensus.tsv:18-19). Change 20. |
| S-006 | Variant B's omission of REQ-1347004 (chain-map rows) | Consensus S-006 = A 3/3 (consensus.tsv:35); REQ-A09 stays. |
| S-002 | Variant C's prose-only requirement form (`variant-C.md:17-41`) | Base-selection.md:181 "Not taken: ... its prose-only requirement form (S-002)"; every row keeps an acceptance proof. |
| X-006 | Variant B's "no inbox source" (`variant-B.md:58`, `:68`) | The owner put the inbox in scope (owner-answers.md:14); A and B withdrew X-006 (round3-A.md:19, round3-B.md:20). B's self-wake argument is kept as the reason for the exclusion rule. Change 8. |
| INV-016 | A count-only payload cap of the first 50 changes (round3-A.md:52) | Fifty changes is not a size limit and a sort-order cut hides urgent changes (round3-B.md:6, round3-C.md:7). Change 6. |
| INV-026 | A's live seed proof "a cron-origin tick in the cron log recording coord_watch seeded" (round3-A.md:58) | Cannot happen on a host that is already seeded without resetting state, which is forbidden (round3-B.md:28). Proof is offline replay plus cron-origin `success` (Change 3). |

Also not taken, outside the strengths table: Variant B's bounded cause list in the `not_seeded` payload (REQ-B02, `variant-B.md:43`). The worker keeps no module payload in `state.json` (invariant-probe.md:14), and the fault notice (Change 9) plus D-1 (Change 4) cover the need. Recorded here, not counted as a separate rejected row.

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A conditional mention left behind contradicts CORE | Restore base section 1 scope bullets and section 2 headings |
| 2 | Low | Coder work wrongly planned here | Restore base step 1 text |
| 3 | High | Seed predicate too wide seeds over a live unread worker, or too narrow keeps `not_seeded` | Restore base REQ-A01/A02 text and I2; keep owner-answers.md:19 as an open item |
| 4 | Medium | Hand and cron ticks keep scanning different Run sets | Remove REQ-A30; keep D-1 as A's read-only step |
| 5 | Medium | Noise stays, or a stuck worker is hidden past 600 s | Remove REQ-A31 and I6 |
| 6 | Medium | Payload still too large, or urgent change cut | Remove REQ-A32 and its boundary lines |
| 7 | Low | A source outage blocks the first seed again | Remove REQ-A33 |
| 8 | Medium | Inbox loop or a consuming read | Remove REQ-A34; inbox stays out with B's fallback text |
| 9 | Medium | Repeated or missing fault notices | Remove REQ-A35 and the I1 clause |
| 10 | Medium | Ask relay keeps sending from the live line | Remove REQ-A36; restore base step 4 |
| 11 | Low | LC9 passes on a sweep-only line | Restore base REQ-A08 and step 8 |
| 12 | Low | Dead watcher goes unnoticed after a reboot | Remove REQ-A37 |
| 13 | Medium | Pull-request read slips past a checked boundary | Restore base REQ-A22 pull-request text |
| 14 | Low | Cause text and requirements disagree | Restore base section 1 paragraphs |
| 15 | Low | Built delivery loses a pin | Remove the regression-pin bullet and I7 |
| 16 | Low | Runbook keeps a stale promise | Restore base section 6 runbook row |
| 17 | Low | REQ-1347003 met only cosmetically | Restore base paragraph at `variant-A.md:87` |
| 18 | Low | Liveness view disagrees with `state.json` | Restore base REQ-A20; remove REQ-A38 |
| 19 | Low | Chat silence hides a fault notice | Restore base REQ-A21 sentence |
| 20 | Low | Decision mute undone by wording | Restore base REQ-A23 |
| 21 | Medium | A reported step is recorded as done without evidence | Restore base section 4 table |
| 22 | Low | New tests unordered or missing | Restore base section 5 |
| 23 | Low | A probe finding dropped | Remove the appended table |
| 24 | Low | An answered question reopened | Restore base section 8 |
| 25 | Low | 2026-12-03 additions guessed into CORE | Remove section 9; restore base scope bullet |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-21T19:33:28Z
