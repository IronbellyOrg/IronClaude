2941c6f8452fabe6ba41e4bd1e5698f843cbf3bb
Review one task for spec compliance.

Task brief: ## Task 1: Read rename lines from the expected-differences file

In `scripts/ci_selection.py`, next to `load_expected` (line 970), add one small helper that splits an entry of the form `old-id -> new-id` into its two ids and returns nothing for any other entry. Both sides must be full node ids (a `.py` path followed by `::`), so that a plain id with ` -> ` inside a parameter stays a plain entry. `load_expected` keeps returning entry to reason, so a rename line is one entry keyed by the whole `old-id -> new-id` text. It raises `InputError` when two different rename lines use the same old id or the same new id, because two old tests must never be accepted as one new test. Update its docstring.

Add tests in `tests/ci_support/test_selection_check.py` beside `test_the_expected_file_is_read_with_a_tab_before_the_reason`.

Acceptance criteria:
T1.AC1: A rename line with and without a tab reason is read, and the helper returns its two ids.
T1.AC2: A plain node id whose parameter holds ` -> ` and a plain whole-file entry are not treated as renames.
T1.AC3: A file with two rename lines that share an old id, or share a new id, raises `InputError` (the command exits 2).
T1.AC4: The existing test of `load_expected` passes unchanged, and `_cmd_check` (line 1214) needs no change.
T1.AC5: Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151
Global constraints: - Change only the compare phase of `scripts/ci_selection.py` (`load_expected`, `check_compare`, their docstrings and the compare help text), its tests in `tests/ci_support/test_selection_check.py`, and the compare sentence of `docs/developer-guide/test-suite-and-ci.md`. Another branch edits the same script at the same time.
- Do not edit `tests/ci_support/ledger.yaml`.
- A ledger row that accepts a changed result under an unchanged name keeps doing so.
- Keep the signatures of `load_expected` (returns entry to reason) and `check_compare`.
- A rename pair applies inside one compared entry (one lane or lane group). A test renamed across entries is not paired; if its new result is not `passed` the comparison fails.
- The new-test rule is per compared entry, as "only in the candidate" already is: a test that did not pass and moved to another lane is refused too. The ledger holds no `move` row today.
Start sha: 2941c6f8452fabe6ba41e4bd1e5698f843cbf3bb
Diff against the start snapshot: diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index f4df45193..137ac9d83 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -967,9 +967,30 @@ def check_summary(
     return problems, notes
 
 
+NODE_ID = re.compile(r"[^\s\[]+\.py::[^\s\[]+(?:\[.*\])?")
+
+
+def _rename(entry: str) -> tuple[str, str] | None:
+    """The (old id, new id) of an ``old-id -> new-id`` entry, or None for any other entry.
+
+    Both sides must be node ids with matched brackets, so a split inside a test's parameter is not a rename.
+    shortcut: a parameter that itself spells out ``] -> path.py::name[`` still reads as one; only a marker that
+    no id can hold would remove that."""
+    for arrow in re.finditer(" -> ", entry):
+        old, new = entry[: arrow.start()], entry[arrow.end() :]
+        if all(
+            NODE_ID.fullmatch(side) and side.count("[") == side.count("]")
+            for side in (old, new)
+        ):
+            return old, new
+    return None
+
+
 def load_expected(path: str | Path) -> dict[str, str]:
-    """The expected-differences file: one entry per line (a whole test file path or a full node id), an optional
-    reason after the first tab; blank lines and lines that start with ``#`` are skipped. Returns entry -> reason."""
+    """The expected-differences file: one entry per line (a whole test file path, a full node id, or
+    ``old-id -> new-id`` for a renamed test), an optional reason after the first tab; blank lines and lines that
+    start with ``#`` are skipped. Returns entry -> reason. Two rename lines with one old id or one new id are
+    unreadable input."""
     try:
         text = Path(path).read_text(encoding="utf-8")
     except OSError as exc:
@@ -982,6 +1003,13 @@ def load_expected(path: str | Path) -> dict[str, str]:
             continue
         entry, _, reason = line.partition("\t")
         entries[entry.strip()] = reason.strip()
+    renames = [pair for pair in map(_rename, entries) if pair]
+    for side, ids in zip(("old", "new"), zip(*renames)):
+        twice = sorted({i for i in ids if ids.count(i) > 1})
+        if twice:
+            raise InputError(
+                f"{path}: more than one rename line has the {side} id {_listed(twice)}"
+            )
     return entries
 
 
diff --git a/tests/ci_support/test_selection_check.py b/tests/ci_support/test_selection_check.py
index 7a4521ce7..e7f99f0a1 100644
--- a/tests/ci_support/test_selection_check.py
+++ b/tests/ci_support/test_selection_check.py
@@ -1124,6 +1124,53 @@ def test_the_expected_file_is_read_with_a_tab_before_the_reason(cli, tmp_path):
         cli.load_expected(tmp_path / "none.txt")
 
 
+def test_a_rename_line_is_one_entry_that_holds_two_ids(cli, tmp_path):
+    path = tmp_path / "expected.txt"
+    old = "tests/a/test_a.py::test_x[a -> b]"
+    new = "tests/a/test_a.py::TestY::test_y[a -> b]"
+    short = "tests/a/test_a.py::test_a1 -> tests/a/test_a.py::test_a2"
+    plain = "tests/a/test_a.py::test_z[a -> b.py::c]"
+    nested = "tests/a/test_a.py::test_z[[a] -> b.py::c]"
+    path.write_text(
+        f"{old} -> {new}\tmoved into a class\n{short}\n{plain}\n{nested}\ntests/b/test_b.py\n",
+        encoding="utf-8",
+    )
+    assert cli.load_expected(path) == {
+        f"{old} -> {new}": "moved into a class",
+        short: "",
+        plain: "",
+        nested: "",
+        "tests/b/test_b.py": "",
+    }
+    assert cli._rename(f"{old} -> {new}") == (old, new)
+    assert cli._rename(plain) is None
+    assert cli._rename(nested) is None
+    assert cli._rename("tests/b/test_b.py") is None
+
+
+@pytest.mark.parametrize("second", [("test_a1", "test_a3"), ("test_a3", "test_a2")])
+def test_two_rename_lines_that_reuse_an_id_are_unreadable_input(cli, tmp_path, second):
+    path = tmp_path / "expected.txt"
+    prefix = "tests/a/test_a.py::"
+    path.write_text(
+        "".join(
+            f"{prefix}{old} -> {prefix}{new}\n"
+            for old, new in (("test_a1", "test_a2"), second)
+        ),
+        encoding="utf-8",
+    )
+    with pytest.raises(cli.InputError, match="more than one rename line"):
+        cli.load_expected(path)
+    command = ["check", "--phase", "compare", "--expected", str(path)]
+    command += [
+        "--baseline-records",
+        str(tmp_path),
+        "--candidate-records",
+        str(tmp_path),
+    ]
+    assert cli.main(command) == 2
+
+
 # ----- the command -----
 def test_baseline_prints_that_the_run_was_recorded_and_not_evaluated(cli, capsys):
     assert cli.main(["check", "--phase", "summary", "--baseline"]) == 0

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index 1f65d42ff..137ac9d83 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -967,15 +967,23 @@ def check_summary(
     return problems, notes
 
 
-_NODE_ID = r"[^\s\[]+\.py::[^\s\[]+(?:\[.*\])?"
-# Both sides must be whole node ids, so a plain id with " -> " inside its parameter stays plain.
-RENAME_LINE = re.compile(rf"({_NODE_ID}) -> ({_NODE_ID})")
+NODE_ID = re.compile(r"[^\s\[]+\.py::[^\s\[]+(?:\[.*\])?")
 
 
 def _rename(entry: str) -> tuple[str, str] | None:
-    """The (old id, new id) of an ``old-id -> new-id`` entry, or None for any other entry."""
-    match = RENAME_LINE.fullmatch(entry)
-    return (match[1], match[2]) if match else None
+    """The (old id, new id) of an ``old-id -> new-id`` entry, or None for any other entry.
+
+    Both sides must be node ids with matched brackets, so a split inside a test's parameter is not a rename.
+    shortcut: a parameter that itself spells out ``] -> path.py::name[`` still reads as one; only a marker that
+    no id can hold would remove that."""
+    for arrow in re.finditer(" -> ", entry):
+        old, new = entry[: arrow.start()], entry[arrow.end() :]
+        if all(
+            NODE_ID.fullmatch(side) and side.count("[") == side.count("]")
+            for side in (old, new)
+        ):
+            return old, new
+    return None
 
 
 def load_expected(path: str | Path) -> dict[str, str]:
diff --git a/tests/ci_support/test_selection_check.py b/tests/ci_support/test_selection_check.py
index eafd7348b..e7f99f0a1 100644
--- a/tests/ci_support/test_selection_check.py
+++ b/tests/ci_support/test_selection_check.py
@@ -1130,18 +1130,21 @@ def test_a_rename_line_is_one_entry_that_holds_two_ids(cli, tmp_path):
     new = "tests/a/test_a.py::TestY::test_y[a -> b]"
     short = "tests/a/test_a.py::test_a1 -> tests/a/test_a.py::test_a2"
     plain = "tests/a/test_a.py::test_z[a -> b.py::c]"
+    nested = "tests/a/test_a.py::test_z[[a] -> b.py::c]"
     path.write_text(
-        f"{old} -> {new}\tmoved into a class\n{short}\n{plain}\ntests/b/test_b.py\n",
+        f"{old} -> {new}\tmoved into a class\n{short}\n{plain}\n{nested}\ntests/b/test_b.py\n",
         encoding="utf-8",
     )
     assert cli.load_expected(path) == {
         f"{old} -> {new}": "moved into a class",
         short: "",
         plain: "",
+        nested: "",
         "tests/b/test_b.py": "",
     }
     assert cli._rename(f"{old} -> {new}") == (old, new)
     assert cli._rename(plain) is None
+    assert cli._rename(nested) is None
     assert cli._rename("tests/b/test_b.py") is None
 
 
@@ -1159,7 +1162,12 @@ def test_two_rename_lines_that_reuse_an_id_are_unreadable_input(cli, tmp_path, s
     with pytest.raises(cli.InputError, match="more than one rename line"):
         cli.load_expected(path)
     command = ["check", "--phase", "compare", "--expected", str(path)]
-    command += ["--baseline-records", str(tmp_path), "--candidate-records", str(tmp_path)]
+    command += [
+        "--baseline-records",
+        str(tmp_path),
+        "--candidate-records",
+        str(tmp_path),
+    ]
     assert cli.main(command) == 2
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC2 at=scripts/ci_selection.py:970 anchor="A plain node id whose parameter holds ` -> ` and a plain whole-file entry are not treated as renames." chk=y,y,n,n family=rename-split-inside-parameter fix=balance the brackets of both sides of a split first=A1 origin=new: the plain id tests/a/test_a.py::test_z[[a] -> b.py::c] is read as a rename, so the comment that a plain id stays plain is false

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
