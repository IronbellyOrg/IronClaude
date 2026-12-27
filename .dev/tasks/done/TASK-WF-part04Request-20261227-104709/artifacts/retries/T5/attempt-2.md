argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1671 diff --no-renames --patch-with-stat 04db39d3e7102decd93d88d05e2cc1b9b9a55c8a 5e413ba7074734f7f8688ec054fed64293dd9c4f -- ':(literal).dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md' ':(literal).dev/eval-workspaces/exp-find-then-disprove/README.md' ':(literal).dev/eval-workspaces/exp-find-then-disprove/tests/test_score_purity.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=112 of=112 truncated=no
raw: .dev/evidence/TASK-WF-part04Request-20261227-104709/attempt-2-20261227T112237Z-8d8e506d.log sha256=8d8e506d8370c69939961953d676c7e7c6f47192381c84bd63a1828c972243fc bytes=8994 lines=112 redactions=0
@@ raw 1-112 sha256=8d8e506d8370c69939961953d676c7e7c6f47192381c84bd63a1828c972243fc
 .../exp-find-then-disprove/LEFT-OUT-RULES.md       | 24 +++++++++++
 .../exp-find-then-disprove/README.md               |  9 ++++
 .../tests/test_score_purity.py                     | 49 ++++++++++++++++++++++
 3 files changed, 82 insertions(+)

diff --git a/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md b/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
index 92a79be580..d22ecb785f 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
+++ b/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
@@ -92,3 +92,27 @@ These are the decisions D1 to D12 of the plan of part 03, which the coordinator
 - The added line a `kept` ruling names may be any line the change added, also one in a block the disprove step was not shown (SPEC.md FR-18 asks only for a line the change added). Arm B can therefore block on a line the model guessed.
 - A `kept` line that lacks a field and holds a quote mark inside `trigger=` or `wrong=` makes the reply unreadable instead of `unproven`.
 - In `path=`, code marks around the file name alone (the name in backticks, then `:2`) make a disprove reply unreadable.
+
+## The pass rule and the catch test
+
+These are the decisions D1 to D10 of the first plan of part 04, which the coordinator approved (message msg_eaae042cb1d3). They are not owner rulings.
+
+- D1: the blocking findings of a repeat are, for arm A, those graded `blocking`; for arm B, those with outcome `kept`, or protected and graded `blocking`; for B-today, those graded `blocking` whose outcome is not `disproved`.
+- D2: a label names a finding by case, arm, repeat and finding id. `catch` and `dismissed-security` are one question, answered once per case and claim hash, across arms and repeats; `clean-block` is answered the same way. Blocking findings of a clean case need a label in failed rows too, and any `yes` among them makes the case a confirmed defective one. Two answers for one key, a label that names no finding of the scored rows, and a label whose finding id names two claims in one row stop the count.
+- D3: `E` counts cases. A dismissed security finding is one at an accepted place of a planted security case that is `disproved` or `unproven`, in any repeat, failed rows and left-out cases included. The case counts in `E` only when the reader answers `yes` to the defect question for such a finding.
+- D4: the token sum of a counted case adds every entry of its rows' `calls`. `invalid_attempt_tokens` is not added.
+- D5: in a counted case, a timed-out call with an unknown counter takes a stand-in: the largest token sum of a call of the same arm and step, in a scored row, that did not time out, has all four counters and was served by the requested model. Without one, line 3 is not met in a computation that counts that call. An unknown counter of a call that did not time out stops the count when its case is counted.
+- D6: a row not marked scored is ignored. A missing row gives no verdict. A doubled row, a row of no scored case, or a row, label or check record of another study or root hash stops the count.
+- D7: in a valid row, a stored `place_match` (also the one under `b_today`), `blocked` or `outcome` that does not follow from the row's findings stops the count, as does an unprotected arm B finding without an outcome. `b_today.blocked` is not compared, and nothing is compared in a failed row.
+- D8: the pass rule's numbers are data (`passrule.RULE`).
+- D9: the reason word is `incomplete`, `protection` or `no signal` when only the lines for that word fail; else the reason lists the failed lines. The verdict's reason starts with the first computation that fails, in the order main, R1, R2, R3, R4. A failed check record gives the reason `integrity` alone, before any row or label is read.
+- D10: R3 and R4 remove only the tokens and stand-ins that the computation had added. A left-out case adds none, also when R2 counts it.
+
+## Known limits of the scoring functions
+
+- `count` and `verdict` do not check record formats; the caller reads the records with `ftd/formats.py`.
+- In a failed arm B row, an unprotected finding with no stored outcome is not in the blocking set, so on a clean case it needs no label and cannot show the case defective.
+- No `catch` or `clean-block` label is asked for a finding that only B-today would count. An `unproven` one at an accepted place of a planted security case still needs its `dismissed-security` label. The B-today numbers are not computed yet.
+- A missing stand-in also gives the word `incomplete`; SPEC.md section 5.1 names that word only for more than 3 stand-ins of arm B.
+- A missing label or row gives no verdict; the message names every missing row, but one missing label.
+- `verdict` asks for a passing check record of the moment `after-last-call`. It does not ask for one of the other moments.
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/README.md b/.dev/eval-workspaces/exp-find-then-disprove/README.md
index c49c86d9a6..af485468fe 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/README.md
+++ b/.dev/eval-workspaces/exp-find-then-disprove/README.md
@@ -32,6 +32,15 @@ then tries to disprove them.
     rulings and gives arm B's outcome.
   - Its tests are `tests/test_find_prompt.py`, `tests/test_reply_find.py`, `tests/test_protect.py`,
     `tests/test_disprove_prompt.py`, `tests/test_disprove.py` and `tests/test_arm_b_purity.py`.
+- The pass rule and the catch test, issue 1671, part 04 (first of two). All pure functions: records
+  or numbers in, results out. The result writer and the scoring command are not built yet.
+  - `ftd/catch.py` says which findings block, which match a case's accepted places, and which
+    reader answer goes with them.
+  - `ftd/passrule.py` computes lines 1 to 6 of the pass rule from counted numbers.
+  - `ftd/robustness.py` counts a study from its records, runs the four robustness checks and gives
+    the verdict.
+  - Its tests are `tests/test_passrule.py`, `tests/test_catch.py`, `tests/test_counts.py`,
+    `tests/test_verdict.py` and `tests/test_score_purity.py`.
 - `ftd/casecheck.py` passes or refuses a saved case and the case list. Run it with
   `uv run python .dev/eval-workspaces/exp-find-then-disprove/check_cases.py [--full] [<cases folder>]`.
   Exit code 0: every case passed. 1: one line per refusal. 2: wrong usage, or a list that
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_score_purity.py b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_score_purity.py
new file mode 100644
index 0000000000..73d54adf42
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_score_purity.py
@@ -0,0 +1,49 @@
+"""The purity rule of the scoring modules, and what the documents and names of their files must hold (issue 1671)."""
+
+import ast
+
+import pytest
+from test_arm_a_purity import NAMES, named, read
+
+PURE = ["ftd/catch.py", "ftd/passrule.py", "ftd/robustness.py"]
+NEW = [*PURE, *(f"tests/test_{name}.py" for name in ("passrule", "catch", "counts", "verdict", "score_purity"))]
+# modules of the package that call no model
+ALLOWED = {"grade", "catch", "passrule"}
+FILE_CALLS = {"open", "read_records", "read_records_raw", "write_records"}
+
+
+def impure(source):
+    """What breaks the rule: any import but the allowed modules of the package, and any use of a file function."""
+    found = []
+    for node in ast.walk(ast.parse(source)):
+        if isinstance(node, ast.Import):
+            found += [alias.name for alias in node.names]
+        elif isinstance(node, ast.ImportFrom):
+            if not node.level:
+                found.append(node.module)
+            found += [alias.name for alias in node.names if node.level and (node.module or alias.name) not in ALLOWED]
+        elif isinstance(node, (ast.Name, ast.Attribute)):
+            name = node.id if isinstance(node, ast.Name) else node.attr
+            if name in FILE_CALLS:
+                found.append(name)
+    return found
+
+
+@pytest.mark.parametrize("path", PURE)
+def test_a_scoring_module_imports_only_allowed_modules_and_touches_no_file(path):
+    assert impure(read(path)) == []
+    assert impure(read(path) + "\nimport os\n") == ["os"]
+    assert impure(read(path) + "\nfrom . import formats\nformats.read_records('x', 'y')\n") == ["formats", "read_records"]
+
+
+def test_no_new_file_names_a_model_family():
+    changed = [*NEW, "README.md", "LEFT-OUT-RULES.md"]
+    assert len(changed) == 10
+    assert {path: named(read(path)) for path in changed} == dict.fromkeys(changed, [])
+    assert named(read("ftd/catch.py") + f"\n# {NAMES[1]}\n") == [NAMES[1]]
+
+
+def test_the_readme_names_every_new_file_and_the_rules_hold_the_ten_decisions():
+    assert [path for path in NEW if f"`{path}`" not in read("README.md")] == []
+    rules = read("LEFT-OUT-RULES.md").split("## The pass rule and the catch test")[-1]
+    assert [n for n in range(1, 11) if f"\n- D{n}: " not in rules] == []
