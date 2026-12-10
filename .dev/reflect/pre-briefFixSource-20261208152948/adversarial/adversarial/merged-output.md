# Provenance: produced by /sc:adversarial
# Base: Variant 2 (variant-2-original.md, qa card, opus class); incorporated from Variant 1 (variant-1-original.md, analyzer card, haiku class)
# Merge date: 2026-12-08
# Plan: refactor-plan.md (7 planned changes)
persona: qa
model_class: opus
model: claude-gw-tier1a[1m]
# Source: header verdict from Variant 1 (X-001), Change 1; self_confidence lowered 0.80 to 0.75, Change 1
verdict: FAIL
self_confidence: 0.75
findings:
  # Source: Variant 2 F1 (base) body and evidence; Variant 1 F2 grade, plan_ref and fix; Change 2 (Change 6 gloss for A4; Change 7 order)
  - id: F1
    grade: Blocking
    plan_ref: Task 3 (plan line 61); Task 4 (plan lines 75-79); Task 5 report contents (plan line 93)
    evidence: tests/paid/test_terminal_asks_real.py:125-126 (`message = suite.wait_relay(ask_id)` runs before `scan = timing.check_scan(...)`); calls of delivered_within_limit only at test_terminal_asks_real.py:318, 378, 525, 601, 662 (C1, C2, C4, C5, C6), and C6 passes `notes.setdefault(ask_id, {})`
    claim: Blocking (Decision): Task 4 sets `notes["coordinator_tools"]` "right after scan = ...". When Task 3's new menu check raises HarnessError inside wait_relay, that line never runs, so the list is missing in exactly the failure this plan targets. C0 and C3 never call delivered_within_limit, and C6 nests the list under the ask id. So Task 5's "the coordinator_tools list of each case" cannot be filled from the case evidence. The spec's R4 stays met because Suite.save copies the coordinator transcript and screen on every case exit (harness.py:750-771); the defect is that Task 4's own required behaviour, a per-case structured list, cannot be delivered on the failure the plan targets. This is the failure that A4 (the failure evidence includes the coordinator screen and tool calls) is meant to document.
    fix: Record `coordinator_tools` where every case ends, in the `finally` of `case` before `suite.save`, or in Suite.save when `self.coordinator.transcript` is set. Add a free test that raises the menu HarnessError through the real case context and checks the saved `coordinator_tools` list (the planned 'no relay message' assertion test exercises a different path).
  # Source: Variant 2 F4 (base) body, evidence and fix; Variant 1 F1 wording ("provides no handoff", "names no owner"); Change 3
  - id: F2
    grade: Medium
    plan_ref: Constraints (plan line 22)
    evidence: source.md:31 "One pull request on branch `ironbelly/issue-1142-brief` into `integration` on IronbellyOrg/IronClaude, opened with `/sc:pr-submit --monitor 3` after the run; no merge, no issue close, no tag."
    claim: The plan says only "the executor commits nothing and opens no pull request" and provides no handoff. It names no owner for the required pull request and never says when it is opened, and the coverage matrix has no row for it. Under the standing practice, the PR is opened after /sc:implement, so nothing inside the plan depends on this.
    fix: Add one line: after Task 5, the PR is opened with `/sc:pr-submit --monitor 3` outside the executor; no merge, no issue close, no tag.
  # Source: Variant 1 F3 (evidence line and cap facts), re-graded from Blocking to Medium; Change 4
  - id: F3
    grade: Medium
    plan_ref: Task 5, line 91
    evidence: tests/paid/test_terminal_asks_real.py:94-99; tests/paid/budget.py:37; tests/paid/budget.py:201-204
    claim: Medium (Decision): 'stop' is not defined. An ordinary assertion failure only calls `case_failed()`, and the stop comes at the cap of two failed cases (`MAX_FAILED_CASES = 2`), so the later cases can still start after the first failure.
    fix: Change the sentence to say what stop means: do not start another run (no rerun), and name the cap (`MAX_FAILED_CASES=2`, `budget.py:37`); the cases after the stop are reported as skipped with the reason. Do not add a first-failure stop; the spec asks for C0 to C6 once.
  # Source: Variant 2 F2 (base), unchanged; Change 7 (reorder)
  - id: F4
    grade: Medium
    plan_ref: Constraints (plan line 24); Task 3
    evidence: source.md:32 "UNVERIFIED items stay marked until settled: R2's flag, whether R1's wording is enough, and the wrapped terminal text of the question menu on other screens."
    claim: The plan marks only two of the three UNVERIFIED items. It drops the wrapped menu text, yet Task 3 relies on exact substrings ("Enter to select" and "Esc to cancel"). On a narrower terminal those strings may wrap, the check would quietly miss the menu, and the suite would fall back to the full wait.
    fix: Add the third UNVERIFIED item to Constraints and Task 3. Have Task 5's report say whether the check ever matched or missed on a real screen.
  # Source: Variant 2 F3 (base) with the factual slip in the claim repaired; Change 6 (Change 7 order)
  - id: F5
    grade: Medium
    plan_ref: Task 5 report contents (plan line 93) and acceptance (plan line 97)
    evidence: source.md:24 "Write `./artifacts/rerun-report.md` with each case result and the first-time gates"; earlier report .dev/tasks/done/TASK-WF-designSpec-20261204-231345/artifacts/rerun-report.md:49-57 (gate table: C0 sender summary, relay message parsed with the ledger row, wrapped C3 summary parse, title, sweep)
    claim: Task 5 lists the exact command, the spend, each case result with its relay body, the coordinator_tools list, the C4 push type and receipt, and the title and sweep captures, but never names the first-time gates table, and its acceptance does not check for it. The C0 summary gate, the parsed-relay gate and the C3 wrapped-summary gate are only implied by the case results.
    fix: Add "the first-time gates table, as in section 4 of the earlier rerun-report.md" to Task 5's report contents and its acceptance.
  # Source: Variant 2 F5 (base), fix rewritten to one pinned phrase (base weakness L1); Change 7 (reorder)
  - id: F6
    grade: Medium
    plan_ref: Task 1 acceptance (plan lines 36-37)
    evidence: source.md:20 "the only tool the coordinator uses is the Bash `orca-ide orchestration check` loop"
    claim: Task 1's body asks for "the only tool you use is Bash for the check command", but none of the acceptance pins checks it. A brief without that clause would still pass the updated test.
    fix: Pin the phrase 'only tool' in the brief test and add it to the Task 1 acceptance list.
  # Source: Variant 2 F6 (base); Change 6 (INF gloss) and Change 7 (cross-reference renumbered)
  - id: F7
    grade: Note
    plan_ref: Coverage matrix (.dev/reflect/pre-briefFixSource-20261208152948/artifacts/coverage-matrix.md, per the brief's slice)
    evidence: source.md:28-32 (section 3, Constraints) has no INF row; INF-003 and INF-005 quote only the first clause of R3 and R5
    claim: The matrix leaves out every Constraints span: scope, free-before-R5, the 148-passed baseline, the PR, and the UNVERIFIED marks. It also leaves out the later clauses of R3 ("never raises on an unreadable screen", "no model call") and R5 (first-time gates, U3 inputs); INF-003 and INF-005 (the matrix rows for R3 and R5) quote only the first clause of each. The plan itself covers the R3 clauses (plan line 61). The R5 and Constraints gaps are F2, F4 and F5.
    fix: Add inferred rows for source.md:28-32 and for the sub-clauses of R3 and R5.
  # Source: Variant 2 F7 (base), unchanged; Change 7 (reorder)
  - id: F8
    grade: Note
    plan_ref: Task 5 acceptance (plan lines 96-97)
    evidence: plan line 96 "or the task ended as blocked with the missing-go reason and no spend" vs plan line 97 "`./artifacts/rerun-report.md` and `./artifacts/u3-gate-inputs.md` exist ..."
    claim: The second criterion has no condition, so it cannot be met on the blocked path that the first criterion allows.
    fix: Make the line 97 criterion conditional on go.md existing.
  # Source: Variant 2 F8 (base), unchanged; Change 7 (reorder)
  - id: F9
    grade: Note
    plan_ref: Task 3 acceptance (plan line 66); Task 2 (plan line 47)
    evidence: source.md:38 "A free test feeds `C1-coordinator.txt` ..."; source.md:21 "(or the exact flag the installed `claude --help` lists)"
    claim: The test uses only a trimmed tail of the captured screen, not the whole file, so it never shows that the Bash-result lines above the menu leave the check unaffected. Task 2 also has no branch for the case where `claude --help` lists a different flag spelling, because its test hardcodes `--disallowedTools`.
    fix: Copy the full captured screen as the fixture, and say what Task 2 does if the help text shows another flag name.
# Source: checked text from Variant 2 (base) with A2 gloss (Change 6); closing verdict sentence replaced (Changes 1 and 5); last four sentences from Variant 1 `checked` (Change 5); id mapping (Change 7)
checked: I read the whole plan, the spec body, and these sources: harness.py (Session, Suite.setup, _claude, _first_run_prompts, start_worker, transcript, screen, Orca.call at 140-164, which turns OSError and ValueError into HarnessError, and save at 750-771), test_terminal_asks_real.py (case at 81-101, delivered_within_limit at 118-176, every start_worker and claude_command call site), timing.records (it raises on a missing file, so tool_names must catch that, as the plan says), and test_harness.py (the brief test, test_wait_relay_returns_the_earliest_relay_message_or_none at 1180-1194, which uses handle "h", so the plan's screen patch is needed to keep the live Orca from being called). Points I confirmed: the sender and C2 launches go through start_worker, so the start_worker check of A2 (launch flags) covers them; C4 calls claude_command with 4 arguments, which stay byte-identical; the new brief pins do not break the model-id or absolute-path checks ("AskUserQuestion" contains no banned model name, and "asks a person" does not contain "ask a person"); a HarnessError raised in the probe leaves wait_for before any sleep and sets suite.halted through case; with message-first order, C0 still passes. Confirmed the historical AskUserQuestion call and the captured menu footer. No commands were run and no files were changed. Installed flag parsing, test results and paid behavior remain unverified. Finding ids F1 to F9 are the judge's ids C-001 to C-009 in the same order. Verdict FAIL because one Blocking finding (F1) stands; the other eight are Medium or Note.
reviewer_model_self_report: claude-gw-tier1a (Claude, Anthropic)
