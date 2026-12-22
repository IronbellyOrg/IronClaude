# Reviewer 2 card (second review, regenerated plan). Returned by the reflect-reviewer agent, saved by the orchestrator.
card:
  reviewer: 2
  persona: qa
  model_class: opus
  verdict: FAIL
  confidence: 0.8
  checked:
    - "plan:1-310 read in four pieces: Constraints, Tasks 1-15, Covers lines, Start state bullets"
    - "plan: Grep for REQ-, numbered and checkbox lines. REQ ids appear only on the 15 Covers lines (33..297). No numbered or checkbox lines."
    - "quality-gates.md:30-33 and 00_mdtm_template_simple_task.md:12-20: the two allowed opt-out texts. Plan:132, 151, 168, 181, 195, 249 use them word for word."
    - "source.md:96-145 and 240-311: the design and Revision 1, checked against the plan"
    - "coverage-matrix.json: the only Revision 1 rows are lines 292, 302 and 303 (json:536, 547, 558)"
    - "changes.py:48-57 (KIND_ORDER), 128-131 (_sorted uses KIND_ORDER.index), 173-218 (_seed), 225 (detect, the cite of Task 5's opt-out), 286-295 (the prev-is-None branch)"
    - "observation.py:65-75, 78-127 (Row and Observation have no source field), 146-179 (_parse_row takes any class string but needs class and rule as strings)"
    - "state.py:60-72, 90-104, 143-174: _from_json needs every key of _TYPES"
    - "pending.py:108-210 (build_event, _accept, _wire), 213-292 (_combined_snapshot), 329-433 (deliver), 436-485 (tick)"
    - "models.py:117-126: CLASSES has the exact names 'waiting on a person', 'finished', 'stalled (proved)', 'could not determine'"
    - "tests/engine/test_quiet_tick.py:1-60, 190-359; fake_modules.py:295-329 (the stand-in hard-codes rule 'running' and notes [])"
    - "tests/coord_watch/test_changes.py:25-129, 640-653; test_pending.py row() at :40 plus the many new-d2 ticks (:222..:1225); test_send.py:153-173; test_module.py:41-42 plus ASKING uses; tests/engine/test_cli.py:460-484, 555-658"
    - "allowlist.py:1-60; contract.py:29-36; probes.py:95-112, 1219-1239; test_allowlist_sweep.py:20-24; test_callsite_static.py:1-60"
    - "cli.py:134-199; discover.py:118-212 (discovery runs only 'orca repo list', which reads no runtime id)"
    - "WORKER-CONTRACT.md:165, 167, 388-390; test_worker_contract.py:2213-2259; Grep for 'decision first became outstanding' outside .dev finds 5 lines, all named by Task 13"
    - "issue-watcher-chain-map.md: every line that cites 757 also names #1347; sweep-engine.md: 'since 2026-12-15' at :7, :9, :164, :165"
  findings:
    - id: Q1
      grade: "Blocking (Decision)"
      claim: "The fixture search in Task 5 is too narrow, so the first review's F1 is only partly fixed. Plan:124 tells the executor to search three files (test_quiet_tick.py, fake_modules.py, test_changes.py) for fixtures that expect a wake from a new row. At least four more test files expect such a wake, and the grace hold silences their rows: (a) test_pending.py:40, where row() defaults to class 'working', and about 15 tests that seed d1 and then tick a new d2 expecting a send or a slot (for example :222, :289, :364); (b) test_send.py:153-173, which ticks a new 'working' d2 and asserts a pending slot; (c) test_module.py:42, where ASKING adds d2 with class 'waiting'. That is not an exact CLASSES name, so under the new rule it joins silently, yet the tests at :167, :182-186, :193, :221-224, :240-243, :251-254 and :594-596 expect a send; (d) test_cli.py:565 and the `refused` fixture at :606-616, whose tests at :638-646 and :649-657 expect two refused sends."
      evidence: ["plan:124", "plan:130", "plan:180", "tests/coord_watch/test_pending.py:40", "tests/coord_watch/test_send.py:153-173", "tests/coord_watch/test_module.py:42", "tests/coord_watch/test_module.py:182-186", "tests/engine/test_cli.py:565", "tests/engine/test_cli.py:606-616", "tests/engine/test_cli.py:638-646", "models.py:117-126"]
      why_it_matters: "An executor following the text would leave these fixtures out of t5-fixture-moves.md. Task 5's own check (`uv run pytest tests/coord_watch`) would then fail on test_pending, test_send and test_module. The test_cli failures would first show in Task 6's `tests/engine` run. Task 8 also says the existing status tests in test_cli.py 'pass unchanged' (plan:180), but the `refused` fixture they use has to change."
      fix: "Widen the search in plan:124 to all of tests/coord_watch and tests/engine, or name test_pending.py, test_send.py, test_module.py and test_cli.py with the fixtures above. In Task 8, say the status tests pass 'after the Task 5 fixture moves'."
    - id: Q2
      grade: "Blocking (Decision)"
      claim: "The fix for F6 (storing the held record in both maps) does not make the retry test pass. Plan:122 says writing the held record into both the baseline and the snapshot keeps it, and plan:126 expects `test_hold_written_while_a_send_slot_retries` to show 'the record is kept'. When an earlier pending slot exists, deliver() resends that old slot first. If it is accepted, _accept sets `baseline=slot['snapshot']` (pending.py:175, 349-358), which is the old slot's snapshot and does not hold this tick's held record. If the resend fails and no new change arrives, the event id does not change and the slot is not superseded (pending.py:389), so its snapshot still lacks the record and loses it on a later accept. Task 5 changes only changes.py, so neither path keeps the record. Only the path where this tick's own new event is accepted (pending.py:413-430) keeps it."
      evidence: ["plan:122", "plan:126", "pending.py:163-180", "pending.py:345-362", "pending.py:389-404", "source.md:299"]
      why_it_matters: "A named Task 5 test cannot pass with the change Task 5 describes. The plan's stated reason (plan:122) is also false for the retry path. Read, not run."
      fix: "Either name pending.py `_accept` and `deliver` in Task 5 and carry over baseline records that have `held_at` and are missing from the accepted slot's snapshot, or follow source.md:299 literally ('held again with a new start time') and change the test to assert that delay."
    - id: Q3
      grade: "Blocking (Decision)"
      claim: "Task 5 makes `pr:` and `inbox:` rows announce as `pr_new` and `inbox_new` (plan:115) and tests this (`test_pr_and_inbox_rows_skip_the_class_rule`, plan:126). But `pr_new` is added to KIND_ORDER only in Task 11 (plan:223), and `inbox_new` only in Task 12's built branch (plan:239). `_sorted` calls `KIND_ORDER.index(c['kind'])` (changes.py:130), so a `pr_new` change in Task 5 raises ValueError."
      evidence: ["plan:115", "plan:126", "plan:223", "plan:239", "changes.py:48-57", "changes.py:128-131"]
      why_it_matters: "Task 5's own new test and its `pytest tests/coord_watch` check fail as written. If Task 12 takes the blocked branch, `inbox_new` is never added at all, yet Task 5's code emits it."
      fix: "Add `pr_new`, `pr_gone` and `inbox_new` to KIND_ORDER as urgent kinds in Task 5, and have Tasks 11 and 12 use them. Or move the prefix exemption and its test into Task 11 and Task 12."
    - id: Q4
      grade: Medium
      claim: "Task 4 never says which source a row belongs to. Plan:95 says `row_gone` for a row needs 'that source' scanned complete. Plan:99 says the marker is set 'for every source present in the stored baseline'. But baseline records and Row carry no source field (observation.py:78-112; changes.py:196-201), and payload source names ('orca worker-list', 'contract <dispatch>', 'transcript ...') do not map to row ids. The stand-in lists no sources at all on a complete scan (fake_modules.py:305-309), so a new Observation field defaulting to empty would block `row_gone` for worker rows unless the executor invents a mapping."
      evidence: ["plan:95", "plan:99", "plan:104", "observation.py:78-127", "changes.py:196-201", "tests/engine/fake_modules.py:305-309"]
      why_it_matters: "The upgrade rule for F13 cannot be computed as written. A literal implementation could silence `row_gone` for worker rows or announce rows wrongly after an upgrade."
      fix: "State the mapping: rows with the `pr:` prefix belong to the pull-request source, rows with `inbox:` to the inbox source, and every other row to the worker scan, whose completeness stays `obs.complete`. Then say which source names the marker records."
    - id: Q5
      grade: Medium
      claim: "Task 3 needs an edit it does not name. `test_host_shape_seeds_through_run_tick` (plan:81) runs through run_tick, which uses the stand-in sweep. The stand-in hard-codes `rule: 'running'` and `notes: []` and can only mark the worker list unscanned (fake_modules.py:305-321). So it cannot produce 14 settled rows with 'contract not readable' notes and contract-source gaps until fake_modules.py is extended. Task 3 does not name that file."
      evidence: ["plan:81", "tests/engine/fake_modules.py:296-321"]
      why_it_matters: "The template (line 16) says each task names every file it needs. The executor would make an unplanned change to a shared test helper."
      fix: "Name tests/engine/fake_modules.py in Task 3 and the fields it must pass through (rule, notes, extra sources)."
    - id: Q6
      grade: Medium
      claim: "The static call-site check would not audit a gh call even after the edit plan:221 asks for. The check finds argv lists only when their first token is in `VERBS = {orchestration, worktree, terminal, automations, git}` (test_callsite_static.py:27). It scans asks/*.py, sweep/ledger.py and coord_watch/*.py (:29-31), not probes.py. Plan:221 points only at lines 29-31. Adding the new file there would still not see a `['gh', ...]` list, the check would pass without auditing anything, and no acceptance line in Task 11 shows the audit works."
      evidence: ["plan:221", "plan:225-229", "tests/engine/test_callsite_static.py:27-31", "source.md:293"]
      why_it_matters: "Revision 1 requires the gh call to be audited (source.md:293). A run where every check passes could still audit nothing."
      fix: "Add 'gh' to VERBS, add the file that holds the gh call (probes.py or pr_source.py) to the scanned set, and add one acceptance line: a self-test showing the check fails on a gh list outside the template."
    - id: Q7
      grade: Medium
      claim: "The plan applies its own Start state rule unevenly. Plan:25 says a task that changes only what a running module reads or writes uses the 'launch path unchanged' opt-out, and lists Tasks 5-9 and 12. Tasks 3, 4 and 11 also change what the cron-run tick reads or writes (Task 11 adds a new gh process to the tick) but have no Start state bullet. Task 9 uses the other opt-out ('reads no runtime id'), not the one plan:25 names, although that bullet is true: discovery runs only `orca repo list` (discover.py:118-134)."
      evidence: ["plan:25", "plan:83-87", "plan:101-105", "plan:225-229", "plan:195", "quality-gates.md:32"]
      why_it_matters: "A gate reviewer applying clause (a) to Task 11 ('changes an automation') could stop with E-GATE."
      fix: "Add `- Start state: none, launch path unchanged: <file:line>` to Tasks 3, 4 and 11, or narrow the wording of plan:25."
    - id: Q8
      grade: Medium
      claim: "The new start-up read sentence in Task 13 overlaps the existing contract without reconciling it. The contract already says every coordinator start, wake and wait timeout runs `superclaude engine status` (WORKER-CONTRACT.md:165, 167). The new sentence says 'one read at session start, not a recurring prompt' (plan:264). Task 13 asks for a search only for other copies of the WC-16 clause and does not ask for these two lines to be reconciled."
      evidence: ["plan:264-265", "WORKER-CONTRACT.md:165", "WORKER-CONTRACT.md:167"]
      why_it_matters: "A coordinator could read 'once' and 'on every wake' as conflicting duties."
      fix: "Tell Task 13 to phrase the new sentence as adding owner reporting to the existing start read, or to edit :165 and :167 to match."
    - id: Q9
      grade: Medium
      claim: "Task 14 names sweep-engine.md lines 7 and 9 for the disputed '2026-12-15' date, but lines 164 and 165 (FU-1 and FU-2 rows) state the same date ('on the host tick since 2026-12-15')."
      evidence: ["plan:282", "docs/developer-guide/sweep-engine.md:164-165"]
      why_it_matters: "A guide-and-runbook date assertion written strictly would fail on those rows. One written loosely would leave the contradicted date in place."
      fix: "Add lines 164 and 165 to Task 14's list."
    - id: Q10
      grade: Note
      claim: "The coverage matrix leaves out most of Revision 1, the section that overrides the design. Only lines 292, 302 and 303 are rows. The requirement-bearing lines 291, 293-295, 299-300 and 304-307 are missing, as are design lines 105 (wire caps), 123 (open questions) and 140 (guide and runbook). The plan does cover each in substance (Tasks 5, 6, 11, 13 and 14), so the plan text is unaffected, but `coverage_pct_union` does not measure the governing section."
      evidence: [".dev/reflect/pre-designSpec-20261221210928/artifacts/coverage-matrix.json:536", "coverage-matrix.json:547", "coverage-matrix.json:558", "source.md:291-307"]
      why_it_matters: "The coverage figure is reported against an incomplete list, so it should not be quoted as a check of the Revision 1 fixes."
      fix: "Add the Revision 1 lines as inferred rows next time the matrix is built."
    - id: Q11
      grade: Note
      claim: "Three small wording or citation slips. (1) Task 7 sends the fault notice 'via _wire', but _wire reads `slot['payload']` and `slot['duplicate_possible']` (pending.py:207-210), and the notice shape {event_id, subject, body, accepted, tries} has neither. (2) Task 11 says `_parse_row` needs a class, but it also needs `rule` as a string (observation.py:170). (3) `_isolated_orca` is defined at workspace.py:105, not 117-118."
      evidence: ["plan:159", "pending.py:202-210", "plan:223", "observation.py:166-171", "plan:189", "src/superclaude/cli/engine/workspace.py:105"]
      why_it_matters: "Each is a small adjustment for the executor. None changes an outcome."
      fix: "Give the notice a payload and a duplicate_possible flag; say 'class and rule'; correct the line number."
  fixed_checks:
    - "F1: partly (plan:124-130 moves fixtures in 3 files; test_pending.py, test_send.py, test_module.py and test_cli.py still expect wakes from rows the hold silences, see Q1)"
    - "F2: fixed (plan:203 one template with PR_LIST_LIMIT = 300 and no paging; plan:205 limit artifact; plan:223 exact-limit result is unscanned; allowlist.py:47-58 matches one template token by token)"
    - "F3: fixed (plan:221 uses _origin_repo, probes.py:1225-1239, and keeps ALLOWED_GIT at 4 entries, test_allowlist_sweep.py:24; the static-check extension is too weak, Q6)"
    - "F4: fixed (plan:63 real bullet for Task 2; plan:181 and plan:249 opt-outs match quality-gates.md:32 word for word)"
    - "F5: fixed in intent (plan:115 and plan:126 exempt pr: and inbox: rows; the kinds are added only after Task 5, see Q3)"
    - "F6: partly (plan:122 stores the record in both maps, which works only when this tick's own event is accepted, pending.py:413-430; the old-slot path loses it, pending.py:175 and 349-358, Q2)"
    - "F7: fixed (plan:26 plus a t<N>-red-green.md artifact in every task that adds a test; plan:208 Task 10 rejection tests fail before check_gh exists)"
    - "F8: fixed (plan:221 runs check_gh before the process starts; plan:226 tests that a rejected command starts no process)"
    - "F9: fixed (plan:189 discovery only through _isolated_orca; plan:192 planted-orca test; discover.py:118-134 reads no runtime id, so the opt-out at plan:195 holds; the recheck itself is not written down)"
    - "F10: fixed (plan:161 and plan:164 add the I5 never-reset rule and its test; plan:299 adds the Q-D1 row)"
    - "F11: fixed (plan:267 and plan:303 ship Tasks 13 and 15 in one pull request)"
    - "F12: fixed (plan:176 Task 8 owns status_command; Tasks 9 and 12 depend on it; plan:241 handles the three-row pin at test_cli.py:471; plan:193 names the Task 8 output as the byte-identical baseline)"
    - "F13: partly (plan:97-102 adds the default and the upgrade test; the source of each row is never defined, Q4)"
    - "F14: fixed (plan:25 states how it reads clause (a); applied unevenly to Tasks 3, 4 and 11, Q7)"
  inferred:
    - "[INFERRED] The Q1 failures were read, not run. They follow from the stand-in passing class strings through unchanged (fake_modules.py:313) and from the Task 5 rule that a first-seen row whose class is not one of the three wake-now names joins silently (plan:118)."
    - "[INFERRED] Q2 assumes Task 5 changes only changes.py, which is all plan:115-122 names. If the executor also edits pending.py, the test could pass."
    - "[INFERRED] I did not reopen every line cite in Tasks 3, 6 and 7 (for example observation.py:203-262 and pending.py:196-199). Spot checks of pending.py:108-210 and 436-485 matched the plan."
  reviewer_model_self_report: "claude-gw-tier1a"
calibration:
  calibrator_model_class: sonnet
  calibrator_diversity: full
  self_reported_confidence: 0.80
  per_dimension: {citation_grounding: 0.92, coverage_completeness: 0.85, deviation_classification_clarity: 0.90, risk_surface_coverage: 0.85, recommendation_actionability: 0.92}
  C: 0.89
  citations_checked: 37
  citations_failed: []
  finding_checks:
    - "Q1: supported (test_pending.py:40, test_send.py:153-173, test_module.py:42 and :164-195, test_cli.py:565 and :638-657; plan:124 names three files)"
    - "Q2: partly (same mechanism as A1/A2 of reviewer 1; the loss shows at a later accept, a test that asserts only 'kept' during the retry could pass)"
    - "Q3: supported (changes.py:48-57 KIND_ORDER lacks pr_new, pr_gone, inbox_new; _sorted at :130 calls KIND_ORDER.index, which raises ValueError)"
    - "Q4: unverified (source-to-row mapping is unstated in plan 95, 99, 104; observation.py and fake_modules.py not opened by the calibrator)"
    - "Q5: unverified (fake_modules.py not opened)"
    - "Q6: supported (VERBS at test_callsite_static.py:27 lacks gh; scanned set at :29-31 omits probes.py)"
    - "Q7: supported (Tasks 3, 4, 11 have no Start state bullet; plan:25 lists Tasks 5-9 and 12)"
    - "Q8: supported (WORKER-CONTRACT.md:165, :167 against plan:264)"
    - "Q9: supported (sweep-engine.md:164-165 repeat the date)"
    - "Q10: unverified (coverage-matrix.json not opened)"
    - "Q11: partly (_isolated_orca is defined at workspace.py:105; the other two items were not opened)"
  calibrator_note: "Q3 is a certain ValueError and Q1 is confirmed in four test files; Q2 is overstated; Q4, Q5, Q10 and two parts of Q11 were not verified by the calibrator."
