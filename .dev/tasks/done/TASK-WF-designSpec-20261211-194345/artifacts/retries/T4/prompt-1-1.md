398b2b479eca920c6026d05fc491195197cc1f76
Review one task for spec compliance.

Task brief: ## Task 4: Add reader tests for `torn`

Depends on: Task 3

Edit `tests/issue_watch/test_audit_reader.py`. Update `test_audit_tail_has_exactly_the_designed_fields` (line 706) so the expected field set includes `torn`. In `test_torn_final_line_is_not_returned_and_not_counted` (line 163) keep `skipped == 0` and add `torn is True`. Add rows, each asserting unchanged `lines`, `skipped`, `files_read` and `exhausted`: a clean final newline with a cut first fragment (`torn` false, `exhausted` true); a torn-only file within the budget (`files_read` not empty, `lines == ()`, `torn` true); good lines then a torn current ending; a valid current file with a torn end of `audit.jsonl.1`; a budget-cut window with no newline at all (`torn` true, `exhausted` true); and a missing file or an unreadable first file (`torn` false).

Covers: REQ-1105005

Acceptance criteria:
- T4.AC1: The new rows pass and show that a torn ending is reported through `torn` while `skipped` stays 0, so a torn line is visible without being counted as a damaged complete line.
- T4.AC2: `test_empty_current_file_counts_as_no_evidence` (line 306), the byte-budget, first-fragment, `.1` boundary and concurrent-rotation tests pass unedited, which shows the read budget and rotation boundary are intact.
- T4.AC3: `uv run pytest tests/issue_watch/test_audit_reader.py tests/issue_watch/test_slo_helper.py -v` passes.
(AC ids: T4.AC1, T4.AC2, T4.AC3)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 398b2b479eca920c6026d05fc491195197cc1f76
Diff against the start snapshot: 
diff --git a/tests/issue_watch/test_audit_reader.py b/tests/issue_watch/test_audit_reader.py
index 363f66789..d687f0e95 100644
--- a/tests/issue_watch/test_audit_reader.py
+++ b/tests/issue_watch/test_audit_reader.py
@@ -169,7 +169,96 @@ def test_torn_final_line_is_not_returned_and_not_counted(tmp_path):
 
     assert _ids(tail) == [_id(1), _id(2)]
     assert tail.skipped == 0
+    assert tail.files_read == ("audit.jsonl",)
+    assert tail.exhausted is False
+    assert tail.torn is True  # the torn line is visible without being counted
+
+
+def test_torn_is_false_for_a_clean_ending_with_a_cut_first_fragment(tmp_path):
+    (tmp_path / "audit.jsonl").write_bytes(A + B + C)
+
+    tail = AuditLog(tmp_path).read_tail(budget_bytes=len(C) + 5)  # starts mid-line
+
+    assert [ln["kind"] for ln in tail.lines] == ["c"]
+    assert tail.skipped == 0
+    assert tail.files_read == ("audit.jsonl",)
+    assert tail.exhausted is True
+    assert tail.torn is False
+
+
+def test_a_torn_only_file_within_the_budget_is_read_and_reports_torn(tmp_path):
+    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1))[:-7])
+
+    tail = AuditLog(tmp_path).read_tail()
+
+    assert tail.lines == ()
+    assert tail.skipped == 0
+    assert tail.files_read == ("audit.jsonl",)  # bytes were read: not "no evidence"
+    assert tail.exhausted is False
+    assert tail.torn is True
+
+
+def test_a_torn_end_of_the_older_file_reports_torn_with_a_valid_current_file(
+    tmp_path,
+):
+    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2))[:-7])
+    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(3)))
+
+    tail = AuditLog(tmp_path).read_tail()
+
+    assert _ids(tail) == [_id(1), _id(3)]
+    assert tail.skipped == 0
+    assert tail.files_read == ("audit.jsonl.1", "audit.jsonl")
+    assert tail.exhausted is False
+    assert tail.torn is True
+
+
+def test_a_torn_older_file_that_is_never_opened_does_not_report_torn(
+    tmp_path, monkeypatch
+):
+    big = b"".join(_raw(_cycle(i)) for i in range(40))
+    (tmp_path / "audit.jsonl").write_bytes(big)
+    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(900))[:-7])
+    opened = _wrap_open(monkeypatch)
+
+    tail = AuditLog(tmp_path).read_tail(budget_bytes=len(big) // 2)
+
+    assert set(opened) == {"audit.jsonl"}  # the older file was not read
+    assert tail.skipped == 0
+    assert tail.files_read == ("audit.jsonl",)
+    assert tail.exhausted is True
+    assert tail.torn is False
+
+
+def test_a_budget_window_with_no_newline_at_all_reports_torn(tmp_path):
+    # An unterminated long final line: the last 50 bytes hold no newline.
+    (tmp_path / "audit.jsonl").write_bytes(A + b'{"kind":"a","pad":"' + b"x" * 300)
+
+    tail = AuditLog(tmp_path).read_tail(budget_bytes=50)
+
+    assert tail.lines == ()
+    assert tail.skipped == 0
+    assert tail.files_read == ("audit.jsonl",)
+    assert tail.exhausted is True
+    assert tail.torn is True  # decided on the bytes read, before the strip empties them
+
+
+def test_torn_is_false_when_the_file_is_missing_or_the_first_file_is_unreadable(
+    tmp_path, monkeypatch
+):
+    missing = AuditLog(tmp_path).read_tail()
+    assert missing == audit.AuditTail((), 0, (), False, None)
+    assert missing.torn is False
+
+    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)))
+    _wrap_open(monkeypatch, fail={"audit.jsonl": PermissionError("denied")})
+    tail = AuditLog(tmp_path).read_tail()
+    assert tail.lines == ()
+    assert tail.skipped == 0
+    assert tail.files_read == ()
     assert tail.exhausted is False
+    assert tail.read_error == "audit_unreadable"
+    assert tail.torn is False
 
 
 @pytest.mark.parametrize(
@@ -710,4 +799,5 @@ def test_audit_tail_has_exactly_the_designed_fields():
         "files_read",
         "exhausted",
         "read_error",
+        "torn",
     }

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: this task edits only tests/issue_watch/test_audit_reader.py (two existing tests edited, six tests added) and changes no production symbol, so there is no dependent outside the touched set. The tests use the existing helpers `_raw`, `_cycle`, `_ids`, `_id`, `_wrap_open` and the module constants `A`, `B`, `C` of that file without changing them.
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
