# Reviewer 2 brief (qa)

Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md. Plan: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md. Mode: UC-1 pre-execution review of a plan; nothing has been implemented. Lens, qa: audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check that every acceptance criterion of the spec can be verified by a step in some task, and that each task's acceptance criteria are testable as written.

Return your result as the final message of your turn: a card in YAML, nothing else. Fields:
reviewer: <N>
persona: <persona>
verdict: PASS | FAIL   # FAIL only when a Blocking finding exists
findings:
  - id: F1
    grade: Blocking | Medium | Note
    claim: <one or two sentences>
    evidence: [<file:line, the line you Read>]
    consequence: <what changes if it is corrected>
    inferred: false | true   # true when you could not cite a line
self_confidence: <0.00-1.00>
reviewer_model_self_report: <the model you are running as, one line>
Grade by consequence, not label. Blocking only when correcting the text would change a named decision, outcome or acceptance check the plan rests on, or a required step is absent, or following the plan would lose data or act outside its scope; name which. A defect in substance that nothing named rests on is Medium. Wording, formatting, a wrong tag or line number on a true statement is a Note. A zero-finding review is valid: say what you checked. Do not invent findings. You are read-only: no commands, no edits; audit the supplied evidence plus what you can Read, Grep and Glob in the checkout at /home/coder/workspaces/worktrees/IronClaude/issue-1452. Re-Read every file:line before you cite it. Call codegraph tools only because the run state line says index_state=fresh, passing that projectPath. A claim you cannot ground is tagged inferred: true. The Tier 1 card below was written by the same session that wrote the plan: treat it as a lead to test, not as a verdict, and disagree with it where the evidence says so.

## T1 card excerpt

# Verdict
The five-task plan covers 12 of 15 requirement rows by deterministic matching; the 3 unmatched rows are carried by the Constraints section and Task 5's acceptance, not by a task of their own. One test in Task 4 is under-specified and one spec criterion (the 400-line diff cap) has no verifying step. No requirement is contradicted.

# Coverage (spec has no labeled IDs: parsed 0, inferred 15; full matrix in artifacts/coverage-matrix.json)
- Matched by containment (ratio >= 0.6): INF-001, 002, 003, 004, 005, 006, 007, 008, 012, 013, 014, 015 (12 of 15, coverage_pct_union 0.8).
- Unmatched: INF-009 (source.md line 40, "limited to the files listed under Files ... make verify-sync"), INF-010 (source.md line 41, diff under 400 lines, else split phase 3), INF-011 (source.md line 11, only marker asks are merged).
- INF-011 is stated in the plan Constraints (plan line 20) and shaped into Task 1 (merge only kind marker). INF-009 is carried by Task 5 acceptance (plan line 93: make test, make lint, make verify-sync). INF-010 is stated in the plan Constraints (plan line 22) but no task has an acceptance step that measures the diff.

# Findings
F1 (Medium) Task 4 test "a payload of five equal marker copies relays exactly one message" (plan line 73) does not say how the payload is built. `send` relays every pending row it is given (src/superclaude/cli/asks/relay.py lines 489 to 513) and `store.observe` keys rows by ask id (src/superclaude/cli/asks/store.py lines 174 to 178), so a hand-made payload with five asks of five ids relays five messages. The test passes only when the payload comes from the real `detect_asks` path after Task 1. Evidence: the two cited ranges.

F2 (Medium) The spec criterion "The diff stays under 400 changed lines" (source.md line 41) has no measuring step in any task. The Constraints (plan line 22) state the rule and the cut order, but Task 5's acceptance (plan lines 91 to 93) checks only tests, lint and sync. An implementer can finish all five tasks and never count the diff.

F3 (Note) Plan Constraints bullet 5 (plan line 23) repeats facts from bullet 1 (plan line 19, never settle or close an ask) and bullet 3 (plan line 21, the seven outside files).

F4 (Note) The optional skip in `check` (relay.py line 437 `pending_relays` call, plan line 71) changes no exit code. On a complete scan `_scan` already closes expired recorded rows through `store.observe` before `check` lists pending rows (relay.py lines 414 to 437; store.py lines 220 to 241); on an incomplete scan `check` returns 0 whether or not rows are pending (relay.py line 442). The plan may drop it, as it already says it will first.

F5 (Medium) No task owns the pull request description, yet the spec requires it to propose a rule for questions settled elsewhere (source.md line 7) and to name the seven outside files (source.md line 30) and to say so when phase 3 is split (source.md line 41). The plan Constraints (plan lines 21 and 22) mention only part of this; the proposal for the settled-elsewhere rule is in no task and no constraint.

F6 (Note) The spec calls the decision-ledger guard "phase 3" (source.md lines 9 and 41) while the plan numbers it Phase 4 (plan lines 80 to 82 and Constraints line 22). The plan is consistent with itself, but the pull request description must use one numbering.

F7 (Medium, unverified lead) The 72 hour expiry reaches only the relay and `record_scan` path (Task 4). `ForwardReader._one` writes `asked` events straight from a transcript with no expiry check (decision_ingest.py lines 1055 to 1063), and a transcript with no cursor entry is read from offset 0 (lines 1026 to 1032). Whether a session idle over 72 hours is ever visited by the forward reader was not checked here. The spec limits the criterion to `record_scan` (source.md line 36), so this is a scope question, not a contradiction.

F8 (Note, unverified lead) Task 2 reads `last_activity` through `getattr` on `row.row`. The troubleshoot run found the field on `SessionRow` (classify.py line 1093); whether a Run-scoped worker row (`orca:` ids, kept by `own_project_asks`, relay.py lines 186 to 187) carries it was not checked here. A row without it is never expired.

# Gaps in grounding
- The test names and helper behavior in tests/sweep and tests/asks were not opened by this card; the plan's line numbers for them (for example tests/sweep/test_asks.py line 1609) are carried from the plan unverified here.
- src/superclaude/cli/sweep/asks.py, report.py, contract.py, probes.py and the `detect_asks` insertion point (plan lines 29 and 45) were read in the workflow's Wave 1 grounding (artifacts/codegraph-grounding.md), not re-read for this card.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-18T19:45:39Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1452 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1452

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:1-58

```markdown
# Remediation: Troubleshoot Report for issue 1452 (ask relay re-sends repeated questions and questions from idle sessions)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/troubleshoot/REPORT.md

## Summary

The ask relay sent 18 messages for 2 questions because the sweep gives every repeat of a marker question its own ask id (one id per assistant record, src/superclaude/cli/sweep/asks.py line 128), and nothing on the relay path looks at how long the asking session has been idle. The owner ruled on 2026-12-18 that repeats of one unanswered question in one session count as one outstanding question, and that a question from a session idle more than 72 hours expires: it is listed once as unanswered and is not re-asked, but it is never settled or closed as answered. The owner gave no rule for questions settled elsewhere, so none is built; the pull request description proposes one.

The fix has three phases, in this order, so the third can be split off if the diff passes the cap of 400 changed lines (the expected size is 410 to 470 changed lines, tests included).

- Phase 1, marker merge: add a helper `_first_copies` in src/superclaude/cli/sweep/asks.py that keeps the earliest copy of every group of equal marker asks of one session (key: the normalised question block `_norm_block(_strip_marker(question))`; an empty block never merges). Call it in `detect_asks` right after the `is_copy` filter and before `_dedupe_announcements`. Only marker asks are merged; dispatch, selection and file asks are not (a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop data). A person's reply between two copies still leaves two asks, because an open marker lies after the last reply.
- Phase 2, 72 hour expiry: in src/superclaude/cli/sweep/report.py add `ASK_EXPIRY_S = 72 * 3600` beside the existing ask limits and a helper `_ask_expired(row, ctx)` that is true only when the row's `last_activity` (read with getattr, default None) is not None and `ctx.now - last_activity` is greater than the limit (a future or equal value is false). `to_json` adds `"expired": bool` to every ask entry. The text report keeps the ask in its table and adds one line after it, `Expired (session idle over 72 hours; unanswered, not relayed): <ask ids>`, printed only when at least one ask is expired and never containing the words `Ask coverage unknown`. In src/superclaude/cli/sweep/contract.py add `"asks[].expired"` to `CONSUMED_FIELDS`. In src/superclaude/cli/asks/relay.py `own_project_asks` drops an ask whose `expired` is true (a missing key is false), so `record_scan` writes no `asked` event for it; a new `expired_rows(payload)` returns the `row_id` of every ask with `expired` true, parsed defensively like `excluded_rows`; `_scan` passes `excluded_rows(payload) | expired_rows(payload)` to `store.observe`, so an already recorded expired row closes as `coverage_excluded` and never as `reply_observed`; `send` skips expired pending rows through the ledger rule `_excluded` by giving `store.pending_relays` an optional `excluded` argument (default empty), so a row first stored as `orca:<dispatch>` is skipped too, and lists them in `summary["expired"]`. The `check` precheck skip is optional and is the first cut if the diff is too large.
- Phase 3, decision-ledger guard: in src/superclaude/cli/asks/decision_ingest.py `ForwardReader._one`, before a new ask is treated as unseen, skip a marker ask when a cursor `pending` view of kind marker has the same question (compare `payload_hash` where the view holds no question text) and no person's reply (`_is_human_reply`) lies before the ask's record in the batch. The skipped ask writes no `asked` event, enters no `built` list and no views; the old pending view stays waiting. Documented shortcut: the guard sees a person's reply only inside the current batch, so a question mark reply or machine record reply in an earlier read keeps the old view pending.

## Files

- src/superclaude/cli/sweep/asks.py
- src/superclaude/cli/sweep/report.py
- src/superclaude/cli/sweep/contract.py
- src/superclaude/cli/asks/relay.py
- src/superclaude/cli/asks/store.py
- src/superclaude/cli/asks/decision_ingest.py
- tests/sweep/test_asks.py
- tests/asks/test_asks.py
- tests/asks/test_decision_cursor.py
- tests/sweep/test_report.py
- tests/sweep/test_relay_contract.py
- tests/sweep/test_cli_contract.py

Seven of these files lie outside the allowed file list of issue 1452 (report.py, contract.py, decision_ingest.py, test_decision_cursor.py, test_report.py, test_relay_contract.py, test_cli_contract.py); the coordinator acknowledges them before work starts and the pull request description names them.

## Acceptance

- A transcript with one marker question repeated N times with only automated machine records between the copies gives one open ask with the earliest copy's id, and the relay sends exactly one message for it (run uv run pytest tests/sweep/test_asks.py tests/asks/test_asks.py -q).
- A person's reply between two equal marker questions still leaves two asks; two different questions with the same first line but different option lines stay two asks; equal questions in two sessions stay two asks.
- A question in a session whose last activity is more than 72 hours old is flagged expired in the sweep JSON, is listed once in the report as unanswered, is not relayed, writes no decision-ledger asked event through record_scan, and an already recorded row closes as coverage_excluded, never as reply_observed; the new tests carry the word stale in their names (run uv run pytest tests/asks -q -k stale); a session that becomes active again returns to pending and a delivered ask is not sent twice.
- At exactly 72 hours, with no last activity, or with a future last activity, the ask is not expired.
- Three ticks of the decision-ledger forward reader, each reading one equal marker copy with a machine record between, write one asked event; a person's reply between two copies gives two.
- The test tests/sweep/test_asks.py test that expects 31 asks from 30 identical bad markers is rewritten to call the annotate helper directly so the repair lookback stays tested, and a new test shows that the repairs link names the earliest bad copy; tests/sweep/test_report.py, tests/sweep/test_relay_contract.py (TYPES and MUTATION_CLASS) and tests/sweep/test_cli_contract.py carry the new expired key.
- The change is limited to the files listed under Files, with no new lint or type errors (run make test and make lint and make verify-sync).
- The diff stays under 400 changed lines; if it does not, split phase 3 and its tests into a second pull request and say so in the pull request description.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/troubleshoot/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/troubleshoot/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/troubleshoot/tier1-hypothesis.md
- Final design: /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/troubleshoot/adversarial/fix-final-design.md
- Merged proposal: /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/troubleshoot/adversarial/fix-merged.md
- Owner rulings: /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/rulings.md
- Impact lookup: /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/troubleshoot/impact/impact.md

## Pipeline Hardening

pipeline_hardening_verdict: advisory
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

```

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:17-37

```markdown
## Constraints

- Owner rulings of 2026-12-18 bind this plan: repeats of one unanswered question count as one outstanding question; a question from a session idle more than 72 hours expires (listed as unanswered, not re-asked, never settled); no rule for questions settled elsewhere is built.
- Only marker asks are merged. Dispatch, selection and file asks are left alone: a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop an answered event.
- The change touches only the files named in the tasks. Seven of them lie outside the allowed file list of the issue: src/superclaude/cli/sweep/report.py, src/superclaude/cli/sweep/contract.py, src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py, tests/sweep/test_report.py, tests/sweep/test_relay_contract.py and tests/sweep/test_cli_contract.py. The coordinator acknowledges them before work starts and the pull request description names them.
- The diff is expected at 410 to 470 changed lines against the issue's cap of 400, deleted lines included. If it passes 400, Phase 4 and its tests are split into a second pull request, and the optional skip in the `check` precheck of Task 4 is dropped first.
- Seven files are listed as outside the allowed list, and the 72 hour rule must never settle or close an ask: it only stops re-asking and lists the ask as unanswered.

## Phase 1: Merge repeated marker questions in the sweep detector

## Task 1: Merge equal marker asks of one session into the earliest copy

Add a helper `_first_copies(asks)` in src/superclaude/cli/sweep/asks.py and call it inside `detect_asks` (line 679) on the `markers` list right after the `is_copy` filter (lines 723 to 725) and before `_dedupe_announcements` (called at line 728). For asks with kind `marker`, the helper builds the key `_norm_block(_strip_marker(ask.question))` (both helpers already exist, lines 270 and 254), never merges an ask whose key is empty, keeps the earliest copy of every key in record order and drops the later copies; survivors keep their order and every other kind is untouched. An open marker always lies after the last person's reply (line 108), so no reply check is needed inside the helper; `_all_asks` in src/superclaude/cli/asks/decision_ingest.py (line 749) calls `detect_asks` once per piece cut at each person's reply, so copies on two sides of a reply are never merged there. Dependents of `detect_asks` that must keep working: `_tail_from_bytes` in src/superclaude/cli/sweep/probes.py (call at line 951) and `_all_asks` (call at line 766).

In tests/sweep/test_asks.py add tests that use the existing helpers `_text`, `_tail`, `_refusal` and the `_all_asks` test helper: N equal marker copies with only machine records between them (a user record with `isMeta` true) give one ask with the earliest id and `moved_on` true; a person's reply between two equal copies gives two asks (marker against marker, the existing test at line 612 covers marker against Bash); the sequence A, B, A gives A (first copy) and B; two questions with the same first line and different option lines stay two asks; copies that differ only in whitespace merge; the same text in two sessions keeps two ids; two equal bad markers, a hook refusal and a fixed marker give a `repairs` link that names the earliest bad copy's id. Rewrite `test_a_repair_links_to_the_latest_of_many_identical_failing_asks` (line 1609): 30 identical bad markers now merge to one, so the test builds 30 hand-made `AskEvidence` values and calls `asks._annotate` directly so the repair lookback (`_REPAIR_LOOKBACK`, line 606) stays tested.

Acceptance criteria:
- A transcript with one marker question repeated five times with only automated machine records between the copies returns exactly one ask from `detect_asks`, and its id is the earliest copy's id (src/superclaude/cli/sweep/asks.py, tests/sweep/test_asks.py).
- A person's reply between two equal marker questions still leaves two asks, two questions that differ in their option lines stay two asks, and equal questions in two sessions keep two ids.
- The rewritten repair test still exercises the lookback of `_annotate` and a new test shows `repairs` equal to the earliest bad copy's id.
- Run uv run pytest tests/sweep/test_asks.py tests/asks/test_asks.py tests/asks/test_decision_cursor.py -q and every test that passed before still passes, apart from the rewritten one.
```

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:80-93

```markdown
## Phase 4: Keep the decision ledger at one open row per repeated question

## Task 5: Guard the decision-ledger forward reader against repeats arriving in later reads

Depends on: Task 1

In src/superclaude/cli/asks/decision_ingest.py, in `ForwardReader._one` (line 1016), inside the loop over `_all_asks(usable, session)` (line 1055) and before a `held is None` ask is treated as new (line 1058), skip a marker ask when a cursor `pending` view of kind marker has the same question (compare the normalised question text, or `payload_hash` where the view holds no question text) and no person's reply (`_is_human_reply`, already imported) lies before the ask's record in this batch. The skipped ask writes no `asked` event, enters neither `built` nor the views, and the old pending view stays waiting so a later reply still settles it. Document the shortcut in a comment: the guard sees a person's reply only inside the current batch, so a question mark reply or a machine record reply in an earlier read keeps the old view pending.

In tests/asks/test_decision_cursor.py add tests that use the helpers `world`, `tape_path`, `put`, `tick`, `asked_events` and the builders of tests/asks/test_decision_matching.py (`says`, `person`): three ticks, each reading one equal marker copy with an `isMeta` wake record between, write exactly one `asked` event; a person's reply between two copies gives two `asked` events; a different question after a pending one is still recorded.

Acceptance criteria:
- Three ticks of the forward reader over one repeated marker question leave one open row in the folded decision ledger, where the unmodified reader wrote three (src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py).
- A person's reply between two copies still gives two rows, and the old pending view is still settled by a later reply.
- Run uv run pytest tests/asks -q and make test, make lint and make verify-sync pass.
```

## Coverage slice

| Requirement | Spec line | Match | Plan task | Quote |
|---|---|---|---|---|
| INF-001 | 34 | containment (0.86) | Task 1 | A transcript with one marker question repeated N times with only automated machine records between the copies gives one open ask with the earliest copy's id, and the relay sends exactly one message for it |
| INF-002 | 35 | containment (1.00) | Task 1 | A person's reply between two equal marker questions still leaves two asks; two different questions with the same first line but different option lines stay two asks; equal questions in two sessions stay two asks. |
| INF-003 | 36 | containment (0.74) | Task 4 | A question in a session whose last activity is more than 72 hours old is flagged expired in the sweep JSON, is listed once in the report as unanswered, is not relayed, writes no decision-ledger asked event through record_scan, and an already recorded row closes as coverage_excluded, never as reply_observed |
| INF-004 | 36 | containment (0.95) | Task 4 | the new tests carry the word stale in their names (run uv run pytest tests/asks -q -k stale); a session that becomes active again returns to pending and a delivered ask is not sent twice. |
| INF-005 | 37 | containment (1.00) | Task 2 | At exactly 72 hours, with no last activity, or with a future last activity, the ask is not expired. |
| INF-006 | 38 | containment (1.00) | Task 5 | Three ticks of the decision-ledger forward reader, each reading one equal marker copy with a machine record between, write one asked event; a person's reply between two copies gives two. |
| INF-007 | 39 | containment (0.89) | Task 1 | The test tests/sweep/test_asks.py test that expects 31 asks from 30 identical bad markers is rewritten to call the annotate helper directly so the repair lookback stays tested, and a new test shows that the repairs link names the earliest bad copy |
| INF-008 | 39 | containment (0.83) | Task 3 | tests/sweep/test_report.py, tests/sweep/test_relay_contract.py (TYPES and MUTATION_CLASS) and tests/sweep/test_cli_contract.py carry the new expired key. |
| INF-009 | 40 | none (0.54) | none | The change is limited to the files listed under Files, with no new lint or type errors (run make test and make lint and make verify-sync). |
| INF-010 | 41 | none (0.36) | none | The diff stays under 400 changed lines; if it does not, split phase 3 and its tests into a second pull request and say so in the pull request description. |
| INF-011 | 11 | none (0.50) | none | Only marker asks are merged; dispatch, selection and file asks are not |
| INF-012 | 12 | containment (0.92) | Task 4 | `send` skips expired pending rows through the ledger rule `_excluded` by giving `store.pending_relays` an optional `excluded` argument (default empty), so a row first stored as `orca:<dispatch>` is skipped too, and lists them in `summary["expired"]`. |
| INF-013 | 13 | containment (0.93) | Task 5 | The skipped ask writes no `asked` event, enters no `built` list and no views; the old pending view stays waiting. |
| INF-014 | 12 | containment (0.82) | Task 2 | The text report keeps the ask in its table and adds one line after it, `Expired (session idle over 72 hours; unanswered, not relayed): <ask ids>`, printed only when at least one ask is expired and never containing the words `Ask coverage unknown`. |
| INF-015 | 12 | containment (1.00) | Task 3 | In src/superclaude/cli/sweep/contract.py add `"asks[].expired"` to `CONSUMED_FIELDS`. |
