# Reviewer 1 brief (analyzer)

Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md. Plan: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md. Mode: UC-1 pre-execution review of a plan; nothing has been implemented. Lens, analyzer: find where the plan's described mechanism would not do what the spec requires. Test each task's described code change against the real source in the hunks (and the rest of the files named in the plan): wrong line anchors, wrong helper names, call paths that bypass the new check, states the plan does not handle.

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

# Findings
F1 (Medium) Task 4 test "a payload of five equal marker copies relays exactly one message" (plan line 73) does not say how the payload is built. `send` relays every pending row it is given (src/superclaude/cli/asks/relay.py lines 489 to 513) and `store.observe` keys rows by ask id (src/superclaude/cli/asks/store.py lines 174 to 178), so a hand-made payload with five asks of five ids relays five messages. The test passes only when the payload comes from the real `detect_asks` path after Task 1. Evidence: the two cited ranges.

F2 (Medium) The spec criterion "The diff stays under 400 changed lines" (source.md line 41) has no measuring step in any task. The Constraints (plan line 22) state the rule and the cut order, but Task 5's acceptance (plan lines 91 to 93) checks only tests, lint and sync. An implementer can finish all five tasks and never count the diff.

F3 (Note) Plan Constraints bullet 5 (plan line 23) repeats facts from bullet 1 (plan line 19, never settle or close an ask) and bullet 3 (plan line 21, the seven outside files).

F4 (Note) The optional skip in `check` (relay.py line 437 `pending_relays` call, plan line 71) changes no exit code. On a complete scan `_scan` already closes expired recorded rows through `store.observe` before `check` lists pending rows (relay.py lines 414 to 437; store.py lines 220 to 241); on an incomplete scan `check` returns 0 whether or not rows are pending (relay.py line 442). The plan may drop it, as it already says it will first.

F5 (Medium) No task owns the pull request description, yet the spec requires it to propose a rule for questions settled elsewhere (source.md line 7) and to name the seven outside files (source.md line 30) and to say so when phase 3 is split (source.md line 41). The plan Constraints (plan lines 21 and 22) mention only part of this; the proposal for the settled-elsewhere rule is in no task and no constraint.

F6 (Note) The spec calls the decision-ledger guard "phase 3" (source.md lines 9 and 41) while the plan numbers it Phase 4 (plan lines 80 to 82 and Constraints line 22). The plan is consistent with itself, but the pull request description must use one numbering.

F7 (Medium, unverified lead) The 72 hour expiry reaches only the relay and `record_scan` path (Task 4). `ForwardReader._one` writes `asked` events straight from a transcript with no expiry check (decision_ingest.py lines 1055 to 1063), and a transcript with no cursor entry is read from offset 0 (lines 1026 to 1032). Whether a session idle over 72 hours is ever visited by the forward reader was not checked here. The spec limits the criterion to `record_scan` (source.md line 36), so this is a scope question, not a contradiction.

F8 (Note, unverified lead) Task 2 reads `last_activity` through `getattr` on `row.row`. The troubleshoot run found the field on `SessionRow` (classify.py line 1093); whether a Run-scoped worker row (`orca:` ids, kept by `own_project_asks`, relay.py lines 186 to 187) carries it was not checked here. A row without it is never expired.

# Checked and found consistent
- Reactivated session: `store.observe` sets a reappearing non-pending row back to pending (store.py lines 217 to 219) and `needs_relay` needs delivery open, uncertain or an expired relaying (store.py lines 110 to 117), so a delivered ask is not sent twice, as Task 4 requires.
- Expired never settles: `record_scan` only appends events for asks it is given and never closes a decision-ledger row (decision_ingest.py lines 331 to 377), so dropping an expired ask from `own_project_asks` writes nothing and closes nothing.
- Forward reader hook point: the new-ask branch is `held is None` inside the loop over `_all_asks` (decision_ingest.py lines 1055 to 1063), matching Task 5's description (the plan cites line 1058 for the `held` assignment; the `held is None` test is on line 1061).
- Task order and `Depends on` lines only point to lower tasks; every task has acceptance criteria.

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

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:67-93

```markdown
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
```

## Coverage slice

| Requirement | Spec line | Match | Plan task | Quote |
|---|---|---|---|---|
| INF-003 | 36 | containment (0.74) | Task 4 | A question in a session whose last activity is more than 72 hours old is flagged expired in the sweep JSON, is listed once in the report as unanswered, is not relayed, writes no decision-ledger asked event through record_scan, and an already recorded row closes as coverage_excluded, never as reply_observed |
| INF-004 | 36 | containment (0.95) | Task 4 | the new tests carry the word stale in their names (run uv run pytest tests/asks -q -k stale); a session that becomes active again returns to pending and a delivered ask is not sent twice. |
| INF-005 | 37 | containment (1.00) | Task 2 | At exactly 72 hours, with no last activity, or with a future last activity, the ask is not expired. |
| INF-006 | 38 | containment (1.00) | Task 5 | Three ticks of the decision-ledger forward reader, each reading one equal marker copy with a machine record between, write one asked event; a person's reply between two copies gives two. |
| INF-012 | 12 | containment (0.92) | Task 4 | `send` skips expired pending rows through the ledger rule `_excluded` by giving `store.pending_relays` an optional `excluded` argument (default empty), so a row first stored as `orca:<dispatch>` is skipped too, and lists them in `summary["expired"]`. |
| INF-013 | 13 | containment (0.93) | Task 5 | The skipped ask writes no `asked` event, enters no `built` list and no views; the old pending view stays waiting. |
