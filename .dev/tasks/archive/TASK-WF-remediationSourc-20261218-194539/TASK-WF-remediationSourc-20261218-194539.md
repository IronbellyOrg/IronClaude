---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261218-194539
version: "1"
priority: Medium
created_date: "2026-12-18"
---

# Make the ask relay count a repeated question once and stop re-asking questions of long idle sessions (issue 1452)

Source: ./source.md
Goal: A marker question that one session repeats is one open ask with one relay message and one decision-ledger row, and a question from a session idle more than 72 hours is listed once as unanswered in the sweep report, is not relayed and is never closed as answered.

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

## Phase 2: Carry the 72 hour expiry in the sweep output

## Task 2: Add the expired flag and the Expired line to the sweep report

Depends on: Task 1

In src/superclaude/cli/sweep/report.py add `ASK_EXPIRY_S = 72 * 3600` beside the ask limits (lines 92 and 93) and a helper `_ask_expired(row, ctx)` that is true only when the row's `last_activity` (read with `getattr(row.row, "last_activity", None)`, because several report tests build `SimpleNamespace` rows) is not None and `ctx.now - last_activity` in seconds is greater than the limit; an equal, a future or a missing value is false. In `to_json` (line 972) add `"expired": bool` to every ask entry of the asks list comprehension (lines 1051 to 1085), computed from the row `r` that `_open_asks` (line 338) kept for that ask, so the flag and the ask's own `row_id` come from the same row. In `_asks` (line 383) keep the ask in the table and add one line after it, `Expired (session idle over 72 hours; unanswered, not relayed): <ask ids>`, printed only when at least one ask is expired; the line must not contain the words `Ask coverage unknown` (the relay reads the report text for that mark, src/superclaude/cli/asks/relay.py line 50).

In tests/sweep/test_report.py add `"expired": False` to the whole-dict ask expectation (lines 616 to 638) and add tests: 72 hours exactly is not expired, 72 hours and one second is expired, a missing last activity is not expired, a future last activity is not expired, the expired line appears once with the ask ids and the ask stays in the table, and the line is absent when nothing is expired.

Acceptance criteria:
- `to_json` carries `"expired": true` for an ask whose session was last active more than 72 hours before `ctx.now` and `false` in the cases of exact 72 hours, no last activity and a future last activity (src/superclaude/cli/sweep/report.py, tests/sweep/test_report.py).
- The text report lists an expired ask once in its table and prints the Expired line naming the ask id, and prints no such line when no ask is expired; existing report text tests stay unchanged.
- Dependents that must keep working: the callers of `to_json` in src/superclaude/cli/sweep/module.py (`output_step`, `output`) and src/superclaude/cli/sweep/commands.py, and the 38 test callers listed in the grounding note; run uv run pytest tests/sweep -q.

## Task 3: Register the expired key in the sweep contract and its pinning tests

Depends on: Task 2

In src/superclaude/cli/sweep/contract.py add `"asks[].expired"` to `CONSUMED_FIELDS` (line 24) after the existing asks entries. In tests/sweep/test_relay_contract.py add the path to `TYPES` (line 149) as a boolean check and to `MUTATION_CLASS` (line 254) as `tolerated` (an older sweep omits the key and nothing expires). In tests/sweep/test_cli_contract.py add `"expired": bool` to the ask schema (lines 1033 to 1054).

Acceptance criteria:
- `"asks[].expired"` is in `CONSUMED_FIELDS` and both pin tables of tests/sweep/test_relay_contract.py name it, so `test_every_consumed_field_has_a_reader_type` and the mutation-class completeness check pass.
- The CLI contract test accepts the new boolean key in each ask of the sweep JSON.
- Run uv run pytest tests/sweep/test_relay_contract.py tests/sweep/test_cli_contract.py -q.

## Phase 3: Make the relay honour the expiry

## Task 4: Skip expired asks in the relay and close their recorded rows as coverage excluded

Depends on: Task 3

In src/superclaude/cli/asks/store.py give `pending_relays` (line 246) an optional argument `excluded=frozenset()` and drop every row for which the existing private rule `_excluded(ask_id, row, excluded)` (line 120) is true, so a row first stored as `orca:<dispatch>` matches through its session too. In src/superclaude/cli/asks/relay.py add `expired_rows(payload)` next to `excluded_rows` (line 126): it returns the set of `row_id` strings of every ask with `expired` true, treats a missing `asks`, a non-list, a non-dict entry, a non-boolean `expired` and a non-string `row_id` as nothing and never raises. `own_project_asks` (line 171) drops an ask whose `expired` is true (a missing key is false), so `record_scan` (src/superclaude/cli/asks/decision_ingest.py line 316) writes no `asked` event for it. `_scan` (line 402) passes `excluded_rows(payload) | expired_rows(payload)` to `store.observe`, so an already recorded expired row closes as `coverage_excluded` and never as `reply_observed`. `send` (line 447) passes the expired set to `pending_relays`, skips those rows and lists their ask ids in a new `summary["expired"]`; the matching skip in `check` (line 426) is optional and is the first cut if the diff is too large.

In tests/asks/test_asks.py add tests whose names contain the word stale: `own_project_asks` drops an ask with expired true and keeps one without the key; a scan with an expired ask closes the already pending row as `coverage_excluded`; `send` sends nothing for an expired undelivered row on an incomplete scan and reports it in `summary["expired"]`; a row first stored as `orca:<dispatch>` with the expired set holding `transcript:<session>` is skipped (call `relay.send`, not the `run_check` helper of tests/sweep/test_relay_contract.py); a session that becomes active again returns to pending and a delivered ask is not sent twice; one parametrized test shows `expired_rows` returns an empty set for malformed input; a payload of five equal marker copies relays exactly one message. Dependents that must keep working: the callers of `pending_relays` pass two or three positional arguments (`check`, `send`, tests/asks/test_asks.py, tests/sweep/test_relay_contract.py `run_check`) and the engine module src/superclaude/cli/asks/module.py reads fixed keys of the summary.

Acceptance criteria:
- A question in a session idle more than 72 hours is not relayed by `relay.send`, writes no decision-ledger `asked` event through `record_scan`, and an already recorded pending row for it ends as `coverage_excluded`, never `reply_observed` (src/superclaude/cli/asks/relay.py, src/superclaude/cli/asks/store.py, tests/asks/test_asks.py).
- The skipped ask ids are listed in `summary["expired"]`, and a reactivated session returns to pending without a second message for a delivered ask.
- Run uv run pytest tests/asks -q -k stale and uv run pytest tests/asks tests/sweep/test_relay_contract.py -q with every earlier test still passing.

## Phase 4: Keep the decision ledger at one open row per repeated question

## Task 5: Guard the decision-ledger forward reader against repeats arriving in later reads

Depends on: Task 1

In src/superclaude/cli/asks/decision_ingest.py, in `ForwardReader._one` (line 1016), inside the loop over `_all_asks(usable, session)` (line 1055) and before a `held is None` ask is treated as new (line 1058), skip a marker ask when a cursor `pending` view of kind marker has the same question (compare the normalised question text, or `payload_hash` where the view holds no question text) and no person's reply (`_is_human_reply`, already imported) lies before the ask's record in this batch. The skipped ask writes no `asked` event, enters neither `built` nor the views, and the old pending view stays waiting so a later reply still settles it. Document the shortcut in a comment: the guard sees a person's reply only inside the current batch, so a question mark reply or a machine record reply in an earlier read keeps the old view pending.

In tests/asks/test_decision_cursor.py add tests that use the helpers `world`, `tape_path`, `put`, `tick`, `asked_events` and the builders of tests/asks/test_decision_matching.py (`says`, `person`): three ticks, each reading one equal marker copy with an `isMeta` wake record between, write exactly one `asked` event; a person's reply between two copies gives two `asked` events; a different question after a pending one is still recorded.

Acceptance criteria:
- Three ticks of the forward reader over one repeated marker question leave one open row in the folded decision ledger, where the unmodified reader wrote three (src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py).
- A person's reply between two copies still gives two rows, and the old pending view is still settled by a later reply.
- Run uv run pytest tests/asks -q and make test, make lint and make verify-sync pass.
