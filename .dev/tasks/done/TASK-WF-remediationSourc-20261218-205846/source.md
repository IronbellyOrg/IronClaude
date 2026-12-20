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

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261218-202752 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261218-202752/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/archive/TASK-WF-remediationSourc-20261218-202752/artifacts/reflect-pre/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
