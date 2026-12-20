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
