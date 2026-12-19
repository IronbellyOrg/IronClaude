a09c026926e3a5ee34bb2a740c2841f39618c0e9
Review one task for spec compliance.

Task brief: ## Task 21: Store the new fields outside the hash and print them in the relay message

Depends on: Task 20, Task 7

In `src/superclaude/cli/asks/store.py` `observe` (line 104) add `source_path`, `quality` (list) and `repairs` to the new-row dict (lines 142-155) and refresh them from the ask on every later observation (lines 158-169); do not touch `payload_hash` (lines 63-70) and keep `LEDGER_VERSION` 1 (old rows lack the keys and every read uses `.get`). In `src/superclaude/cli/asks/relay.py` `format_body` (line 330) add `File: <path>` after the `Kind:` line when `source_path` is set, then after the option lines `Quality: <plain words, comma separated>` when `quality` is not empty (plain words from `QUALITY_TEXT` in `superclaude.cli.sweep.ask_format`, an import already allowed by Task 7), then `Repair of: <id>; the earlier ask also remains pending` when `repairs` is set, then the existing duplicate line. Keep the first line `[ASK-RELAY] <ask id>` unchanged. Add tests to `tests/asks/test_asks.py`: a malformed ask observed, its linked repair observed, a complete rescan with both present: neither row becomes `reply_observed` until a person's reply record exists, and the second relay body holds the `Repair of:` line; a warning-only rewrite gives two asks and no link; the relay body prints `File:` and `Quality:`; the `payload_hash` of a row stored before the change is unchanged and a refresh of the new fields never sets `conflict`.

Acceptance criteria:
- `uv run pytest tests/asks/ tests/sweep/ tests/engine/ -v` passes, including the new tests and every existing observe, relay and sentinel test.
- Dependents checked: the 20 or more callers of `store.observe` in `tests/asks/test_asks.py` and `tests/paid/test_terminal_asks_real.py` are unchanged and pass or are skipped as before; `relay.send` (`relay.py:478`) is the only caller of `format_body`.
- The relay message for a bare legacy marker prints `Quality: legacy marker, no fields` and no list of missing keys.

AC ids (source order):
T21.AC1: `uv run pytest tests/asks/ tests/sweep/ tests/engine/ -v` passes, including the new tests and every existing observe, relay and sentinel test.
T21.AC2: Dependents checked: the 20 or more callers of `store.observe` in `tests/asks/test_asks.py` and `tests/paid/test_terminal_asks_real.py` are unchanged and pass or are skipped as before; `relay.send` (`relay.py:478`) is the only caller of `format_body`.
T21.AC3: The relay message for a bare legacy marker prints `Quality: legacy marker, no fields` and no list of missing keys.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: a09c026926e3a5ee34bb2a740c2841f39618c0e9
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/relay.py b/src/superclaude/cli/asks/relay.py
index 024675b15..9761877ab 100644
--- a/src/superclaude/cli/asks/relay.py
+++ b/src/superclaude/cli/asks/relay.py
@@ -25,6 +25,7 @@ from pathlib import Path
 from superclaude.cli.engine.orca import orca_runner
 from superclaude.cli.engine.state import LockTimeout
 from superclaude.cli.issue_watch.launch import parse_origin
+from superclaude.cli.sweep import ask_format
 from superclaude.cli.sweep import ledger as run_ledger
 from superclaude.cli.sweep.contract import ASK_SOURCE_PREFIXES
 from superclaude.cli.sweep.scope import project_scope
@@ -328,16 +329,30 @@ def project_run_from_reply(code: int, out: str, name: str) -> Discovery:
 
 
 def format_body(row: dict) -> str:
-    """The relay message: the id line, the handle, then the question and options word for word."""
+    """The relay message: the id line, the handle, then the question and options word for word.
+
+    Issue 1298 adds, only when the row carries them: ``File: <path>`` after the ``Kind:`` line,
+    ``Quality: <plain words>`` after the options, then ``Repair of: <id>; the earlier ask also
+    remains pending``. The first line (the id line) never changes.
+    """
     lines = [
         f"[ASK-RELAY] {row['ask_id']}",
         f"Kind: {row.get('kind')}  Handle: {row.get('row_id')}  First seen: {row.get('first_seen')}",
-        "",
-        str(row.get("question") or ""),
     ]
+    if row.get("source_path"):
+        lines.append(f"File: {row['source_path']}")
+    lines += ["", str(row.get("question") or "")]
     for i, opt in enumerate(row.get("options") or [], 1):
         label, desc = opt.get("label", ""), opt.get("description", "")
         lines.append(f"{i}. {label}" + (f" - {desc}" if desc else ""))
+    quality = [q for q in row.get("quality") or [] if isinstance(q, str)]
+    if quality:
+        words = ", ".join(ask_format.QUALITY_TEXT.get(q, q) for q in quality)
+        lines.append(f"Quality: {words}")
+    if row.get("repairs"):
+        lines.append(
+            f"Repair of: {row['repairs']}; the earlier ask also remains pending"
+        )
     if row.get("duplicate_possible"):
         lines.append("(a copy of this ask may already have been sent)")
     return "\n".join(lines)
diff --git a/src/superclaude/cli/asks/store.py b/src/superclaude/cli/asks/store.py
index 373c4a50c..0ff9181bb 100644
--- a/src/superclaude/cli/asks/store.py
+++ b/src/superclaude/cli/asks/store.py
@@ -147,6 +147,10 @@ def observe(
                     "options": ask.get("options") or [],
                     "payload_hash": digest,
                     "project_key": ask.get("project_key"),
+                    # issue 1298: outside the payload hash, so a change never sets ``conflict``
+                    "source_path": ask.get("source_path"),
+                    "quality": list(ask.get("quality") or []),
+                    "repairs": ask.get("repairs"),
                     "first_seen": stamp,
                     "last_seen": stamp,
                     "run_id": run_id,
@@ -158,6 +162,11 @@ def observe(
             row["last_seen"] = stamp
             if run_id is not None:
                 row["run_id"] = run_id
+            # the quality list, the file and the repair link are refreshed on every scan: a rewrite or
+            # an announcement can change them while the question text (the hash) stays the same
+            row["source_path"] = ask.get("source_path")
+            row["quality"] = list(ask.get("quality") or [])
+            row["repairs"] = ask.get("repairs")
             if row.get("project_key") is None and ask.get("project_key") is not None:
                 row["project_key"] = ask[
                     "project_key"
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 275d12fe3..96d7389df 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -1325,3 +1325,170 @@ def test_check_with_a_pending_ask_records_no_scan_time_and_send_then_records_it(
     )
     assert summary["last_scan_recorded"] is True
     assert run_ledger.last_scan(run_file) == NOW
+
+
+# --- the ask-format fields in the ledger and the relay message (issue 1298, Task 21) --------------------
+
+FIRST_ID = "ask1:S1:rec:u-1#0"
+REPAIR_ID = "ask1:S1:rec:u-2#0"
+
+
+def test_a_new_row_records_the_file_the_quality_list_and_the_repair_link(files):
+    ledger_file, _ = files
+    ask = an_ask(
+        "ask1:S1:tu:toolu_9#0",
+        kind="file",
+        source_path="/work/holds/hold-1.md",
+        quality=["T2", "unannounced"],
+        repairs=FIRST_ID,
+    )
+    store.observe(ledger_file, [ask], NOW, True)
+    row = store.read_store(ledger_file)["asks"]["ask1:S1:tu:toolu_9#0"]
+    assert row["source_path"] == "/work/holds/hold-1.md"
+    assert row["quality"] == ["T2", "unannounced"] and row["repairs"] == FIRST_ID
+
+
+def test_a_refresh_of_the_new_fields_never_sets_conflict_and_the_hash_is_unchanged(
+    files,
+):
+    ledger_file, _ = files
+    plain = an_ask()
+    store.observe(ledger_file, [plain], NOW, True)
+    # a row stored before the change has none of the three keys
+    data = store.read_store(ledger_file)
+    for key in ("source_path", "quality", "repairs"):
+        data["asks"][FIRST_ID].pop(key, None)
+    ledger_file.write_text(json.dumps(data))
+    before = store.read_store(ledger_file)["asks"][FIRST_ID]["payload_hash"]
+    richer = an_ask(
+        source_path="/work/h.md", quality=["T2"], repairs="ask1:S1:rec:u-0#0"
+    )
+    assert store.payload_hash(richer) == store.payload_hash(plain) == before
+    store.observe(ledger_file, [richer], NOW + timedelta(minutes=5), True)
+    row = store.read_store(ledger_file)["asks"][FIRST_ID]
+    assert "conflict" not in row and row["payload_hash"] == before
+    assert row["source_path"] == "/work/h.md" and row["quality"] == ["T2"]
+    assert row["repairs"] == "ask1:S1:rec:u-0#0"
+
+
+def test_a_malformed_ask_and_its_linked_repair_close_only_with_a_persons_reply(
+    tmp_path, files
+):
+    ledger_file, run_file = files
+    bad = an_ask(FIRST_ID, "Which order?\nCategory: open-decision", quality=["T2"])
+    fixed = an_ask(
+        REPAIR_ID, "Which order?\nCategory: open-decision\nContext: x", repairs=FIRST_ID
+    )
+    bodies: dict[str, str] = {}
+
+    def sender(run_id, subject, body):
+        bodies[body.splitlines()[0]] = body
+        return True, "m"
+
+    relay.send(
+        NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, [bad])), sender
+    )
+    both = payload_of(tmp_path, [bad, fixed])
+    relay.send(
+        NOW + timedelta(minutes=2), ledger_file, run_file, sweep_of(both), sender
+    )
+    # a complete rescan with both present closes neither: no person's reply record exists yet
+    relay.send(
+        NOW + timedelta(minutes=4), ledger_file, run_file, sweep_of(both), sender
+    )
+    rows = store.read_store(ledger_file)["asks"]
+    assert rows[FIRST_ID]["resolution"] == "pending" == rows[REPAIR_ID]["resolution"]
+    assert "Repair of:" not in bodies[f"[ASK-RELAY] {FIRST_ID}"]
+    assert (
+        f"Repair of: {FIRST_ID}; the earlier ask also remains pending"
+        in bodies[f"[ASK-RELAY] {REPAIR_ID}"]
+    )
+    # the person replies: both asks leave the scan and close together
+    relay.send(
+        NOW + timedelta(minutes=6),
+        ledger_file,
+        run_file,
+        sweep_of(payload_of(tmp_path, [])),
+        sender,
+    )
+    rows = store.read_store(ledger_file)["asks"]
+    assert (
+        rows[FIRST_ID]["resolution"]
+        == "reply_observed"
+        == rows[REPAIR_ID]["resolution"]
+    )
+
+
+def test_a_rewrite_with_no_link_is_two_rows_and_no_repair_line(tmp_path, files):
+    ledger_file, run_file = files
+    first = an_ask(FIRST_ID, "Which order?", quality=["T2"])
+    second = an_ask(REPAIR_ID, "Which order, please?")
+    bodies: list[str] = []
+    relay.send(
+        NOW,
+        ledger_file,
+        run_file,
+        sweep_of(payload_of(tmp_path, [first, second])),
+        lambda r, s, b: (bodies.append(b), (True, "m"))[1],
+    )
+    assert len(bodies) == 2 and not any("Repair of:" in b for b in bodies)
+    rows = store.read_store(ledger_file)["asks"]
+    assert rows[REPAIR_ID]["repairs"] is None
+
+
+def _row(**kw) -> dict:
+    base = {
+        "ask_id": FIRST_ID,
+        "kind": "marker",
+        "row_id": "transcript:S1",
+        "first_seen": "2026-11-08T12:00:00Z",
+        "question": "Merge PR 12?",
+        "options": [{"label": "Yes", "description": "push now"}],
+    }
+    base.update(kw)
+    return base
+
+
+def test_the_relay_body_prints_the_file_the_quality_and_the_repair_lines_in_order():
+    body = relay.format_body(
+        _row(
+            kind="file",
+            source_path="/work/holds/hold-1.md",
+            quality=["T2", "unannounced"],
+            repairs=FIRST_ID,
+            duplicate_possible=True,
+        )
+    )
+    lines = body.splitlines()
+    assert lines[0] == f"[ASK-RELAY] {FIRST_ID}"
+    assert (
+        lines[1].startswith("Kind: file") and lines[2] == "File: /work/holds/hold-1.md"
+    )
+    assert (
+        lines[3] == ""
+        and lines[4] == "Merge PR 12?"
+        and lines[5] == "1. Yes - push now"
+    )
+    assert lines[6].startswith("Quality: required lines are missing")
+    assert "file ask with no chat message that names the file" in lines[6]
+    assert lines[7] == f"Repair of: {FIRST_ID}; the earlier ask also remains pending"
+    assert lines[8] == "(a copy of this ask may already have been sent)"
+
+
+def test_a_row_without_the_new_fields_prints_exactly_the_old_body():
+    body = relay.format_body(_row())
+    assert body == "\n".join(
+        [
+            f"[ASK-RELAY] {FIRST_ID}",
+            "Kind: marker  Handle: transcript:S1  First seen: 2026-11-08T12:00:00Z",
+            "",
+            "Merge PR 12?",
+            "1. Yes - push now",
+        ]
+    )
+
+
+def test_the_relay_message_of_a_bare_legacy_marker_prints_the_legacy_quality_only():
+    body = relay.format_body(_row(quality=["legacy_marker"], options=[]))
+    assert "Quality: legacy marker, no fields" in body.splitlines()
+    assert "missing" not in body and "Category" not in body


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task changes `observe` in src/superclaude/cli/asks/store.py (new rows get `source_path`, `quality` as a list and `repairs`; every later observation refreshes them from the ask; `payload_hash` and `LEDGER_VERSION` are untouched) and `format_body` in src/superclaude/cli/asks/relay.py (adds the `File:` line after the `Kind:` line, then after the option lines `Quality:` in plain words from `ask_format.QUALITY_TEXT`, then `Repair of:`, then the existing duplicate line; the first line is unchanged; relay.py imports `superclaude.cli.sweep.ask_format`, a name Task 7 put into `ASKS_MAY_IMPORT`). Dependents: a Grep finds one source caller of `format_body` (`relay.send`, relay.py:493); `store.observe` is called by relay.py and by the tests (tests/asks/test_asks.py, tests/paid/test_terminal_asks_real.py is skipped without the paid flag); every old reader of a row uses `.get`, so a row stored before the change works. Tests added to tests/asks/test_asks.py: new-row fields, a refresh that never sets `conflict` with the hash unchanged (also for a row whose three keys are removed to simulate an old row), a malformed ask and its linked repair neither closing on a complete rescan with both present and both closing together when the person's reply removes them from the scan, with the `Repair of:` line in the second relay body only, a rewrite with no link giving two rows and no `Repair of:` line, the body order of the new lines, the old body byte for byte for a row without the new keys, and the bare legacy marker printing `Quality: legacy marker, no fields`. `uv run ruff check` passes; `uv run pytest tests/asks tests/sweep tests/engine tests/paid tests/coord_watch -q` gives 2396 passed, 8 skipped. Two existing tests call `format_body` (tests/engine/test_allowlist_asks.py and tests/engine/test_callsite_inventory.py) and pass unchanged.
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
