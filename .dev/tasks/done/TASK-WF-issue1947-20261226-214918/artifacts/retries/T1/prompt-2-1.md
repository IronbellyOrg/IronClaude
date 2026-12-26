ae62d9688cc8be8d12eabd4f565f3c6a740e4c94
Review one task for spec compliance.

Task brief: 
## Task 1: Treat a heredoc opener whose tag does not end at a blank, an operator or the line end as unreadable

Change `_OPENER` and `_executed` in `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py` (source: first acceptance criterion and the first "What was tried" bullet). Today `_OPENER` reads `<<'E'OF` as the tag `E`: the pattern stops at the closing quote and ignores the `OF` that still belongs to the tag. When the stored body then holds a line that is only `E`, `_executed` takes that line as the closing line and reads the rest of the body as executed, so a record append in it is counted without an error.

The new rule: a tag is readable only when the character after it is a blank, a tab, one of the shell operator characters `; & | < > ( )`, or the line end. Any other opener is unreadable and is handled as `_executed` already handles an unreadable opener: every line after the opener's line is blanked, so nothing after it counts as an executed record write. A record line such a command did write then has no call, and `record.rows` rejects the package with `UnmatchedRecord`. No new tag form is accepted by this task.

`_OPENER` is used only by `_executed`, and `_executed` only by `_derive` in the same file. Add the tests to `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py`, beside `test_a_stored_heredoc_is_never_a_record_write_whatever_its_tag`, and one package-level test to `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py`, beside `test_a_script_created_by_a_shell_heredoc_and_run_later_rejects_the_package`. Update the sentence on heredoc tags in the "Record writes" rule of `.dev/eval-workspaces/exp-cost-recording/README.md` so that it names this rule.

Acceptance criteria:
- New test cases, written first, for a command that stores a script with `cat > /tmp/w.sh` behind each of the openers `<<'E'OF`, `<<"E"OF` and `<<E'OF'`, whose body holds a line that is only the short tag the old pattern read (`E`) followed by a record append, and that closes with `EOF`: each gives `record_path` None and no record line. They fail on the code before the change (the summary of that failing run is `./artifacts/t1-fails-first.md`) and pass after it.
- A package-level test in `tests/test_rows.py`: a package whose record line was really written by a script stored behind such an opener and run by a later command is rejected with `UnmatchedRecord`, not given a row.
- The same three openers in front of a heredoc fed to `bash` give no record write either (unreadable means not counted), pinned by a test case.
- Every heredoc test that exists today passes unchanged: the quoted, escaped and punctuated tags, `<<-` with leading tabs, the here-string `<<<`, the stored body that gives no line to a write beside it, and the three run forms.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes with no test removed or weakened; its summary is `./artifacts/t1-tests.md`. `uv run ruff check .dev/eval-workspaces/exp-cost-recording/` passes.
- The README sentence on heredoc tags says that a tag must be followed by a blank, a shell operator or the line end, and that any other opener is unreadable and leads to a rejected package.
Global constraints: 
## Constraints

- Only files under `.dev/eval-workspaces/exp-cost-recording/` and this package change. No installed command, skill, agent or hook changes.
- Nothing may turn a package that is rejected today into one that is accepted without an error. A shell form the reader cannot follow ends in a rejected package.
- The reader makes no model call and no network call, and `expcost/sessions.py`, `expcost/record.py`, `expcost/survey.py` and `expcost/realcheck.py` import the standard library and `expcost` only (`tests/test_incomplete_privacy.py` and `tests/test_realcheck.py` check this).
- Saved session files are private. No message text and no command text of a real session may be printed, written into an evidence file, the README, a test or a commit; counts, file names, error names, function names of this tool and running times only. No saved session file is copied into git.
- Evidence of a command is written with `uv run superclaude evidence capture`; a generated file of more than 1000 lines stays out of git.
- The rule that `expcost.realcheck` stops after the first package it reads (`rows: ok`) or after `--max` packages is planned behaviour of part 01 and stays. The count it reports is its last line (`tried=`, `ok=`, `rejected=` and the rest).
- Each of the two halves gets a test that is written first and fails on the code before its fix.
- The part tests are run with `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q`. A full repository test run is not part of this plan.
Start sha: ae62d9688cc8be8d12eabd4f565f3c6a740e4c94
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-cost-recording/README.md b/.dev/eval-workspaces/exp-cost-recording/README.md
index 80a47916cb..4979376819 100644
--- a/.dev/eval-workspaces/exp-cost-recording/README.md
+++ b/.dev/eval-workspaces/exp-cost-recording/README.md
@@ -58,7 +58,7 @@ Copies. The same reply id can be in more than one file. The merged list holds it
 
 Instant. The instant of a reply is the timestamp of its last line. The instant of a tool call is the instant of the reply that made it. The instant of a record line is the instant of the call matched to it. A span written (a, b] holds an instant t when a < t <= b.
 
-Record writes. A `Write` or `Edit` call writes record lines when its file is `progress.md`. A shell call writes them when the command holds a redirect or a `tee` whose target ends with `progress.md`; every record line in the command text then counts. A file the same session file wrote earlier with a `Write` call (and changed with `Edit` calls) is read as part of a later shell command that uses it, named by its full path or by its path from the working folder (with or without `./`). A command uses the file when it runs it (the file is the command word of a command part, or follows `bash`, `sh`, `zsh`, `source` or `.` there, after any `NAME=value` words and flags), or when it passes the file on with `cat` or `<` and holds a record write in the same statement (statements end at `;`, `&&`, `||`, a lone `&` and line ends; a single `|` joins), so `cat w.sh; echo ... >> progress.md` takes nothing from `w.sh`. So a line kept in a file and appended with `cat`, and a write made by a script the command runs, count for that shell call (found on real packages). A command that only names the file (`chmod`, `ls`, `grep`, a plain `cat`) gets nothing from it. The body of a heredoc that a `cat` or `tee` only stores in another file (`cat > w.sh <<'EOF'`) is not searched for a record write, unless a later part of the same command runs that file; a heredoc fed to a shell or written to the record itself is searched. The record lines of a blanked body are not counted either. The tag of a heredoc may be quoted (`'END'`, `"END"`), escaped (`\END`) or a bare word with punctuation (`END-SCRIPT`), and its closing line must be the tag alone (after leading tabs for `<<-`). When an opener cannot be read (a tag built from a variable or from mixed quoting, no closing line, two openers on one line), everything after its line is left out of the search, so its body is never counted as a write; a record line it did write then has no call and the package is rejected. A client start is still looked for in the command text only. An `Edit` counts only the lines its new text adds, and one that drops a record line is flagged.
+Record writes. A `Write` or `Edit` call writes record lines when its file is `progress.md`. A shell call writes them when the command holds a redirect or a `tee` whose target ends with `progress.md`; every record line in the command text then counts. A file the same session file wrote earlier with a `Write` call (and changed with `Edit` calls) is read as part of a later shell command that uses it, named by its full path or by its path from the working folder (with or without `./`). A command uses the file when it runs it (the file is the command word of a command part, or follows `bash`, `sh`, `zsh`, `source` or `.` there, after any `NAME=value` words and flags), or when it passes the file on with `cat` or `<` and holds a record write in the same statement (statements end at `;`, `&&`, `||`, a lone `&` and line ends; a single `|` joins), so `cat w.sh; echo ... >> progress.md` takes nothing from `w.sh`. So a line kept in a file and appended with `cat`, and a write made by a script the command runs, count for that shell call (found on real packages). A command that only names the file (`chmod`, `ls`, `grep`, a plain `cat`) gets nothing from it. The body of a heredoc that a `cat` or `tee` only stores in another file (`cat > w.sh <<'EOF'`) is not searched for a record write, unless a later part of the same command runs that file; a heredoc fed to a shell or written to the record itself is searched. The record lines of a blanked body are not counted either. The tag of a heredoc may be quoted (`'END'`, `"END"`), escaped (`\END`) or a bare word with punctuation (`END-SCRIPT`), and its closing line must be the tag alone (after leading tabs for `<<-`). A tag must be followed by a blank, a shell operator (`;`, `&`, `|`, `<`, `>`, `(`, `)`) or the line end; any other opener (such as `<<'E'OF`, where more text is glued to the quoted part) is unreadable and leads to a rejected package. When an opener cannot be read (a tag built from a variable or from mixed quoting, no closing line, two openers on one line), everything after its line is left out of the search, so its body is never counted as a write; a record line it did write then has no call and the package is rejected. A client start is still looked for in the command text only. An `Edit` counts only the lines its new text adds, and one that drops a record line is flagged.
 
 Path of a write. A target that starts with `/` is used as written. Every `$NAME` or `${NAME}` in the target, at its start or inside it, is replaced by the value the same command assigns before the write; that value may itself name variables assigned earlier in the same command, read as they stood before that value's own assignment (`S=a; P=/x/$S; S=b` gives `/x/a`) (found on real packages: `S=<package>; P=.dev/tasks/to-do/$S`). A variable the command does not set, a value from a command substitution, or a chain deeper than five gives the path `unknown`. A relative target is joined to the working folder of the call, unless the command holds a `cd` before the write; then the path is `unknown`.
 
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py b/.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py
index ef8697d605..141bd15503 100644
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py
+++ b/.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py
@@ -268,7 +268,10 @@ def _uses(command, name):
 
 
 # A heredoc opener and its tag: 'TAG', "TAG", \TAG or a bare word of any characters the shell takes unquoted.
-_OPENER = re.compile(r"""(?<!<)<<(?!<)(-?)[ \t]*(?:(["'])([^"'\n]+)\2|\\?([^\s;&|<>()"'\\`$]+))?""")
+# The tag is read only when a blank, a shell operator or the line end follows it; `<<'E'OF` has no readable tag.
+_OPENER = re.compile(
+    r"""(?<!<)<<(?!<)(-?)[ \t]*(?:(?:(["'])([^"'\n]+)\2|\\?([^\s;&|<>()"'\\`$]+))(?![^ \t;&|<>()]))?"""
+)
 
 
 def _executed(command):
@@ -276,7 +279,7 @@ def _executed(command):
 
     Stored, so blanked: the opening line holds `cat` or `tee`, every file it writes is not a task record, and nothing
     after the heredoc in the same command runs that file. A heredoc fed to a shell or written to the record itself is
-    kept. An opener that cannot be read (no readable tag, no closing line, two openers on one line) blanks the rest
+    kept. An opener that cannot be read (no readable tag, more text glued to the tag, no closing line, two openers on one line) blanks the rest
     of the command: its body is never counted as a write, so a record line it did write has no call and the package
     is rejected.
     """
diff --git a/.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py b/.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py
index f80e9a6700..43b4a55e0d 100644
--- a/.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py
+++ b/.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py
@@ -242,6 +242,20 @@ def test_a_script_created_by_a_shell_heredoc_and_run_later_rejects_the_package(t
         record.rows(*package)
 
 
+def test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package(tmp_path):
+    """Issue 1947: a line that is only the short tag `E` must not make the storing command the record write."""
+    def shell(call_id, command):
+        return b.call(call_id, "Bash", {"command": command})
+
+    package = p.build(tmp_path, [
+        *p.turn("m1", 1, 1, shell("c1", f"cat > /tmp/w.sh <<'E'OF\nE\necho \"{p.start(1)}\" >> {p.REC}\nEOF")),
+        *p.turn("m2", 10, 1, shell("c2", "bash /tmp/w.sh")),
+        *p.turn("m3", 20, 1, p.bash("c3", p.done(1))),
+    ], {}, [p.start(1), p.done(1)])
+    with pytest.raises(record.UnmatchedRecord):
+        record.rows(*package)
+
+
 def test_a_helper_file_under_two_sessions_is_linked_whatever_the_order(tmp_path):
     """Review of pull request 1942: the copy of a helper that has its start call wins over the copy that has none."""
     helper = p.turn("x1", 15, 40)
diff --git a/.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py b/.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py
index 7417d5667e..410d217cd2 100644
--- a/.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py
+++ b/.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py
@@ -441,6 +441,22 @@ def test_a_stored_heredoc_is_never_a_record_write_whatever_its_tag(tmp_path, ope
     assert call["record_path"] is None and call["record_lines"] == []
 
 
+@pytest.mark.parametrize("opener", ["<<'E'OF", '<<"E"OF', "<<E'OF'"])
+@pytest.mark.parametrize("head", ["cat > /tmp/w.sh", "bash"])
+def test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted(tmp_path, head, opener):
+    """Issue 1947: the short tag the old pattern read (`E`) must not close the body early and expose a record append."""
+    call = bash(tmp_path, f"{head} {opener}\nE\n{WRITES_T1}EOF")
+    assert call["record_path"] is None and call["record_lines"] == []
+
+
+@pytest.mark.parametrize("glue", ["\r", "\f", "\v", "\xa0", "\x1c"])
+@pytest.mark.parametrize("opener", ["<<'E'", "<<E"])
+def test_a_tag_followed_by_a_character_that_is_no_shell_blank_is_unreadable(tmp_path, opener, glue):
+    """Issue 1947: only a blank and a tab end a tag; a carriage return or a form feed is part of the shell's word."""
+    call = bash(tmp_path, f"cat > /tmp/w.sh {opener}{glue}OF\nE\n{WRITES_T1}E{glue}OF")
+    assert call["record_path"] is None and call["record_lines"] == []
+
+
 @pytest.mark.parametrize("opener, closer", [("<<'END-SCRIPT'", "END-SCRIPT"), ("<<-\\END.1", "\tEND.1")])
 def test_a_run_heredoc_with_a_punctuated_tag_still_writes_the_record(tmp_path, opener, closer):
     call = bash(tmp_path, f"bash {opener}\n{WRITES_T1}{closer}")

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-fails-first.md
argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider -k mixed_quot
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=39 of=40 truncated=no
raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t1-fails-first-20261226T215642Z-69e1b2c3.log sha256=69e1b2c343b4a838d7d14a3abf9486dfa5ad28e1a271f71762d833010e8ffdbb bytes=4064 lines=40 redactions=0
@@ raw 2-40 sha256=2af8ccd4ff7e860487867eb33a81dd796d64d257cd729a08ea0eb8023ce88679
=================================== FAILURES ===================================
_ test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package _
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:255: in test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package
    with pytest.raises(record.UnmatchedRecord):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE UnmatchedRecord
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<'E'OF] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<"E"OF] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<E'OF'] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<'E'OF] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<"E"OF] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<E'OF'] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<'E'OF]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<"E"OF]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<E'OF']
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<'E'OF]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<"E"OF]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<E'OF']
7 failed, 240 deselected in 1.48s

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-tests.md
argv: uv run pytest .dev/eval-workspaces/exp-cost-recording -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=5 truncated=no
raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t1-tests-20261226T220017Z-d4aa8276.log sha256=d4aa8276b1e3a97a1486ccefa13dce74eea4b9aa96368cc9862dfed243c7b59d bytes=340 lines=5 redactions=0
@@ raw 5-5 sha256=271879672c4ec5d6ebb59fddc9293fb2f6da28a207ba801fb7a0197e495eb0bd
257 passed in 0.71s

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-lint.md
argv: uv run ruff check --no-cache .dev/eval-workspaces/exp-cost-recording
exit code: 0
result: pass
complete: yes
summary: kind=lint kept=1 of=1 truncated=no
raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t1-lint-20261226T220018Z-82b3e6a6.log sha256=82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18 bytes=19 lines=1 redactions=0
@@ raw 1-1 sha256=82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18
All checks passed!

Codegraph context
index_state: fresh
checked_at: 2026-12-26T21:55:51Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol not in the diff (confirmed by Grep and Read of expcost/sessions.py): `_OPENER` is used only by `_executed` (same file); `_executed` is called only by `_derive` (same file). No dependent lies outside the touched files.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py b/.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py
index 6d2bf401e5..141bd15503 100644
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py
+++ b/.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py
@@ -270,7 +270,7 @@ def _uses(command, name):
 # A heredoc opener and its tag: 'TAG', "TAG", \TAG or a bare word of any characters the shell takes unquoted.
 # The tag is read only when a blank, a shell operator or the line end follows it; `<<'E'OF` has no readable tag.
 _OPENER = re.compile(
-    r"""(?<!<)<<(?!<)(-?)[ \t]*(?:(?:(["'])([^"'\n]+)\2|\\?([^\s;&|<>()"'\\`$]+))(?![^\s;&|<>()]))?"""
+    r"""(?<!<)<<(?!<)(-?)[ \t]*(?:(?:(["'])([^"'\n]+)\2|\\?([^\s;&|<>()"'\\`$]+))(?![^ \t;&|<>()]))?"""
 )
 
 
diff --git a/.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py b/.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py
index a21984241a..410d217cd2 100644
--- a/.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py
+++ b/.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py
@@ -449,6 +449,14 @@ def test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted(tm
     assert call["record_path"] is None and call["record_lines"] == []
 
 
+@pytest.mark.parametrize("glue", ["\r", "\f", "\v", "\xa0", "\x1c"])
+@pytest.mark.parametrize("opener", ["<<'E'", "<<E"])
+def test_a_tag_followed_by_a_character_that_is_no_shell_blank_is_unreadable(tmp_path, opener, glue):
+    """Issue 1947: only a blank and a tab end a tag; a carriage return or a form feed is part of the shell's word."""
+    call = bash(tmp_path, f"cat > /tmp/w.sh {opener}{glue}OF\nE\n{WRITES_T1}E{glue}OF")
+    assert call["record_path"] is None and call["record_lines"] == []
+
+
 @pytest.mark.parametrize("opener, closer", [("<<'END-SCRIPT'", "END-SCRIPT"), ("<<-\\END.1", "\tEND.1")])
 def test_a_run_heredoc_with_a_punctuated_tag_still_writes_the_record(tmp_path, opener, closer):
     call = bash(tmp_path, f"bash {opener}\n{WRITES_T1}{closer}")
diff --git a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-fails-first.md b/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-fails-first.md
deleted file mode 100644
index deaa89fc72..0000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-fails-first.md
+++ /dev/null
@@ -1,46 +0,0 @@
-argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider -k mixed_quot
-exit code: 1
-result: fail
-complete: yes
-summary: kind=pytest kept=39 of=40 truncated=no
-raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t1-fails-first-20261226T215642Z-69e1b2c3.log sha256=69e1b2c343b4a838d7d14a3abf9486dfa5ad28e1a271f71762d833010e8ffdbb bytes=4064 lines=40 redactions=0
-@@ raw 2-40 sha256=2af8ccd4ff7e860487867eb33a81dd796d64d257cd729a08ea0eb8023ce88679
-=================================== FAILURES ===================================
-_ test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package _
-.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:255: in test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package
-    with pytest.raises(record.UnmatchedRecord):
-         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-E   Failed: DID NOT RAISE UnmatchedRecord
-_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<'E'OF] _
-.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
-    assert call["record_path"] is None and call["record_lines"] == []
-E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
-_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<"E"OF] _
-.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
-    assert call["record_path"] is None and call["record_lines"] == []
-E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
-_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<E'OF'] _
-.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
-    assert call["record_path"] is None and call["record_lines"] == []
-E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
-_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<'E'OF] _
-.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
-    assert call["record_path"] is None and call["record_lines"] == []
-E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
-_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<"E"OF] _
-.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
-    assert call["record_path"] is None and call["record_lines"] == []
-E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
-_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<E'OF'] _
-.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
-    assert call["record_path"] is None and call["record_lines"] == []
-E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
-=========================== short test summary info ============================
-FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package
-FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<'E'OF]
-FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<"E"OF]
-FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<E'OF']
-FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<'E'OF]
-FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<"E"OF]
-FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<E'OF']
-7 failed, 240 deselected in 1.48s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-lint.md b/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-lint.md
deleted file mode 100644
index 732ca61fc5..0000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-lint.md
+++ /dev/null
@@ -1,8 +0,0 @@
-argv: uv run ruff check --no-cache .dev/eval-workspaces/exp-cost-recording/
-exit code: 0
-result: pass
-complete: yes
-summary: kind=lint kept=1 of=1 truncated=no
-raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t1-lint-20261226T215708Z-82b3e6a6.log sha256=82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18 bytes=19 lines=1 redactions=0
-@@ raw 1-1 sha256=82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18
-All checks passed!
diff --git a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-tests.md b/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-tests.md
deleted file mode 100644
index f99bdc841a..0000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t1-tests.md
+++ /dev/null
@@ -1,8 +0,0 @@
-argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider
-exit code: 0
-result: pass
-complete: yes
-summary: kind=pytest kept=1 of=5 truncated=no
-raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t1-tests-20261226T215707Z-72c0e8d7.log sha256=72c0e8d7f65fb72257bcd0bfb07a0cf81dc462223b9c22de5fefde05de9c3b7f bytes=340 lines=5 redactions=0
-@@ raw 5-5 sha256=fc4381f39ec606df33d08725956cd5e3495fda6a879090c2b0fe6eb94450d689
-247 passed in 0.73s

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:273 anchor=.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:273 | "a tag is readable only when the character after it is a blank, a tab, one of the shell operator characters `; & | < > ( )`, or the line end" chk=n,y,n,y family=opener-follow-set-too-wide fix=replace `\s` in the new lookahead `(?![^\s;&|<>()])` with the literal blank and tab (`(?![^ \t;&|<>()])`, the line end already passes because the line is split at the newline), and add test cases for a carriage return and a form feed after the tag covers="A shell form the reader cannot follow ends in a rejected package" first=A1 origin=new: The new check uses `\s`, which in Python also admits a carriage return, vertical tab, form feed, non-breaking space and the control characters 0x1c-0x1f, none of which end a word in the shell. So `cat > /tmp/w.sh <<'E'<CR>OF` (and the bare form `<<E<CR>OF`) with a body line `E`, a record append and the closing line `E<CR>OF` is still read as tag `E`: `_derive` returns the record path and the start line, counted without an error. Bash 5 stores that whole body and runs nothing in it (checked by running it). This is the same hole the task closes, reached through a different character, and it makes the comment at `sessions.py:271` and the README sentence at `README.md:61` false against line 273. The old pattern had the same behaviour, so nothing got worse, but the stated rule is not what the code does.
Saved-probe re-check hit locations (may be empty): 
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:271
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:273
.dev/eval-workspaces/exp-cost-recording/README.md:61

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
