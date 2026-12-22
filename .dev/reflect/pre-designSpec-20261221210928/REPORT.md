```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.89
citations_total: 330
citations_revalidated: 330
citations_dropped: 1
citations_inferred: 6
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the second review of the plan for issue 1347 (Sweep Engine stage 2). The first plan failed its review and was written again; this report reviews the rewritten plan against the same design spec. Two reviewers with different strengths read it, a debate settled their disagreements, and a separate pass re-read every cited line.
What each answer does: The rewritten plan still fails (5 blocking findings, 8 medium, 6 notes). Yes, repair it: the workflow's repair step fixes the five blocking findings on a copy and places a new package, then re-reviews it. No, keep it as is: `/sc:implement` would build a plan whose Task 5 test run cannot pass and whose Task 4 and Task 7 rules contradict the code. Nothing here asks the owner to decide a product question.
Risks: The first blocking finding class (Task 4 marker rule) and the third (Task 7 sentence) came from one reviewer each, and the Task 7 grade was adjudicated by the orchestrator after the advocates split. The consequences of the held-record and marker findings were read in the code, not run.

# Reflect report: second pre-review of TASK-WF-designSpec-20261221-210348

- **Mode and tier**: UC-1 (pre-execution), Tier 2 (the parsed-sparse coverage pre-filter forbids a Tier 1 stop; rule 4, three domains). Reviewers: reviewer 1 analyzer lens (haiku class), reviewer 2 qa lens (opus class); the panel could not resolve (rule D4), so the legacy rotation ran. Calibrator: sonnet class (`calibrator_diversity: full`). Vendor diversity: single (warn only).
- **Plan**: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/TASK-WF-designSpec-20261221-210348.md` (7 phases, 15 tasks), the regenerated package that superseded `.dev/tasks/archive/TASK-WF-designSpec-20261221-200046/`. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/source.md`.
- **Verdict**: FAIL. `finding_counts: {blocking: 5, medium: 8, note: 6}`.
- **Calibrated confidence**: reviewer 1 0.85 (self 0.91), reviewer 2 0.89 (self 0.80). Tier 1 card 0.61.
- **Merge**: adversarial (`adversarial/merged-verdict.yaml`), convergence 0.952 (20 of 21 diff points), base reviewer 2 (0.912098 against 0.711666).
- **Input drift**: none (46 of 46 input files unchanged at Wave 5).
- **Status**: `partial`, because the evidence validator dropped 1 cite (see Grounding Gaps). All 330 citations (283 file:line cites in the findings and 47 inferred-requirement rows) were re-read, stricter than the 20-citation sampling threshold, so the policy is recorded as `full_reread`.

## Coverage (UC-1)

- Parsed requirement ids: 4 of 4 mapped (`coverage_pct: 1.0`): REQ-1347001 to REQ-1347004.
- Union (parsed plus inferred): `coverage_pct_union: 0.7255` over 51 rows, `coverage_degraded: parsed-sparse` (47 inferred against 4 parsed). The unmapped union rows are mostly design section headings; see "Report coverage notes" for the Revision 1 section, which has only three matrix rows.

## Inferred requirements (Pass 2)

All 47 rows were validated: each quote was found at its cited `source.md` line (0 dropped). 33 rows map to a task by word containment (ratio at least 0.6); the rest are unmapped.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The seeding block must be fixed with a test. | source.md:13 | matched Task 3 (containment, 0.75) |
| INF-002 | The design treats them as claims to record and re-check, never as proof. | source.md:19 | unmapped (best ratio 0.56) |
| INF-003 | The only new reads are two sweep sources (open pull requests, the coordinator Run's inbox) and th... | source.md:41 | matched Task 9 (containment, 0.6) |
| INF-004 | 3.0 Corrections to the merged requirements found while grounding | source.md:54 | unmapped (best ratio 0.2) |
| INF-005 | / K-1 / MR-21 and MR-22: the ask relay is "retired"; the live line must be watcher-only (`--modul... | source.md:58 | matched Task 15 (containment, 0.74) |
| INF-006 | 3.1 Seed completeness (MR-01, MR-02, MR-15, MR-18) | source.md:63 | unmapped (best ratio 0.43) |
| INF-007 | For a dispatch in `ended` the contract-unreadable note and any contract-source reason are waived ... | source.md:69 | matched Task 3 (containment, 0.84) |
| INF-008 | It must NOT reuse `cleaned`: a `cleaned` row has class, rule and result ignored when compared (`C... | source.md:70 | matched Task 3 (containment, 0.83) |
| INF-009 | If it does not, the sweep module adds one source note in `sweep/` (own file, tests in `tests/swee... | source.md:71 | matched Task 11 (containment, 0.92) |
| INF-010 | The dry seed (MR-02 proof) is a test-side helper that feeds a copy of a cron-origin `latest.json`... | source.md:72 | matched Task 3 (containment, 0.91) |
| INF-011 | Blast radius (codegraph callers, graph rows checked by Read above): one production caller `run_ti... | source.md:73 | unmapped (best ratio 0.4) |
| INF-012 | A source whose first complete read comes after the seed joins the baseline silently; a failed or ... | source.md:74 | matched Task 4 (containment, 1.0) |
| INF-013 | 3.2 Watcher noise: grace hold for new rows (MR-16, NR-1) | source.md:78 | unmapped (best ratio 0.44) |
| INF-014 | row still "could not determine" and `at - epoch(held_at) >= GRACE_S`: announce `new_row` once (a ... | source.md:93 | matched Task 5 (containment, 0.88) |
| INF-015 | row absent from the observation: drop the record silently (never announced, so no `row_gone`). | source.md:95 | matched Task 5 (containment, 0.89) |
| INF-016 | `held_at` is bookkeeping: not in `FINGERPRINT_FIELDS` (`observation.py:65-72`), never compared, p... | source.md:97 | matched Task 5 (containment, 0.77) |
| INF-017 | Interaction checks the plan must keep.** `unread_ticks` and `stuck_partial` bookkeeping (`changes... | source.md:99 | unmapped (best ratio 0.58) |
| INF-018 | 3.3 Wire size and priority (MR-17) | source.md:101 | unmapped (best ratio 0.2) |
| INF-019 | 3.4 Failure isolation and the self-fault notice (MR-18, MR-20) | source.md:107 | unmapped (best ratio 0.25) |
| INF-020 | Design.** A small file `<state_dir>/fault.json` (watcher state folder, never `watch.json`, which ... | source.md:111 | matched Task 7 (containment, 0.87) |
| INF-021 | 3.5 New sweep sources: open pull requests and the coordinator inbox (MR-13, MR-14, MR-18, MR-19) | source.md:113 | unmapped (best ratio 0.54) |
| INF-022 | Open pull requests.** New file `src/superclaude/cli/sweep/pr_source.py` with its own read-only ar... | source.md:119 | matched Task 10 (containment, 0.81) |
| INF-023 | Title and branch are display text and never compared, so a push or a comment never wakes. | source.md:120 | matched Task 11 (containment, 1.0) |
| INF-024 | Paging and failure.** At most 3 pages of 100 and a per-call deadline from the sweep's time budget... | source.md:121 | matched Task 11 (containment, 0.77) |
| INF-025 | Rows `inbox:<message id>`, add-only: a message leaving the inbox by acknowledgement is never a ch... | source.md:122 | matched Task 12 (containment, 0.95) |
| INF-026 | Watcher.** `coord_watch/policy.py` grows by read templates only, never a second send. | source.md:124 | matched Task 7 (containment, 0.8) |
| INF-027 | 3.6 `engine status`: liveness view and workspace rows (MR-11, MR-23) | source.md:126 | unmapped (best ratio 0.56) |
| INF-028 | A workspace with zero ready projects prints a fault and exits nonzero, never an empty table. | source.md:130 | matched Task 9 (containment, 1.0) |
| INF-029 | 3.7 Coordinator start-up health read (MR-22) | source.md:132 | matched Task 7 (containment, 0.71) |
| INF-030 | Per K-1 the `asks` module is NOT excluded from this read unless the owner decides the ask relay i... | source.md:134 | unmapped (best ratio 0.55) |
| INF-031 | 3.8 Contract and documents (MR-03 to MR-10, MR-12, MR-21, MR-22) | source.md:136 | unmapped (best ratio 0.38) |
| INF-032 | Coordinator loop`) and its parity file `docs/designs/orchestrator-mode.md`; the pinned sentences ... | source.md:138 | matched Task 13 (containment, 0.78) |
| INF-033 | Sync.** The contract lives under `src/superclaude/core/`: edit there only, never the installed or... | source.md:139 | matched Task 13 (containment, 0.7) |
| INF-034 | The row records "reported by the coordinator" unless the writing agent reads the inbox or ledger ... | source.md:143 | unmapped (best ratio 0.5) |
| INF-035 | Order rule: LC8 is never recorded before LC4 passes (the coordinator would otherwise have no wake). | source.md:173 | matched Task 15 (containment, 0.82) |
| INF-036 | Rules: each new test must fail before its change and pass after (the plan records both runs); no ... | source.md:177 | matched Task 1 (containment, 0.74) |
| INF-037 | / MR-18 sources / `test_late_source_seeds_silently`, `test_source_failure_does_not_block_seed`, a... | source.md:183 | matched Task 4 (containment, 0.82) |
| INF-038 | / MR-13, MR-19 sources / a rejected-command test per new tuple, paging (reordered, missing pages)... | source.md:187 | matched Task 12 (containment, 0.63) |
| INF-039 | I5: LC8 is never recorded before LC4; the watcher's durable state is never reset to turn health g... | source.md:223 | matched Task 13 (containment, 0.62) |
| INF-040 | I7: a source that cannot be read is unknown coverage, never "item disappeared", and never blocks ... | source.md:225 | matched Task 11 (containment, 0.75) |
| INF-041 | / Q-D1 / Does MR-16's "a new row that carries an ask wakes at once" mean the watcher must announc... | source.md:239 | matched Task 5 (containment, 0.71) |
| INF-042 | / Q-D2 / The live engine line: no `--module` flag (sweep, asks and coord_watch run) or `--module ... | source.md:240 | matched Task 15 (containment, 0.81) |
| INF-043 | Is that the coordinator's wake-prompt check? / Yes: a push or a comment never wakes / More fields... | source.md:244 | unmapped (best ratio 0.44) |
| INF-044 | / MR-18 source failure never blocks seed / 3.1 item 6 / `coord_watch/changes.py`, `observation.py... | source.md:270 | matched Task 4 (containment, 0.79) |
| INF-045 | A result with exactly that many rows is recorded as unscanned (unknown coverage), never as pull r... | source.md:292 | matched Task 11 (containment, 1.0) |
| INF-046 | `discover.py` 118-123, 189-212), and a test shows a planted `orca` is never run. | source.md:302 | matched Task 9 (containment, 1.0) |
| INF-047 | The watcher never deletes or resets `watch.json` or `fault.json` to turn health green (second hal... | source.md:303 | matched Task 7 (containment, 0.93) |

Postscript: no inferred row was dropped, so `coverage_pct_union`, `unmapped_requirements_union` and `S_dev_density` were not recomputed.

## Findings

### F1. Task 4 marker rule cannot be computed and is wrong for an empty old baseline

<!-- Source: Q4 (variant 2, Medium, regraded) + A1 (variant 1, Blocking (Decision)) + INV-001 (probe, Medium); consensus M-B1 -->
- id: F1
- source ids: Q4, A1, INV-001 (consensus M-B1, diff point C-001)
- grade: Blocking (Decision)
- claim: Task 4 says `row_gone` for a row needs "that source" scanned complete (plan:95) and that the upgrade marker is set "for every source present in the stored baseline" (plan:99). But a `Row` and a baseline record carry no source field, and the payload source names ('orca worker-list', 'contract <dispatch>', 'transcript ...') do not map to row ids. So the rule cannot be computed as written. It is also wrong in the empty case: an old watcher can have finished its first scan with no rows, or with no worker rows, so "sources present in the stored baseline" is empty and the first real worker row after the upgrade joins silently, which contradicts the task's own requirement to announce a genuinely new worker on that first tick. A third cause (INV-001): `_seed` builds its `Detection` with no `sources`, and the test helper `seeded()` and a bare `DetectorState()` build seeded states with an empty mapping. If nothing sets the worker marker at seed, at load or in `detect`, the first new worker row after every fresh seed is silenced, and every immediate `new_row` test fails at Task 4 time. That breaks Task 4's own line "no existing test edited except to add the new default" (plan:104). The stand-in also lists no sources at all on a complete scan (`fake_modules.py:305-309`), so a new `Observation` field defaulting to empty would block `row_gone` for worker rows unless the executor invents a mapping.
- evidence:
  - `plan:95`, `plan:99`, `plan:95-102`, `plan:104`
  - `source.md:306`
  - `observation.py:78-127` (Row and Observation have no source field)
  - `changes.py:196-201`, `changes.py:195-217`, `changes.py:173-218` (`_seed` returns a Detection without sources and can store an empty baseline)
  - `state.py:35-48`
  - `tests/engine/fake_modules.py:305-309`
  - `tests/coord_watch/test_changes.py:62-65` (`seeded()` builds `DetectorState(baseline=base, seeded=True)`), `tests/coord_watch/test_changes.py:84-93` (a new row after `seeded()` must be `new_row`)
  - Calibrator check on A1: supported for the empty baseline (`changes.py:195-218` seeds an empty baseline); the "only another row kind" variant depends on a source-to-row mapping the plan does not state. Calibrator check on Q4: unverified (observation.py and fake_modules.py not opened by the calibrator). Runtime effect read, not run, UNVERIFIED.
- why it matters: The upgrade rule that stops a flood of false "new row" announcements after an upgrade (first-review F13) cannot be carried out as written. A literal implementation could silence `row_gone` for worker rows, silently absorb the first real worker after an upgrade, or break the existing immediate-announce tests.
- fix: State the row-to-source mapping: rows with the `pr:` prefix belong to the pull-request source, rows with `inbox:` to the inbox source, and every other row to the worker scan, whose completeness stays `obs.complete`. Say which source names the marker records. Say where the marker is set (`_seed`, load in `state.py`, or `detect`) and set the worker-scan marker for every old file, so an absent stored row never counts as proof that a source is new. Add two upgrade tests: an empty old baseline, and an old baseline that holds only workers (or only another row kind).

### F2. Task 5 two-map write does not survive an accepted resend of an older pending slot

<!-- Source: Q2 (variant 2, Blocking (Decision)) + A2 (variant 1, Blocking (Decision)) + INV-002 (probe, HIGH, resolved by the FIX below) + INV-012 (probe, see N6); consensus M-B2 -->
- id: F2
- source ids: Q2, A2, INV-002 (INV-012 as the retry-drop test, see N6); consensus M-B2, diff point C-002
- grade: Blocking (Decision)
- claim: Task 5 stores the held record in both the baseline and the snapshot (plan:122) and expects `test_hold_written_while_a_send_slot_retries` to show "the record is kept" (plan:126). When an older pending slot exists, `deliver()` resends that slot first. If the resend is accepted, `_accept` sets `baseline = slot["snapshot"]` (pending.py:163-175, 349-358), which is the old slot's snapshot and does not hold this tick's held record. If the resend fails and no new change arrives, the event id does not change and the slot is not rebuilt (pending.py:389), so its snapshot still lacks the record and loses it at a later accept. Only the path where this tick's own new event is accepted (pending.py:413-430) keeps it. Task 5 changes only `changes.py`, so no other path keeps the record. The consequence is narrower than either card said: the hold timer slips or the row is held again with a new start time (as `source.md:299` allows), not "rows discarded silently" and not "the test cannot pass" (a test that asserts only "kept" during the retry could pass). INV-002 adds the late-source case: a late-source silent join has no field that tells it apart from a normal row, so if those join rows are lost on an accepted resend, the marker says "joined" while the rows have no baseline record, and the next tick announces each as `pr_new` or `inbox_new` (up to PR_LIST_LIMIT - 1 rows, capped on the wire by Task 6).
- evidence:
  - `plan:120-126`, `plan:122`, `plan:126`, `plan:223` (Task 11)
  - `source.md:299`
  - `pending.py:163-180` (`_accept` replaces the baseline only), `pending.py:163-175`, `pending.py:253`, `pending.py:345-362`, `pending.py:346` (`s.with_detector(d.state())` before the slot branch), `pending.py:349-358` (accepted resend uses the old slot's snapshot), `pending.py:389-404`, `pending.py:389-392` (the slot is rebuilt only when the event id changes), `pending.py:413-430`
  - `pending.py:168-180` (`_accept` uses `dataclasses.replace`, so a `sources` marker already on the state survives while `baseline` is replaced; an earlier draft cited `state.py:60-69` here, which is `with_detector`, not `_accept`)
  - Calibrators: Q2 "partly (same mechanism as A1/A2 of reviewer 1; the loss shows at a later accept)"; A2 "supported, consequence overstated". [INFERRED] by reviewer 2: this assumes Task 5 changes only `changes.py`; if the executor also edits `pending.py` the test could pass (this is diff point A-003). Runtime effect read, not run, UNVERIFIED.
- why it matters: A named Task 5 test cannot be relied on to pass with the change Task 5 describes, and the plan's stated reason (plan:122) is false for the retry path. The hold timer can slip or restart, and late-source rows can come back as a flood of announcements.
- fix: Name `pending.py` (`_accept` and `deliver`) in Task 5. Carry over, from the live baseline into the accepted slot's snapshot, only those records that carry `held_at` or a late-join marker and are missing from the snapshot. Never carry over every missing baseline key, and never resurrect a row that a delivered `row_gone` removed. Add delivery-level tests: an older pending wake, a new held or late-join row, an accepted retry, a state reload, and a check that the original timer or silent admission survives; a test that a delivered `row_gone` is not resurrected; and a test that a drop during a retry is not undone (see N6). Alternative: follow `source.md:299` literally ("held again with a new start time") and change the test at plan:126 to assert that delay. Resolution of INV-002 (HIGH): it is resolved by the carry-over limit in this fix; the orchestrator verified it against `pending.py:163-180, :253, :349-358, :389-392`, and it was not debated.

### F3. Task 7 says an unseeded tick both updates and leaves unchanged the fault state

<!-- Source: A3 (variant 1, label MEDIUM, graded Blocking (Decision)) + INV-009 (see F13) + INV-010 (see N5); adjudicated by the orchestrator; consensus M-B3 -->
- id: F3
- source ids: A3 (INV-009 is F13, INV-010 is N5); consensus M-B3, diff point C-003
- grade: Blocking (Decision)
- claim: The main instruction of Task 7 raises the persistent `count` on every unseeded tick and stores notice delivery progress (plan:159). The added state-protection sentence says such a tick "leaves both files as they are" (plan:161), and plan:164 pins `test_failed_tick_never_resets_state_files` on it. Both cannot hold. A failed tick with `watch.json` present goes to `_health_only`, which returns the unreadable counter plus one and can flip `degraded`; `deliver` then saves (pending.py:408-410), so `watch.json` is rewritten. A `not_seeded` tick also writes `fault.json`. A test that asserts the files stay byte-equal cannot pass, and an executor who forced it would stop the health counter. The source only forbids deleting or resetting state to make health look good (source.md:223, source.md:303); it does not forbid ordinary fault tracking. Reviewer 1 labelled the finding MEDIUM but graded it Blocking (Decision); the merge uses the grade alone (decided in the forced round on S-002). Advocate 2 held Medium; the orchestrator adjudicated Blocking (Decision) because the plan states two requirements that cannot both hold and pins an acceptance test on one of them, the same shape as the paging finding of the first review.
- evidence:
  - `plan:159-166`, `plan:159`, `plan:161`, `plan:164`
  - `source.md:223`, `source.md:303`
  - `changes.py:150-170` (`_health_only`), `changes.py:241`, `changes.py:152`, `changes.py:166`, `changes.py:155-158`
  - `pending.py:408-410`, `pending.py:475-485`
  - `state.py:43`, `state.py:55`, `state.py:66`
  - Round 2 note: advocate 1 did not open the body of `deliver`, so "the file is rewritten" is read from the call and the state fields, not run. Calibrator on A3: supported (plan 153-160 increments count and writes `fault.json` while the added sentence says an unseeded tick leaves both files as they are).
- why it matters: Sending one fault notice after three unseeded ticks and keeping its delivery state across restarts needs the count and the delivery progress to be saved. Leaving the files unchanged prevents that; updating them breaks the new sentence. The pinned test is unsatisfiable as worded.
- fix: Replace the unchanged-files sentence with: "never deleted and never reset to a clean value; the unreadable counter and the fault count may rise". Explicitly permit durable count, retry and acceptance updates during an unseeded episode. Pin `test_failed_tick_never_resets_state_files` on the corrected sentence, and test the permitted updates separately from the protection against resets.

### F4. Task 5 fixture search is too narrow

<!-- Source: Q1 (variant 2, Blocking (Decision) in the card, graded Blocking (Missing) by the advocates) + INV-007 (probe, sort test part); consensus M-B4 -->
- id: F4
- source ids: Q1, INV-007 (sort test part; the count is N3); consensus M-B4, diff point C-004
- grade: Blocking (Missing)
- claim: Plan:124 tells the executor to search three files (`test_quiet_tick.py`, `fake_modules.py`, `test_changes.py`) for fixtures that expect a wake from a new row. At least four more test files expect such a wake, and the grace hold silences their rows: (a) `test_pending.py:40`, where `row()` defaults to class 'working', and about 15 tests that seed d1 and then tick a new d2 expecting a send or a slot (for example :222, :289, :364); (b) `test_send.py:153-173`, which ticks a new 'working' d2 and asserts a pending slot; (c) `test_module.py:42`, where ASKING adds d2 with class 'waiting'. That is not an exact CLASSES name, so under the new rule it joins silently, yet the tests at :167, :182-186, :193, :221-224, :240-243, :251-254 and :594-596 expect a send; (d) `test_cli.py:565` and the `refused` fixture at :606-616, whose tests at :638-646 and :649-657 expect two refused sends. The first review's F1 is therefore only partly fixed. In addition (INV-007), plan:149 says the ordering tests in `test_changes.py` "pass unchanged" after Task 5, yet `test_changes_are_sorted_by_kind_order_then_row_id` builds `row("orca:new2")` (class "working") and `cls="waiting"`, which Task 5 silences or leaves un-announced, and it is not in the list at plan:124.
- evidence:
  - `plan:124`, `plan:130`, `plan:149`, `plan:180`
  - `tests/coord_watch/test_pending.py:40`
  - `tests/coord_watch/test_send.py:153-173`
  - `tests/coord_watch/test_module.py:42`, `tests/coord_watch/test_module.py:182-186`, `tests/coord_watch/test_module.py:164-195`
  - `tests/engine/test_cli.py:565`, `tests/engine/test_cli.py:606-616`, `tests/engine/test_cli.py:638-646`, `tests/engine/test_cli.py:638-657`
  - `models.py:117-126` (CLASSES holds the exact names 'waiting on a person', 'finished', 'stalled (proved)', 'could not determine')
  - `tests/coord_watch/test_changes.py:336-362` (the sort test)
  - Calibrator: Q1 supported (`test_pending.py:40`, `test_send.py:153-173`, `test_module.py:42` and :164-195, `test_cli.py:565` and :638-657; plan:124 names three files). The invariant probe opened the cites at `test_module.py:42`, `test_send.py:153-173` and `test_cli.py:564-565` and they match. [INFERRED] by reviewer 2: the failures were read, not run; they follow from the stand-in passing class strings through unchanged (`fake_modules.py:313`) and from the Task 5 rule that a first-seen row whose class is not one of the three wake-now names joins silently (plan:118).
- why it matters: An executor following the text would leave these fixtures out of `t5-fixture-moves.md`. Task 5's own check (`uv run pytest tests/coord_watch`) would then fail on `test_pending`, `test_send` and `test_module`. The `test_cli` failures would first show in Task 6's `tests/engine` run. Task 8 says the existing status tests in `test_cli.py` "pass unchanged" (plan:180), but the `refused` fixture they use has to change.
- fix: Widen the search in plan:124 to all of `tests/coord_watch` and `tests/engine`, or name `test_pending.py`, `test_send.py`, `test_module.py` and `test_cli.py` with the fixtures above, and list each in `t5-fixture-moves.md`. In Task 8, say the status tests pass "after the Task 5 fixture moves". Add the sort test (`test_changes_are_sorted_by_kind_order_then_row_id`) to the moved list and correct the "pass unchanged" claim at plan:149.

### F5. Task 5 uses kinds that Tasks 11 and 12 add

<!-- Source: Q3 (variant 2, Blocking (Decision)) + INV-006 (probe, Medium); consensus M-B5 -->
- id: F5
- source ids: Q3, INV-006; consensus M-B5, diff point C-005
- grade: Blocking (Decision)
- claim: Task 5 makes `pr:` and `inbox:` rows announce as `pr_new` and `inbox_new` (plan:115) and tests this (`test_pr_and_inbox_rows_skip_the_class_rule`, plan:126). But `pr_new` is added to KIND_ORDER only in Task 11 (plan:223), and `inbox_new` only in Task 12's built branch (plan:239). `_sorted` calls `KIND_ORDER.index(c['kind'])` (changes.py:130), so a `pr_new` change in Task 5 raises ValueError. If Task 12 takes the blocked branch, `inbox_new` is never added at all, yet Task 5's code emits it. Adding the names to Task 5 is not enough on its own (INV-006): other places key on kind names. `OBLIGATION_KINDS` is a kept positive fact (`pr_gone`, like `row_gone`, loses its confirmation when a slot is rebuilt and only comes back after a new 240 s hysteresis), and `_combined_snapshot` pops a gone row only for the literal kind `row_gone`. If the fix edits only Task 5, a literal executor adds the names twice, because Tasks 11 and 12 still say "add the kinds to KIND_ORDER". No existing test pins the position or urgency of a new kind (`test_changes.py:336-362` sorts only `new_row` rows; :652 pins only index 0), so Task 6's "every kind except `new_row` and `bootstrap` is urgent" rests on tuple membership alone.
- evidence:
  - `plan:115`, `plan:126`, `plan:142`, `plan:223`, `plan:239`
  - `changes.py:48-57` (KIND_ORDER), `changes.py:128-131` (`_sorted`)
  - `pending.py:48-55` (`OBLIGATION_KINDS`), `pending.py:289-291` (`_combined_snapshot` pops only `row_gone`)
  - `tests/coord_watch/test_changes.py:336-362`, `tests/coord_watch/test_changes.py:650-652`
  - Calibrator: Q3 supported (`changes.py:48-57` KIND_ORDER lacks `pr_new`, `pr_gone`, `inbox_new`; `_sorted` at :130 calls `KIND_ORDER.index`, which raises ValueError). The calibrator called Q3 a certain ValueError. Runtime effect of the INV-006 points read, not run, UNVERIFIED.
- why it matters: Task 5's own new test and its `pytest tests/coord_watch` check fail as written.
- fix: Add `pr_new`, `pr_gone` and `inbox_new` to KIND_ORDER as urgent kinds in Task 5, and have Tasks 11 and 12 use them (their "add the kinds" lines must not add the names a second time). Check `OBLIGATION_KINDS` and the `row_gone` literal in `_combined_snapshot` for `pr_gone`. Or move the prefix exemption and its test into Task 11 and Task 12.

### F6. Task 3 needs an edit to `fake_modules.py` that it does not name

<!-- Source: Q5 (variant 2, Medium); consensus M-M1 -->
- id: F6
- source ids: Q5; consensus M-M1, diff point C-006
- grade: Medium
- claim: `test_host_shape_seeds_through_run_tick` (plan:81) runs through `run_tick`, which uses the stand-in sweep. The stand-in hard-codes `rule: 'running'` and `notes: []` and can only mark the worker list unscanned (`fake_modules.py:305-321`). So it cannot produce 14 settled rows with 'contract not readable' notes and contract-source gaps until `fake_modules.py` is extended. Task 3 does not name that file.
- evidence:
  - `plan:81`
  - `tests/engine/fake_modules.py:296-321`, `tests/engine/fake_modules.py:305-321`
  - Calibrator check on Q5: unverified (`fake_modules.py` not opened by the calibrator).
- why it matters: The template (line 16) says each task names every file it needs. The executor would make an unplanned change to a shared test helper.
- fix: Name `tests/engine/fake_modules.py` in Task 3 and the fields it must pass through (rule, notes, extra sources).

### F7. The static call-site check cannot see a gh call

<!-- Source: Q6 (variant 2, Medium) + INV-011 (probe, Medium); consensus M-M2 -->
- id: F7
- source ids: Q6, INV-011; consensus M-M2, diff point C-007
- grade: Medium
- claim: The static call-site check would not audit a gh call even after the edit plan:221 asks for. The check finds argv lists only when their first token is in `VERBS = {orchestration, worktree, terminal, automations, git}` (`test_callsite_static.py:27`). It scans `asks/*.py`, `sweep/ledger.py` and `coord_watch/*.py` (:29-31), not `probes.py`. Plan:221 points only at lines 29-31. Adding the new file there would still not see a `['gh', ...]` list, the check would pass without auditing anything, and no acceptance line in Task 11 shows the audit works. INV-011 adds that adding `gh` to `VERBS` and `probes.py` to the scan set is still not enough: `argv_literals` matches only `ast.List` nodes whose first element is a verb constant, while `probes.py` builds its argv positionally (`_call(budget, "orchestration", "worker-list", ...)`) and keeps its templates as tuples, so the walker finds nothing in that file today and would find nothing for a gh call written the same way. `misfits` has no `gh` family branch (an unknown family falls into the asks policies), and the "git call is the only one" test enumerates a fixed file tuple. A self-test that builds a list literal would pass while the real call stays unaudited.
- evidence:
  - `plan:221`, `plan:225-229`
  - `source.md:293`
  - `tests/engine/test_callsite_static.py:27-31`, `tests/engine/test_callsite_static.py:27`, `tests/engine/test_callsite_static.py:34-46`, `tests/engine/test_callsite_static.py:49-67`, `tests/engine/test_callsite_static.py:101-111`
  - `probes.py:1438-1447`, `probes.py:1-3` (the only module that starts a process)
  - Calibrator: Q6 supported (VERBS at `test_callsite_static.py:27` lacks gh; scanned set at :29-31 omits `probes.py`). INV-011 runtime effect UNVERIFIED.
- why it matters: Revision 1 requires the gh call to be audited (source.md:293). A run where every check passes could still audit nothing.
- fix: Add 'gh' to VERBS, add the file that holds the gh call (`probes.py` or `pr_source.py`) to the scanned set, and add one acceptance line: a self-test showing the check fails on a gh list outside the template. The walker matches only list literals, so the self-test must use the real call shape of the new gh call (or the walker must be extended to that shape), not a list literal built for the test.

### F8. The plan applies its own Start state rule unevenly

<!-- Source: Q7 (variant 2, Medium); consensus M-M3 -->
- id: F8
- source ids: Q7; consensus M-M3, diff point C-008
- grade: Medium
- claim: Plan:25 says a task that changes only what a running module reads or writes uses the 'launch path unchanged' opt-out, and lists Tasks 5-9 and 12. Tasks 3, 4 and 11 also change what the cron-run tick reads or writes (Task 11 adds a new gh process to the tick) but have no Start state bullet. Task 9 uses the other opt-out ('reads no runtime id'), not the one plan:25 names, although that bullet is true: discovery runs only `orca repo list` (`discover.py:118-134`).
- evidence:
  - `plan:25`, `plan:83-87`, `plan:101-105`, `plan:225-229`, `plan:195`
  - `quality-gates.md:32`
  - `discover.py:118-134`
  - Calibrator: Q7 supported (Tasks 3, 4, 11 have no Start state bullet; plan:25 lists Tasks 5-9 and 12).
- why it matters: A gate reviewer applying clause (a) to Task 11 ('changes an automation') could stop with E-GATE.
- fix: Add `- Start state: none, launch path unchanged: <file:line>` to Tasks 3, 4 and 11, or narrow the wording of plan:25.

### F9. Task 13 start-up read sentence overlaps the contract's per-wake read

<!-- Source: Q8 (variant 2, Medium); round 2 advocates 1 and 2 (both Medium); consensus M-M4 -->
- id: F9
- source ids: Q8; consensus M-M4, diff point C-009
- grade: Medium
- claim: The new start-up read sentence in Task 13 overlaps the existing contract without reconciling it. The contract already says every coordinator start, wake and wait timeout runs `superclaude engine status` (`WORKER-CONTRACT.md:165`, `:167`). The new sentence says 'one read at session start, not a recurring prompt' (plan:264). After the edit the contract would say both "every wake" and "once at start". Task 13 asks for a search only for other copies of the WC-16 clause and does not ask for these two lines to be reconciled. Plan:262 edits the paragraph that holds line 167 but names neither clause. The new sentence answers whether the start read is the retired recurring prompt (Q-D5, source.md:243); it is not meant to remove the per-wake read.
- evidence:
  - `plan:262`, `plan:264-265`, `plan:272`
  - `WORKER-CONTRACT.md:165`, `WORKER-CONTRACT.md:167`
  - `source.md:134`, `source.md:243`
  - Both advocates left unchecked: whether `orchestrator-mode.md` repeats `WORKER-CONTRACT.md:165` and `:167`.
- why it matters: A coordinator could read 'once' and 'on every wake' as conflicting duties.
- fix: Tell Task 13 to phrase the new sentence as adding owner reporting to the existing start read (the start read is in addition to the per-wake read), or to edit `WORKER-CONTRACT.md:165` and `:167` to match.

### F10. Task 14 misses the date lines 164 and 165

<!-- Source: Q9 (variant 2, Medium); both round 2 advocates (Medium); consensus M-M5 -->
- id: F10
- source ids: Q9; consensus M-M5, diff point C-010
- grade: Medium
- claim: Task 14 names `sweep-engine.md` lines 7 and 9 for the disputed '2026-12-15' date, but lines 164 and 165 (the FU-1 and FU-2 rows) state the same date ('on the host tick since 2026-12-15'). The acceptance list at plan:287-289 has no search for the date, while Task 13 does name such a search (plan:265).
- evidence:
  - `plan:282`, `plan:265`, `plan:287-289`
  - `docs/developer-guide/sweep-engine.md:164-165`
  - Round 2 advocates: line 136 gives the dated install; lines 164 and 165 both say "on the host tick since 2026-12-15".
- why it matters: A guide-and-runbook date assertion written strictly would fail on those rows. One written loosely would leave the contradicted date in place.
- fix: Add lines 164 and 165 to Task 14's list, and add a date search to its acceptance lines.

### F11. The `sources` marker has more carriers than `DetectorState`

<!-- Source: INV-003 (probe, Medium); consensus did not carry it -->
- id: F11
- source ids: INV-003
- grade: Medium
- claim: Adding `sources` to `DetectorState` is not a one-field change. The marker must also be carried by `Detection` and its four constructors, `Detection.state()` (positional), `WatchState.detector()`, `with_detector()`, `to_json()` (uses `self.__dict__`) and `_from_json` (builds from `_TYPES` only, so an optional key needs its own branch and its own type check). `_health_only` rebuilds the state from `state.*` field by field: if `sources` is left out there (or defaults to empty), one unreadable tick erases every marker and the next tick treats each source as a late join, which is the bug F1 fixes. A file saved with `sources: {}` is also not an "old file" without the key. A wrong-typed `sources` in a stored file has no stated outcome (default, or invalid). The consensus did not mention any of these carriers.
- evidence:
  - `plan:97`
  - `changes.py:92-101` (`state()` positional), `changes.py:150-170` (`_health_only`), `changes.py:183-194`, `changes.py:207-218`, `changes.py:358-369`
  - `state.py:50-69`, `state.py:71-72`, `state.py:90-104`, `state.py:153-174`
  - `tests/coord_watch/test_state.py:80-86` (round trip of the detector part), `tests/coord_watch/test_state.py:90-99` (BAD cases built from `to_json()`)
  - Runtime effect UNVERIFIED (read, not run).
- why it matters: Missing one carrier makes the upgrade marker vanish after a single unreadable tick, which brings back the flood of false announcements Task 4 exists to prevent.
- fix: In Task 4, list every carrier above, require `_health_only` to copy `sources` through, and state the outcome for a wrong-typed or absent `sources` in a stored file (default, or invalid), with a test for each in `test_state.py`.

### F12. A held row that later enters a terminal ask is announced by the hold branch

<!-- Source: INV-004 (probe, Medium); consensus did not carry it -->
- id: F12
- source ids: INV-004
- grade: Medium
- claim: The new `held_at` branch ("now in WAKE_NOW_CLASSES announces `new_row`") sits beside the `entered_in_ask` branch but is not ordered against it. A terminal-ask row has class "waiting on a person" (a wake-now class) and rule `terminal_ask`. A row held as "could not determine" that then enters a terminal ask would be announced by the hold branch, against Q-D1 ("a new row in a terminal ask stays frozen because the ask relay delivers asks"). The plan fixes the order only for the first sighting (`prev is None`, terminal ask frozen). The consensus is silent on the held-then-ask path.
- evidence:
  - `changes.py:286-302` (freeze at :287-291; the ask guard at :301 comes after the place plan:120 puts the new branch)
  - `observation.py:95-102` (`terminal_ask` is `rule == "terminal_ask"`)
  - `classify.py:343` (a terminal ask is classed C_WAITING)
  - `plan:22`, `plan:115-120`
  - Runtime effect UNVERIFIED.
- why it matters: The ask relay already delivers asks, so the same row could be announced twice, once as an ask and once as a new row.
- fix: In Task 5, say what a held row that enters a terminal ask does. Per Q-D1 it stays frozen, so the terminal-ask guard must come before the `held_at` branch (or the plan must state the exception), with a test of the held-then-ask path.

### F13. An unusable payload with no state file never reaches the fault counter

<!-- Source: INV-009 (probe, Medium); consensus did not carry it -->
- id: F13
- source ids: INV-009
- grade: Medium
- claim: Task 7 assumes a host that cannot seed always shows up as a `not_seeded` tick. `tick` names `not_seeded` only when the observation was usable but incomplete. An unusable payload (schema, window, scope root) with the state file missing returns outcome None, writes nothing and never reaches Task 7's counter. No fault notice is ever sent for that failure, and the "start-up health read" has no counter to show. The consensus fix for F3 rewords only the never-reset sentence and leaves this cause outside the counter.
- evidence:
  - `pending.py:466-472` (`named = NOT_SEEDED if isinstance(obs, Observation) else None`)
  - `observation.py:265-309` (the unusable reasons)
  - `plan:159`
  - Runtime effect UNVERIFIED.
- why it matters: One of the ways a host fails to seed produces no fault notice and no count, so the new fault path is silent for it.
- fix: In Task 7, state whether an unusable payload with the state file missing counts toward the fault counter. If it does, route it to the counter and test it; if it does not, say so in the plan and say what the start-up health read shows for it.

### N1. Three small wording or citation slips

<!-- Source: Q11 (variant 2, Note); consensus C-012 -->
- id: N1
- source ids: Q11; consensus C-012, diff point C-012
- grade: Note
- claim: (1) Task 7 sends the fault notice 'via _wire', but `_wire` reads `slot['payload']` and `slot['duplicate_possible']` (pending.py:207-210), and the notice shape {event_id, subject, body, accepted, tries} has neither. (2) Task 11 says `_parse_row` needs a class, but it also needs `rule` as a string (observation.py:170). (3) `_isolated_orca` is defined at `workspace.py:105`, not 117-118.
- evidence:
  - `plan:159`, `pending.py:202-210`
  - `plan:223`, `observation.py:166-171`
  - `plan:189`, `src/superclaude/cli/engine/workspace.py:105`
  - Calibrator: Q11 partly verified (`_isolated_orca` is defined at `workspace.py:105`; the other two items were not opened).
- why it matters: Each is a small adjustment for the executor. None changes an outcome.
- fix: Give the notice a payload and a duplicate_possible flag; say 'class and rule'; correct the line number.

### N2. A `held_at` stamp that does not parse raises on every tick

<!-- Source: INV-005 (probe, LOW) -->
- id: N2
- source ids: INV-005
- grade: Note
- claim: The plan computes `at - epoch(held_at) >= GRACE_S`. `epoch()` returns None for a bad stamp, so a corrupt or hand-edited record raises TypeError inside `detect` on every tick. `_from_json` checks only that each baseline value is an object, whereas candidates get a content check (`_candidates_ok`) and a test with a damaged candidate exists. No consensus fix adds the same guard for `held_at`, or says a bad stamp announces at once.
- evidence:
  - `changes.py:104-109` (`epoch` returns None), `changes.py:253-259` (`confirmed` guards `first is not None`)
  - `state.py:129-140`, `state.py:166`
  - `tests/coord_watch/test_pending.py:1042` (damaged candidates test)
  - `plan:120`
  - Runtime effect UNVERIFIED.
- why it matters: One damaged record would break detection on every tick until someone edits the file.
- fix: Say in Task 5 what a bad `held_at` does (for example, announce at once, or drop the record) and add the same kind of damaged-record test the candidates have.

### N3. The fixture-move count is an estimate, and the sort test is not "unchanged"

<!-- Source: INV-007 (probe, LOW); sort test part is also in F4 -->
- id: N3
- source ids: INV-007 (the sort test also feeds F4)
- grade: Note
- claim: The size of the fixture move is stated as "about 15 tests" in `test_pending.py` plus the five named places (M-B4). A coarse count (functions that mention `new_row`, `waiting`, `ASKING`, `NEW_ROW` or a `row("orca:d2"...)`) gives an upper bound of 30 of 48 tests in `test_pending.py`, 14 of 41 in `test_changes.py`, 12 of 27 in `test_module.py` and 10 of 12 in `test_quiet_tick.py`. The true number that expects a wake is UNVERIFIED and sits between. The list file `t5-fixture-moves.md` makes the miscount survivable. The still-open point is a plan contradiction: plan:149 says the ordering tests in `test_changes.py` "pass unchanged" after Task 5, yet `test_changes_are_sorted_by_kind_order_then_row_id` builds `row("orca:new2")` (class "working") and `cls="waiting"`, which Task 5 silences or leaves un-announced, and it is not in the list at plan:124 (lines 84-124 only).
- evidence:
  - `tests/coord_watch/test_changes.py:38-49`, `tests/coord_watch/test_changes.py:336-362`
  - `tests/coord_watch/test_pending.py:40-51`, `tests/coord_watch/test_pending.py:152`, `tests/coord_watch/test_pending.py:1145`
  - `plan:124`, `plan:130`, `plan:149`
  - consensus M-B4 ("about 15")
- why it matters: The executor should treat the count as a floor to check, not a figure to match; the sort test would fail if left in place.
- fix: Treat "about 15" as an estimate, rely on the `t5-fixture-moves.md` list, and add the sort test to it (see F4).

### N4. Task 6's order rule gives the recovery `bootstrap` change no position

<!-- Source: INV-008 (probe, LOW) -->
- id: N4
- source ids: INV-008
- grade: Note
- claim: Plan:142 says "every kind except `new_row` and `bootstrap`, in `KIND_ORDER` order, then `new_row`". The recovery `bootstrap` change (which lists up to 20 rows plus a `more` count) has no stated position, and with the new kinds from F5 and `watch_fault` the cap drops "from the tail" with an `omitted` map keyed by kind. Whether a bootstrap is kept, last or dropped is undefined, and `hidden` counts `more` rows separately.
- evidence:
  - `plan:142`
  - `changes.py:47-57`, `changes.py:134-147`
  - `pending.py:122-131`
  - Runtime effect UNVERIFIED.
- why it matters: The wire cap could drop or reorder a bootstrap change in a way no test pins.
- fix: Say in Task 6 where a bootstrap change sits in the order and whether the cap can drop it.

### N5. The reworded never-reset test needs planted state

<!-- Source: INV-010 (probe, LOW, status ADDRESSED by the F3 wording fix) -->
- id: N5
- source ids: INV-010 (follows F3)
- grade: Note
- claim: The reworded sentence of F3 ("never deleted and never reset to a clean value; the unreadable counter and the fault count may rise") can be pinned by `test_failed_tick_never_resets_state_files` with both files present, but only by planting both files by hand. The unreadable counter does rise on a failed tick when `watch.json` exists (`_health_only`, then `deliver` saves when state changed), so that half holds. But Task 7 raises `count` only on a `not_seeded` tick, which `tick` reaches only when `watch.json` is missing, so "both files present and the fault count rises" cannot arise from the code. The closing of an episode by the first seeded tick is itself a reset that the new sentence must keep outside its scope. The wording fix removes the contradiction; it leaves a pin that needs a planted state.
- evidence:
  - `changes.py:150-170`
  - `pending.py:408-411`, `pending.py:451-472`
  - `plan:159`, `plan:161`, `plan:164`
  - consensus M-B3
- why it matters: Without a note, the executor may look for a natural way to get both files and find none.
- fix: In Task 7, say the test plants both files, and state that closing an episode on the first seeded tick is not a violation of the never-reset sentence.

### N6. A held record dropped during a retry comes back from the old slot snapshot

<!-- Source: INV-012 (probe, LOW); related to F2 -->
- id: N6
- source ids: INV-012 (related to F2)
- grade: Note
- claim: Plan:120 says a held row "absent from the observation drops the record silently", and `test_grace_vanish_and_quiet_seed` (plan:126) tests that at `detect` level with no pending slot. In production, when a slot is retrying, `_combined_snapshot` starts from `{k: v for k in old if k not in new}`, so the dropped held record comes back from the old slot snapshot and is restored to the baseline on accept (the same path already restores a dropped `entered_in_ask` row). A row that reappears after more than 600 s then announces at once on the stale `held_at` instead of starting a new hold. The carry-over rule of F2 only adds records; it does not stop this re-adding, and none of the named tests (`test_held_record_survives_an_accepted_wake`, `test_hold_written_in_the_same_tick_as_an_accepted_wake`, `test_hold_written_while_a_send_slot_retries`) covers a drop during a retry. A proof that no further gate falsifier exists was not attempted: the plan gate (`quality-gates.md:28-45`) is structural, and the items it checks (Depends-on order, Covers lines, Start state bullets) are not changed by the consensus text.
- evidence:
  - `pending.py:253` (`_combined_snapshot` re-adds old-only keys), `pending.py:389-392`
  - `changes.py:334-340` (the existing silent drop for `entered_in_ask` pops from both maps)
  - `plan:120`, `plan:126`
  - `quality-gates.md:28-45`
  - Runtime effect UNVERIFIED (read, not run).
- why it matters: A row that comes back after a quiet gap could skip its new hold.
- fix: Add the drop-during-a-retry test to the F2 test list, and make the F2 carry-over respect a drop made in the same tick.

## Report coverage notes

<!-- Source: Q10 (variant 2, Note); consensus C-011; moved out of the plan findings by refactor-plan.md change 15 -->
- R1 (from Q10, a report-level note, not a plan finding): The coverage matrix leaves out most of Revision 1, the section that overrides the design. Only lines 292, 302 and 303 are rows (three rows from the Revision 1 section). The requirement-bearing lines 291, 293-295, 299-300 and 304-307 are missing, as are design lines 105 (wire caps), 123 (open questions) and 140 (guide and runbook). The plan does cover each in substance (Tasks 5, 6, 11, 13 and 14), so the plan text is unaffected, but `coverage_pct_union` does not measure the governing section.
- evidence: `.dev/reflect/pre-designSpec-20261221210928/artifacts/coverage-matrix.json:536`, `coverage-matrix.json:547`, `coverage-matrix.json:558`, `source.md:291-307`. The calibrator did not open `coverage-matrix.json` (Q10 unverified by the calibrator).
- why it matters: The coverage figure is reported against an incomplete list, so it should not be quoted as a check of the Revision 1 fixes.
- fix: Add the Revision 1 lines as inferred rows next time the matrix is built.

## Counts

<!-- Source: refactor-plan.md change 16 (header and counts) -->
```yaml
finding_counts: {blocking: 5, medium: 8, note: 6}
```

- Blocking 5: F1, F2, F3, F5 are Blocking (Decision); F4 is Blocking (Missing).
- Medium 8: F6, F7, F8, F9, F10, F11, F12, F13.
- Note 6: N1, N2, N3, N4, N5, N6.
- The report coverage note R1 and the first-review status table are not counted.

## Invariants

<!-- Source: invariant-probe.md (INV-001..INV-012); refactor-plan.md changes 1 to 14 -->
The probe examined the round 2 consensus against the plan and the code (static read only, nothing run). It found 12 items: 1 HIGH, 6 MEDIUM, 5 LOW; the probe itself marked 1 ADDRESSED (INV-010) and 11 UNADDRESSED.

INV-002 (HIGH) is resolved by a FIX inside F2: carry over only records that carry `held_at` or a late-join marker, never every missing baseline key, and never resurrect a row removed by a delivered `row_gone`. The orchestrator verified it against `pending.py:163-180, :253, :349-358, :389-392`; it was not debated. The other eleven are recorded as findings or notes.

| Probe id | Probe severity | Topic | Recorded as | How it is handled |
|----------|----------------|-------|-------------|-------------------|
| INV-001 | MEDIUM | Where the worker-scan marker is set | F1 (Blocking (Decision)) | Folded into F1: state where the marker is set and test empty and workers-only old baselines |
| INV-002 | HIGH | Carry-over through `_accept` must not resurrect rows or break the `sources` marker | F2 (Blocking (Decision)) | Resolved by a FIX inside F2 (carry-over limited to `held_at` and late-join records) |
| INV-003 | MEDIUM | Carriers of `sources` beyond `DetectorState` | F11 (Medium) | Own finding |
| INV-004 | MEDIUM | Held row entering a terminal ask | F12 (Medium) | Own finding |
| INV-005 | LOW | `held_at` stamp that does not parse | N2 (Note) | Note |
| INV-006 | MEDIUM | Other places that key on kind names; names added twice | F5 (Blocking (Decision)) | Folded into F5 |
| INV-007 | LOW | Fixture-move count and the sort test said to pass unchanged | N3 (Note); sort test also in F4 | Note, with the sort test added to F4 |
| INV-008 | LOW | Position of `bootstrap` in Task 6's order | N4 (Note) | Note |
| INV-009 | MEDIUM | Unusable payload never reaches the fault counter | F13 (Medium) | Own finding |
| INV-010 | LOW | The never-reset test needs planted state | N5 (Note); follows F3 | Probe status ADDRESSED by the F3 wording; kept as a Note |
| INV-011 | MEDIUM | Static check walks only list literals | F7 (Medium) | Folded into F7 |
| INV-012 | LOW | Held record dropped during a retry comes back | N6 (Note); related to F2 | Note, and one more test in the F2 list |

## First-review status table

<!-- Source: consensus C-013; both round 2 advocates (one status table, no separate findings, not counted in the totals) -->
Items of the first review (`.dev/reflect/pre-designSpec-20261221200802/REPORT.md`) that the regenerated plan only partly fixed. Each already has a finding above, so none is counted twice.

| First-review item | Status in the regenerated plan | Pointer to the new finding |
|-------------------|--------------------------------|----------------------------|
| F1 (fixture search) | partly fixed: plan:124-130 moves fixtures in 3 files; `test_pending.py`, `test_send.py`, `test_module.py` and `test_cli.py` still expect wakes from rows the hold silences | F4 |
| F5 (pr: and inbox: rows skip the class rule) | partly fixed: fixed in intent (plan:115 and plan:126), but the kinds are added only after Task 5 | F5 |
| F6 (held record kept across a retrying slot) | partly fixed: plan:122 stores the record in both maps, which works only when this tick's own event is accepted (pending.py:413-430); the old-slot path loses it (pending.py:175 and 349-358) | F2 (and N6) |
| F10 (terminal-ask runbook record and never-reset rule) | partly fixed: the runbook record is included, but the added state-protection wording contradicts fault tracking | F3 |
| F13 (upgrade default for old state files) | partly fixed: plan:97-102 adds the default and the upgrade test; the source of each row is never defined and an empty old baseline is missed | F1 |

Reviewer 2 graded first-review F10 "fixed", which the consensus overturned (plan:159 against plan:161); reviewer 1 graded first-review F1 and F5 "fixed", which the consensus also overturned.


## Grounding Gaps

The evidence validator dropped 1 distinct cite (seen by both partitions); it was corrected in the findings and its grade did not change.

| Finding | Dropped cite | Original claim | What the lines say |
|---|---|---|---|
| F2 | `state.py:60-69` | `_accept` uses `dataclasses.replace`, so a `sources` marker survives while `baseline` is replaced | The lines are `WatchState.with_detector`; `_accept` and its `replace` call are at `pending.py:168-180`, now cited |

Counted as inferred, not dropped: F9 `plan:272` (supports its claim only by absence), F10 `plan:265` (a search for other copies, not for a date), N3 `test_pending.py:152` and `:1145` (a first-seed test and a recovery test, which fit only the finding's coarse count).


## Inferred-claim audit

- `citations_inferred: 6`
- Inferred-fraction: `6 / 330` = 0.02

The six: the four cites above, and two claims the draft marks `[INFERRED]` (the Q2 assumption that Task 5 edits only `changes.py`, and the Q1 failures read from the stand-in's pass-through of class strings, not run).


## Recommendations

### Recommendation R-001: Repair the five blocking findings on a copy, then re-review

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/TASK-WF-designSpec-20261221-210348.md`
- **Change:** Apply the fixes of F1 to F5: the row-to-source mapping and the worker-scan marker for old files (Task 4); the carry-over of held records through `_accept` limited to records that carry `held_at` or a late-join marker, with a test through an accepted resend (Task 5); the reworded never-reset sentence and its test (Task 7); the wider fixture search over `tests/coord_watch` and `tests/engine` (Task 5 and Task 8); and the new kinds in `KIND_ORDER` in Task 5.
- **Verifier:** the plan gate checks of `quality-gates.md` pass on the copy, and a re-review reports `finding_counts.blocking == 0`.
- **Linked deviation(s):** none
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass

- **File:** the same plan file
- **Change:** Apply F6 to F13 (Task 3 `fake_modules.py`, the static call-site check, Start state bullets for Tasks 3, 4 and 11, the Task 13 contract overlap, the date lines, the `sources` carriers, the held-then-ask path, the unusable-payload counter).
- **Verifier:** one final review of the repaired plan lists no Blocking finding.
- **Linked deviation(s):** none
- **Priority:** P1

### Recommendation R-003: Add the Revision 1 section to the coverage matrix next time

- **File:** `.dev/reflect/pre-designSpec-20261221210928/artifacts/coverage-matrix.json`
- **Change:** Re-extract inferred rows over `source.md` lines 285 to 311 and the design lines 105, 123 and 140.
- **Verifier:** `coverage_pct_union` is recomputed over the larger set.
- **Linked deviation(s):** none
- **Priority:** P2


## Process notes

- Wave 0 to 2: Tier 1 card calibrated at 0.61; the parsed-sparse pre-filter forced Tier 2.
- Wave 3: reviewer 1 (haiku class, 3 findings) and reviewer 2 (opus class, 11 findings); both calibrated blind by sonnet-class calibrators (31 and 37 citations checked, none failed).
- Wave 4: `sc-adversarial-protocol` Mode A at standard depth: diff analysis (21 points), Round 1 and Round 2 advocates, a forced round for the surface level, a Round 2.5 invariant probe (12 findings, 1 HIGH resolved inside F2), scoring validated by `validate_scoring.py`, merge by the merge-executor (16 changes). Artifacts: `adversarial/adversarial/`.
- Wave 5: input drift guard clean; the evidence validator ran as two partitions (87 and 196 cites) plus a mechanical check of the 47 inferred rows; 1 cite dropped and fixed in place.
- Not run: no live execution of any plan step, no tests, no `gh` call. Findings that rest on runtime behaviour are labelled "read, not run".
