# Reviewer 1 brief (analyzer)

Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md. Plan: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md. Mode: UC-1 pre-execution review of a plan; nothing has been implemented. Lens, analyzer: find where the plan's described mechanism would not do what the spec requires. Test each task's described code change against the real source in the hunks (and the rest of the files named in the plan): wrong line anchors, wrong helper names, call paths that bypass the new check, states the plan does not handle.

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

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-18T19:45:39Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1452 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1452

### src/superclaude/cli/asks/relay.py:471-514

```python
        "failed": [],
        "skipped": [],
        "deferred": [],
    }
    payload, complete, reason = _scan(sweep, ledger_file, now, run_id)
    if payload is None:
        summary["reason"] = reason
        return summary
    summary["scan"] = "complete" if complete else "coverage-unknown"
    if complete:
        summary["last_scan_recorded"] = run_ledger.record_scan(run_ledger_file, now)
    else:
        # Issue 1142: say how many rows made the scan unknown, so a failed pass explains itself.
        coverage = payload.get("ask_coverage")
        rows = coverage.get("unknown_rows") if isinstance(coverage, dict) else None
        if isinstance(rows, list):
            summary["unknown_rows"] = len(rows)
    run_id = run_id or single_run(payload)
    for row in store.pending_relays(ledger_file, now, run_id):
        ask_id = row["ask_id"]
        if run_id is None:
            summary["failed"].append(
                {"ask_id": ask_id, "reason": "no single Run to send to"}
            )
            continue
        if ready is not None and not ready():
            summary["deferred"].append(ask_id)  # no time for a send: it stays pending
            continue
        if not store.begin_relay(ledger_file, ask_id, now):
            summary["skipped"].append(
                ask_id
            )  # another pass holds it, or it is delivered
            continue
        stored = store.read_store(ledger_file)["asks"][ask_id]
        ok, receipt = sender(
            run_id,
            SUBJECT,
            format_body(stored, decision_ingest.asked_code(stored, sources)),
        )
        store.finish_relay(ledger_file, ask_id, now, ok, receipt)
        (summary["relayed"] if ok else summary["failed"]).append(
            ask_id if ok else {"ask_id": ask_id, "reason": "the send was not accepted"}
        )
    return summary
```

### src/superclaude/cli/asks/store.py:215-243

```python
            if row.get("payload_hash") != digest:
                row["conflict"] = True  # quarantined: never sent again
            if row.get("resolution") != "pending":
                row["resolution"] = "pending"
                row.pop("resolved_at", None)
        if coverage_complete:
            for ask_id, row in rows.items():
                in_scope = row.get("run_id") in (None, run_id)
                key = row.get("project_key")
                in_view = (
                    scanned_keys is None
                    or not isinstance(key, str)
                    or key in scanned_keys
                )
                if (
                    ask_id not in seen
                    and in_scope
                    and in_view
                    and row.get("resolution") == "pending"
                ):
                    row["resolved_at"] = stamp
                    if _excluded(ask_id, row, excluded):
                        row["resolution"] = "coverage_excluded"
                        closed_excluded.append(ask_id)
                    else:
                        row["resolution"] = "reply_observed"
                        resolved.append(ask_id)
        write_atomic(path, data)
    return {"new": new, "resolved": resolved, "excluded": closed_excluded}
```

### src/superclaude/cli/asks/decision_ingest.py:1053-1099

```python
        events: list[dict[str, Any]] = []
        built: list[tuple[Any, dict, dict, dict]] = []
        for ask in _all_asks(usable, session):
            payload, view = _build(ask, usable, session)
            ask_id = payload["ask_id"]
            held = state.rows.get(ask_id)
            code = held.code if held is not None else short_code(ask_id, state.taken)
            asked = _asked(payload, code, source, state.run, state.stamp)
            if held is None:
                state.taken.add(code)
                events.append(asked)
            elif held.payload_hash != view["payload_hash"]:
                refused = {**asked, "v": RECORD_VERSION, "by": BY}
                conflict = _flag(
                    "payload_conflict",
                    ask_id,
                    asked["payload_hash"],
                    state.stamp,
                    refused,
                )
                events.append(conflict)
                continue  # a conflicting ask is not settled either: it stays as it was
            built.append((ask, payload, view, asked))
            if source is None:
                ref = ask_id.split(":", 2)[-1]
                events.append(_flag("unresolved_worktree", ask_id, ref, state.stamp))
        views = [*pending, *(view for _, _, view, _ in built)]
        settled, waiting = _settle(
            usable, views, session=session, transcript=key, at=state.stamp
        )
        events += settled

        if not self._write(dest, events, state, out):
            out.behind = True  # the cursor stays: the next tick reads these bytes again
            return
        results = {
            b.get("tool_use_id")
            for r in usable
            if r["type"] == "user"
            for b in _blocks(r)
            if b.get("type") == "tool_result"
        }
        out.asks += [
            ForwardAsk(asked, _settled_by(ask, usable)) for ask, _, _, asked in built
        ]
        out.answers += [e for e in settled if e["event"] == "answered"]
        out.flags += [e for e in events if e["event"] == "flagged"]
```

### src/superclaude/cli/sweep/asks.py:696-732

```python
            k,
            _first_line_key(_strip_marker(q)),
            _norm_block(_strip_marker(q)),
        )
        for k, q, unparsed in _bash_questions(records)
        if not unparsed
    ]

    def is_copy(ask: AskEvidence) -> bool:
        m = index.get(ask.record_uuid)
        if m is None:
            return False
        key = _first_line_key(ask.question)
        # a block with field lines is a copy only of an equal whole block; a bare legacy marker keeps
        # the first-line rule (issue 1118: "Use A" must not hide "Use A or B?")
        whole = _norm_block(ask.question) if _has_fields(ask.question) else None
        for b, q, full in bash:
            if whole is not None:
                if not full or full != whole:
                    continue
            elif not q or q != key:
                continue
            low, high = sorted((m, b))
            if not any(_is_human_reply(r) for r in records[low + 1 : high]):
                return True
        return False

    markers = [
        a for a in _marker_asks(records, session_id, parse_time) if not is_copy(a)
    ]
    files = _file_asks(records, session_id, parse_time)
    asks = _selection_asks(records, session_id, parse_time) + dispatch + markers
    asks = _dedupe_announcements(asks, files, answered_dispatch, records, index)
    asks = _annotate(asks, records, index)
    return tuple(
        sorted(asks, key=lambda a: (a.record_ts is None, a.record_ts, a.ask_id))
    )
```

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:30-52

```markdown
## Task 1: Merge equal marker asks of one session into the earliest copy

Add two helpers in src/superclaude/cli/sweep/asks.py: `_marker_key(ask)` and `_first_copies(asks)`. Call `_first_copies` inside `detect_asks` (line 679) on the `markers` list right after the `is_copy` filter (lines 723 to 725) and before `_dedupe_announcements` (called at line 728). `_marker_key` returns a pair: the block `_norm_block(_strip_marker(ask.question))` (helpers at lines 270 and 254) and whether that block fails `ask_format.check(_block_text(ask), source="chat")`, the check `_annotate` makes at line 627. The second part keeps a failing copy and an indentation-only repaired copy apart, because `ask_format.parse` reads a key line only at column 0 (src/superclaude/cli/sweep/ask_format.py line 210) and `_annotate` then still links the repair. `_first_copies` merges asks of kind `marker` only, never merges an ask whose normalised block is empty, keeps the earliest copy of every key in record order and drops the later copies; survivors keep their order and every other kind is untouched. Above `_first_copies` add a comment `shortcut: the earliest copy keeps its id only while it lies inside the transcript tail window (4 MiB read from the end, src/superclaude/cli/sweep/probes.py line 121); when it slides out the next copy's id is used; replace this by an id kept in the ledger if a real transcript shows it`. An open marker lies after the last person's reply (line 108), so the helper needs no reply check. `_all_asks` in src/superclaude/cli/asks/decision_ingest.py (line 749) calls `detect_asks` once per piece cut at each person's reply, so copies on two sides of a reply are never merged there. Dependents of `detect_asks` that must keep working: `_tail_from_bytes` in src/superclaude/cli/sweep/probes.py (call at line 951) and `_all_asks` (call at line 766).

In tests/sweep/test_asks.py add these tests, using the existing helpers `_text`, `_tail`, `_refusal` and the `_all_asks` test helper (line 1397); the ledger-level test imports `_all_asks` from src/superclaude/cli/asks/decision_ingest.py under another name:
- test_five_equal_marker_copies_with_machine_records_between_give_one_ask_with_the_earliest_id (the machine records are user records with `isMeta` true; the ask has `moved_on` true)
- test_a_persons_reply_between_two_equal_marker_copies_leaves_the_later_copy_at_sweep_level (one ask, the later copy's id; the existing test at line 612 shows the same behavior for marker against Bash)
- test_a_persons_reply_between_two_equal_marker_copies_leaves_two_asks_in_the_ledger_reader (two asks)
- test_a_b_a_marker_sequence_keeps_the_first_a_and_b
- test_equal_first_line_with_different_option_lines_stays_two_asks
- test_valid_marker_copies_that_differ_only_in_whitespace_merge (both copies pass the format check)
- test_the_same_marker_text_in_two_sessions_keeps_two_ids
- test_an_empty_marker_block_never_merges
- test_equal_selection_dispatch_and_file_asks_stay_separate
- test_a_failing_copy_and_an_indentation_only_repaired_copy_stay_two_asks_and_keep_the_repairs_link
- test_two_equal_bad_markers_a_refusal_and_a_fixed_marker_link_the_repair_to_the_earliest_bad_copy
- Rewrite `test_a_repair_links_to_the_latest_of_many_identical_failing_asks` (line 1609): 30 identical bad markers now merge to one, so the test builds 30 hand-made `AskEvidence` values and calls `asks._annotate` directly, so the repair lookback (`_REPAIR_LOOKBACK`, line 606) stays tested.

Acceptance criteria:
- A transcript with one marker question repeated five times with only automated machine records between the copies returns exactly one ask from `detect_asks`, and its id is the earliest copy's id (src/superclaude/cli/sweep/asks.py, tests/sweep/test_asks.py).
- Marker, person's reply, marker gives one ask at sweep level (the later copy) and two asks through the ledger reader; two questions that differ in their option lines stay two asks; equal questions in two sessions keep two ids; an empty block never merges; equal selection, dispatch and file asks stay separate.
- A failing copy followed by an indentation-only repaired copy stays two asks and the repaired one keeps its `repairs` link; the rewritten repair test still exercises the lookback of `_annotate`, and a new test shows `repairs` equal to the earliest bad copy's id.
- Run uv run pytest tests/sweep/test_asks.py tests/asks -q: every test that passed before still passes, apart from the rewritten one. The whole tests/asks folder is run because `detect_asks` feeds the ledger reader through `_all_asks`.
```

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:88-132

```markdown
## Task 4: Skip expired asks in the relay and close their recorded rows as coverage excluded

Depends on: Task 3

In src/superclaude/cli/asks/store.py give `pending_relays` (line 246) an optional argument `excluded=frozenset()` and drop every row for which the existing private rule `_excluded(ask_id, row, excluded)` (line 120) is true, so a row first stored as `orca:<dispatch>` matches through its session too. In src/superclaude/cli/asks/relay.py add one helper `_is_expired(ask)` that is true only when the ask is a dict and its `expired` value is the boolean true (a missing key, a non-boolean value or a non-dict is false) and use it in two places. `own_project_asks` (line 171) drops an ask for which `_is_expired` is true, so `record_scan` (src/superclaude/cli/asks/decision_ingest.py line 316) writes no `asked` event for it. A new `expired_rows(payload)` next to `excluded_rows` (line 126) returns the row id of every expired ask whose `row_id` is a string and, for every expired ask whose id has the form `ask1:<session>:...`, also `transcript:<session>`; a missing `asks`, a non-list and a non-dict entry give nothing and it never raises. `_scan` (line 402) passes `excluded_rows(payload) | expired_rows(payload)` to `store.observe`, so an already recorded expired row closes as `coverage_excluded` and never as `reply_observed`. `send` (line 447) passes the expired set to `pending_relays`, skips those rows and lists their ask ids in a new `summary["expired"]`. The `check` precheck (line 426) is not changed: on an incomplete scan it returns 0 whatever is pending and on a complete scan `_scan` has already closed the expired rows.

In tests/asks/test_asks.py add these tests (the ask payloads of the relay tests come from the transcript helpers named below, never from five hand-made asks with different ids):
- test_stale_ask_is_dropped_by_own_project_asks_and_one_without_the_key_is_kept
- test_stale_record_scan_writes_no_asked_event_for_an_expired_ask
- test_stale_scan_closes_the_already_pending_row_as_coverage_excluded
- test_stale_undelivered_row_is_not_sent_on_an_incomplete_scan_and_is_listed_in_summary_expired
- test_stale_orca_row_is_skipped_through_its_session (call `relay.send`, not the `run_check` helper of tests/sweep/test_relay_contract.py)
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
| INF-003 | 36 | containment (0.81) | Task 4 | A question in a session whose last activity is more than 72 hours old is flagged expired in the sweep JSON, is listed once in the report as unanswered, is not relayed, writes no decision-ledger asked event through record_scan, and an already recorded row closes as coverage_excluded, never as reply_observed |
| INF-005 | 37 | containment (1.00) | Task 2 | At exactly 72 hours, with no last activity, or with a future last activity, the ask is not expired. |
| INF-006 | 38 | containment (0.95) | Task 5 | Three ticks of the decision-ledger forward reader, each reading one equal marker copy with a machine record between, write one asked event; a person's reply between two copies gives two. |
| INF-012 | 12 | containment (0.89) | Task 4 | `send` skips expired pending rows through the ledger rule `_excluded` by giving `store.pending_relays` an optional `excluded` argument (default empty), so a row first stored as `orca:<dispatch>` is skipped too, and lists them in `summary["expired"]`. |
| INF-013 | 13 | containment (0.93) | Task 5 | The skipped ask writes no `asked` event, enters no `built` list and no views; the old pending view stays waiting. |
| INF-016 | 65 | containment (0.73) | Task 1 | The new plan states that at sweep level a reply between two equal copies leaves one open ask, the later copy, and that two asks exist only through the decision-ledger reader (`_all_asks` in decision_ingest.py), and its tests assert each at its own level. |
| INF-021 | 73 | containment (0.77) | Task 4 | the test "five equal marker copies relay one message" builds its payload from a five-copy transcript through `detect_asks` and then calls `relay.send` with a fake sender. |
| INF-022 | 74 | containment (0.88) | Task 5 | the guard task has a fourth test: tick, skipped copy, then a person's reply in a later tick writes an answered event for the first ask. |
| INF-025 | 77 | containment (0.91) | Task 1 | The key of a marker ask is its normalised block plus whether that block passes `ask_format.check` (the same check `_annotate` uses), so a failing copy and an indentation-only repaired copy stay two asks and the repairs link is kept; |
| INF-026 | 78 | containment (0.86) | Task 4 | `own_project_asks` and `expired_rows` use one strict check (the value is the boolean true); `expired_rows` returns the row id of each expired ask and also `transcript:<session>` taken from its ask id, so a row stored under another id form is closed or skipped too; |
| INF-029 | 81 | containment (0.79) | Task 4 | one test feeds a real sweep payload built from a transcript whose last activity is older than 72 hours into `relay.send` and shows no message and `summary["expired"]`. |
