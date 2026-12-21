1a3f9aa48d2ac58633d607d6c4c3b8e73643e5e2
Review one task for spec compliance.

Task brief: ## Task 1: Merge equal marker asks of one session into the earliest copy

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
- T1.AC1: A transcript with one marker question repeated five times with only automated machine records between the copies returns exactly one ask from `detect_asks`, and its id is the earliest copy's id (src/superclaude/cli/sweep/asks.py, tests/sweep/test_asks.py).
- T1.AC2: Marker, person's reply, marker gives one ask at sweep level (the later copy) and two asks through the ledger reader; two questions that differ in their option lines stay two asks; equal questions in two sessions keep two ids; an empty block never merges; equal selection, dispatch and file asks stay separate.
- T1.AC3: A failing copy followed by an indentation-only repaired copy stays two asks and the repaired one keeps its `repairs` link; the rewritten repair test still exercises the lookback of `_annotate`, and a new test shows `repairs` equal to the earliest bad copy's id.
- T1.AC4: Run uv run pytest tests/sweep/test_asks.py tests/asks -q: every test that passed before still passes, apart from the rewritten one. The whole tests/asks folder is run because `detect_asks` feeds the ledger reader through `_all_asks`.
Global constraints: - Owner rulings of 2026-12-18 bind this plan: repeats of one unanswered question count as one outstanding question; a question from a session idle more than 72 hours expires (listed as unanswered, not re-asked, never settled or closed); no rule for questions settled elsewhere is built.
- Only marker asks are merged. Dispatch, selection and file asks are left alone: a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop an answered event.
- The sweep and the decision-ledger reader differ on a person's reply between two equal copies. The sweep keeps open asks only, so marker, reply, marker gives one ask, the later copy. The ledger reader cuts the transcript at each reply and gives two. The source text that says the reply "still leaves two asks" is true at ledger level only; every test in this plan asserts each result at its own level.
- The change touches only the files named in the tasks. Seven of them lie outside the allowed file list of the issue: src/superclaude/cli/sweep/report.py, src/superclaude/cli/sweep/contract.py, src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py, tests/sweep/test_report.py, tests/sweep/test_relay_contract.py and tests/sweep/test_cli_contract.py. The coordinator acknowledges them before work starts.
- New tests are named by test id in the tasks and run by those ids. A run with `-k stale` proves nothing, because three older tests in tests/asks already contain that word.
Start sha: 1a3f9aa48d2ac58633d607d6c4c3b8e73643e5e2
Diff against the start snapshot: (the files are live in the working tree at /home/coder/workspaces/worktrees/IronClaude/issue-1452; this is `git diff 1a3f9aa48d2ac58633d607d6c4c3b8e73643e5e2 -- src/superclaude/cli/sweep/asks.py tests/sweep/test_asks.py`)
```diff
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 9f49c8b50..80362ebf1 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -157,6 +157,36 @@ def _block_text(ask: AskEvidence) -> str:
     )
 
 
+def _marker_key(ask: AskEvidence) -> tuple[str, bool]:
+    """Merge key of a marker ask: its normalised block and whether that block fails the format check.
+
+    The second part keeps a failing copy and an indentation-only repaired copy apart: the key line is
+    read at column 0 only (``ask_format._scan``), and ``_annotate`` still links the repair."""
+    block = _norm_block(_strip_marker(ask.question))
+    return block, ask_format.check(_block_text(ask), source="chat").result == "invalid"
+
+
+# shortcut: the earliest copy keeps its id only while it lies inside the transcript tail window (4 MiB
+# read from the end, probes.py TRANSCRIPT_TAIL); when it slides out the next copy's id is used; replace
+# this by an id kept in the ledger if a real transcript shows it
+def _first_copies(asks: list[AskEvidence]) -> list[AskEvidence]:
+    """Keep the earliest copy of every equal marker ask of one session (issue 1452).
+
+    An open marker lies after the last person's reply (``_marker_asks``), so no reply check is needed
+    here. Other kinds and an ask whose normalised block is empty are never merged."""
+    seen: set[tuple[str, bool]] = set()
+    kept: list[AskEvidence] = []
+    for ask in asks:
+        if ask.kind == "marker":
+            key = _marker_key(ask)
+            if key[0]:
+                if key in seen:
+                    continue
+                seen.add(key)
+        kept.append(ask)
+    return kept
+
+
 def _selection_asks(
     records: list[dict], session_id: str, parse_time: ParseTime
 ) -> list[AskEvidence]:
@@ -720,9 +750,9 @@ def detect_asks(
                 return True
         return False
 
-    markers = [
-        a for a in _marker_asks(records, session_id, parse_time) if not is_copy(a)
-    ]
+    markers = _first_copies(
+        [a for a in _marker_asks(records, session_id, parse_time) if not is_copy(a)]
+    )
     files = _file_asks(records, session_id, parse_time)
     asks = _selection_asks(records, session_id, parse_time) + dispatch + markers
     asks = _dedupe_announcements(asks, files, answered_dispatch, records, index)
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index ba93fdca8..aa149d039 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -1607,19 +1607,173 @@ def test_a_repair_after_a_refusal_is_linked_and_nothing_is_removed(tmp_path):
 
 
 def test_a_repair_links_to_the_latest_of_many_identical_failing_asks(tmp_path):
+    """Thirty equal bad markers now merge into one in `detect_asks` (issue 1452), so the lookback of
+    `_annotate` is tested here on thirty hand-made asks."""
+    from superclaude.cli.sweep import asks as sweep_asks
+
     bad = [
         _text("assistant", BAD_BLOCK, ts=f"2026-12-02T10:00:{k:02d}.000Z")
         for k in range(30)
     ]
     fixed = _text("assistant", FILE_BLOCK, ts="2026-12-02T10:02:00.000Z")
-    asks = sorted(
-        _all_asks(tmp_path, [*bad, _refusal(), fixed]), key=lambda a: a.record_ts
-    )
+    records = [*bad, _refusal(), fixed]
+    index = {r["uuid"]: k for k, r in enumerate(records)}
+
+    def ask_of(record: dict, text: str) -> AskEvidence:
+        return AskEvidence(
+            ask_id=f"ask1:{SID}:rec:{record['uuid']}#0",
+            kind="marker",
+            question=text.removeprefix("DECISION NEEDED:").strip(),
+            record_uuid=record["uuid"],
+        )
+
+    made = [ask_of(r, BAD_BLOCK) for r in bad] + [ask_of(fixed, FILE_BLOCK)]
+    asks = sweep_asks._annotate(made, records, index)
     assert len(asks) == 31
     assert asks[-1].repairs == asks[-2].ask_id
     assert all(a.repairs is None for a in asks[:-1])
 
 
+# --- equal marker asks of one session merge into the earliest copy (issue 1452, Task 1) ----------------
+
+
+def _machine(ts: str) -> dict:
+    """An injected wake record: a user record with `isMeta`, never a person's reply."""
+    return _rec("user", [{"type": "text", "text": "wake up"}], ts, isMeta=True)
+
+
+def _at(k: int) -> str:
+    return f"2026-12-02T10:{k:02d}:00.000Z"
+
+
+def _ask_id_of(record: dict) -> str:
+    return f"ask1:{SID}:rec:{record['uuid']}#0"
+
+
+def test_five_equal_marker_copies_with_machine_records_between_give_one_ask_with_the_earliest_id(
+    tmp_path,
+):
+    copies = [_text("assistant", FILE_BLOCK, ts=_at(2 * k)) for k in range(5)]
+    records = [r for k, c in enumerate(copies) for r in (c, _machine(_at(2 * k + 1)))]
+    (ask,) = _tail(tmp_path, records).asks
+    assert ask.ask_id == _ask_id_of(copies[0])
+    assert ask.moved_on is True
+
+
+def test_a_persons_reply_between_two_equal_marker_copies_leaves_the_later_copy_at_sweep_level(
+    tmp_path,
+):
+    first = _text("assistant", FILE_BLOCK, ts=_at(0))
+    reply = _text("user", "Take the first order.", ts=_at(1))
+    second = _text("assistant", FILE_BLOCK, ts=_at(2))
+    (ask,) = _tail(tmp_path, [first, reply, second]).asks
+    assert ask.ask_id == _ask_id_of(second)
+
+
+def test_a_persons_reply_between_two_equal_marker_copies_leaves_two_asks_in_the_ledger_reader():
+    from superclaude.cli.asks.decision_ingest import _all_asks as ledger_all_asks
+
+    first = _text("assistant", FILE_BLOCK, ts=_at(0))
+    reply = _text("user", "Take the first order.", ts=_at(1))
+    second = _text("assistant", FILE_BLOCK, ts=_at(2))
+    found = ledger_all_asks([first, reply, second], SID)
+    assert [a.ask_id for a in found] == [_ask_id_of(first), _ask_id_of(second)]
+
+
+def test_a_b_a_marker_sequence_keeps_the_first_a_and_b(tmp_path):
+    other = FILE_BLOCK.replace("rollout order", "rollback plan")
+    a1 = _text("assistant", FILE_BLOCK, ts=_at(0))
+    b = _text("assistant", other, ts=_at(1))
+    a2 = _text("assistant", FILE_BLOCK, ts=_at(2))
+    asks = sorted(_tail(tmp_path, [a1, b, a2]).asks, key=lambda a: a.record_ts)
+    assert [a.ask_id for a in asks] == [_ask_id_of(a1), _ask_id_of(b)]
+
+
+def test_equal_first_line_with_different_option_lines_stays_two_asks(tmp_path):
+    other = FILE_BLOCK.replace(
+        "- Second: ship the hook part before the sweep part",
+        "- Second: ship both parts on the same day",
+    )
+    one = _text("assistant", FILE_BLOCK, ts=_at(0))
+    two = _text("assistant", other, ts=_at(1))
+    assert len(_tail(tmp_path, [one, two]).asks) == 2
+
+
+def test_valid_marker_copies_that_differ_only_in_whitespace_merge(tmp_path):
+    from superclaude.cli.sweep import ask_format
+
+    spaced = FILE_BLOCK.replace("Context: Two", "Context:   Two") + "\n\n"
+    assert ask_format.check(spaced, source="chat").result != "invalid"
+    assert ask_format.check(FILE_BLOCK, source="chat").result != "invalid"
+    one = _text("assistant", FILE_BLOCK, ts=_at(0))
+    two = _text("assistant", spaced, ts=_at(1))
+    (ask,) = _tail(tmp_path, [one, two]).asks
+    assert ask.ask_id == _ask_id_of(one)
+
+
+def test_the_same_marker_text_in_two_sessions_keeps_two_ids():
+    from superclaude.cli.sweep.asks import detect_asks
+
+    records = [_text("assistant", FILE_BLOCK, ts=_at(0))]
+    (one,) = detect_asks(records, "session-one", lambda _: None)
+    (two,) = detect_asks(records, "session-two", lambda _: None)
+    assert one.ask_id != two.ask_id
+
+
+def test_an_empty_marker_block_never_merges():
+    from superclaude.cli.sweep import asks as sweep_asks
+
+    empties = [
+        AskEvidence(ask_id=f"ask1:{SID}:rec:e{k}#0", kind="marker", question=text)
+        for k, text in enumerate(["", "   ", "\n"])
+    ]
+    assert sweep_asks._first_copies(empties) == empties
+
+
+def test_equal_selection_dispatch_and_file_asks_stay_separate(tmp_path):
+    records = [
+        _selection("toolu_S1", ts=_at(0)),
+        _selection("toolu_S2", ts=_at(1)),
+        _bash("toolu_D1", ORCA_ASK, ts=_at(2)),
+        _bash("toolu_D2", ORCA_ASK, ts=_at(3)),
+        _write("toolu_F1", ".dev/holds/one.md", OPTED_IN, ts=_at(4)),
+        _write("toolu_F2", ".dev/holds/two.md", OPTED_IN, ts=_at(5)),
+    ]
+    kinds = sorted(a.kind for a in _tail(tmp_path, records).asks)
+    assert kinds == ["dispatch", "dispatch", "file", "file", "selection", "selection"]
+
+
+def test_a_failing_copy_and_an_indentation_only_repaired_copy_stay_two_asks_and_keep_the_repairs_link(
+    tmp_path,
+):
+    # one key line indented: the parser reads key lines at column 0 only, so the block fails (T2)
+    indented = "\n".join(
+        "  " + line if line.startswith("Evidence:") else line
+        for line in FILE_BLOCK.split("\n")
+    )
+    failing = _text("assistant", indented, ts=_at(0))
+    fixed = _text("assistant", FILE_BLOCK, ts=_at(2))
+    early, late = sorted(
+        _tail(tmp_path, [failing, _refusal(), fixed]).asks, key=lambda a: a.record_ts
+    )
+    assert early.ask_id == _ask_id_of(failing) and early.repairs is None
+    assert late.ask_id == _ask_id_of(fixed) and late.repairs == early.ask_id
+
+
+def test_two_equal_bad_markers_a_refusal_and_a_fixed_marker_link_the_repair_to_the_earliest_bad_copy(
+    tmp_path,
+):
+    bad1 = _text("assistant", BAD_BLOCK, ts=_at(0))
+    bad2 = _text("assistant", BAD_BLOCK, ts="2026-12-02T10:00:30.000Z")
+    fixed = _text("assistant", FILE_BLOCK, ts=_at(2))
+    early, late = sorted(
+        _tail(tmp_path, [bad1, bad2, _refusal(), fixed]).asks,
+        key=lambda a: a.record_ts,
+    )
+    assert early.ask_id == _ask_id_of(bad1)
+    assert late.ask_id == _ask_id_of(fixed) and late.repairs == _ask_id_of(bad1)
+
+
 def test_a_rewrite_after_a_persons_reply_is_not_linked(tmp_path):
     first = _text("assistant", BAD_BLOCK)
     reply = _text("user", "Please try again.", ts="2026-12-02T10:01:30.000Z")
```
Codegraph context: index_state: stale, checked_at: 2026-12-20T00:25:30Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1452, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1452. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: dependents of `detect_asks` not in the diff are `_tail_from_bytes` (src/superclaude/cli/sweep/probes.py) and `_all_asks` (src/superclaude/cli/asks/decision_ingest.py), both read-only consumers.
Orchestrator facts for the diff (context, not an AC): this is a re-review of the task after the archive FINAL flagged the saved prompt of its first review as differing from the template (the parenthesis before the colon of the diff line). The reviewed diff is `git diff 1a3f9aa48d2ac58633d607d6c4c3b8e73643e5e2 -- src/superclaude/cli/sweep/asks.py tests/sweep/test_asks.py` against the working tree, so edits by later tasks to the same paths are in it; judge only this task's acceptance criteria, against the files as they are now. End-state gate, logs in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-205846/artifacts/: t5c-gate-summary.txt (lint exit 0, verify-sync exit 0, uv run pytest tests/asks exit 0, make test exit 2), t5c-make-test.log (line 43170: 6 failed, 42923 passed). The six failures are the environment failures the coordinator accepted in writing: tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval and ::test_ruff_passes_on_real_adapter_module (ruff is not a python module in the venv), tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755, tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755 and tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n (files are mode 700 here), and tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified (also fails on the base commit); none of those files is in any task's diff. Where an acceptance criterion says the gate must pass, an end state whose only failures are those six counts as the accepted outcome; cite t5c-gate-summary.txt and t5c-make-test.log. Earlier gate logs (t4-*, t5-*, t5b-*) were taken before the stale ignored dev copies were removed and are history.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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