# Reviewer 3 card (persona refactorer, model class opus). Saved by the orchestrator on receipt; the reply's trailing prose is kept as a comment.
reviewer: 3
persona: refactorer
verdict: FAIL
findings:
  - id: R1
    grade: Blocking
    blocking_reason: Missing
    claim: The spec requires a settled Orca row to be run through the sweep's to_json and to carry lifecycle == "settled". Task 3 only checks the existing test_watch_contract fixture, which has a single transcript (person session) row and no Orca row, so that row's lifecycle is "unknown". Task 3 also contains an escape clause that lets the executor move the producer check to the classifier test and simply mention this in the pull request.
    evidence: source.md:30 ("a settled Orca row run through the sweep's `to_json` carries `lifecycle == "settled"`"); plan Task 3 at TASK-WF-...md:60 (pin is "one of settled, running or unknown") and :66 (the fallback clause); tests/sweep/test_watch_contract.py:30-59 (fixture is "one transcript session", "the sweep has one row"); tests/sweep/test_module_stages.py:41-43 (worker-list answered with {"workers": []}); src/superclaude/cli/sweep/classify.py:949-954 (no Orca observation gives "unknown"); src/superclaude/cli/sweep/report.py:886-887 (to_json writes dimensions.lifecycle from row.lifecycle)
    consequence_if_corrected: Task 3 must add a test that builds a real settled Orca row in the to_json path. The fallback must stop being an option the executor can pick without asking. As written, Task 3's acceptance check passes while the spec's named producer check is missing.
    suggested_fix: In Task 3, tell the executor to override the world fixture's `patch_orca.respond(("orchestration","worker-list",...))` (and worker-show, if the sweep needs it) with one worker whose outcome is `succeeded`, then assert that row's `detail.dimensions.lifecycle == "settled"`. Change the fallback from "the pull request says so" to "stop and ask", which matches the scope guard at source.md:45. Whether the fixture can do this without a non-allowed file is [INFERRED] and not checked.
  - id: R2
    grade: Blocking
    blocking_reason: Decision
    claim: Task 4's acceptance check "a grep of the diff shows no `startswith`, `in` or regular expression added for an exemption" fails on the code Task 4 itself tells the executor to write. The prescribed code adds lines with `startswith` and `in` (the comprehension `[n for n in row["notes"] if n.startswith(UNREAD_NOTES)]`, plus `dispatch in gone_only` and Task 6's `row_id in cleaned`). A grep cannot judge the "for an exemption" qualifier.
    evidence: plan TASK-WF-...md:20 (Constraint: never use startswith, in or a regex for an exemption), :79 (prescribed comprehension with startswith; "dispatch is in gone_only"), :85 (the grep acceptance check), :106 (`cleaned=row_id in cleaned`); current trigger rule at src/superclaude/cli/coord_watch/observation.py:190
    consequence_if_corrected: The wording of the acceptance check changes so a verifier can run it. As written, a strict verifier fails correct code, or the check has to be waived by judgment, which hides what it is meant to catch.
    suggested_fix: Reword the Task 4 check and the Constraint to "no substring `in`, `startswith`, `removeprefix`-based match or regex applied to a lifecycle, note or reason text in the new exemption branches. Set membership of a dispatch id in `gone_only`/`cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed".
  - id: R3
    grade: Medium
    blocking_reason: null
    claim: Task 2 adds four keyword arguments to the scan() helper (lifecycle, notes, sources, observed_at) but none for rule. The helper hardcodes "rule": "running". Task 2's live-shaped scan needs one row with rule `terminal_ask`, and Task 5's cleanup sequence needs rule `fallback`, so the executor cannot build either case from the helper as described.
    evidence: tests/coord_watch/test_module.py:41-61 (`"rule": "running"` hardcoded; rows are (row_id, cls, kind) tuples); plan TASK-WF-...md:49 (keyword list), :51 ("one of them rule `terminal_ask`"), :96 ("rule `fallback`")
    consequence_if_corrected: The helper gets a per-row `rules` mapping. Without it, the executor will improvise or the cases quietly lose their rule values.
    suggested_fix: Add `rules` (a mapping from row id to rule, default "running") to Task 2's list of scan() keyword arguments.
  - id: R4
    grade: Note
    blocking_reason: null
    claim: Task 5 says the existing `Row(...)` keyword construction is at the diff_fields tests near lines 291-326 of test_observation.py. Those tests actually build rows through `as_row` (observe), and test_observation.py does not import `Row`. The keyword form is in test_changes.py and test_pending.py.
    evidence: tests/coord_watch/test_observation.py:14-22 (imports, no Row), :286-288 (as_row), :291-327; tests/coord_watch/test_changes.py:37-48; tests/coord_watch/test_pending.py:40-51
    consequence_if_corrected: Only the citation changes. The executor also needs to import Row.
    suggested_fix: Point to test_changes.py:37 for the keyword form and add "import Row from observation".
  - id: R5
    grade: Note
    blocking_reason: null
    claim: Task 4's acceptance asks for "the unread count of the same payload is 0 of 23", but replay_tick.py only prints `complete` and the tick outcome, not an unread count. Separately, Task 5 says candidate dropping is "pinned by a case in test_observation.py that calls diff_fields". diff_fields only returns a list; the candidate pop happens in changes.detect.
    evidence: artifacts/replay_tick.py:13,24; src/superclaude/cli/coord_watch/changes.py:303-308; plan TASK-WF-...md:84, :96
    consequence_if_corrected: Wording only. Say how the unread count is obtained, and pin candidate dropping at module level, which Task 5 already does through test_module.
    suggested_fix: Say "count rows with `unread` True on the observe() result", and move the candidate-drop pin to the test_module sequence.
verified_ok:
  - "Every file the plan edits is in the issue's allowed set (observation.py, test_observation.py, test_module.py, test_watch_contract.py, test_classify.py). Not editing probes.py, classify.py or test_probes_allowlist.py is allowed (plan :19; source.md:15-20,45)"
  - "Dependencies are not circular and the order works: 1 -> 2 -> 4, 3 -> 4, 4 -> 5 -> 6 -> 7. The equality pin in Task 1 fails until Task 4 adds the constant, as Task 1's acceptance says (plan :38,:41,:73,:92,:104,:117)"
  - "Part B (the cleaned guard) is required by the spec, not added scope (source.md:10, :28). Without it, once Part A makes a cleaned row read, detect would turn finished -> could-not-determine into a class_changed candidate (changes.py:303-318). Putting the guard in diff_fields keeps changes.py unedited; returning [] makes detect pop the candidate (changes.py:305-308); the new_decision path runs before diff_fields, so a cleaned row that gains a decision still sends one (changes.py:298-302)"
  - "diff_fields has a single production caller, at changes.py:305; _unread_rows has a single caller, at observation.py:248; nothing in coord_watch serializes Row with asdict"
  - "A defaulted `cleaned` field keeps the keyword-built Row helpers valid (test_changes.py:37-48, test_pending.py:40-51)"
  - "No test pins wording that this change touches. The `worktree removed: contract gone` text is pinned only through probes.WORKTREE_GONE_REASON (probes.py:2133; test_probes_allowlist.py:4185 and others), and probes.py is not edited. The exit note text is pinned at test_classify.py:93, and classify.py is not edited"
  - "Existing unread tests keep passing because lifecycle defaults to absent: the parametrized NOTE_EXITED_UNREADABLE case at test_observation.py:170-191 and the contract-not-readable case at :223-229"
  - "Keep-incomplete cases already pass today: ASK_SOURCE_PREFIXES = ('claude project ', 'transcript ') (report.py:88) and the worker-list gap rule (observation.py:251-254). The not_seeded check in test_quiet_tick uses an unscanned `orca worker-list` source (tests/engine/fake_modules.py:297-301), which the plan does not change"
  - "Lifecycle values: settled for succeeded, partial and failed; unknown when there is no outcome; running otherwise (classify.py:106,121-122,949-954)"
  - "Task 7's thirteen members add up: 2 + 5 + 4 + 1 + 1 = 13 (plan :119); replay_tick.py prints the `observe -> Observation complete =` and `tick outcome =` strings its acceptance expects (replay_tick.py:13,24)"
checked: The brief; source.md; the plan (all 7 tasks, Constraints, Depends on and Acceptance lines); codegraph-grounding.md; observation.py in full; changes.detect (codegraph, lines 210-355); the test_observation.py helpers and lines 160-334; test_module.py lines 1-110 and 300-339; test_changes.py:37 and test_pending.py:40 helpers; test_watch_contract.py in full; test_module_stages.py world fixture; test_probes_allowlist.py 4160-4199 and 4380-4429; classify._lifecycle/_settled; report._row_detail; ASK_SOURCE_PREFIXES; test_quiet_tick not_seeded test and fake_modules incomplete source; artifacts folder, replay_tick.py, hc1-negative-witness-unfixed.txt; greps for the gone text, the exit note, not_seeded/stuck_partial, _unread_rows/_parse_row callers, asdict/replace.
self_confidence: 0.75
# reviewer's closing note: Not checked: whether the sweep test world can actually produce a settled Orca row through to_json without touching a file outside the allowed list. The suggested fix for R1 assumes it can. R2 is graded Blocking under the brief's "broken plan check" rule, but the fix is a one-line rewording.
