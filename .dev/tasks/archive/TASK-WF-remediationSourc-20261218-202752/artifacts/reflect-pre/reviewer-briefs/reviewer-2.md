# Reviewer 2 brief (qa)

Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md. Plan: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md. Mode: UC-1 pre-execution review of a plan; nothing has been implemented. Lens, qa: audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check that every acceptance criterion of the spec can be verified by a step in some task, and that each task's acceptance criteria are testable as written.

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
This plan replaces one that a Tier 2 review failed on two Blocking findings (the reply test that cannot pass at sweep level, and the missing pull request description duties). Both are addressed in the text. The review feedback section of the source (source.md lines 59 to 86) asks for twelve Medium fixes; the matrix below maps 26 of 30 requirement rows to a task, and the four unmatched rows are carried by the Constraints or by task text that the containment rule scores below 0.6. No requirement is contradicted. Two clarity problems remain in Task 5 and in the size estimate.

# Coverage (spec has no labeled IDs: parsed 0, inferred 30; full matrix in artifacts/coverage-matrix.json)
- Matched by containment (ratio >= 0.6): 26 of 30, coverage_pct_union 0.8667, S_dev_density 0.1333.
- Unmatched: INF-004 (source.md line 36, new tests carry the word stale; the plan names the tests by id instead and says why, plan line 25), INF-017 (source.md line 66, the pull request description duties; carried by the Constraints bullet at plan line 26, which the matcher does not read because it only compares task items), INF-023 and INF-024 (source.md lines 75 and 76, the two `shortcut:` comments; carried in Task 1 and Task 5 text at plan lines 32 and 121, below the 0.6 ratio).
- Review feedback rows M1, M2, M3 to M14 map as: M1 Task 1 (plan lines 30 to 52) and Constraints (plan line 21); M2 and M3 Constraints (plan lines 24 to 26); M4 and M5 the closing acceptance of Task 4 (plan lines 112 and 113) and Task 1's run command (plan line 52); M6 and M14 Task 4 tests (plan lines 98 to 104); M7 Task 5's fourth test (plan line 127); M8 and M9 the two `shortcut:` comments; M10 `_marker_key` (plan line 32); M11 `_is_expired` and `expired_rows` (plan line 92); M12 the test ids; M13 Task 1 tests (plan lines 42 and 43).

# Findings
F1 (Medium) Task 5 reuses Task 1's key helper, but `_marker_key(ask)` takes an ask and the cursor `pending` view of Task 5 is a dict that holds the raw question text (src/superclaude/cli/asks/decision_ingest.py:820). `_block_text` needs only `ask.question` (src/superclaude/cli/sweep/asks.py:153 to 157). Task 5 leaves the signature to the implementer ("read `_block_text` ... to see what the helper needs", plan line 121), so Task 1 and Task 5 can disagree on it. Fix: define `_marker_key(question)` over the question text in Task 1.

F2 (Note) The expected diff size "460 to 530 lines" (plan line 23) has no recorded basis; the source's own estimate is 410 to 470 (source.md line 9) before the new tests. The size rule does not depend on it because Task 4 counts the real diff.

F3 (Note) The Task 4 test "test_stale_transcript_row_is_skipped_when_the_sweep_names_it_as_orca" (plan line 100) does not say which ids it builds; the Task 4 text (plan line 92) gives the rule (a row stored as `transcript:S` while the payload names it `orca:D` with an ask id `ask1:S:...`).

F4 (Note) Task 4's closing acceptance counts the diff "against the integration branch" (plan line 112) without naming the ref; the repository's pull request base is `origin/integration`.

F5 (Medium, unverified lead from the calibrator) The merge keeps the earliest copy, so the surviving ask keeps that copy's `record_ts` and `moved_on`. The report ages an ask from `record_ts` (src/superclaude/cli/sweep/report.py:345 to 350) and `_marker_asks` sets `moved_on` true for every copy that has a later assistant record (src/superclaude/cli/sweep/asks.py:110). The plan does not name this change of reading and no test asserts it beyond `moved_on` true in the five-copy case.

F6 (Note, from the calibrator) A merged-away later copy that was already stored as a row closes as `reply_observed` on the next complete scan (src/superclaude/cli/asks/store.py:229 to 241). The plan lists this as a pull request description limit (plan line 26) but no task test covers it.

# Checked and found consistent
- `_block_text`, `ask_format.check(text, source=...)` and the `is_copy` filter exist where the plan says (src/superclaude/cli/sweep/asks.py:153, src/superclaude/cli/sweep/ask_format.py:488, src/superclaude/cli/sweep/asks.py:723 to 728).
- `ask_format.parse` reads a key line only at column 0 (src/superclaude/cli/sweep/ask_format.py:210), so the check part of the merge key is needed to keep an indentation-only repair apart.
- `tests/asks` holds three older tests whose names contain "stale" (tests/asks/test_decision_matching.py:296 and :1191, tests/asks/test_decision_rollup.py:902), as plan line 25 says.
- Task order and `Depends on` lines point to lower tasks only; every task has acceptance criteria; four phases, within the standard cap.

# Gaps in grounding
- The test names and helpers in tests/sweep and tests/asks that the plan quotes by line (for example tests/sweep/test_asks.py:1609, 1397, 612) were verified in the first run's review; the new test ids are not checked against the repository.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-18T19:45:39Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1452 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1452

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md:1-86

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

## Review Feedback

The first plan for this source, package TASK-WF-remediationSourc-20261218-194539, was reviewed by /sc:reflect (pre-execution, Tier 2, two reviewers, adversarial merge). It has 2 Blocking, 12 Medium and 10 Note findings, so it was archived and this source asks for a new plan. The reflect report is at .dev/tasks/archive/TASK-WF-remediationSourc-20261218-194539/artifacts/reflect-pre/REPORT.md and the full finding list (M1 to M24, with evidence and the change each needs) is at .dev/tasks/archive/TASK-WF-remediationSourc-20261218-194539/artifacts/reflect-pre/adversarial/merged-reviewer-card.md. The new plan keeps the design of the three phases above and changes only what the findings below require. Facts checked by the orchestrator: sweep/asks.py line 108 drops a marker that has a later person's reply, so the sweep returns one ask for marker, reply, marker; the ledger reader in decision_ingest.py cuts the transcript at each reply and so returns two; `ask_format.parse` reads a key line only at column 0 (ask_format.py line 210 matches the raw line), so an indented `Options:` line is a hard failure.

### Blocking findings the new plan must fix

- M1: the Phase 1 test and acceptance "a person's reply between two equal marker questions leaves two asks" cannot pass at sweep level. The new plan states that at sweep level a reply between two equal copies leaves one open ask, the later copy, and that two asks exist only through the decision-ledger reader (`_all_asks` in decision_ingest.py), and its tests assert each at its own level. The lines of this source that say "still leaves two asks" (Phase 1 and Acceptance) carry the same contradiction: the plan says so in its constraints and the pull request description repeats it.
- M2: the pull request description duties are in no task or constraint. The new plan lists them in its Constraints: the proposed rule for questions settled elsewhere (not built; proposed text: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay), the seven outside files, the notice that the decision-ledger guard (spec phase 3, plan Phase 4) was split off when it is, and the limits listed under the Medium findings below.

### Medium findings the new plan must not repeat

- M3: use one phase numbering. The spec's phase 3 is the decision-ledger guard; the plan names it Phase 4 because the standard depth needs four phases. The plan says so in its Constraints and in the pull request description duties.
- M4: the plan measures the diff. The cap rule says "under 400 changed lines, deleted lines included, not counting files under .dev/tasks"; the closing acceptance of the last relay task counts the lines with the numstat view of the diff against the integration branch and decides the split before the decision-ledger guard task starts.
- M5: the full checks (make test, make lint, make verify-sync) and the file-list check run in the same closing acceptance, so they run whether or not the guard task is split off; the first task's run command also covers the decision-ledger tests that call `detect_asks` (tests/asks/test_decision_matching.py, tests/asks/test_decision_rollup.py, tests/asks/test_decision_view.py).
- M6: the test "five equal marker copies relay one message" builds its payload from a five-copy transcript through `detect_asks` and then calls `relay.send` with a fake sender.
- M7: the guard task has a fourth test: tick, skipped copy, then a person's reply in a later tick writes an answered event for the first ask.
- M8: the merge keeps the earliest copy's id only while that copy is inside the transcript tail window (4 MiB read from the end); the first task states this as a `shortcut:` comment with the condition for replacing it, and the pull request description names it.
- M9: the Goal promises one open ask and one relay message; the decision-ledger part is worded as the spec words it (three ticks of the forward reader give one row) because `record_scan` and `ForwardReader` write rows from different earliest copies; the guard task states that two-writer limit as a `shortcut:` comment.
- M10: the merge key must not drop a repaired copy. The key of a marker ask is its normalised block plus whether that block passes `ask_format.check` (the same check `_annotate` uses), so a failing copy and an indentation-only repaired copy stay two asks and the repairs link is kept; a test covers it, and the test that two copies differing only in whitespace merge uses copies that are both valid.
- M11: `own_project_asks` and `expired_rows` use one strict check (the value is the boolean true); `expired_rows` returns the row id of each expired ask and also `transcript:<session>` taken from its ask id, so a row stored under another id form is closed or skipped too; a test covers a row stored as `transcript:S` while the sweep names it `orca:D`.
- M12: the new tests are named by test id in the acceptance criteria and the run command lists those ids, because `-k stale` already matches three older tests and passes with none of the new ones.
- M13: the first task also tests that an empty question block never merges and that equal selection, dispatch and file asks stay separate.
- M14: one test feeds a real sweep payload built from a transcript whose last activity is older than 72 hours into `relay.send` and shows no message and `summary["expired"]`.

### Notes to take when cheap

- M15: a direct `record_scan` test for an expired ask; M16: say "the test callers of `to_json`" instead of "the 38 test callers listed in the grounding note"; M22: the guard task uses the first task's key helper instead of a second definition and drops the `payload_hash` fallback of the Phase 3 text above; M23: no constraint repeats another one; M24: the optional `check` skip is dropped because it changes no exit code (relay.py `check` returns 0 on an incomplete scan whatever is pending, and a complete scan has already closed the expired rows).
- Other notes (M17 to M21: coverage bookkeeping, owner wording, `last_activity` counts machine records so a session woken daily never expires, persisted duplicate rows close as `reply_observed` after deploy, guard and `_settle` differ on a question mark reply) go into the pull request description duties as limits, not into tasks.
```

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:17-27

```markdown
## Constraints

- Owner rulings of 2026-12-18 bind this plan: repeats of one unanswered question count as one outstanding question; a question from a session idle more than 72 hours expires (listed as unanswered, not re-asked, never settled or closed); no rule for questions settled elsewhere is built.
- Only marker asks are merged. Dispatch, selection and file asks are left alone: a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop an answered event.
- The sweep and the decision-ledger reader differ on a person's reply between two equal copies. The sweep keeps open asks only, so marker, reply, marker gives one ask, the later copy. The ledger reader cuts the transcript at each reply and gives two. The source text that says the reply "still leaves two asks" is true at ledger level only; every test in this plan asserts each result at its own level.
- The change touches only the files named in the tasks. Seven of them lie outside the allowed file list of the issue: src/superclaude/cli/sweep/report.py, src/superclaude/cli/sweep/contract.py, src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py, tests/sweep/test_report.py, tests/sweep/test_relay_contract.py and tests/sweep/test_cli_contract.py. The coordinator acknowledges them before work starts.
- Size rule: the diff stays under 400 changed lines, deleted lines included, not counting files under .dev/tasks. The expected size is 460 to 530 lines, so Phase 4 (Task 5 and its tests) is expected to go to a second pull request. The closing acceptance of Task 4 counts the lines and decides before Task 5 starts. The optional skip in the `check` precheck is not built, because it changes no exit code.
- Phase numbering: the source calls the decision-ledger guard its phase 3; this plan calls it Phase 4 because the standard depth needs four phases. The pull request description says "decision-ledger guard (source phase 3, plan Phase 4)".
- New tests are named by test id in the tasks and run by those ids. A run with `-k stale` proves nothing, because three older tests in tests/asks already contain that word.
- The pull request description carries these duties. First, the proposed rule for questions settled elsewhere, which is not built: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay. Second, the seven outside files above. Third, the split notice when Phase 4 goes to a second pull request, with the numbering above. Fourth, the known limits: the merge keeps the earliest copy's id only while that copy is inside the 4 MiB transcript tail window; `last_activity` counts machine records, so a session woken every day never expires; after deploy, rows already stored for repeated copies close as `reply_observed` on a complete scan; `record_scan` and the forward reader write rows from different earliest copies, so two rows remain possible; the forward reader guard sees a person's reply only inside the current batch.

```

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:100-132

```markdown
- test_stale_transcript_row_is_skipped_when_the_sweep_names_it_as_orca
- test_stale_session_that_wakes_again_returns_to_pending_and_a_delivered_ask_is_not_sent_twice
- test_stale_expired_rows_returns_an_empty_set_for_malformed_input (one parametrized test)
- test_five_equal_marker_copies_from_a_transcript_relay_exactly_one_message (the transcript has five equal copies with machine records between; the payload comes from `detect_asks` over its records, then `relay.send` with a fake sender)
- test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed (the payload is built with the helpers that tests/sweep/test_relay_contract.py already uses for its sweep payload, lines 46 to 97, with the transcript's last activity 73 hours before `now`; the relay sends nothing and `summary["expired"]` names the ask)

Dependents that must keep working: the callers of `pending_relays` pass two or three positional arguments (`check`, `send`, tests/asks/test_asks.py, tests/sweep/test_relay_contract.py `run_check`) and the engine module src/superclaude/cli/asks/module.py reads fixed keys of the summary.

Acceptance criteria:
- A question in a session idle more than 72 hours is not relayed by `relay.send`, writes no decision-ledger `asked` event through `record_scan`, and an already recorded pending row for it ends as `coverage_excluded`, never `reply_observed` (src/superclaude/cli/asks/relay.py, src/superclaude/cli/asks/store.py, tests/asks/test_asks.py).
- The skipped ask ids are listed in `summary["expired"]`, a reactivated session returns to pending without a second message for a delivered ask, and five equal copies in one transcript relay exactly one message.
- Run uv run pytest tests/asks/test_asks.py -v and confirm that each of the ten tests named above is listed as passed; then run uv run pytest tests/asks tests/sweep -q with every earlier test still passing.
- Count the diff: add the added and deleted lines of the numstat view of the diff against the integration branch for every file outside .dev/tasks. If the sum reaches 400, Task 5 goes to a second pull request and the first pull request description says so; otherwise Task 5 stays in this one.
- Run make test, make lint and make verify-sync, and confirm that the changed files outside .dev/tasks are all named in this plan.

## Phase 4: Keep the decision ledger at one open row per repeated question

## Task 5: Guard the decision-ledger forward reader against repeats arriving in later reads

Depends on: Task 4

In src/superclaude/cli/asks/decision_ingest.py, in `ForwardReader._one` (line 1016), inside the loop over `_all_asks(usable, session)` (line 1055) and before a `held is None` ask is treated as new (line 1061), skip a marker ask when a cursor `pending` view of kind marker holds the same question and no person's reply (`_is_human_reply`, already imported) lies before the ask's record in this batch. The question comparison uses the key helper `_marker_key` of Task 1 on both sides (read `_block_text` in src/superclaude/cli/sweep/asks.py to see what the helper needs for a view's stored question) and has no `payload_hash` fallback, because a built view always carries its raw question. The skipped ask writes no `asked` event, enters neither `built` nor the views, and the old pending view stays waiting so a later reply still settles it. Add two `shortcut:` comments there. First, the guard sees a person's reply only inside the current batch, so a question mark reply or a machine record reply in an earlier read keeps the old view pending, and `_settle` and the guard also differ on a question mark reply inside the batch (decision_ingest.py lines 633 to 661). Second, `record_scan` and the forward reader write rows from different earliest copies, so one question can still get two rows.

In tests/asks/test_decision_cursor.py add these tests, using the helpers `world`, `tape_path`, `put`, `tick`, `asked_events` and the builders of tests/asks/test_decision_matching.py (`says`, `person`):
- test_three_ticks_of_one_repeated_marker_question_write_one_asked_event (each tick reads one equal marker copy with an `isMeta` wake record between)
- test_a_persons_reply_between_two_copies_gives_two_asked_events
- test_a_different_question_after_a_pending_one_is_still_recorded
- test_a_later_reply_in_a_later_tick_settles_the_old_pending_view_after_a_skipped_copy

Acceptance criteria:
- Three ticks of the forward reader over one repeated marker question leave one open row in the folded decision ledger, where the unmodified reader wrote three (src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py).
- A person's reply between two copies still gives two rows, and the old pending view is still settled by a later reply, also when the reply arrives in a later tick.
- Run uv run pytest tests/asks -q, then make test, make lint and make verify-sync; all pass, and the changed files outside .dev/tasks are all named in this plan.
```

## Coverage slice

| Requirement | Spec line | Match | Plan task | Quote |
|---|---|---|---|---|
| INF-001 | 34 | containment (0.81) | Task 1 | A transcript with one marker question repeated N times with only automated machine records between the copies gives one open ask with the earliest copy's id, and the relay sends exactly one message for it |
| INF-002 | 35 | containment (0.82) | Task 1 | A person's reply between two equal marker questions still leaves two asks; two different questions with the same first line but different option lines stay two asks; equal questions in two sessions stay two asks. |
| INF-003 | 36 | containment (0.81) | Task 4 | A question in a session whose last activity is more than 72 hours old is flagged expired in the sweep JSON, is listed once in the report as unanswered, is not relayed, writes no decision-ledger asked event through record_scan, and an already recorded row closes as coverage_excluded, never as reply_observed |
| INF-004 | 36 | none (0.59) | none | the new tests carry the word stale in their names (run uv run pytest tests/asks -q -k stale); a session that becomes active again returns to pending and a delivered ask is not sent twice. |
| INF-005 | 37 | containment (1.00) | Task 2 | At exactly 72 hours, with no last activity, or with a future last activity, the ask is not expired. |
| INF-006 | 38 | containment (0.95) | Task 5 | Three ticks of the decision-ledger forward reader, each reading one equal marker copy with a machine record between, write one asked event; a person's reply between two copies gives two. |
| INF-007 | 39 | containment (0.86) | Task 1 | The test tests/sweep/test_asks.py test that expects 31 asks from 30 identical bad markers is rewritten to call the annotate helper directly so the repair lookback stays tested, and a new test shows that the repairs link names the earliest bad copy |
| INF-008 | 39 | containment (0.83) | Task 3 | tests/sweep/test_report.py, tests/sweep/test_relay_contract.py (TYPES and MUTATION_CLASS) and tests/sweep/test_cli_contract.py carry the new expired key. |
| INF-009 | 40 | containment (0.69) | Task 4 | The change is limited to the files listed under Files, with no new lint or type errors (run make test and make lint and make verify-sync). |
| INF-010 | 41 | containment (0.86) | Task 4 | The diff stays under 400 changed lines; if it does not, split phase 3 and its tests into a second pull request and say so in the pull request description. |
| INF-011 | 11 | containment (1.00) | Task 1 | Only marker asks are merged; dispatch, selection and file asks are not |
| INF-012 | 12 | containment (0.89) | Task 4 | `send` skips expired pending rows through the ledger rule `_excluded` by giving `store.pending_relays` an optional `excluded` argument (default empty), so a row first stored as `orca:<dispatch>` is skipped too, and lists them in `summary["expired"]`. |
| INF-013 | 13 | containment (0.93) | Task 5 | The skipped ask writes no `asked` event, enters no `built` list and no views; the old pending view stays waiting. |
| INF-014 | 12 | containment (0.82) | Task 2 | The text report keeps the ask in its table and adds one line after it, `Expired (session idle over 72 hours; unanswered, not relayed): <ask ids>`, printed only when at least one ask is expired and never containing the words `Ask coverage unknown`. |
| INF-015 | 12 | containment (1.00) | Task 3 | In src/superclaude/cli/sweep/contract.py add `"asks[].expired"` to `CONSUMED_FIELDS`. |
| INF-016 | 65 | containment (0.73) | Task 1 | The new plan states that at sweep level a reply between two equal copies leaves one open ask, the later copy, and that two asks exist only through the decision-ledger reader (`_all_asks` in decision_ingest.py), and its tests assert each at its own level. |
| INF-017 | 66 | none (0.54) | none | The new plan lists them in its Constraints: the proposed rule for questions settled elsewhere (not built; proposed text: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay), the seven outside files, the notice that the decision-ledger guard (spec phase 3, plan Phase 4) was split off when it is, and the limits listed under the Medium findings below. |
| INF-018 | 70 | containment (0.71) | Task 4 | The plan says so in its Constraints and in the pull request description duties. |
| INF-019 | 71 | containment (0.69) | Task 4 | the plan measures the diff. The cap rule says "under 400 changed lines, deleted lines included, not counting files under .dev/tasks"; the closing acceptance of the last relay task counts the lines with the numstat view of the diff against the integration branch and decides the split before the decision-ledger guard task starts. |
| INF-020 | 72 | containment (0.65) | Task 4 | the full checks (make test, make lint, make verify-sync) and the file-list check run in the same closing acceptance, so they run whether or not the guard task is split off; the first task's run command also covers the decision-ledger tests that call `detect_asks` (tests/asks/test_decision_matching.py, tests/asks/test_decision_rollup.py, tests/asks/test_decision_view.py). |
| INF-021 | 73 | containment (0.77) | Task 4 | the test "five equal marker copies relay one message" builds its payload from a five-copy transcript through `detect_asks` and then calls `relay.send` with a fake sender. |
| INF-022 | 74 | containment (0.88) | Task 5 | the guard task has a fourth test: tick, skipped copy, then a person's reply in a later tick writes an answered event for the first ask. |
| INF-023 | 75 | none (0.55) | none | the first task states this as a `shortcut:` comment with the condition for replacing it, and the pull request description names it. |
| INF-024 | 76 | none (0.50) | none | the guard task states that two-writer limit as a `shortcut:` comment. |
| INF-025 | 77 | containment (0.91) | Task 1 | The key of a marker ask is its normalised block plus whether that block passes `ask_format.check` (the same check `_annotate` uses), so a failing copy and an indentation-only repaired copy stay two asks and the repairs link is kept; |
| INF-026 | 78 | containment (0.86) | Task 4 | `own_project_asks` and `expired_rows` use one strict check (the value is the boolean true); `expired_rows` returns the row id of each expired ask and also `transcript:<session>` taken from its ask id, so a row stored under another id form is closed or skipped too; |
| INF-027 | 79 | containment (0.91) | Task 4 | the new tests are named by test id in the acceptance criteria and the run command lists those ids, |
| INF-028 | 80 | containment (0.93) | Task 1 | the first task also tests that an empty question block never merges and that equal selection, dispatch and file asks stay separate. |
| INF-029 | 81 | containment (0.79) | Task 4 | one test feeds a real sweep payload built from a transcript whose last activity is older than 72 hours into `relay.send` and shows no message and `summary["expired"]`. |
| INF-030 | 85 | containment (0.73) | Task 4 | M24: the optional `check` skip is dropped because it changes no exit code (relay.py `check` returns 0 on an incomplete scan whatever is pending, and a complete scan has already closed the expired rows). |
