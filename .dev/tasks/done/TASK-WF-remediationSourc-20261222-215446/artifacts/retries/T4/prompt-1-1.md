3f0e57b2145bf60e03ed7c0b6c7dcc011622aec9
Review one task for spec compliance.

Task brief: T4: Prove the trust checks and the classifier with authority tests
Depends on: Task 3

In `tests/asks/test_decision_authority.py` add failing-first tests that the new path keeps every existing trust check and that each guard row of the specification's Test plan can fail: machine records including text that contains `[ASK-RELAY]` or starts with `<task-notification>`, the untrusted transcript variants (wrong `cwd`, wrong `sessionId`, symlink, non-regular file) with the window reader monkeypatched to raise so that it is proved never reached, relay records from another session or a sidechain, a conflicting code (`pointer_mismatch`), a mention-only code (`unbound_code`), duplicate codes (`ambiguous_code`), a stale `payload_hash` (`hash_mismatch` flagged once), stale saved-question evidence (the tool_result relay question text not matching the ledger question), line damage (exit 3), and the static check that only `_closing_event` and `selection_answer` build a closing event (the test at line 274 and 345-363 stays passing). Keep `tests/asks/test_decision_authority.py:1685` with every assertion and add a `candidates` check. Name the mutant that makes each guard row fail in the test's docstring (fit always true, competitors filtered by outstanding, competitors filtered by code (R1:F4), boundary built from `_is_human_reply` alone, question-shaped check removed, stale-question compare dropped, damage check skipped, `match` value changed). Run the classifier over a real transcript slice covering both windows (read-only, from the live coordinator transcript named in Task 3, through a copy, after the same existence and owner-record check, with its location written to the log, R1:F7) and write per-consumer outcomes to `./artifacts/t4-classifier.log`: for each `<task-notification>` record and each orchestration notice in the slice, the answer-path boundary and owner-record outcome, the `_settle` result (machine record, no closing) and the sweep detector result (unchanged from base); and for the summary record, that it is a boundary.
Acceptance criteria:
- T4.AC1: Each listed guard case has a test that passes on the new code, and each named mutant makes at least its guard test fail (checked by applying the mutant locally and restoring it; the result is recorded in `./artifacts/t4-mutants.md`, the single mutant log, which also has one row for every mutant named in Tasks 1 to 3, R1:F6); the test that kills "competitors filtered by outstanding" is named there, and so is the test that kills "competitors filtered by code" (it fails when `rows` replaces `ledger.rows` in the competitor lookup, R1:F4).
- T4.AC2: No test or code path lets a machine record, the wrong transcript, a conflicting or duplicate code, a stale `payload_hash`, stale saved-question evidence or a sidechain record produce an `answered` line (REQ-1628006); a repeated accepted recording adds no duplicate closing line.
- T4.AC3: The static test that restricts closing-event construction still passes, `uv run pytest tests/asks/test_decision_authority.py tests/asks/test_decision_matching.py -q` passes, and so does the whole `uv run pytest tests/asks -q` run: the tick path (`_settle` and `settle_records` in `src/superclaude/cli/asks/decision_ingest.py`) and the cursor, rollup and consumer tests depend on the prefix tuple that Task 1 extended, and `test_random_automated_transcripts_produce_zero_closing_events` (tests/asks/test_decision_authority.py:694) still produces zero closing events.
- T4.AC4: `./artifacts/t4-classifier.log` shows that `<task-notification>` records and orchestration notices are not window boundaries and not accepted as owner records, that the summary record is a boundary, and one row per consumer per record kind (answer path, `_settle`, sweep detector), on the real slice; the sweep detector row of a `<task-notification>` record states the base value literally: accepted as a typed reply (specification, "Out of scope", R1:F2).
Global constraints: - The specification of every rule is `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md` (read it in full: Gate 0, reader and window, relay grammar, competitors, rules R1 to R9, label parser, refusal payload, contract bullet text, docs text, test plan) plus the implementer notes in `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/REPORT.md`; where this plan and that file differ, that file wins. Every task below also points at the rules it implements, so a task read alone gives the same answer.
- A reply ending in `?` stays `context_request` with no `candidates` (specification, "Accept and refuse rules" and "Refusal payload" give `candidates` to the `ambiguous` refusal only); where REQ-1628002 asks for a candidate list for a question reply, the specification wins (R1:F15).
- `_closing_event` in `src/superclaude/cli/asks/decision_commands.py` stays the only closing-event builder and the stored `evidence` stays unchanged (a retried body must stay byte-identical: `src/superclaude/cli/asks/decision_store.py:296-308`); `match` stays `named_by_cli`; `_owner_record` (lines 422-478) stays untouched; `src/superclaude/cli/asks/decision_match.py` stays pure (no file, no clock, no Orca call); the sweep prefix tuple `src/superclaude/cli/sweep/asks.py:39-46` is not changed.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Tests are written failing first on the unchanged code, and every guard row that passes on the old code names the mutant that makes it fail. Every new transcript fixture is written compact (`json.dumps(record, ensure_ascii=False, separators=(",", ":"))`), as real transcripts are, so the reader's byte filter parses them.
- Deferred, not part of this plan: the coordinator's recording of the two original refused replies, REQ-1628008 (q-8f5f00, owner record c95bbd15-661c-4c5b-87bc-c167135db75c; q-be8830, owner record 1058960e-2b57-458d-a4ae-31e1c47d5679), which runs after this change is merged and installed; the coordinator verifies both in resolved history through `superclaude asks outstanding --json --all` without closing unrelated entries and without fabricating a replacement owner message; also deferred: the `--corrects` fit gate; the sweep detector accepting `<task-notification>` records as typed replies; an append-time lock against double closure; the "unambiguous issue reference" route beyond the number test inside the relay window.
- After the last task, the independent post review (`/sc:reflect --mode post`) and the pull request review monitor run; they are not tasks of this plan.
Start sha: 3f0e57b2145bf60e03ed7c0b6c7dcc011622aec9
Diff against the start snapshot: 
diff --git a/tests/asks/test_decision_authority.py b/tests/asks/test_decision_authority.py
index a84858b5c..a64ad9a25 100644
--- a/tests/asks/test_decision_authority.py
+++ b/tests/asks/test_decision_authority.py
@@ -1687,6 +1687,7 @@ def test_m6_two_open_entries_and_no_code_stay_ambiguous_whatever_the_damage(aw):
     damage_mirror(aw)
     code, out = aw.say("q-000001", "go ahead with master")
     assert (code, out["reason"]) == (2, "ambiguous")
+    assert (out["detail"], out.get("candidates")) == ("no_relay_evidence", [])
     assert aw.coord_source.read_bytes() == b""
 
 
@@ -1727,3 +1728,294 @@ def test_a_busy_lock_and_an_unexpected_error_are_exit_3_failures(aw):
     assert (broke.exit_code, out["reason"]) == (3, "exception")
     assert "RuntimeError" in out["detail"]
     assert aw.coord_source.read_bytes() == b""
+
+
+# ------------------------- the plain-reply gate keeps every trust check (issue 1628, REQ-1628006)
+#
+# The relay window only NAMES questions; every other check of ``asks answer`` still runs on the
+# plain-reply path. Each guard below passes on the old code too (the old gate refused every plain
+# reply with more than one open entry), so its docstring names the mutant that makes it fail; the
+# mutants are applied and restored by artifacts/t4-mutants.md's script run. Every transcript is
+# compact, as the host writes them.
+
+OWNER = "owner-1"
+GOOD_WORDS = "ship the launcher"
+
+
+def two_asks(aw: tm.AnswerWorld, **first) -> None:
+    aw.write_asks(tm.real_ask(21, tm.Q_SHIP, **first), tm.real_ask(22, tm.Q_BLOCK))
+
+
+def good_window(
+    tx: tm.Tx, words: str = GOOD_WORDS, owner: dict | None = None
+) -> list[dict]:
+    """A boundary, a relay of ask 21 and the owner's reply: what accepts the plain reply."""
+    return [
+        tx.person("boundary", "b-1"),
+        tx.result(tm.relay_msg(21, tm.Q_SHIP)),
+        owner or tx.person(words, OWNER),
+    ]
+
+
+def only_the_closing_lines(aw: tm.AnswerWorld) -> list[dict]:
+    return [e for e in aw.lines() if e["event"] in CLOSING]
+
+
+def test_the_plain_reply_records_named_by_cli_once_with_the_owner_words_and_no_relay_key(
+    aw,
+):
+    """Mutants: ``match`` changed to ``bound_code`` (the stored line would claim a typed code);
+    the accepted recording written twice (a second closing line)."""
+    two_asks(aw)
+    records = good_window(tm.Tx(aw))
+    code, out = tm.run_with(aw, records, tm.code_of(21))
+    assert (code, out["status"], out["match"]) == (0, "applied", "named_by_cli")
+    (line,) = only_the_closing_lines(aw)
+    assert (line["match"], line["answer"], line["channel"]) == (
+        "named_by_cli",
+        GOOD_WORDS,
+        "chat",
+    )
+    assert set(line["evidence"]) == {"record_uuid", "transcript"}
+    assert not any("relay" in key for key in line)
+    again, out2 = tm.run_with(aw, records, tm.code_of(21))
+    assert (again, out2["status"]) == (0, "duplicate")
+    assert (
+        len(only_the_closing_lines(aw)) == 1
+    )  # a repeated accepted recording adds no line
+
+
+MACHINE_TEXTS = [
+    pytest.param(f"{marker} q-000015: ship the launcher", id=marker)
+    for marker in dm.MACHINE_PREFIXES
+] + [
+    pytest.param(
+        "ship the launcher\n[ASK-RELAY] ask1:x#0\nKind: marker",
+        id="relay-marker-anywhere",
+    ),
+    pytest.param(
+        "[ASK-RELAY] ask1:x#0\nKind: marker\n\nship the launcher",
+        id="relay-text-itself",
+    ),
+    pytest.param("ship the launcher\n[SWEEP-CHANGE] x", id="sweep-marker-anywhere"),
+    pytest.param(
+        "\nYou have 3 orchestration messages. Run `orca orchestration check`. ship the launcher",
+        id="orchestration-notice",
+    ),
+    pytest.param(
+        "<task-notification><task-id>b1</task-id><summary>ship the launcher</summary></task-notification>",
+        id="task-notification-with-fitting-words",
+    ),
+]
+
+
+@pytest.mark.parametrize("text", MACHINE_TEXTS)
+def test_a_machine_record_is_never_the_owner_s_reply_on_the_plain_path(aw, text):
+    """Mutants: a member dropped from ``dm.MACHINE_PREFIXES`` (``<task-notification>`` first of
+    all: before issue 1628 it passed as a typed reply); the machine check dropped from the answer
+    path. Every record of a machine kind exits 2 ``machine_record`` and writes nothing."""
+    two_asks(aw)
+    tx = tm.Tx(aw)
+    code, out = tm.run_with(
+        aw, good_window(tx, owner=tx.person(text, OWNER)), tm.code_of(21)
+    )
+    assert (code, out["reason"]) == (2, "machine_record")
+    assert aw.coord_source.read_bytes() == b""
+    assert tm.status_of(aw) == {tm.ask_id(21): "open", tm.ask_id(22): "open"}
+
+
+def untrusted_plain(aw: tm.AnswerWorld, tx: tm.Tx, name: str) -> Path:
+    records = good_window(tx)
+    if name == "worker cwd":
+        records[-1]["cwd"] = str(aw.wt)
+    elif name == "other session id":
+        records[-1]["sessionId"] = "not-the-file-name"
+    path = tx.write(*records)
+    if name == "symbolic link":
+        link = path.with_name("link.jsonl")
+        link.symlink_to(path)
+        return link
+    if name == "directory":
+        folder = path.with_name("dir.jsonl")
+        folder.mkdir()
+        return folder
+    return path
+
+
+@pytest.mark.parametrize(
+    "name", ["worker cwd", "other session id", "symbolic link", "directory"]
+)
+def test_an_untrusted_transcript_is_refused_before_the_window_reader_is_reached(
+    aw, monkeypatch, name
+):
+    """Mutant: the plain-reply gate (the window reader) runs before ``_owner_record``'s trust
+    checks. The reader is replaced by one that raises, so reaching it ends in exit 3."""
+    two_asks(aw)
+
+    def reached(*args, **kwargs):
+        raise AssertionError("the window reader was reached")
+
+    monkeypatch.setattr(dc, "_relays_before", reached)
+    path = untrusted_plain(aw, tm.Tx(aw), name)
+    held = snapshot(aw)
+    result = aw.run(tm.code_of(21), path, OWNER)
+    assert (result.exit_code, json.loads(result.output)["reason"]) == (
+        2,
+        "not_coordinator_transcript",
+    )
+    assert snapshot(aw) == held and aw.coord_source.read_bytes() == b""
+
+
+@pytest.mark.parametrize("skip", ["other_session", "sidechain"])
+def test_a_relay_of_another_session_or_a_sidechain_is_no_evidence_on_the_command(
+    aw, skip
+):
+    """Mutants: the reader ignores ``sessionId`` / ``isSidechain`` (the relay below would count and
+    the reply would close ask 21)."""
+    two_asks(aw)
+    tx = tm.Tx(aw)
+    relay = getattr(tx, skip)(tx.result(tm.relay_msg(21, tm.Q_SHIP)))
+    records = [tx.person("boundary", "b-1"), relay, tx.person(GOOD_WORDS, OWNER)]
+    code, out = tm.run_with(aw, records, tm.code_of(21))
+    assert (code, out["reason"], out["detail"]) == (2, "ambiguous", "no_relay_evidence")
+    assert out["candidates"] == [] and aw.coord_source.read_bytes() == b""
+
+
+def test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate(
+    aw,
+):
+    """Mutants: the ``pointer_mismatch`` branch removed (the label fit would close ask 21 although
+    the record binds ask 22's code); the ``unbound_code`` branch removed; the ``ambiguous_code``
+    check removed."""
+    two_asks(aw)
+    tx = tm.Tx(aw)
+    other = tm.code_of(22)
+    mismatch = good_window(tx, f"{other}: ship the launcher")
+    assert tm.run_with(aw, mismatch, tm.code_of(21))[1]["reason"] == "pointer_mismatch"
+    mention = good_window(tx, f"about {tm.code_of(21)} I agree: ship the launcher")
+    assert tm.run_with(aw, mention, tm.code_of(21))[1]["reason"] == "unbound_code"
+    assert aw.coord_source.read_bytes() == b""
+    aw.write_asks(
+        tm.real_ask(23, tm.Q_THIRD, code=tm.code_of(21))
+    )  # a second holder of the code
+    # the target is a code two open asks hold and the words name no code, so only the lookup
+    # check can refuse (the words would otherwise fit ask 21 and close it)
+    duplicate = good_window(tx)
+    assert tm.run_with(aw, duplicate, tm.code_of(21))[1]["reason"] == "ambiguous_code"
+    assert aw.coord_source.read_bytes() == b""
+
+
+def test_a_stale_saved_hash_never_closes_on_the_plain_path_and_flags_once(aw):
+    """Mutant: the payload-hash check skipped for the plain path (``named_by_cli``)."""
+    two_asks(aw, payload_hash="b" * 64)
+    records = good_window(tm.Tx(aw))
+    code, out = tm.run_with(aw, records, tm.code_of(21))
+    assert (code, out["reason"]) == (2, "hash_mismatch")
+    assert [e["event"] for e in aw.lines()] == ["flagged"]
+    again, _ = tm.run_with(aw, records, tm.code_of(21))
+    assert again == 2 and [e["event"] for e in aw.lines()] == [
+        "flagged"
+    ]  # flagged once
+    assert not only_the_closing_lines(aw)
+
+
+def test_stale_saved_question_evidence_is_dropped_and_closes_nothing(aw):
+    """Mutant: the stale-question compare dropped (a relay of an OLDER question text would then
+    count, and the owner's words about the new question's label would close it)."""
+    two_asks(aw)
+    tx = tm.Tx(aw)
+    records = [
+        tx.person("boundary", "b-1"),
+        tx.result(tm.relay_msg(21, "An older version of the question?")),
+        tx.person(GOOD_WORDS, OWNER),
+    ]
+    code, out = tm.run_with(aw, records, tm.code_of(21))
+    assert (code, out["detail"]) == (2, "no_relay_evidence")
+    assert out["dropped"] == [
+        {"ask_id": tm.ask_id(21), "reason": "relay_text_mismatch"}
+    ]
+    assert aw.coord_source.read_bytes() == b""
+
+
+@pytest.mark.parametrize(
+    ("line", "token"),
+    [
+        (b"{not json\n", "damaged_source"),
+        (b'{"v":2,"event":"asked"}\n', "newer_version"),
+    ],
+)
+def test_damage_with_an_unresolved_relayed_id_is_exit_3_and_unrelated_damage_is_not(
+    aw, line, token
+):
+    """Mutant: the damage check skipped on the relay path (the first run would be refused as
+    ambiguous or accepted instead of exit 3)."""
+    two_asks(aw)
+    damage_mirror(aw, line)
+    tx = tm.Tx(aw)
+    gone = [
+        tx.person("boundary", "b-1"),
+        tx.result(
+            f"{tm.relay_msg(21, tm.Q_SHIP)}\n---\n{tm.relay_msg(29, 'Gone question?')}"
+        ),
+        tx.person(GOOD_WORDS, OWNER),
+    ]
+    code, out = tm.run_with(aw, gone, tm.code_of(21))
+    assert (code, out["status"], out["reason"]) == (3, "failed", token)
+    assert aw.coord_source.read_bytes() == b""
+    code, out = tm.run_with(
+        aw, good_window(tx), tm.code_of(21)
+    )  # every relayed id resolves
+    assert (code, out["status"]) == (0, "applied")
+
+
+def test_a_closed_relayed_competitor_still_counts_on_the_command(aw):
+    """Mutant: competitors filtered by outstanding (a relayed ask that is already closed would be
+    skipped and the reply would close ask 21). The killer of that mutant, with the reader test
+    ``test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code``."""
+    two_asks(aw)
+    aw.write_asks(
+        tm.real_ask(23, tm.Q_THIRD)
+    )  # a third open ask: ask 21 is not the only one
+    aw.write_asks(
+        close_event("answered", tm.ask_id(22), "rec-old", by=tm.COORD_BY), root=aw.coord
+    )
+    held = aw.coord_source.read_bytes()
+    tx = tm.Tx(aw)
+    records = [
+        tx.person("boundary", "b-1"),
+        tx.result(
+            f"{tm.relay_msg(21, tm.Q_SHIP)}\n---\n{tm.relay_msg(22, tm.Q_BLOCK)}"
+        ),
+        tx.person("ship the launcher and move the block in both templates", OWNER),
+    ]
+    code, out = tm.run_with(aw, records, tm.code_of(21))
+    assert (code, out["detail"]) == (2, "several_fit")
+    assert aw.coord_source.read_bytes() == held
+
+
+def test_notices_between_the_relay_and_the_reply_do_not_cut_the_window_on_the_command(
+    aw,
+):
+    """Mutant: the window boundary built from ``_is_human_reply`` alone (the notice and the
+    ``<task-notification>`` below would cut it and the reply would find no relay)."""
+    two_asks(aw)
+    tx = tm.Tx(aw)
+    records = [
+        tx.person("boundary", "b-1"),
+        tx.result(tm.relay_msg(21, tm.Q_SHIP)),
+        tx.notice(),
+        tx.task_notice(),
+        tx.person(GOOD_WORDS, OWNER),
+    ]
+    code, out = tm.run_with(aw, records, tm.code_of(21))
+    assert (code, out["status"]) == (0, "applied")
+
+
+def test_a_question_shaped_reply_is_a_context_request_even_with_a_perfect_fit(aw):
+    """Mutant: the question-shaped check (``?``) removed (the fitting words below would close)."""
+    two_asks(aw)
+    code, out = tm.run_with(
+        aw, good_window(tm.Tx(aw), "ship the launcher?"), tm.code_of(21)
+    )
+    assert (code, out["reason"]) == (2, "context_request")
+    assert not only_the_closing_lines(aw)
diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index 68db41f95..b13390114 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -1806,7 +1806,10 @@ def test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do(world):
         ],
     )
     assert (ids_of(kept), kept.window_start_uuid) == ([ask_id(1)], "b-1")
-    for cut in (tx.person("a typed line"), tx.summary()):
+    # a summary the human-reply check does not see as typed words (the host marks it ``isMeta``)
+    # is a boundary only through the explicit summary check: Mutant: ``_is_summary`` dropped
+    meta_summary = {**tx.summary(), "isMeta": True}
+    for cut in (tx.person("a typed line"), tx.summary(), meta_summary):
         window = window_of(
             world,
             [tx.result(relay_msg(1)), cut, tx.person("the reply", "owner-1")],
--- a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
@@ -167,3 +167,54 @@
 FAILED tests/asks/test_decision_matching.py::test_unrelated_damage_does_not_stop_a_relay_answer_but_an_unresolved_relayed_id_does
 ================== 26 failed, 166 passed, 1 warning in 7.17s ===================
 
+## Task 4 authority tests on the base code (scratch copy of the package with the base decision_commands.py and decision_match.py), 2026-12-22T22:53:47Z
+using /tmp/impl-1628/base-src/superclaude/cli/asks/decision_match.py
+$ PYTHONPATH=<scratch copy with the base decision_commands.py and decision_match.py> PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/asks/test_decision_authority.py -q --no-header -p no:cacheprovider --tb=line --maxfail=500
+E   AssertionError: assert (None, None) == ('no_relay_evidence', [])
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1690: AssertionError: assert (None, None) == ('no_relay_evidence', [])
+E   KeyError: 'match'
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1772: KeyError: 'match'
+E   AssertionError: assert (2, 'ambiguous') == (2, 'machine_record')
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1822: AssertionError: assert (2, 'ambiguous') == (2, 'machine_record')
+E   AttributeError: <module 'superclaude.cli.asks.decision_commands' from '/tmp/impl-1628/base-src/superclaude/cli/asks/decision_commands.py'> has no attribute '_relays_before'
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1858: AttributeError: <module 'superclaude.cli.asks.decision_commands' from '/tmp/impl-1628/base-src/superc
+E   AttributeError: <module 'superclaude.cli.asks.decision_commands' from '/tmp/impl-1628/base-src/superclaude/cli/asks/decision_commands.py'> has no attribute '_relays_before'
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1858: AttributeError: <module 'superclaude.cli.asks.decision_commands' from '/tmp/impl-1628/base-src/superc
+E   AttributeError: <module 'superclaude.cli.asks.decision_commands' from '/tmp/impl-1628/base-src/superclaude/cli/asks/decision_commands.py'> has no attribute '_relays_before'
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1858: AttributeError: <module 'superclaude.cli.asks.decision_commands' from '/tmp/impl-1628/base-src/superc
+E   AttributeError: <module 'superclaude.cli.asks.decision_commands' from '/tmp/impl-1628/base-src/superclaude/cli/asks/decision_commands.py'> has no attribute '_relays_before'
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1858: AttributeError: <module 'superclaude.cli.asks.decision_commands' from '/tmp/impl-1628/base-src/superc
+E   AssertionError: assert (2, 'ambiguous', None) == (2, 'ambiguou...lay_evidence')
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1880: AssertionError: assert (2, 'ambiguous', None) == (2, 'ambiguou...lay_evidence')
+E   AssertionError: assert (2, 'ambiguous', None) == (2, 'ambiguou...lay_evidence')
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1880: AssertionError: assert (2, 'ambiguous', None) == (2, 'ambiguou...lay_evidence')
+E   AssertionError: assert (2, 'ambiguous') == (2, 'hash_mismatch')
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1911: AssertionError: assert (2, 'ambiguous') == (2, 'hash_mismatch')
+E   AssertionError: assert (2, None) == (2, 'no_relay_evidence')
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1931: AssertionError: assert (2, None) == (2, 'no_relay_evidence')
+E   AssertionError: assert (2, 'refused', 'ambiguous') == (3, 'failed',...maged_source')
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1961: AssertionError: assert (2, 'refused', 'ambiguous') == (3, 'failed',...maged_source')
+E   AssertionError: assert (2, 'refused', 'ambiguous') == (3, 'failed', 'newer_version')
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1961: AssertionError: assert (2, 'refused', 'ambiguous') == (3, 'failed', 'newer_version')
+E   AssertionError: assert (2, None) == (2, 'several_fit')
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:1990: AssertionError: assert (2, None) == (2, 'several_fit')
+E   AssertionError: assert (2, 'refused') == (0, 'applied')
+/home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/asks/test_decision_authority.py:2009: AssertionError: assert (2, 'refused') == (0, 'applied')
+FAILED tests/asks/test_decision_authority.py::test_m6_two_open_entries_and_no_code_stay_ambiguous_whatever_the_damage
+FAILED tests/asks/test_decision_authority.py::test_the_plain_reply_records_named_by_cli_once_with_the_owner_words_and_no_relay_key
+FAILED tests/asks/test_decision_authority.py::test_a_machine_record_is_never_the_owner_s_reply_on_the_plain_path[task-notification-with-fitting-words]
+FAILED tests/asks/test_decision_authority.py::test_an_untrusted_transcript_is_refused_before_the_window_reader_is_reached[worker cwd]
+FAILED tests/asks/test_decision_authority.py::test_an_untrusted_transcript_is_refused_before_the_window_reader_is_reached[other session id]
+FAILED tests/asks/test_decision_authority.py::test_an_untrusted_transcript_is_refused_before_the_window_reader_is_reached[symbolic link]
+FAILED tests/asks/test_decision_authority.py::test_an_untrusted_transcript_is_refused_before_the_window_reader_is_reached[directory]
+FAILED tests/asks/test_decision_authority.py::test_a_relay_of_another_session_or_a_sidechain_is_no_evidence_on_the_command[other_session]
+FAILED tests/asks/test_decision_authority.py::test_a_relay_of_another_session_or_a_sidechain_is_no_evidence_on_the_command[sidechain]
+FAILED tests/asks/test_decision_authority.py::test_a_stale_saved_hash_never_closes_on_the_plain_path_and_flags_once
+FAILED tests/asks/test_decision_authority.py::test_stale_saved_question_evidence_is_dropped_and_closes_nothing
+FAILED tests/asks/test_decision_authority.py::test_damage_with_an_unresolved_relayed_id_is_exit_3_and_unrelated_damage_is_not[{not json\n-damaged_source]
+FAILED tests/asks/test_decision_authority.py::test_damage_with_an_unresolved_relayed_id_is_exit_3_and_unrelated_damage_is_not[{"v":2,"event":"asked"}\n-newer_version]
+FAILED tests/asks/test_decision_authority.py::test_a_closed_relayed_competitor_still_counts_on_the_command
+FAILED tests/asks/test_decision_authority.py::test_notices_between_the_relay_and_the_reply_do_not_cut_the_window_on_the_command
+================== 15 failed, 193 passed, 1 warning in 6.90s ===================
+Note: the tests of Task 4 that pass on the base code are the guard rows that name a mutant in their docstring (machine records other than <task-notification>, the code checks, the question-shaped reply); the 15 listed fail on the base code on an assertion or, for the four untrusted-transcript cases, because the base module has no window reader to replace.
+
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t4-mutants.md b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t4-mutants.md
new file mode 100644
index 000000000..8638bec59
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t4-mutants.md
@@ -0,0 +1,57 @@
+# t4-mutants.md: each named mutant applied locally, tested, restored
+
+date: 2026-12-22T23:10:03Z
+
+command per mutant: `uv run pytest tests/asks/test_decision_matching.py tests/asks/test_decision_authority.py` (plus `tests/sweep/test_asks.py` for the sweep mutant) `-q --tb=no --maxfail=40`
+baseline (no mutant): exit 0; ======================== 540 passed, 1 warning in 9.63s ========================
+
+Each mutant is one literal text replacement in one source file, applied in a script that holds the original bytes and writes them back in a `finally` block. Verdict `killed` means the run failed and the named guard test is among the failures.
+
+| id | named in | mutant | guard test expected to fail | verdict | failing tests (first four) | pytest summary |
+|---|---|---|---|---|---|---|
+| T1-1 | Task 1 | ignore `options` and parse the question text only | test_a_non_empty_options_list_is_the_label_source_and_the_parser_is_not_used | killed | test_a_label_only_in_a_competitors_options_list_and_a_reply_fitting_both_is_several_fit; test_a_non_empty_options_list_is_the_label_source_and_the_parser_is_not_used | =================== 2 failed, 399 passed, 1 warning in 8.51s =================== |
+| T1-2a | Task 1 | accept 2-digit numbers | test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits | killed | test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits | =================== 1 failed, 400 passed, 1 warning in 8.34s =================== |
+| T1-2b | Task 1 | number substrings (no token boundary) | test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits | killed | test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits | =================== 3 failed, 398 passed, 1 warning in 8.99s =================== |
+| T1-2c | Task 1 | split the question on whitespace for the number test | test_the_owner_words_of_both_live_exchanges_fit_only_their_own_ask | killed | test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits; test_the_owner_words_of_both_live_exchanges_fit_only_their_own_ask; test_the_two_live_layouts_close_exactly_the_named_ask_with_the_owner_s_exact_words | ================== 5 failed, 396 passed, 1 warning in 11.05s =================== |
+| T1-3a | Tasks 1, 4 | `fit` always true | test_relay_target_refuses_no_fit_when_no_candidate_fits | killed | test_a_non_empty_options_list_is_the_label_source_and_the_parser_is_not_used; test_a_refused_then_clarified_exchange_records_the_owner_s_next_reply_only; test_corrects_stays_ungated_and_withdraw_follows_the_same_rules; test_refusal_no_fit_when_no_relayed_ask_fits | ================== 17 failed, 384 passed, 1 warning in 9.16s =================== |
+| T1-3b | Task 1 | `fit` always false | test_relay_target_accepts_only_when_the_named_ask_fits_and_no_other_candidate_does | killed | test_a_closed_competitor_still_counts_because_competitors_are_status_agnostic; test_a_closed_relayed_competitor_still_counts_on_the_command; test_a_competitor_relayed_only_as_a_paraphrased_assistant_text_still_counts; test_a_competitor_without_a_code_still_counts | ================== 26 failed, 375 passed, 1 warning in 8.87s =================== |
+| T1-4 | Task 1 | `import os` added to decision_match.py | test_decision_match_keeps_its_base_import_set_so_it_stays_pure | killed | test_decision_match_keeps_its_base_import_set_so_it_stays_pure | =================== 1 failed, 400 passed, 1 warning in 8.53s =================== |
+| T1-5 | Tasks 1, 4 | `<task-notification>` dropped from MACHINE_PREFIXES | test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix | killed | test_a_machine_record_is_never_the_owner_s_reply_on_the_plain_path; test_notices_between_the_relay_and_the_reply_do_not_cut_the_window_on_the_command; test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do; test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix | =================== 6 failed, 393 passed, 1 warning in 9.65s =================== |
+| T1-6 | Task 1 | treat the command's target as a candidate when it was not relayed | test_the_explicit_target_is_never_evidence_by_itself | killed | test_a_refusal_lists_a_dropped_relay_with_its_reason; test_a_relay_of_another_session_or_a_sidechain_is_no_evidence_on_the_command; test_check_l_a_record_naming_no_code_while_two_are_open_is_ambiguous_and_writes_nothing; test_m6_two_open_entries_and_no_code_stay_ambiguous_whatever_the_damage | =================== 8 failed, 393 passed, 1 warning in 8.74s =================== |
+| T1-7 | Task 1 | a bare affirmation ignores whether the question was shown | test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim | killed | test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim; test_a_bare_yes_is_accepted_only_when_the_question_was_shown_verbatim | ================== 8 failed, 393 passed, 1 warning in 12.01s =================== |
+| T1-8 | Task 4 | the sweep detector's tuple gains `<task-notification>` | test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix | killed | test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix | ================== 1 failed, 541 passed, 1 warning in 16.47s =================== |
+| T2-1 | Task 2 | count the line bound from the file start | test_the_line_bound_counts_the_window_not_the_file | killed | test_the_line_bound_counts_the_window_not_the_file | =================== 1 failed, 400 passed, 1 warning in 9.70s =================== |
+| T2-2 | Task 2 | drop the byte check | test_the_byte_bound_is_one_byte_exact_and_never_truncates | killed | test_the_byte_bound_is_one_byte_exact_and_never_truncates | ================== 1 failed, 400 passed, 1 warning in 10.00s =================== |
+| T2-3 | Tasks 2, 4 | window boundary built from `_is_human_reply` alone | test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do | killed | test_notices_between_the_relay_and_the_reply_do_not_cut_the_window_on_the_command; test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do; test_the_boundary_scan_calls_both_the_human_check_and_the_machine_check; test_the_two_live_layouts_close_exactly_the_named_ask_with_the_owner_s_exact_words | =================== 5 failed, 396 passed, 1 warning in 9.41s =================== |
+| T2-4 | Task 2 | a summary record is not a boundary | test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do | killed | test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do | ================== 1 failed, 400 passed, 1 warning in 11.73s =================== |
+| T2-5 | Tasks 2, 4 | ignore `isSidechain` in the reader's walk | test_sidechain_and_other_session_records_are_skipped_in_all_three_roles | killed | test_a_relay_of_another_session_or_a_sidechain_is_no_evidence_on_the_command; test_sidechain_and_other_session_records_are_skipped_in_all_three_roles | ================== 2 failed, 399 passed, 1 warning in 10.41s =================== |
+| T2-6 | Tasks 2, 4 | ignore the `sessionId` of window records | test_sidechain_and_other_session_records_are_skipped_in_all_three_roles | killed | test_a_relay_of_another_session_or_a_sidechain_is_no_evidence_on_the_command; test_sidechain_and_other_session_records_are_skipped_in_all_three_roles | =================== 2 failed, 399 passed, 1 warning in 9.94s =================== |
+| T2-7 | Task 2 | drop the `Code:` comparison | test_a_relay_with_a_wrong_code_or_a_stale_question_is_dropped_and_listed | killed | test_a_relay_with_a_wrong_code_or_a_stale_question_is_dropped_and_listed | =================== 1 failed, 400 passed, 1 warning in 9.57s =================== |
+| T2-8 | Tasks 2, 4 | drop the contiguous-question comparison (stale-question compare) | test_stale_saved_question_evidence_is_dropped_and_closes_nothing | killed | test_a_refusal_lists_a_dropped_relay_with_its_reason; test_a_relay_with_a_wrong_code_or_a_stale_question_is_dropped_and_listed; test_stale_saved_question_evidence_is_dropped_and_closes_nothing; test_the_question_is_checked_as_a_contiguous_run_inside_a_packed_tool_result | =================== 4 failed, 397 passed, 1 warning in 8.69s =================== |
+| T2-9 | Task 2 | count relays, not distinct ids | test_distinct_ids_are_capped_at_32_and_the_same_id_twice_counts_once | killed | test_distinct_ids_are_capped_at_32_and_the_same_id_twice_counts_once | =================== 1 failed, 400 passed, 1 warning in 8.56s =================== |
+| T2-10 | Tasks 2, 4 | competitors filtered by outstanding (reader resolves open rows only) | test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code | killed | test_a_closed_relayed_competitor_still_counts_on_the_command; test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code | =================== 2 failed, 399 passed, 1 warning in 8.91s =================== |
+| T2-11 | Task 2 | competitors filtered by code (reader resolves rows with a code only) | test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code | killed | test_a_relayed_ask_whose_ledger_row_has_no_code_still_counts_as_a_competitor; test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code | =================== 2 failed, 399 passed, 1 warning in 9.37s =================== |
+| T2-12 | Task 2 | a paraphrase without the marker does not end the shown-question check | test_the_last_assistant_text_decides_whether_the_question_was_shown | killed | test_a_bare_yes_is_accepted_only_when_the_question_was_shown_verbatim; test_the_last_assistant_text_decides_whether_the_question_was_shown | =================== 2 failed, 399 passed, 1 warning in 9.18s =================== |
+| T2-13 | Task 2 | a tool_use-only record counts as the last assistant text | test_the_last_assistant_text_decides_whether_the_question_was_shown | killed | test_the_last_assistant_text_decides_whether_the_question_was_shown | =================== 1 failed, 400 passed, 1 warning in 8.62s =================== |
+| T2-14 | Task 2 | the owner uuid need not be met exactly once | test_the_owner_uuid_must_be_met_exactly_once_as_a_uuid_field | killed | test_the_owner_uuid_must_be_met_exactly_once_as_a_uuid_field | =================== 1 failed, 400 passed, 1 warning in 8.34s =================== |
+| T3-1 | Task 3 | the old whole-ledger gate (every plain reply with several open entries is refused) | test_the_two_live_layouts_close_exactly_the_named_ask_with_the_owner_s_exact_words | killed | test_a_bare_yes_is_accepted_only_when_the_question_was_shown_verbatim; test_a_closed_relayed_competitor_still_counts_on_the_command; test_a_competitor_relayed_only_as_a_paraphrased_assistant_text_still_counts; test_a_no_code_record_naming_a_closed_ask_while_another_is_open_is_ambiguous | ================== 30 failed, 371 passed, 1 warning in 8.50s =================== |
+| T3-2 | Task 3 | the prefilter skips assistant lines without the marker | test_a_bare_yes_is_accepted_only_when_the_question_was_shown_verbatim | killed | test_a_bare_yes_is_accepted_only_when_the_question_was_shown_verbatim; test_the_last_assistant_text_decides_whether_the_question_was_shown | ================== 2 failed, 399 passed, 1 warning in 10.47s =================== |
+| T3-3a | Task 3 | drop the sidechain refusal after `_owner_record` | test_a_summary_or_sidechain_record_is_never_the_owner_s_record | killed | test_a_summary_or_sidechain_record_is_never_the_owner_s_record | =================== 3 failed, 398 passed, 1 warning in 8.75s =================== |
+| T3-3b | Task 3 | drop the summary refusal after `_owner_record` | test_a_summary_or_sidechain_record_is_never_the_owner_s_record | killed | test_a_summary_or_sidechain_record_is_never_the_owner_s_record | =================== 3 failed, 398 passed, 1 warning in 9.04s =================== |
+| T3-4 | Task 3 | competitors filtered by code at the gate (`rows` instead of `ledger.rows`) | test_a_relayed_ask_whose_ledger_row_has_no_code_still_counts_as_a_competitor | killed | test_a_relayed_ask_whose_ledger_row_has_no_code_still_counts_as_a_competitor | =================== 1 failed, 400 passed, 1 warning in 8.25s =================== |
+| T3-5 | Task 3 | competitors filtered by outstanding at the gate | test_a_closed_relayed_competitor_still_counts_on_the_command | killed | test_a_closed_relayed_competitor_still_counts_on_the_command | =================== 1 failed, 400 passed, 1 warning in 8.63s =================== |
+| T4-1 | Task 4 | `match` value changed to `bound_code` | test_the_plain_reply_records_named_by_cli_once_with_the_owner_words_and_no_relay_key | killed | test_a_bare_yes_is_accepted_only_when_the_question_was_shown_verbatim; test_a_record_naming_no_code_closes_the_only_open_entry_as_named_by_cli; test_corrects_stays_ungated_and_withdraw_follows_the_same_rules; test_the_plain_reply_records_named_by_cli_once_with_the_owner_words_and_no_relay_key | =================== 7 failed, 394 passed, 1 warning in 8.46s =================== |
+| T4-2 | Task 4 | question-shaped check removed | test_a_question_shaped_reply_is_a_context_request_even_with_a_perfect_fit | killed | test_a_no_code_question_is_a_context_request_too; test_a_question_shaped_reply_is_a_context_request_even_with_a_perfect_fit; test_a_reply_ending_in_a_question_mark_is_a_context_request_with_no_candidates | =================== 3 failed, 398 passed, 1 warning in 9.09s =================== |
+| T4-3 | Task 4 | damage check skipped on the relay path | test_damage_with_an_unresolved_relayed_id_is_exit_3_and_unrelated_damage_is_not | killed | test_damage_with_an_unresolved_relayed_id_is_exit_3_and_unrelated_damage_is_not; test_unrelated_damage_does_not_stop_a_relay_answer_but_an_unresolved_relayed_id_does | =================== 3 failed, 398 passed, 1 warning in 8.37s =================== |
+| T4-4 | Task 4 | payload-hash check skipped | test_a_stale_saved_hash_never_closes_on_the_plain_path_and_flags_once | killed | test_a_stale_saved_hash_is_a_hash_mismatch_flag_and_no_closing; test_a_stale_saved_hash_never_closes_on_the_plain_path_and_flags_once | =================== 2 failed, 399 passed, 1 warning in 8.62s =================== |
+| T4-5 | Task 4 | `pointer_mismatch` branch removed | test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate | killed | test_a_bound_code_of_a_closed_ask_is_still_not_the_argument; test_a_bound_code_that_is_not_the_argument_is_a_pointer_mismatch; test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate | =================== 3 failed, 398 passed, 1 warning in 9.42s =================== |
+| T4-6 | Task 4 | `unbound_code` branch removed | test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate | killed | test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate; test_a_code_named_only_as_a_mention_is_an_unbound_code | =================== 2 failed, 399 passed, 1 warning in 8.93s =================== |
+| T4-7 | Task 4 | `ambiguous_code` check removed | test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate | killed | test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate | =================== 1 failed, 400 passed, 1 warning in 8.07s =================== |
+| T4-8 | Task 4 | the window reader runs before `_owner_record`'s trust checks | test_an_untrusted_transcript_is_refused_before_the_window_reader_is_reached | killed | test_an_untrusted_transcript_is_refused_before_the_window_reader_is_reached | =================== 4 failed, 397 passed, 1 warning in 9.92s =================== |
+
+sha256 of the three edited files before and after the whole run: identical
+- src/superclaude/cli/asks/decision_commands.py: before 6db5a6b9b898b089f42319d4b36f6836be1404bcc7dceed7e72c83a4d6c41a0e after 6db5a6b9b898b089f42319d4b36f6836be1404bcc7dceed7e72c83a4d6c41a0e
+- src/superclaude/cli/asks/decision_match.py: before 361e24d5400a02fd4c2f2437017a398ba66f4d7534207ed43e3752e3c8ee2088 after 361e24d5400a02fd4c2f2437017a398ba66f4d7534207ed43e3752e3c8ee2088
+- src/superclaude/cli/sweep/asks.py: before 683d6d1510547c584d9e88a22b0133d39ae3d9540cd64dbc2927e1477fcd885d after 683d6d1510547c584d9e88a22b0133d39ae3d9540cd64dbc2927e1477fcd885d
+
+mutants not killed by their named guard test: none
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t4-classifier.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t4-classifier.log
new file mode 100644
index 000000000..df437d7d0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t4-classifier.log
@@ -0,0 +1,65 @@
+# t4-classifier.log: the record classifiers over a real slice of the live coordinator transcript
+date: 2026-12-22T23:10:45Z
+
+## 1. The live transcript (read only) and its copy
+location: /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/9d81e243-524f-42ae-b05c-865bfd363a0c.jsonl
+  [ok] the live transcript exists
+size at copy time: 106759384 bytes; prefix copied: 106759384 bytes; sha256 of the prefix: bba1de2a58ab2c4ac34808c6b5ee236356c9acf9c90b3d60e7342a39b490be1d
+copy: /tmp/classifier-1628-81hpm45z/9d81e243-524f-42ae-b05c-865bfd363a0c.jsonl
+  [ok] both owner records are in the copy: {'c95bbd15-661c-4c5b-87bc-c167135db75c': 36055, '1058960e-2b57-458d-a4ae-31e1c47d5679': 36813}
+slice: raw lines 34630 to 36814 of the copy (from the nearest summary record before exchange 1); both windows lie inside it
+user and assistant records in the slice: 332
+
+## 2. Record kinds in the slice
+  orchestration notice: 7
+  other machine record: 1
+  person-typed record: 4
+  summary record: 1
+  task-notification record: 5
+  tool_result record: 115
+  [ok] the slice holds <task-notification> records
+  [ok] the slice holds orchestration notices
+  [ok] the slice holds a summary record
+
+## 3. One row per consumer per record kind (counts over the records of the slice)
+task-notification record (5 in the slice):
+  - answer path: a window boundary?: 5 x no, it does not cut the window
+  - answer path: as the owner's record: 5 x refused: machine_record
+  - tick path _settle (decision_ingest.settle_records): 5 x flag machine_record; closes nothing
+  - sweep detector (sweep/asks.py _is_human_reply): 5 x accepted as a typed reply
+orchestration notice (7 in the slice):
+  - answer path: a window boundary?: 7 x no, it does not cut the window
+  - answer path: as the owner's record: 7 x refused: machine_record
+  - tick path _settle (decision_ingest.settle_records): 7 x flag machine_record; closes nothing
+  - sweep detector (sweep/asks.py _is_human_reply): 7 x accepted as a typed reply
+summary record (1 in the slice):
+  - answer path: a window boundary?: 1 x yes, it cuts the window
+  - answer path: as the owner's record: 1 x refused: not_owner_record (summary_record)
+  - tick path _settle (decision_ingest.settle_records): 1 x flag unverified_source; closes nothing
+  - sweep detector (sweep/asks.py _is_human_reply): 1 x accepted as a typed reply
+person-typed record (4 in the slice):
+  - answer path: a window boundary?: 4 x yes, it cuts the window
+  - answer path: as the owner's record: 4 x accepted as the owner's record (the gate then decides)
+  - tick path _settle (decision_ingest.settle_records): 4 x flag unverified_source; closes nothing
+  - sweep detector (sweep/asks.py _is_human_reply): 4 x accepted as a typed reply
+
+## 4. Checks
+  [ok] task-notification record: never a window boundary
+  [ok] task-notification record: never accepted as the owner's record (machine_record)
+  [ok] task-notification record: the tick path closes nothing
+  [ok] orchestration notice: never a window boundary
+  [ok] orchestration notice: never accepted as the owner's record (machine_record)
+  [ok] orchestration notice: the tick path closes nothing
+  [ok] <task-notification>: the tick path flags machine_record (it was unverified_source before issue 1628)
+  [ok] <task-notification>: the sweep detector still accepts it as a typed reply (the base value, specification 'Out of scope')
+  [ok] the summary record is a window boundary
+  [ok] the summary record is refused as the owner's record
+  [ok] a person-typed record is a window boundary (control)
+
+## 5. The two real windows through the reader
+exchange 1: outcome=no_relay_evidence window_start_uuid=e77857fd-af7e-494b-a34e-81cae994da69 relayed ids seen (unresolved in an empty ledger)=1
+  [ok] exchange 1: the window starts after a boundary record
+exchange 2: outcome=no_relay_evidence window_start_uuid=ff604731-6241-4e2b-bfdb-1760ddad7a9b relayed ids seen (unresolved in an empty ledger)=1
+  [ok] exchange 2: the window starts after a boundary record
+
+RESULT: PASS

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T22:03:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1628
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1628
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Q2b ran on the Grep/Read floor: Task 4 edits tests only (the source files are unchanged since Task 3 except that the mutant script applied and restored each mutant, sha256 identical before and after, see ./artifacts/t4-mutants.md); the dependents of the prefix tuple per consumer are in ./artifacts/t4-classifier.log.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
