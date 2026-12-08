af832caec70040b896f6058b9837f8e02e217d97
Review one task for spec compliance.

Task brief: ## Task 4: Test read_history in test_audit_reader.py

Depends on: Task 3

Add tests to `tests/issue_watch/test_audit_reader.py`: the five-file case, the cut-by-budget case, a missing middle file, the read-only check, a damaged line in `.2` counted in `skipped`, a permission error on `.3` that keeps the lines already read and sets `read_error`, and the DC-1 case of Task 2 for a rotation that lands between the opening of `.1` and `.2`. Keep the existing pin tests (`test_status_tail_bytes_is_below_the_rotation_size`, `test_files_dot_2_to_dot_4_are_never_opened`) unchanged: they prove `read_tail` is untouched.

Acceptance criteria (ids added):
T4.AC1: Every new test works its expected ids out from the file bytes by a plain rule, in the style of that file.
T4.AC2: `uv run pytest tests/issue_watch/test_audit_reader.py -v` passes, including every test that existed before.
T4.AC3: A test fails if `read_history` bridges a gap (older file read after a newer one was cut).
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: af832caec70040b896f6058b9837f8e02e217d97
Diff against the start snapshot: diff --git a/tests/issue_watch/test_audit_reader.py b/tests/issue_watch/test_audit_reader.py
index a4901a184..363f66789 100644
--- a/tests/issue_watch/test_audit_reader.py
+++ b/tests/issue_watch/test_audit_reader.py
@@ -500,6 +500,209 @@ def test_the_walk_goes_on_to_the_next_name_after_a_duplicate_is_skipped(
     assert tail.read_error is None
 
 
+HISTORY_NAMES = (
+    "audit.jsonl.4",
+    "audit.jsonl.3",
+    "audit.jsonl.2",
+    "audit.jsonl.1",
+    "audit.jsonl",
+)
+
+
+def _write_set(state_dir: Path, groups: dict[str, list[int]]) -> None:
+    """Write one file per suffix (``""``, ``".1"`` ...) holding one cycle per id."""
+    for suffix, ids in groups.items():
+        data = b"".join(_raw(_cycle(i)) for i in ids)
+        (state_dir / f"audit.jsonl{suffix}").write_bytes(data)
+
+
+FIVE_FILES = {
+    "": [40, 41],
+    ".1": [30, 31],
+    ".2": [20, 21],
+    ".3": [10, 11],
+    ".4": [0, 1],
+}
+ALL_IDS = [0, 1, 10, 11, 20, 21, 30, 31, 40, 41]
+
+
+def test_history_budget_covers_the_whole_rotation_set():
+    rotation_set = (audit._ROTATIONS + 1) * audit.ROTATE_BYTES
+    assert audit.HISTORY_TAIL_BYTES > rotation_set
+    assert AuditLog.read_history.__kwdefaults__["budget_bytes"] == (
+        audit.HISTORY_TAIL_BYTES
+    )
+
+
+def test_history_reads_all_five_files_oldest_first(tmp_path, monkeypatch):
+    _write_set(tmp_path, FIVE_FILES)
+    opened = _wrap_open(monkeypatch)
+
+    tail = AuditLog(tmp_path).read_history()
+
+    assert _ids(tail) == [_id(i) for i in ALL_IDS]
+    assert tail.files_read == HISTORY_NAMES
+    assert tail.exhausted is False
+    assert tail.skipped == 0
+    assert tail.read_error is None
+    assert set(opened) == set(HISTORY_NAMES)
+
+
+def test_history_cut_by_the_budget_keeps_the_newest_lines(tmp_path, monkeypatch):
+    _write_set(tmp_path, FIVE_FILES)
+    line = len(_raw(_cycle(0)))  # every line has the same length
+    # Current file (2 lines) and ``.1`` (2 lines) are read whole. The remaining
+    # ``line + 1`` bytes of ``.2`` are its last line plus the newline before it,
+    # which is the look-behind byte: line 21 only. The budget is then spent.
+    budget = 4 * line + line + 1
+    opened = _wrap_open(monkeypatch)
+
+    tail = AuditLog(tmp_path).read_history(budget_bytes=budget)
+
+    assert _ids(tail) == [_id(i) for i in (21, 30, 31, 40, 41)]
+    assert tail.files_read == ("audit.jsonl.2", "audit.jsonl.1", "audit.jsonl")
+    assert tail.exhausted is True
+    assert tail.skipped == 0
+    assert tail.read_error is None
+    # No gap is bridged: an older file is never opened after a newer one was cut.
+    assert set(opened) == {"audit.jsonl", "audit.jsonl.1", "audit.jsonl.2"}
+    assert sum(opened.values()) == budget
+
+
+def test_history_passes_over_a_missing_file_in_the_middle(tmp_path):
+    _write_set(tmp_path, {"": [40], ".1": [30], ".2": [20], ".4": [0]})
+
+    tail = AuditLog(tmp_path).read_history()
+
+    assert _ids(tail) == [_id(i) for i in (0, 20, 30, 40)]
+    assert tail.files_read == (
+        "audit.jsonl.4",
+        "audit.jsonl.2",
+        "audit.jsonl.1",
+        "audit.jsonl",
+    )
+    assert tail.read_error is None
+    assert tail.exhausted is False
+
+
+def test_history_with_a_missing_current_file_is_not_an_error(tmp_path):
+    _write_set(tmp_path, {".1": [30], ".2": [20]})
+
+    tail = AuditLog(tmp_path).read_history()
+
+    assert _ids(tail) == [_id(20), _id(30)]
+    assert tail.read_error is None
+    assert tail.exhausted is False
+
+
+def test_history_with_no_file_gives_no_evidence(tmp_path):
+    assert AuditLog(tmp_path).read_history() == audit.AuditTail((), 0, (), False, None)
+
+
+def test_history_creates_and_changes_nothing(tmp_path, monkeypatch):
+    def forbidden(*args, **kwargs):
+        raise AssertionError("the reader must not write or rotate")
+
+    monkeypatch.setattr(AuditLog, "append", forbidden)
+    monkeypatch.setattr(AuditLog, "rotate_if_needed", forbidden)
+    log = AuditLog(tmp_path)
+
+    assert log.read_history().files_read == ()
+    assert list(tmp_path.iterdir()) == []
+
+    _write_set(tmp_path, FIVE_FILES)
+    before = {
+        p.name: (p.stat().st_mtime_ns, p.stat().st_size) for p in tmp_path.iterdir()
+    }
+
+    log.read_history()
+
+    after = {
+        p.name: (p.stat().st_mtime_ns, p.stat().st_size) for p in tmp_path.iterdir()
+    }
+    assert after == before
+
+
+def test_history_counts_a_damaged_line_in_an_older_file(tmp_path):
+    groups = {k: v for k, v in FIVE_FILES.items() if k != ".2"}
+    _write_set(tmp_path, groups)
+    (tmp_path / "audit.jsonl.2").write_bytes(
+        _raw(_cycle(20)) + b"this is not json\n" + _raw(_cycle(21))
+    )
+
+    tail = AuditLog(tmp_path).read_history()
+
+    assert _ids(tail) == [_id(i) for i in ALL_IDS]
+    assert tail.skipped == 1
+    assert tail.read_error is None
+
+
+def test_history_permission_error_keeps_the_lines_already_read(tmp_path, monkeypatch):
+    _write_set(tmp_path, FIVE_FILES)
+    opened = _wrap_open(monkeypatch, fail={"audit.jsonl.3": PermissionError("denied")})
+
+    tail = AuditLog(tmp_path).read_history()
+
+    # The walk stops at ``.3``: current, ``.1`` and ``.2`` were read, ``.4`` was not.
+    assert _ids(tail) == [_id(i) for i in (20, 21, 30, 31, 40, 41)]
+    assert tail.read_error == "audit_unreadable"
+    assert tail.files_read == ("audit.jsonl.2", "audit.jsonl.1", "audit.jsonl")
+    assert tail.exhausted is False
+    assert set(opened) == {"audit.jsonl", "audit.jsonl.1", "audit.jsonl.2"}
+
+
+def _rotate_after_open_of(
+    monkeypatch: pytest.MonkeyPatch, state_dir: Path, name: str
+) -> None:
+    """Run a whole rotation right after the file called ``name`` is opened.
+
+    ``.3`` to ``.4`` (the old ``.4`` is dropped), ``.2`` to ``.3``, ``.1`` to
+    ``.2``, the current file to ``.1``, then a new current file with line 99.
+    """
+    real_open = builtins.open
+    done = {"rotated": False}
+
+    def fake(path, mode="r", *args, **kwargs):
+        handle = real_open(path, mode, *args, **kwargs)
+        if Path(path).name == name and not done["rotated"]:
+            done["rotated"] = True
+            for n in (3, 2, 1):
+                os.replace(
+                    state_dir / f"audit.jsonl.{n}", state_dir / f"audit.jsonl.{n + 1}"
+                )
+            os.replace(state_dir / "audit.jsonl", state_dir / "audit.jsonl.1")
+            (state_dir / "audit.jsonl").write_bytes(_raw(_cycle(99)))
+        return handle
+
+    monkeypatch.setattr(audit, "open", fake, raising=False)
+
+
+def test_history_rotation_between_the_second_and_third_open_counts_once(
+    tmp_path, monkeypatch
+):
+    """DC-1 for the longer walk: the rotation lands right after ``.1`` is opened."""
+    _write_set(tmp_path, FIVE_FILES)
+    _rotate_after_open_of(monkeypatch, tmp_path, "audit.jsonl.1")
+
+    tail = AuditLog(tmp_path).read_history()
+
+    # The reader holds the current file (40, 41) and the old ``.1`` (30, 31). The
+    # rotation then renames the old ``.1`` to ``.2``: opening ``.2`` returns the
+    # inode already read and is skipped. ``.3`` now holds the old ``.2`` (20, 21)
+    # and ``.4`` the old ``.3`` (10, 11). The old ``.4`` (0, 1) was dropped by the
+    # rotation, and line 99 was appended after the reader opened the old current.
+    assert _ids(tail) == [_id(i) for i in (10, 11, 20, 21, 30, 31, 40, 41)]
+    assert tail.files_read == (
+        "audit.jsonl.4",
+        "audit.jsonl.3",
+        "audit.jsonl.1",
+        "audit.jsonl",
+    )
+    assert tail.skipped == 0
+    assert tail.read_error is None
+    assert tail.exhausted is False
+
+
 def test_audit_tail_has_exactly_the_designed_fields():
     assert audit.AuditTail.__dataclass_fields__.keys() == {
         "lines",


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task only adds test code. No production symbol changed. The tests call AuditLog.read_history and AuditLog._read_chain (src/superclaude/cli/issue_watch/audit.py), added by Tasks 1 and 3. The pin tests test_status_tail_bytes_is_below_the_rotation_size and test_files_dot_2_to_dot_4_are_never_opened are unchanged.
Mutation checks run by the orchestrator (production file restored byte for byte afterwards): removing the older-file gate (`if index > 0 and (not reached_start or remaining <= 0):` replaced by `if False:`) fails test_history_cut_by_the_budget_keeps_the_newest_lines and test_older_file_is_not_opened_when_current_was_not_read_from_its_start; removing the identity guard fails the three rotation tests.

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
