91313fdb1ed53c8830172126fa0b0db0de3b2653
Review one task for spec compliance.

Task brief: ## Task 17: Use one shared reader for the Orca ask question and tighten the copy rule

Depends on: Task 16

In `src/superclaude/cli/sweep/asks.py` replace both uses of `_QUESTION_ARG` (`_bash_questions` at line 250 and `_dispatch_asks` at line 275) with `ask_format.read_question_arg`; add `_dispatch_all` holding the current body of `_dispatch_asks` without the answered filter, each ask carrying an `answered` flag, and make `_dispatch_asks` return only the unanswered ones so today's output is unchanged. A dispatch ask whose question was read with the unparsed flag carries the quality id `unparsed` and never causes a marker copy to be dropped. Change `is_copy` (line 352): for a marker ask whose block holds field lines it drops the ask only when the whole normalised block (each line stripped, inner whitespace collapsed) equals the dispatch question in the same exchange; a bare legacy marker keeps today's first-line rule. Fill the named list of the golden test (Task 15) with the dispatch fixtures whose stored question the old reader cut, if any exist in the fixtures. Add tests to `tests/sweep/test_asks.py`: a question holding `\"owner words\"` inside double quotes and one with an apostrophe written as `'\''` relay whole; an unbalanced quote keeps the full marker copy; a block with field lines is not dropped by a differing dispatch question.

Acceptance criteria:
- The golden test passes with the named list as the only allowed difference, and `uv run pytest tests/sweep/ -v` passes.
- The pull request text will state the upgrade effect (a pending dispatch row whose stored question the old reader cut gets a new hash and is held back as a conflict once); the golden test names those fixtures.

AC ids (source order):
T17.AC1: The golden test passes with the named list as the only allowed difference, and `uv run pytest tests/sweep/ -v` passes.
T17.AC2: The pull request text will state the upgrade effect (a pending dispatch row whose stored question the old reader cut gets a new hash and is held back as a conflict once); the golden test names those fixtures.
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
Start sha: 91313fdb1ed53c8830172126fa0b0db0de3b2653
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 7a22ed704..6a71358d9 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -192,7 +192,6 @@ def _selection_asks(
 
 
 _ORCA_ASK = re.compile(r"\borchestration\s+ask\b")
-_QUESTION_ARG = re.compile(r"--question(?:\s+|=)(?:'([^']*)'|\"([^\"]*)\"|(\S+))")
 # A tool result that only says the wait timed out leaves the question pending in Orca, so it is
 # not the answer. UNVERIFIED against a live capture (decision record INV-011; paid case C4).
 _PENDING_RESULT = re.compile(
@@ -229,10 +228,35 @@ def _first_line_key(text: str) -> str:
     return " ".join(first.split()).casefold()
 
 
-def _bash_questions(records: list[dict]) -> list[tuple[int, str]]:
-    """``(record index, --question text)`` of every Bash ``orca orchestration ask`` call, answered
-    or not."""
-    found: list[tuple[int, str]] = []
+def _norm_block(text: str) -> str:
+    """A block with every line stripped and inner whitespace collapsed, blank lines dropped."""
+    lines = (" ".join(ln.split()) for ln in text.strip().splitlines())
+    return "\n".join(ln for ln in lines if ln)
+
+
+def _has_fields(text: str) -> bool:
+    """True when a marker body holds at least one ``Key: value`` field line of the ask block."""
+    fields = ask_format.parse(text)
+    return any(
+        fields[key]
+        for key in (
+            "category",
+            "context",
+            "options",
+            "recommend",
+            "risk",
+            "evidence",
+            "complexity",
+            "prior_answer",
+            "reserved",
+        )
+    )
+
+
+def _bash_questions(records: list[dict]) -> list[tuple[int, str, bool]]:
+    """``(record index, --question text, unparsed)`` of every Bash ``orca orchestration ask`` call,
+    answered or not. ``unparsed`` is True when the question could not be read exactly."""
+    found: list[tuple[int, str, bool]] = []
     for k, record in enumerate(records):
         if record["type"] != "assistant":
             continue
@@ -247,20 +271,20 @@ def _bash_questions(records: list[dict]) -> list[tuple[int, str]]:
                 and isinstance(command, str)
                 and _ORCA_ASK.search(command)
             ):
-                arg = _QUESTION_ARG.search(command)
-                text = next((g for g in arg.groups() if g), "") if arg else ""
-                if text.strip():
-                    found.append((k, text.strip()))
+                text, unparsed = ask_format.read_question_arg(command)
+                if text and text.strip():
+                    found.append((k, text.strip(), unparsed))
     return found
 
 
-def _dispatch_asks(
+def _dispatch_all(
     records: list[dict], session_id: str, parse_time: ParseTime
-) -> list[AskEvidence]:
-    """A Dispatch worker's Bash ``orca orchestration ask --question ...`` with no answer yet.
+) -> list[tuple[AskEvidence, bool]]:
+    """Every Bash ``orca orchestration ask --question ...`` of the records as ``(ask, answered)``.
 
     Its id is ``tu:<tool use id>``, settled only by that tool use's own ``tool_result`` (a result
-    that only reports a timeout or offers ``--resume`` is not an answer).
+    that only reports a timeout or offers ``--resume`` is not an answer). A question that could
+    not be read exactly carries the quality id ``unparsed``.
     """
     answered = {
         b.get("tool_use_id")
@@ -271,7 +295,7 @@ def _dispatch_asks(
         and not b.get("is_error")
         and not _PENDING_RESULT.search(_result_text(b))
     }
-    asks: list[AskEvidence] = []
+    asks: list[tuple[AskEvidence, bool]] = []
     for k, record in enumerate(records):
         if record["type"] != "assistant":
             continue
@@ -285,29 +309,44 @@ def _dispatch_asks(
                 b.get("type") != "tool_use"
                 or b.get("name") != "Bash"
                 or not isinstance(tid, str)
-                or tid in answered
                 or not isinstance(command, str)
                 or not _ORCA_ASK.search(command)
             ):
                 continue
-            found = _QUESTION_ARG.search(command)
-            question = next((g for g in found.groups() if g), "") if found else ""
+            question, unparsed = ask_format.read_question_arg(command)
             if not question:
                 continue  # a --resume wait or an unreadable command names no new question
             asks.append(
-                AskEvidence(
-                    ask_id=f"ask1:{session_id}:tu:{tid}",
-                    kind="dispatch",
-                    question=question.strip(),
-                    record_uuid=record["uuid"],
-                    tool_use_id=tid,
-                    record_ts=parse_time(record.get("timestamp")),
-                    moved_on=any(r["type"] == "assistant" for r in records[k + 1 :]),
+                (
+                    AskEvidence(
+                        ask_id=f"ask1:{session_id}:tu:{tid}",
+                        kind="dispatch",
+                        question=question.strip(),
+                        record_uuid=record["uuid"],
+                        tool_use_id=tid,
+                        record_ts=parse_time(record.get("timestamp")),
+                        moved_on=any(
+                            r["type"] == "assistant" for r in records[k + 1 :]
+                        ),
+                        quality=("unparsed",) if unparsed else (),
+                    ),
+                    tid in answered,
                 )
             )
     return asks
 
 
+def _dispatch_asks(
+    records: list[dict], session_id: str, parse_time: ParseTime
+) -> list[AskEvidence]:
+    """A Dispatch worker's Bash ``orca orchestration ask --question ...`` with no answer yet."""
+    return [
+        ask
+        for ask, answered in _dispatch_all(records, session_id, parse_time)
+        if not answered
+    ]
+
+
 def has_human_reply(parsed: list[object]) -> bool:
     """True when the records hold a person's own reply.
 
@@ -329,17 +368,30 @@ def detect_asks(
     # exchange means no person's reply between the two records; a later, independent decision
     # with the same wording is its own ask.
     index = {r["uuid"]: k for k, r in enumerate(records)}
-    bash = [(k, _first_line_key(_strip_marker(q))) for k, q in _bash_questions(records)]
+    # A question that could not be read exactly (unbalanced quote, substitution) never hides a marker.
+    bash = [
+        (
+            k,
+            _first_line_key(_strip_marker(q)),
+            _norm_block(_strip_marker(q)),
+        )
+        for k, q, unparsed in _bash_questions(records)
+        if not unparsed
+    ]
 
     def is_copy(ask: AskEvidence) -> bool:
         m = index.get(ask.record_uuid)
         if m is None:
             return False
         key = _first_line_key(ask.question)
-        for b, q in bash:
-            # equal first lines only: a short Bash question must not hide a longer marker that
-            # merely contains it (issue 1118, "Use A" against "Use A or B?")
-            if not q or q != key:
+        # a block with field lines is a copy only of an equal whole block; a bare legacy marker keeps
+        # the first-line rule (issue 1118: "Use A" must not hide "Use A or B?")
+        whole = _norm_block(ask.question) if _has_fields(ask.question) else None
+        for b, q, full in bash:
+            if whole is not None:
+                if not full or full != whole:
+                    continue
+            elif not q or q != key:
                 continue
             low, high = sorted((m, b))
             if not any(_is_human_reply(r) for r in records[low + 1 : high]):
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 9705061d3..d4b2d6485 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -636,8 +636,13 @@ GOLDEN_FIXTURES = (
     "synthetic-ask-c2-selection",
     "synthetic-ask-c3-grey",
 )
-# Dispatch cases whose stored question the old reader cut (Task 17 names them here once it fixes the reader).
-DISPATCH_QUESTION_CUT_ALLOWED: tuple[str, ...] = ()
+# Dispatch cases whose stored question the old reader cut at the first inner quote or apostrophe; the shared
+# reader (`ask_format.read_question_arg`) now reads them whole, so their golden literals stay as the old
+# (cut) values and the test below requires exactly these two names to differ.
+DISPATCH_QUESTION_CUT_ALLOWED: tuple[str, ...] = (
+    "dispatch-inner-double-quotes",
+    "dispatch-apostrophe",
+)
 
 
 def _g(uuid: str, kind: str, content, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
@@ -1113,6 +1118,81 @@ def test_golden_baseline_of_every_existing_ask_form(tmp_path):
         "the golden test lists every fixture and case by name"
     )
     changed = {name for name in GOLDEN if actual[name] != GOLDEN[name]}
-    assert changed <= set(DISPATCH_QUESTION_CUT_ALLOWED), {
+    assert changed == set(DISPATCH_QUESTION_CUT_ALLOWED), {
         n: (GOLDEN[n], actual[n]) for n in changed
     }
+
+
+# --- the shared question reader and the copy rule (issue 1298, Task 17) ------------------------------
+
+
+def test_a_question_with_inner_double_quotes_is_relayed_whole(tmp_path):
+    command = 'orca-ide orchestration ask --question "say \\"owner words\\" now" --timeout-ms 1500000'
+    (ask,) = _tail(tmp_path, [_text("user", "go"), _bash("toolu_Q", command)]).asks
+    assert ask.question == 'say "owner words" now' and ask.quality == ()
+
+
+def test_a_question_with_an_apostrophe_written_quote_backslash_quote_quote_is_relayed_whole(
+    tmp_path,
+):
+    command = "orca-ide orchestration ask --question 'it'\\''s fine to push?' --timeout-ms 1500000"
+    (ask,) = _tail(tmp_path, [_text("user", "go"), _bash("toolu_Q", command)]).asks
+    assert ask.question == "it's fine to push?"
+
+
+def test_an_unbalanced_quote_keeps_the_full_marker_copy_and_flags_the_dispatch_ask(
+    tmp_path,
+):
+    said = _text("assistant", "DECISION NEEDED: use A or B?")
+    command = "orca-ide orchestration ask --question 'use A or B? --timeout-ms 1500000"
+    tail = _tail(tmp_path, [said, _bash("toolu_U", command)])
+    assert len(tail.asks) == 2 and _kinds(tail) == {"tu", "rec"}
+    (dispatch,) = [a for a in tail.asks if a.kind == "dispatch"]
+    assert dispatch.quality == ("unparsed",)
+
+
+def test_a_block_with_field_lines_is_not_dropped_by_a_differing_dispatch_question(
+    tmp_path,
+):
+    block = (
+        "DECISION NEEDED: use A or B?\n"
+        "Category: open-decision\n"
+        "Context: two ways exist and none is chosen yet.\n"
+        "Evidence: src/a.py"
+    )
+    said = _text("assistant", block)
+    tail = _tail(
+        tmp_path, [said, _bash("toolu_X", ORCA_ASK)]
+    )  # the Bash question is the first line only
+    assert len(tail.asks) == 2 and _kinds(tail) == {"tu", "rec"}
+
+
+def test_a_block_with_field_lines_that_equals_the_dispatch_question_is_one_ask(
+    tmp_path,
+):
+    block = (
+        "use A or B?\nCategory: open-decision\n"
+        "Context: two ways exist and none is chosen yet.\nEvidence: src/a.py"
+    )
+    said = _text("assistant", "DECISION NEEDED: " + block)
+    command = f"orca-ide orchestration ask --question '{block}' --timeout-ms 1500000"
+    tail = _tail(tmp_path, [said, _bash("toolu_X", command)])
+    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_X"]
+
+
+def test_the_dispatch_detector_keeps_answered_asks_for_the_shared_reader(tmp_path):
+    from superclaude.cli.sweep import asks as sweep_asks
+
+    records = [
+        _bash("toolu_A", ORCA_ASK),
+        _result("toolu_A"),
+        _bash("toolu_B", ORCA_ASK),
+    ]
+    flags = [
+        (a.tool_use_id, answered)
+        for a, answered in sweep_asks._dispatch_all(records, SID, lambda _: None)
+    ]
+    assert flags == [("toolu_A", True), ("toolu_B", False)]
+    assert [
+        a.tool_use_id for a in sweep_asks._dispatch_asks(records, SID, lambda _: None)
+    ] == ["toolu_B"]


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task changes src/superclaude/cli/sweep/asks.py (the old `_QUESTION_ARG` pattern leaves the file and lives on only inside `ask_format.read_question_arg`; `_bash_questions` now returns `(index, text, unparsed)` triples; new `_dispatch_all` returns `(AskEvidence, answered)` pairs; `_dispatch_asks` returns only the unanswered ones as before; new `_norm_block` and `_has_fields`; `is_copy` compares the whole normalised block for a marker with field lines and keeps the first-line rule for a bare marker; a dispatch question flagged unparsed never hides a marker) and adds tests and the two names of the allowed list to tests/sweep/test_asks.py. Dependents: `_bash_questions` and `_dispatch_asks` are used only inside asks.py (`detect_asks`) and the new tests; `detect_asks` keeps its signature and return type, so probes.py is unaffected. The golden test of Task 15 now requires exactly the two names `dispatch-inner-double-quotes` and `dispatch-apostrophe` to differ from the old literals (they are the two whose question the old reader cut) and every other case to match. `uv run ruff check` passes on both files; `uv run pytest tests/sweep tests/asks tests/engine tests/skills/test_turn_end_marker.py -q` gives 1973 passed. Upgrade effect for the pull request text: a pending dispatch row whose stored question the old reader cut gets a new payload hash and is held back once as a conflict.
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
