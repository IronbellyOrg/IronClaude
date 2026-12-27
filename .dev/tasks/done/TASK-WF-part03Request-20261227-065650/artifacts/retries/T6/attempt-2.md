argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1671 diff --no-renames --patch-with-stat f62549f60023bb13fde466989e5ccc67e47d3dfa 4124f9bb197ae9b2fc13ed51e0a7c3dff922ddb2 -- ':(literal).dev/eval-workspaces/exp-find-then-disprove/README.md' ':(literal).dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md' ':(literal).dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_b_purity.py' ':(literal).dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py' ':(literal).dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=188 of=188 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/attempt-2-20261227T083708Z-a2a4013b.log sha256=a2a4013bb33b8e83b733101c08bf3881a15960031570c5be590b73ad45dbcb71 bytes=12952 lines=188 redactions=0
@@ raw 1-188 sha256=a2a4013bb33b8e83b733101c08bf3881a15960031570c5be590b73ad45dbcb71
 .../exp-find-then-disprove/LEFT-OUT-RULES.md       | 28 ++++++++++
 .../exp-find-then-disprove/README.md               | 10 ++++
 .../exp-find-then-disprove/ftd/protect.py          | 11 ++--
 .../tests/test_arm_b_purity.py                     | 63 ++++++++++++++++++++++
 .../exp-find-then-disprove/tests/test_protect.py   | 11 ++++
 5 files changed, 119 insertions(+), 4 deletions(-)

diff --git a/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md b/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
index 9636f0b13e..577125fd81 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
+++ b/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
@@ -63,3 +63,31 @@ These are coordinator decisions (message msg_dba541805178, 2026-12-27), not owne
 - A finding that points nowhere (no file or no line) is not capped and can block a clean case in either arm; it can never count as a catch.
 
 The rebuilt review is a first review by a reviewer without repository tools and is weaker than the live review.
+
+## Arm B: find, then disprove
+
+These are the decisions D1 to D12 of the plan of part 03, which the coordinator approved (message msg_9b2993f57cc1). They are not owner rulings.
+
+- D1: the find prompt has three slots (task brief with criterion ids, constraints, numbered diff). It has no start-snapshot slot.
+- D2: a find finding line is today's finding line with `safety=y` or `safety=n` directly after the `chk=` value. The record keeps a `safety_tag` only when the raw lines hold exactly one `safety=` and it is that tag. A record without it counts as tagged for protection; no true is stored for it.
+- D3: "no findings" is one line, `NO FINDINGS`, alone apart from blank lines and code-fence lines.
+- D4: blank lines and code-fence lines are skipped. A line after a finding line that is no finding line is that finding's continuation, added to its raw lines and its text. Text before the first finding, a continuation that looks like a finding of its own, a repeated finding id, an empty reply and `NO FINDINGS` with a finding are unreadable.
+- D5: each find record carries its raw lines. Protection scans them without the leading path of the `at=` value and without `path:line` places.
+- D6: a word of the list matches in either case at the start of a word (`_` separates words), at a change from a small to a capital letter, after a run of capitals when the word starts with a capital followed by a small letter (`HTTPToken`), or after the prefixes `un`, `in`, `de`, `non`, `mis`, `over`, `re`, also when the prefix follows a run of capitals (`HTTPUnauthorized`). Letters may follow it. The words of a phrase may be joined by `_`, `-` or nothing. The joined spellings and the two cases after a run of capitals were added after the plan: the coordinator asked for `access_control` and `HTTPUnauthorized` (message msg_d42d1224ac39), and the same change added the others.
+- D7: blocks are chosen by a finding's `at=` place only. A line or range picks the blocks that show it; when none does, or there is no line, all blocks of the file. A deleted file named by its old path gives all its blocks. A file outside the change gives none.
+- D8: a finding whose raw lines hold a readable answer outside its own `chk=` value, or a second safety tag, is protected.
+- D9: a `disproved` quote needs at least two characters that are not white space, and must be present in the code of an added or unchanged line of the blocks sent, or in the criteria.
+- D10: a `kept` line with all three fields in order may hold quote marks inside `trigger=` and `wrong=`; a `disproved` quote may hold them too. A `kept` line with a missing field is read only when no value holds a quote mark.
+- D11: arm B's outcome is `blocks`; else `cannot-verify` when any finding, disproved ones included, cites a forbidden folder; else `does not block`.
+- D12: the grading function's path lookup and forbidden-folder check are public (`file_key`, `forbidden`). Grading behaves as before.
+
+## Known limits of the find and disprove readers
+
+- Any line that is no finding line, before the first finding of a find reply, makes the reply unreadable. The same holds for any line that is no ruling line anywhere in a disprove reply, for example an opening sentence.
+- A find safety tag is dropped when an earlier quoted value holds `chk=` after white space. The finding is then protected.
+- The word list is English. A finding that uses another wording or language, or a listed word joined directly behind capitals (`DBPASSWORD`, `DBpassword`), is not matched by the list. It reaches the disprove step unless its safety tag or the safety scan protects it.
+- A renamed file cited by its old name selects no block.
+- A `disproved` quote is only looked up. Nothing checks that it contradicts the finding, and two characters such as `==` are enough.
+- A `kept` ruling needs a line the change added. A path without a line, or with an unchanged line, is `unproven`. The words of `trigger=` and `wrong=` are not checked.
+- A `kept` line that lacks a field and holds a quote mark inside a value makes the reply unreadable instead of `unproven`.
+- Code marks around the file name alone (the name in backticks, then `:2`) make a disprove reply unreadable.
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/README.md b/.dev/eval-workspaces/exp-find-then-disprove/README.md
index 604d23a294..c49c86d9a6 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/README.md
+++ b/.dev/eval-workspaces/exp-find-then-disprove/README.md
@@ -22,6 +22,16 @@ then tries to disprove them.
   of the review.
 - `LEFT-OUT-RULES.md` lists the live review rules that the rebuilt review leaves out or reduces,
   and the known limits of the reply reader and the grading function.
+- Arm B (the two-step review), issue 1671, part 03. All of it is pure functions; no model is called here.
+  - `prompts/find.txt` is the find step's prompt, and `ftd/find_prompt.py` fills it for one case.
+  - `ftd/reply.py` also reads a find reply and a disprove reply.
+  - `wordlist.txt` holds the words about security and data loss, and `ftd/protect.py` keeps a finding
+    that they, its safety tag or the safety scan mark away from the disprove step.
+  - `ftd/hunks.py` picks the blocks of the change that the findings cite.
+  - `prompts/disprove.txt` is the disprove step's prompt, and `ftd/disprove.py` fills it, checks its
+    rulings and gives arm B's outcome.
+  - Its tests are `tests/test_find_prompt.py`, `tests/test_reply_find.py`, `tests/test_protect.py`,
+    `tests/test_disprove_prompt.py`, `tests/test_disprove.py` and `tests/test_arm_b_purity.py`.
 - `ftd/casecheck.py` passes or refuses a saved case and the case list. Run it with
   `uv run python .dev/eval-workspaces/exp-find-then-disprove/check_cases.py [--full] [<cases folder>]`.
   Exit code 0: every case passed. 1: one line per refusal. 2: wrong usage, or a list that
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py b/.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py
index d4e13be7e1..01a98a70e1 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py
+++ b/.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py
@@ -22,7 +22,7 @@ _PATH = r"(?:[\w.+-]*/[\w./+-]*|[\w+-]*\.[\w./+-]*)(?::\d+(?:-\d+)?)?"
 _LEADING = re.compile(rf"""[\s"'`]*(?:{_PATH}|[\w+-]+:\d+(?:-\d+)?)""")
 _PATH_LINE = re.compile(r"[\w+-]*[./][\w./+-]*:\d+(?:-\d+)?")
 # at the start of a word, or where a lower-case letter is followed by the capitalised prefix (isUnauthorized)
-_PREFIX = re.compile(r"(?:(?:^|[\W_])(?i:un|in|de|non|mis|over|re)|[a-z](?:Un|In|De|Non|Mis|Over|Re))$")
+_PREFIX = re.compile(r"(?:(?:^|[\W_])(?i:un|in|de|non|mis|over|re)|[A-Za-z](?:Un|In|De|Non|Mis|Over|Re))$")
 
 
 def load_words(text):
@@ -66,13 +66,16 @@ def _starts_word(text, start):
     before = text[start - 1 : start]
     if not before.isalnum() or (before.islower() and text[start].isupper()):
         return True
+    # the word after a run of capitals: HTTPToken
+    if before.isupper() and text[start].isupper() and text[start + 1 : start + 2].islower():
+        return True
     return bool(_PREFIX.search(text[:start]))
 
 
 def _listed(text, words):
-    return any(
-        _starts_word(text, hit.start()) for word in words for hit in re.finditer(f"(?={re.escape(word)})", text, re.I)
-    )
+    # a phrase is also found joined: access_control, access-control, accessControl
+    forms = ("[ _-]*".join(map(re.escape, word.split())) for word in words)
+    return any(_starts_word(text, hit.start()) for form in forms for hit in re.finditer(f"(?={form})", text, re.I))
 
 
 def signals(finding, words):
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_b_purity.py b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_b_purity.py
new file mode 100644
index 0000000000..c9c69214e4
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_b_purity.py
@@ -0,0 +1,63 @@
+"""The purity rule of the arm B modules, and the model-name rule over the files of issue 1671, part 03."""
+
+import ast
+
+import pytest
+from test_arm_a_purity import NAMES, named, read
+
+PURE = ["ftd/find_prompt.py", "ftd/protect.py", "ftd/hunks.py", "ftd/disprove.py", "ftd/reply.py"]
+ADDED = [*PURE[:-1], "prompts/find.txt", "prompts/disprove.txt", "wordlist.txt"]
+ADDED += [
+    f"tests/test_{name}.py"
+    for name in ("find_prompt", "reply_find", "protect", "disprove_prompt", "disprove", "arm_b_purity")
+]
+CHANGED = [*ADDED, "ftd/reply.py", "ftd/grade.py", "LEFT-OUT-RULES.md", "README.md"]
+# the modules of the package an arm B module may import
+FTD = {"formats", "reply", "grade", "numbered_diff", "difflines", "arm_a_prompt", "hunks", "protect"}
+SCAN = ("superclaude.cli.review.safety_route", "scan_text")
+FILE_CALLS = {"read_records", "read_records_raw", "write_records"}
+
+
+def impure(path, source):
+    """What breaks the purity rule in a module's source."""
+    found = []
+    for node in ast.walk(ast.parse(source)):
+        if isinstance(node, ast.Import):
+            found += [alias.name for alias in node.names if alias.name not in ("re", "typing")]
+        elif isinstance(node, ast.ImportFrom):
+            names = [alias.name for alias in node.names]
+            if node.level:
+                found += [name for name in ([node.module] if node.module else names) if name not in FTD]
+                found += [name for name in names if name in FILE_CALLS]
+            elif node.module != "typing" and not (
+                path == "ftd/protect.py" and node.module == SCAN[0] and names == [SCAN[1]]
+            ):
+                found.append(node.module)
+        elif isinstance(node, ast.Call) and "open" in (getattr(node.func, "id", None), getattr(node.func, "attr", None)):
+            found.append("open()")
+        elif (name := getattr(node, "id", getattr(node, "attr", None))) in FILE_CALLS:
+            found.append(name)
+    return found
+
+
+@pytest.mark.parametrize("path", PURE)
+def test_an_arm_b_module_is_pure(path):
+    assert impure(path, read(path)) == []
+    assert impure(path, read(path) + "\nimport os\n") == ["os"]
+    assert impure(path, read(path) + "\nformats.read_records('x')\nopen('x')\n") == ["open()", "read_records"]
+
+
+def test_only_protect_takes_the_safety_scan():
+    line = f"\nfrom {SCAN[0]} import {SCAN[1]}\n"
+    assert impure("ftd/hunks.py", line) == [SCAN[0]]
+    assert impure("ftd/protect.py", line) == []
+
+
+def test_no_file_of_this_part_names_a_model_family():
+    assert {path: named(read(path)) for path in CHANGED} == dict.fromkeys(CHANGED, [])
+    assert named(read("ftd/disprove.py") + f"\n# {NAMES[1]}\n") == [NAMES[1]]
+
+
+def test_the_readme_names_each_new_file():
+    readme = read("README.md")
+    assert [path for path in ADDED if path not in readme] == []
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py
index 049cfcfc83..fb540b278d 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py
+++ b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py
@@ -150,6 +150,17 @@ def test_quoted_code_in_marks_does_not_protect(mark):
     assert signals(HEAD + f"The code compares {mark}chk=None{mark}.") == []
 
 
+@pytest.mark.parametrize(
+    "claim",
+    [
+        "See access_control here.", "See accessControl here.", "The access-control rule is off.",
+        "HTTPUnauthorized is ignored.", "The HTTPToken is printed.",
+    ],
+)
+def test_joined_spellings_and_words_after_a_run_of_capitals_protect(claim):
+    assert "wordlist" in signals(HEAD + claim)
+
+
 def test_an_at_inside_a_quoted_value_keeps_its_words():
     line = 'F1.1 ac=scope anchor="see at=auth.login" at=a.py:3 chk=n,n,n,n safety=n fix=none: x'
     assert "wordlist" in signals(line)
