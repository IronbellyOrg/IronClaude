# Reviewer 1 card (persona analyzer, model class sonnet). Saved by the orchestrator on receipt (HTML escapes in the reply turned back into plain characters).
reviewer: 1
persona: analyzer
verdict: FAIL   # one Blocking (Missing) finding, A1, in Task 3. It is outside the Tasks 4 and 6 lens, and the grade can be argued down (see A1). No Blocking finding in Tasks 4 or 6.
findings:
  - id: A1
    grade: Blocking
    blocking_reason: Missing
    claim: >
      Spec acceptance line 30 requires "a settled Orca row run through the sweep's to_json carries
      lifecycle == settled". Task 3 has no step that does this. The classifier test checks
      SessionRow.lifecycle, not the JSON. The contract test runs on a fixture whose only row is a
      transcript row, so it can only ever see "unknown". The plan then allows a fallback that drops
      the to_json pin.
    evidence: >
      source.md:30. Plan Task 3 text and acceptance (plan lines 58-67, fallback at line 66).
      tests/sweep/test_watch_contract.py:31-49 and :141 (one person-session transcript row).
      src/superclaude/cli/sweep/models.py:282 (default lifecycle is "unknown").
      src/superclaude/cli/sweep/classify.py:1060 and :949-954 (_lifecycle is set only on Orca rows).
      src/superclaude/cli/sweep/report.py:887 and :958 (to_json writes lifecycle into
      detail.dimensions). src/superclaude/cli/sweep/module.py:299 (to_json is called as
      commands.to_json(result, ctx, "") on a classify result).
    consequence_if_corrected: >
      Task 3 gains a concrete assertion: classify a settled Orca row with the existing run, orca,
      sweep_input and make_ctx helpers, pass the result through to_json, and assert
      rows[].detail.dimensions.lifecycle == "settled". The "cannot be run" fallback is removed.
      Without this, every acceptance check in the plan can pass while the spec's real-producer pin
      is absent.
    suggested_fix: >
      In Task 3, replace the classifier-only sentence with a test that calls
      to_json(run(sweep_input(..., orca_rows=[orca(outcome="succeeded")]), ctx), ctx, "") and
      asserts lifecycle == "settled" on that row's JSON. Delete the fallback clause, or make it
      require the owner's go. If the orchestrator accepts the explicit fallback as a recorded
      deviation, downgrade this to Medium.
  - id: A2
    grade: Note
    blocking_reason: null
    claim: >
      Task 2 and Task 5 need rows with rule "terminal_ask" and rule "fallback", but the scan()
      extension the plan describes (lifecycle, notes, sources, observed_at) has no way to set a
      row's rule. scan() hardcodes "running".
    evidence: tests/coord_watch/test_module.py:41-61 (rule "running" at line 53). Plan Task 2 line 49 and 51, Task 5 line 96.
    consequence_if_corrected: >
      No design change. The executor must add a rules mapping or edit the row dict after the call,
      as the existing test at test_module.py:328 does.
    suggested_fix: Add "rules (row id to rule)" to the scan() keyword list in Task 2.
  - id: A3
    grade: Note
    blocking_reason: null
    claim: >
      Task 5 says the existing Row(...) keyword construction is at the diff_fields tests near
      lines 291-326 of test_observation.py. Those tests build rows through as_row() and observe().
      Direct Row(...) construction is in tests/coord_watch/test_changes.py:38 and
      tests/coord_watch/test_pending.py:41.
    evidence: tests/coord_watch/test_observation.py:286-288 and :291-326. Grep of "Row(" under tests/.
    consequence_if_corrected: Only the pointer to the helper the executor should copy.
    suggested_fix: Cite tests/coord_watch/test_changes.py:38 as the model for building a Row by keyword.
  - id: A4
    grade: Note
    blocking_reason: null
    claim: >
      Task 4's acceptance, "a grep of the diff shows no startswith, in or regular expression added
      for an exemption", is ambiguous against the plan's own design. The design adds
      n.startswith(UNREAD_NOTES) in the trigger-note comprehension and dispatch in gone_only as set
      membership. Both are exact-id or existing-rule uses, and Constraints line 20 makes the intent
      clear, so this is wording only.
    evidence: Plan lines 20, 79 and 85.
    consequence_if_corrected: Wording only.
    suggested_fix: >
      Reword to "no substring test or regex is applied to a note or reason text to grant an
      exemption; set membership on exact dispatch ids is expected".
verified_ok:
  - "Unread rule today: notes startswith(UNREAD_NOTES) first, then cut_shows or contract_gaps, then the transcript rule (observation.py:187-198). Task 4's restructure keeps that order."
  - "_parse_row builds result from dims at observation.py:141. Adding lifecycle the same way, outside the ok clause (:144-158), leaves Row.fields(), FINGERPRINT_FIELDS and the Unusable checks untouched."
  - "Row(...) in observe uses explicit keywords (observation.py:260-270). An extra dict key is ignored, and cleaned: bool = False after unread (no default) is a valid dataclass order."
  - "Premise of the exit-note exemption: fenced_evidence defaults to 'unreadable' (models.py:185) and is never assigned anywhere under src/superclaude/cli. So _exit_proof (classify.py:272-275) puts NOTE_EXITED_UNREADABLE on every exited row."
  - "The exit-note exemption cannot hide an unreadable transcript. When transcript_readable is False, classify adds NOTE_TRANSCRIPT_UNREADABLE (classify.py:523-524), which stays an unread trigger under the plan."
  - "Any row with an unscanned contract <dispatch> source gets NOTE_CONTRACT_UNREADABLE and is forced to 'could not determine' with waiting_kind None (classify.py:981-992, :1131-1132). That is why a finished row flips class after cleanup, and why Part B is needed."
  - "WORKTREE_GONE_REASON exists at probes.py:2133. The removed-worktree reason is produced by _outside_reason (:2136-2144). Sources of one dispatch can be duplicated or mixed (:2280-2312), which the set-equality gone_only rule handles. The kept-copy answer replaces held rows (:2318-2326)."
  - "Reduced live payload: 23 rows, 11 settled rows with contract notes and gone sources (3 of them with duplicated sources, so set equality is needed), 2 settled exit-note rows (one terminal_ask), 3 unscanned git status sources. Unread is 13 today and 0 under the plan."
  - "Interaction with detect (changes.py:261-308): a cleaned row is not unread, so unread_ticks are popped (:270-271). new_decision (:298-302) runs before diff_fields (:305), so a cleaned row that gains a decision still fires. diff_fields returning [] hits candidates.pop (:306-308), which drops a pending candidate. The unread branch (:303-304) freezes it instead. This matches the Task 6 comment."
  - "diff_fields has one production caller, changes.py:305 (grep). _unread_rows and _parse_row are private and not called by tests, so the Task 6 signature change breaks no existing test."
  - "terminal_ask rows: the unread count at changes.py:266-271 runs before the terminal_ask 'continue' (:288). The exit-note exemption therefore stops ticks accruing on that row, with no other effect."
  - "HYSTERESIS_S is 240 (changes.py:36), so scans 300 s apart confirm a working-baseline change."
  - "pending.tick returns TickResult(None, ...) for a quiet seed and NOT_SEEDED for an incomplete missing state (pending.py:374-377, :433-438). That matches the replay witnesses."
  - "The lifecycle field is absent from WATCH_CONSUMED_FIELDS and QUIET_FINGERPRINT_FIELDS (contract.py:44-67). The watcher receives the full to_json payload, so it is not hidden from the watcher."
  - "Task 7 member count: 2 notes + 5 reasons + 4 notes that stay unread + cut worker-show + transcript rule = 13."
  - "Existing test helpers named in the plan exist: row(), payload() and source() at test_observation.py:42-77. The sweep helpers are at tests/sweep/test_classify.py:137-261 and test_watch_contract.py:62-95. All eight test files named in Task 6's acceptance exist."
checked: >
  Read the brief, source.md and the plan in full. Read observation.py lines 1-310, changes.py lines
  1-60 and 140-371, and pending.py lines 296-452. Read the sweep code the plan relies on (probes.py,
  classify.py, models, contract, report). Read the existing tests (test_observation, test_module
  and test_watch_contract), the reduced live payload, replay_tick.py and the unfixed witness. Did not
  run anything. Not covered: exact line numbers in test_classify.py, and whether the positive replay
  prints as the plan expects (it needs the code change first).
self_confidence: 0.8   # about 0.9 on "no Blocking defect in Tasks 4 and 6"; about 0.55 on the grade of A1
