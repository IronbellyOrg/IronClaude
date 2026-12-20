379203806c7558caa452738c47b438af488e8b1a
Review one task for spec compliance.

Task brief: ## Task 4: Skip expired asks in the relay and close their recorded rows as coverage excluded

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
- T4.AC1: A question in a session idle more than 72 hours is not relayed by `relay.send`, writes no decision-ledger `asked` event through `record_scan`, and an already recorded pending row for it ends as `coverage_excluded`, never `reply_observed` (src/superclaude/cli/asks/relay.py, src/superclaude/cli/asks/store.py, tests/asks/test_asks.py).
- T4.AC2: The skipped ask ids are listed in `summary["expired"]`, a reactivated session returns to pending without a second message for a delivered ask, and five equal copies in one transcript relay exactly one message.
- T4.AC3: Run uv run pytest tests/asks/test_asks.py -v and confirm that each of the ten tests named above is listed as passed; then run uv run pytest tests/asks tests/sweep -q with every earlier test still passing.
- T4.AC4: Run make test, make lint and make verify-sync, and confirm that the changed files outside .dev/tasks are all named in this plan.
Global constraints: - Owner rulings of 2026-12-18 bind this plan: repeats of one unanswered question count as one outstanding question; a question from a session idle more than 72 hours expires (listed as unanswered, not re-asked, never settled or closed); no rule for questions settled elsewhere is built.
- Only marker asks are merged. Dispatch, selection and file asks are left alone: a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop an answered event.
- The sweep and the decision-ledger reader differ on a person's reply between two equal copies. The sweep keeps open asks only, so marker, reply, marker gives one ask, the later copy. The ledger reader cuts the transcript at each reply and gives two. The source text that says the reply "still leaves two asks" is true at ledger level only; every test in this plan asserts each result at its own level.
- The change touches only the files named in the tasks. Seven of them lie outside the allowed file list of the issue: src/superclaude/cli/sweep/report.py, src/superclaude/cli/sweep/contract.py, src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py, tests/sweep/test_report.py, tests/sweep/test_relay_contract.py and tests/sweep/test_cli_contract.py. The coordinator acknowledges them before work starts.
- Size rule: the diff stays under 400 changed lines, deleted lines included, not counting files under .dev/tasks. The expected size is 460 to 530 lines, so Phase 4 (Task 5 and its tests) is expected to go to a second pull request. The closing acceptance of Task 5 counts the whole diff of all five tasks once and writes the count to ./artifacts/diff-count.md; the delivery rule below acts on that count after the executor has finished. Source line 41 overrides the earlier review's M4 (source line 71), which put the count before Task 5. (M1) The optional skip in the `check` precheck is not built, because it changes no exit code.
- Delivery rule (run by the worker after the executor has finished and archived the package; it is not a task and sits in no acceptance check): read the count in `./artifacts/diff-count.md`. Under 400: open one pull request. At 400 or more: split by file. The first pull request holds every changed file except src/superclaude/cli/asks/decision_ingest.py and tests/asks/test_decision_cursor.py. The second holds those two files and is based on the first branch, not on integration, because Task 5 imports `_marker_key` of Task 1. Each pull request is counted against its own base with the count rule above; if the first pull request alone reaches 400, the worker stops and reports the count to the coordinator instead of opening it. The executor commits nothing unless asked, so all five tasks end in one uncommitted tree: the worker builds the first branch from it without the two Task 5 files, reruns make test, make lint and make verify-sync there, and only then opens the first pull request. Both descriptions carry the split notice and the phase numbering above. (M2)
- Phase numbering: the source calls the decision-ledger guard its phase 3; this plan calls it Phase 4 because the standard depth needs four phases. The pull request description says "decision-ledger guard (source phase 3, plan Phase 4)".
- New tests are named by test id in the tasks and run by those ids. A run with `-k stale` proves nothing, because three older tests in tests/asks already contain that word.
- The pull request description carries these duties. First, the proposed rule for questions settled elsewhere, which is not built: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay. Second, the seven outside files above. Third, the split notice when Phase 4 goes to a second pull request, with the numbering above. Fourth, the known limits: the merge keeps the earliest copy's id only while that copy is inside the 4 MiB transcript tail window; `last_activity` counts machine records, so a session woken every day never expires; after deploy, rows already stored for repeated copies close as `reply_observed` on a complete scan; `record_scan` and the forward reader write rows from different earliest copies, so two rows remain possible; the forward reader guard sees a person's reply only inside the current batch.
Start sha: 379203806c7558caa452738c47b438af488e8b1a
Diff against the start snapshot (the files are live in the working tree at /home/coder/workspaces/worktrees/IronClaude/issue-1452):
```diff
diff --git a/src/superclaude/cli/asks/relay.py b/src/superclaude/cli/asks/relay.py
index 0547a989a..02d759e56 100644
--- a/src/superclaude/cli/asks/relay.py
+++ b/src/superclaude/cli/asks/relay.py
@@ -136,6 +136,37 @@ def excluded_rows(payload: dict) -> frozenset[str]:
     return frozenset(r for r in rows if isinstance(r, str))
 
 
+def _is_expired(ask: object) -> bool:
+    """True only for an ask dict whose ``expired`` value is the boolean true (issue 1452).
+
+    A missing key (an older sweep), a non-boolean value or a non-dict is not expired."""
+    return isinstance(ask, dict) and ask.get("expired") is True
+
+
+def expired_rows(payload: dict) -> frozenset[str]:
+    """The row ids of the sweep's expired asks (a session idle over 72 hours; owner ruling D2).
+
+    Each expired ask gives its own string ``row_id`` and, for an id ``ask1:<session>:...``, also
+    ``transcript:<session>``, so a row first stored under ``orca:<dispatch>`` matches through its
+    session as ``excluded_rows`` rows do. A missing or non-list ``asks`` and a non-dict entry give
+    nothing; it never raises."""
+    asks = payload.get("asks")
+    if not isinstance(asks, list):
+        return frozenset()
+    rows: set[str] = set()
+    for ask in asks:
+        if not _is_expired(ask):
+            continue
+        row_id = ask.get("row_id")
+        if isinstance(row_id, str):
+            rows.add(row_id)
+        ask_id = ask.get("ask_id")
+        parts = ask_id.split(":", 2) if isinstance(ask_id, str) else []
+        if len(parts) == 3 and parts[0] == "ask1":
+            rows.add(f"transcript:{parts[1]}")
+    return frozenset(rows)
+
+
 def _project_key(path: str) -> str:
     return re.sub(r"[^A-Za-z0-9]", "-", path)
 
@@ -179,15 +210,32 @@ def own_project_asks(payload: dict) -> list[dict]:
     own = own_project_keys(payload)
     kept = []
     for ask in payload.get("asks") or []:
-        key = ask.get("project_key")
-        if isinstance(key, str):
-            if key in own:
-                kept.append(ask)
-        elif key is None and str(ask.get("row_id", "")).startswith("orca:"):
+        if _is_expired(ask):
+            continue  # a session idle over 72 hours: listed as unanswered, never relayed or recorded
+        if _in_project(ask, own):
             kept.append(ask)
     return kept
 
 
+def _in_project(ask: dict, own: frozenset[str]) -> bool:
+    key = ask.get("project_key")
+    if isinstance(key, str):
+        return key in own
+    return key is None and str(ask.get("row_id", "")).startswith("orca:")
+
+
+def expired_asks(payload: dict) -> list[str]:
+    """The ids of the destination project's expired asks, in the sweep's order (issue 1452)."""
+    own = own_project_keys(payload)
+    return [
+        ask["ask_id"]
+        for ask in payload.get("asks") or []
+        if _is_expired(ask)
+        and _in_project(ask, own)
+        and isinstance(ask.get("ask_id"), str)
+    ]
+
+
 def single_run(payload: dict) -> str | None:
     """The one Run id the sweep read, or None when it read none or several (or ``scope`` is not a dict)."""
     scope = payload.get("scope")
@@ -417,7 +465,7 @@ def _scan(
         now,
         coverage_complete=complete,
         run_id=run_id or single_run(payload),
-        excluded=excluded_rows(payload),
+        excluded=excluded_rows(payload) | expired_rows(payload),
         scanned_keys=own_project_keys(payload),
     )
     return payload, complete, "" if complete else "ask coverage unknown"
@@ -463,7 +511,8 @@ def send(
     one Run the scan read is used, and with none or several nothing is sent. ``ready`` is asked before
     each send (the engine module's time check): when it says no, the ask is deferred and stays pending,
     so a send is never started that the module's deadline would cut short. ``skipped`` holds the asks
-    that another pass holds or that are already delivered; ``deferred`` holds the asks still waiting.
+    that another pass holds or that are already delivered; ``deferred`` holds the asks still waiting;
+    ``expired`` holds the pending asks of a session idle over 72 hours, which are never sent.
     """
     summary: dict = {
         "scan": "failed",
@@ -471,6 +520,7 @@ def send(
         "failed": [],
         "skipped": [],
         "deferred": [],
+        "expired": [],
     }
     payload, complete, reason = _scan(sweep, ledger_file, now, run_id)
     if payload is None:
@@ -486,7 +536,17 @@ def send(
         if isinstance(rows, list):
             summary["unknown_rows"] = len(rows)
     run_id = run_id or single_run(payload)
-    for row in store.pending_relays(ledger_file, now, run_id):
+    # an expired ask is never sent; its id is listed in ``summary["expired"]`` (issue 1452)
+    live = store.pending_relays(ledger_file, now, run_id, expired_rows(payload))
+    sendable = {r["ask_id"] for r in live}
+    skipped_rows = [
+        r["ask_id"]
+        for r in store.pending_relays(ledger_file, now, run_id)
+        if r["ask_id"] not in sendable
+    ]
+    listed = expired_asks(payload)
+    summary["expired"] = listed + [a for a in skipped_rows if a not in listed]
+    for row in live:
         ask_id = row["ask_id"]
         if run_id is None:
             summary["failed"].append(
diff --git a/src/superclaude/cli/asks/store.py b/src/superclaude/cli/asks/store.py
index 25bf48055..ae76272db 100644
--- a/src/superclaude/cli/asks/store.py
+++ b/src/superclaude/cli/asks/store.py
@@ -243,15 +243,27 @@ def observe(
     return {"new": new, "resolved": resolved, "excluded": closed_excluded}
 
 
-def pending_relays(path: Path, now: datetime, run_id: str | None = None) -> list[dict]:
+def pending_relays(
+    path: Path,
+    now: datetime,
+    run_id: str | None = None,
+    excluded: frozenset[str] | set[str] = frozenset(),
+) -> list[dict]:
     """Rows that still need a relay, oldest first seen.
 
     Only rows of ``run_id`` (or rows with no Run) are listed: another Run's backlog is neither
-    sent to this Run's coordinator nor a reason for this Run's precheck to start the agent.
+    sent to this Run's coordinator nor a reason for this Run's precheck to start the agent. A row
+    whose session is in ``excluded`` (``_excluded``, issue 1452: an expired ask) is left out.
     """
     rows = read_store(path)["asks"].values()
     return sorted(
-        (r for r in rows if needs_relay(r, now) and r.get("run_id") in (None, run_id)),
+        (
+            r
+            for r in rows
+            if needs_relay(r, now)
+            and r.get("run_id") in (None, run_id)
+            and not _excluded(r["ask_id"], r, excluded)
+        ),
         key=lambda r: (r.get("first_seen") or "", r["ask_id"]),
     )
 
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 3b1c75a57..c8a32c79a 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -17,6 +17,17 @@ from superclaude.cli.asks import commands, decision_ingest, net, relay, store
 from superclaude.cli.asks.decision_store import Failure, Source, read_source
 from superclaude.cli.sweep import ledger as run_ledger
 
+# The fixtures of the sweep tests (only the ones the real-sweep test below asks for, none of the
+# autouse ones, which would change every test of this file).
+from tests.sweep.conftest import (  # noqa: F401
+    fixed_now,
+    patch_git,
+    patch_orca,
+    sweep_home,
+    sweep_root,
+)
+from tests.sweep.test_relay_contract import _run_sweep
+
 NOW = datetime(2026, 11, 8, 12, 0, tzinfo=timezone.utc)
 RUN = "run_0123456789ab"
 
@@ -815,6 +826,228 @@ def test_send_skips_an_ask_and_leaves_it_open_when_ready_says_no(tmp_path, files
     assert row["delivery"] == "open"  # begin_relay was never called
 
 
+# --- an ask of a session idle over 72 hours is not relayed (issue 1452, owner ruling D2) ---------------
+
+STALE = "ask1:S5:rec:u-5#0"
+
+
+def stale_ask(ask_id: str = STALE, **kw) -> dict:
+    """An ask the sweep marked expired: its session was last active more than 72 hours ago."""
+    return an_ask(
+        ask_id, "Still waiting?", **{"row_id": "transcript:S5", "expired": True, **kw}
+    )
+
+
+def send_nothing(sent: list):
+    return lambda *a: sent.append(a) or (True, "m")
+
+
+def test_stale_ask_is_dropped_by_own_project_asks_and_one_without_the_key_is_kept(
+    tmp_path,
+):
+    asks = [
+        stale_ask(),
+        an_ask("ask1:S1:rec:u-1#0"),  # no expired key: an older sweep
+        an_ask("ask1:S2:rec:u-2#0", expired=False),
+        an_ask("ask1:S3:rec:u-3#0", expired="yes"),  # not a boolean: not expired
+    ]
+    kept = [a["ask_id"] for a in relay.own_project_asks(payload_of(tmp_path, asks))]
+    assert kept == ["ask1:S1:rec:u-1#0", "ask1:S2:rec:u-2#0", "ask1:S3:rec:u-3#0"]
+
+
+def test_stale_record_scan_writes_no_asked_event_for_an_expired_ask(tmp_path):
+    work, sources, payload = ledgered(tmp_path, stale_ask(), record=False)
+    written = decision_ingest.record_scan(payload, NOW, sources=sources)
+    assert written.asked == 0 and not written.unwritten
+    assert not (work / ".dev" / "decisions" / "issue-989.jsonl").exists()
+
+
+def test_stale_scan_closes_the_already_pending_row_as_coverage_excluded(
+    tmp_path, files
+):
+    ledger_file, run_file = files
+    pending = an_ask(STALE, row_id="transcript:S5")
+    store.observe(ledger_file, [pending], NOW, True, run_id=RUN)
+    payload = payload_of(tmp_path, [stale_ask()])
+    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 1
+    row = store.read_store(ledger_file)["asks"][STALE]
+    assert row["resolution"] == "coverage_excluded"  # never reply_observed
+
+
+def test_stale_undelivered_row_is_not_sent_on_an_incomplete_scan_and_is_listed_in_summary_expired(
+    tmp_path, files
+):
+    ledger_file, run_file = files
+    store.observe(
+        ledger_file, [an_ask(STALE, row_id="transcript:S5")], NOW, True, run_id=RUN
+    )
+    payload = payload_of(tmp_path, [stale_ask()], unknown=True)
+    sent: list = []
+    out = relay.send(NOW, ledger_file, run_file, sweep_of(payload), send_nothing(sent))
+    assert sent == [] and out["relayed"] == [] and out["expired"] == [STALE]
+    assert store.read_store(ledger_file)["asks"][STALE]["resolution"] == "pending"
+
+
+def test_stale_orca_row_is_skipped_through_its_session(tmp_path, files):
+    ledger_file, run_file = files
+    store.observe(
+        ledger_file, [an_ask(STALE, row_id="orca:D5")], NOW, True, run_id=RUN
+    )  # first stored on the worker's Orca row; the sweep names it by its transcript now
+    payload = payload_of(tmp_path, [stale_ask()], unknown=True)
+    sent: list = []
+    out = relay.send(NOW, ledger_file, run_file, sweep_of(payload), send_nothing(sent))
+    assert sent == [] and out["expired"] == [STALE]
+
+
+def test_stale_transcript_row_is_skipped_when_the_sweep_names_it_as_orca(
+    tmp_path, files
+):
+    ledger_file, run_file = files
+    store.observe(
+        ledger_file, [an_ask(STALE, row_id="transcript:S5")], NOW, True, run_id=RUN
+    )
+    payload = payload_of(
+        tmp_path, [stale_ask(row_id="orca:D5")], unknown=True
+    )  # the sweep now holds the ask on an Orca row
+    sent: list = []
+    out = relay.send(NOW, ledger_file, run_file, sweep_of(payload), send_nothing(sent))
+    assert sent == [] and out["expired"] == [STALE]
+
+
+def test_stale_session_that_wakes_again_returns_to_pending_and_a_delivered_ask_is_not_sent_twice(
+    tmp_path, files
+):
+    ledger_file, run_file = files
+    delivered, waiting = "ask1:S5:rec:u-5#0", "ask1:S5:rec:u-6#0"
+    both = [
+        an_ask(delivered, row_id="transcript:S5"),
+        an_ask(waiting, row_id="transcript:S5"),
+    ]
+    store.observe(ledger_file, both, NOW, True, run_id=RUN)
+    assert store.begin_relay(ledger_file, delivered, NOW)
+    store.finish_relay(ledger_file, delivered, NOW, True, "msg_1")
+    idle = payload_of(tmp_path, [stale_ask(delivered), stale_ask(waiting)])
+    relay.check(NOW, ledger_file, run_file, sweep_of(idle))
+    rows = store.read_store(ledger_file)["asks"]
+    assert {rows[i]["resolution"] for i in (delivered, waiting)} == {
+        "coverage_excluded"
+    }
+    sent: list = []
+    out = relay.send(
+        NOW + timedelta(minutes=5),
+        ledger_file,
+        run_file,
+        sweep_of(payload_of(tmp_path, both)),
+        send_nothing(sent),
+    )
+    assert (
+        out["relayed"] == [waiting] and len(sent) == 1
+    )  # the delivered ask is not sent twice
+    rows = store.read_store(ledger_file)["asks"]
+    assert rows[delivered]["resolution"] == "pending"
+    assert rows[delivered]["delivery"] == "delivered"
+
+
+@pytest.mark.parametrize(
+    "payload",
+    [
+        {},
+        {"asks": None},
+        {"asks": "transcript:S1"},
+        {
+            "asks": [
+                None,
+                5,
+                "x",
+                {"expired": True},  # no row id and no ask id
+                {"expired": 1, "row_id": "transcript:S1"},
+                {"expired": "true", "row_id": "transcript:S2"},
+                {"expired": True, "row_id": 7, "ask_id": 9},
+            ]
+        },
+    ],
+    ids=["no-asks", "none", "not-a-list", "entries-that-are-not-expired-asks"],
+)
+def test_stale_expired_rows_returns_an_empty_set_for_malformed_input(payload):
+    assert relay.expired_rows(payload) == frozenset()
+
+
+def test_five_equal_marker_copies_from_a_transcript_relay_exactly_one_message(
+    tmp_path, files
+):
+    from superclaude.cli.engine.clock import parse_time
+    from superclaude.cli.sweep.asks import detect_asks
+
+    question = "DECISION NEEDED: Which rollout order should the release train use?"
+    records = []
+    for k in range(5):  # five equal copies with an injected wake record after each
+        records.append(
+            {
+                "type": "assistant",
+                "uuid": f"a-{k}",
+                "sessionId": "S1",
+                "timestamp": f"2026-11-08T11:{2 * k:02d}:00.000Z",
+                "message": {
+                    "role": "assistant",
+                    "content": [{"type": "text", "text": question}],
+                },
+            }
+        )
+        records.append(
+            {
+                "type": "user",
+                "uuid": f"m-{k}",
+                "sessionId": "S1",
+                "isMeta": True,
+                "timestamp": f"2026-11-08T11:{2 * k + 1:02d}:00.000Z",
+                "message": {
+                    "role": "user",
+                    "content": [{"type": "text", "text": "wake up"}],
+                },
+            }
+        )
+    found = detect_asks(records, "S1", parse_time)
+    assert [a.ask_id for a in found] == ["ask1:S1:rec:a-0#0"]
+    payload = payload_of(
+        tmp_path, [an_ask(a.ask_id, a.question, kind=a.kind) for a in found]
+    )
+    ledger_file, run_file = files
+    sent: list = []
+    out = relay.send(NOW, ledger_file, run_file, sweep_of(payload), send_nothing(sent))
+    assert len(sent) == 1 and out["relayed"] == ["ask1:S1:rec:a-0#0"]
+
+
+def test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed(
+    tmp_path,
+    files,
+    sweep_root,  # noqa: F811
+    patch_orca,  # noqa: F811
+    patch_git,  # noqa: F811
+    monkeypatch,
+    fixed_now,  # noqa: F811
+):
+    """The payload is a real ``sweep run`` of a transcript whose last activity is 73 hours before
+    ``now`` (the helper of tests/sweep/test_relay_contract.py): nothing is sent and
+    ``summary["expired"]`` names the ask."""
+    monkeypatch.setenv(
+        "SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "no-run-ledger" / "run-ledger.json")
+    )
+    payload = _run_sweep(
+        sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, timedelta(hours=73)
+    )
+    (ask,) = payload["asks"]
+    assert ask["expired"] is True
+    ledger_file, run_file = files
+    sent: list = []
+    out = relay.send(
+        fixed_now, ledger_file, run_file, sweep_of(payload), send_nothing(sent)
+    )
+    assert sent == [] and out["relayed"] == []
+    assert out["expired"] == [ask["ask_id"]]
+    assert relay.own_project_asks(payload) == []
+    assert relay.expired_rows(payload) >= {ask["row_id"]}
+
+
 def test_a_failed_scan_sends_nothing(files):
     ledger_file, run_file = files
     out = relay.send(
diff --git a/tests/sweep/test_relay_contract.py b/tests/sweep/test_relay_contract.py
index c9373c6a9..175e1f9f0 100644
--- a/tests/sweep/test_relay_contract.py
+++ b/tests/sweep/test_relay_contract.py
@@ -46,6 +46,15 @@ QUESTION = "Merge pull request 12 into integration?"
 @pytest.fixture
 def sweep_payload(sweep_root, patch_orca, patch_git, monkeypatch, fixed_now) -> dict:
     """The JSON of ``sweep run --run RUN`` on a person session whose last words are an ask."""
+    return _run_sweep(
+        sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, timedelta(minutes=10)
+    )
+
+
+def _run_sweep(
+    sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, idle: timedelta
+) -> dict:
+    """The sweep JSON when the session's last record, the ask, is ``idle`` old."""
     monkeypatch.setattr(probes, "read_orca_version", lambda: None)
     monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)
     patch_git.default = "## main\0"
@@ -68,7 +77,7 @@ def sweep_payload(sweep_root, patch_orca, patch_git, monkeypatch, fixed_now) ->
     )
     patch_orca.respond(("worktree", "ps", "--json"), {"worktrees": []})
 
-    stamp = (fixed_now - timedelta(minutes=10)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
+    stamp = (fixed_now - idle).strftime("%Y-%m-%dT%H:%M:%S.000Z")
     record = {
         "type": "assistant",
         "uuid": "uuid-0001",
```
Codegraph context: index_state: stale, checked_at: 2026-12-20T00:25:30Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1452, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1452. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the callers of `pending_relays` not in the diff are tests/sweep/test_relay_contract.py `run_check` (three positional arguments, unchanged), `check` and `send` in relay.py (in the diff); `own_project_asks` is called by `_scan` and by `record_scan` in src/superclaude/cli/asks/decision_ingest.py; the engine module src/superclaude/cli/asks/module.py reads fixed keys of the relay summary and ignores `expired`.
Orchestrator facts for the diff (context, not an AC): the full gate of this task ran in the working tree before the first review; its logs are in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-205846/artifacts/: t4-make-lint.log (make lint exit 0), t4-make-test.log (line 43418: 7 failed, 42918 passed), t4-make-verify-sync.log (exit 2). Six of the seven failures are the environment failures the coordinator accepted (two tests need ruff as a python module, three expect script mode 755 and this checkout has 700, one builds a temporary repo that adds an ignored local file), named in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/regression/gate-notes.md. The seventh, tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero, and the verify-sync exit 2 both come from one local ignored file, .claude/hooks/scripts/iterplan-worker-guard.sh, which exists only in the gitignored .claude copy and has no source in src; it is not caused by this diff, and the launch guard blocks the worker from removing it. Since that run the tenth named test was moved into tests/asks/test_asks.py (it imports the sweep fixtures and the `_run_sweep` helper from tests/sweep) and `make lint`, `uv run pytest tests/asks tests/sweep -q` (2386 passed) were re-run.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 952a3bbd3..c8a32c79a 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -17,6 +17,17 @@ from superclaude.cli.asks import commands, decision_ingest, net, relay, store
 from superclaude.cli.asks.decision_store import Failure, Source, read_source
 from superclaude.cli.sweep import ledger as run_ledger
 
+# The fixtures of the sweep tests (only the ones the real-sweep test below asks for, none of the
+# autouse ones, which would change every test of this file).
+from tests.sweep.conftest import (  # noqa: F401
+    fixed_now,
+    patch_git,
+    patch_orca,
+    sweep_home,
+    sweep_root,
+)
+from tests.sweep.test_relay_contract import _run_sweep
+
 NOW = datetime(2026, 11, 8, 12, 0, tzinfo=timezone.utc)
 RUN = "run_0123456789ab"
 
@@ -1006,6 +1017,37 @@ def test_five_equal_marker_copies_from_a_transcript_relay_exactly_one_message(
     assert len(sent) == 1 and out["relayed"] == ["ask1:S1:rec:a-0#0"]
 
 
+def test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed(
+    tmp_path,
+    files,
+    sweep_root,  # noqa: F811
+    patch_orca,  # noqa: F811
+    patch_git,  # noqa: F811
+    monkeypatch,
+    fixed_now,  # noqa: F811
+):
+    """The payload is a real ``sweep run`` of a transcript whose last activity is 73 hours before
+    ``now`` (the helper of tests/sweep/test_relay_contract.py): nothing is sent and
+    ``summary["expired"]`` names the ask."""
+    monkeypatch.setenv(
+        "SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "no-run-ledger" / "run-ledger.json")
+    )
+    payload = _run_sweep(
+        sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, timedelta(hours=73)
+    )
+    (ask,) = payload["asks"]
+    assert ask["expired"] is True
+    ledger_file, run_file = files
+    sent: list = []
+    out = relay.send(
+        fixed_now, ledger_file, run_file, sweep_of(payload), send_nothing(sent)
+    )
+    assert sent == [] and out["relayed"] == []
+    assert out["expired"] == [ask["ask_id"]]
+    assert relay.own_project_asks(payload) == []
+    assert relay.expired_rows(payload) >= {ask["row_id"]}
+
+
 def test_a_failed_scan_sends_nothing(files):
     ledger_file, run_file = files
     out = relay.send(
diff --git a/tests/sweep/test_relay_contract.py b/tests/sweep/test_relay_contract.py
index 99f0e7ec8..175e1f9f0 100644
--- a/tests/sweep/test_relay_contract.py
+++ b/tests/sweep/test_relay_contract.py
@@ -227,31 +227,6 @@ def test_check_returns_0_with_one_pending_ask(tmp_path, sweep_payload, fixed_now
     assert run_check(tmp_path, sweep_payload, fixed_now) == (0, 1)
 
 
-def test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed(
-    tmp_path, sweep_root, patch_orca, patch_git, monkeypatch, fixed_now
-):
-    """Issue 1452: the transcript's last activity is 73 hours before ``now``; the relay sends
-    nothing and ``summary["expired"]`` names the ask. (Lives here, not in tests/asks/test_asks.py:
-    the ``sweep_root``, ``patch_orca`` and ``patch_git`` fixtures exist only under tests/sweep.)"""
-    payload = _run_sweep(
-        sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, timedelta(hours=73)
-    )
-    (ask,) = payload["asks"]
-    assert ask["expired"] is True
-    sent: list = []
-    summary = relay.send(
-        fixed_now,
-        tmp_path / "asks-state" / "asks.json",
-        tmp_path / "run-state" / "run-ledger.json",
-        lambda: (copy.deepcopy(payload), ""),
-        lambda *a: sent.append(a) or (True, "m"),
-    )
-    assert sent == [] and summary["relayed"] == []
-    assert summary["expired"] == [ask["ask_id"]]
-    assert relay.own_project_asks(payload) == []
-    assert relay.expired_rows(payload) >= {ask["row_id"]}
-
-
 # --- the source prefixes --------------------------------------------------------------------
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC3 at=tests/sweep/test_relay_contract.py:230 anchor="Run uv run pytest tests/asks/test_asks.py -v and confirm that each of the ten tests named above is listed as passed" chk=y,n,n,n family=ac3-test-location fix=move the tenth test into tests/asks/test_asks.py by importing the sweep fixtures first=A1 origin=new: the tenth test sits in tests/sweep/test_relay_contract.py, so a run of tests/asks/test_asks.py -v lists only nine

Saved-probe re-check hit locations (may be empty): tests/asks/test_asks.py:1020:def test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed(


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
