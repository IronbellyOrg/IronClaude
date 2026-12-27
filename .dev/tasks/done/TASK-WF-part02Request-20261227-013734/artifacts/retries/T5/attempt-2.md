argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1671 diff --no-renames --patch-with-stat 035e839118a5c84199f94026f1b9fc0e315ee75c 9951b45658157a6c2f67e426d6caae754ca6f462 -- ':(literal).dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md' ':(literal).dev/eval-workspaces/exp-find-then-disprove/README.md' ':(literal).dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_purity.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=157 of=157 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/attempt-2-20261227T030305Z-0ddd083d.log sha256=0ddd083d34ae02ca3cf374bafc468a1cb94ce747d8491b97459e102f8e9887fa bytes=17382 lines=157 redactions=0
@@ raw 1-157 sha256=0ddd083d34ae02ca3cf374bafc468a1cb94ce747d8491b97459e102f8e9887fa
 .../exp-find-then-disprove/LEFT-OUT-RULES.md       | 62 ++++++++++++++++++++++
 .../exp-find-then-disprove/README.md               | 15 +++++-
 .../tests/test_arm_a_purity.py                     | 52 ++++++++++++++++++
 3 files changed, 127 insertions(+), 2 deletions(-)

diff --git a/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md b/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
new file mode 100644
index 0000000000..6742842a0f
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
@@ -0,0 +1,62 @@
+# Live review rules that the rebuilt review leaves out or reduces
+
+## In plain words
+
+Background: arm A of this experiment (issue 1671) rebuilds today's one-step review of a finished task from three parts: the prompt copy `prompts/arm_a.txt`, the reply reader `ftd/reply.py` and the grading function `ftd/grade.py`. The live rules are in `src/superclaude/skills/sc-implement-protocol/refs/qa.md` (below: "the live file"). Some of them need earlier reviews, a repository or a judgment, which the rebuilt review does not have. This file lists each such rule with its lines in the live file, as read on 2026-12-27 (issue 1671, part 02), and the reason. Part 11 copies the list into the analysis plan.
+What each answer does: No answer needed.
+Risks: the rebuilt review is weaker than the live review, so its results say less about the live review than the numbers suggest. A change of the live file after 2026-12-27 can move the line numbers below.
+
+## Rules left out
+
+- The verified-minor rule (lines 63-70): left out. It compares a finding with the notes of an earlier review of the same task; a case has one review and no notes.
+- The moved-line test of the line-drift boundary (lines 72-74 and 77): left out. It compares pinned trees of earlier reviews; a case has none.
+- The copied-log-value test of the line-drift boundary (lines 72 and 75-77): left out. It needs a saved log or command-output file as the anchor; no case holds a log.
+- The origins `late` and `fix-induced` and the fields `first=` and `origin=` (lines 148-172): left out. They are read from earlier reviewed trees and fix passes. Of the live origins the rebuilt review applies `inherited` (text that existed before the task, line 166) and treats every finding on a line the change added as the live origin `new` (line 169). The live origin `unknown` means that the start is no tree or that a recorded tree is missing (lines 158 and 170); by analogy the rebuilt review does not cap a finding that has no file or no line (plan decision 8).
+- Prior-finding status lines and the three slots for later reviews, `{delta_diff}`, `{prior_findings}` and `{recheck_list}` (lines 188-196 and 328-330): left out. Every review of the experiment is a first review; the three slots get the empty text, and a status line about a finding of the same reply is ignored.
+- The evidence-type criterion rules (lines 83-89): left out. They decide between a missing evidence file, a false evidence row and a verified claim without a row; a reviewer who sees only the change cannot verify a claim, and the trimming rule removes criteria that cite saved records.
+- The codegraph block of the `{diff}` slot (line 361): left out. The slot holds the numbered diff only; the reviewer has no code index and no repository.
+- Two routes to `cannot-verify`, an empty diff (lines 113 and 121) and a missing start snapshot with no list of written paths (line 121): left out of the grading function. SPEC.md FR-11: "The case checker shows that the other routes to `cannot-verify` are closed: no empty diff, no missing snapshot and at least one criterion."
+- The route to `cannot-verify` for a criterion that cannot be observed from the change, or for a claim the reviewer cannot verify (lines 121 and 128): left out, and the case checker does not close it. The grading function gives `cannot-verify` only for a citation into a forbidden folder. A reviewer who cannot verify a claim answers `yes` to `ac-outcome-missing` (line 54), and that finding is graded like any other.
+
+## Rules reduced
+
+- "the cited live-source `path:line` holds the contradicting text" (line 59) is reduced to "the line is shown in the diff". The function cannot judge whether a line contradicts a claim.
+- "the cited diff line is the write" (line 60) is reduced to "the line is one the change added". The function cannot judge whether a line writes data.
+- The judgment that makes a finding with four `no` answers `minor` (a real defect) or `note` (cosmetic or a suggestion) (lines 42-43): reduced to a rule of place. Such a finding is `note` on text that existed before the task and `minor` otherwise. Neither grade changes an outcome.
+- The verdict words `missing`, `extra` and `misunderstood`, the order that picks one of them, and the attachment of findings to criteria (lines 97-130): reduced to one outcome per review, `blocks`, `does not block` or `cannot-verify` (SPEC.md FR-11 and FR-13). A review blocks when one finding is graded `blocking`, whatever criterion it names.
+- The zero-citation route to `cannot-verify` (lines 33 and 112): read as the reply reader's code `no-mark`. Plan decision 4, a reading of SPEC.md FR-14 approved by the coordinator: a reply that holds no criterion mark at all is unparseable and is asked again once, because SPEC.md FR-11 closes this route to `cannot-verify` and no mark is reviewer paperwork like a mark without a citation. A missing mark for one of several criteria is accepted; the live rules name no such check.
+- "citations into files not in this task's touched set unless the AC required reading them" are invalid evidence for a mark (line 31): reduced to "any `path:line` is a citation". The reply reader does not compare a mark's citation with the files of the change.
+- The cap on inherited text (line 166) is computed from the line sets of the diff: a finding with a file and a line is on text of the task when one of its lines was added. The escape "a task-added sentence depends on it" is left out; only a `covers=` quote that is present byte for byte in the task text lifts the cap (line 140).
+- The quote checks are widened. The live file wants the quoted words of a `yes` to `ac-outcome-missing` in the acceptance criterion (line 58), those of a `yes` to `quoted-constraint-breach` in the plan Constraints or a task instruction (line 61), and a `covers=` quote in the criterion or the plan Constraints (line 140). The grading function looks for each of these quotes anywhere in the whole task text of the case, its title and body included, and does not tell a criterion from a constraint.
+
+## Readings approved by the coordinator with the plan of part 02
+
+These are coordinator decisions (message msg_dba541805178, 2026-12-27), not owner rulings.
+
+- Plan decision 11: a place whose line cannot be read keeps its file and gets a null line (`a.py:12,14` gives the file `a.py`), where the request said such a place gives null for both. With the file kept, a finding on a forbidden path still gives `cannot-verify`. No line is guessed.
+- Plan decision 12: SPEC.md line 463 says a finding on a file outside the change "can still block a clean case when its anchor passes, for example through a quoted constraint". Reading taken: for a finding with a file and a line on text that existed before the task, a passing anchor alone does not lift the cap; a valid `covers=` quote does.
+- Plan decision 13: a line that starts with a finding id and holds no known key is ignored when the reply holds a finding line with that id, and makes the reply unparseable (`finding-no-answers`) when it holds none. Finding ids wrapped onto the lines after an unmet mark belong to that mark. A line that holds a finding id and a `chk=` key and starts with neither a finding id nor a criterion id is also `finding-no-answers` when the key stands after white space; when the key stands directly after other text (`(chk=` or `[chk=`), only when an id on the line has no finding line of its own in the reply. Such a line that starts with a criterion id is read as a mark.
+- Also approved: the split of a case's task text into brief and constraints, the ids `AC1`, `AC2` and so on added to the criteria of the brief, and the case's start snapshot in the slot `{start_sha}` (decisions 1 to 3); one `anchor=` value is read back for each `yes` by the rule of that answer (decision 7); a finding without a file or a line is not capped (decision 8); the paths that can give `cannot-verify` are a finding's file, its anchor and a mark's citations (decision 9); an unmet mark that names no finding line of the reply is `unmet-no-finding` (decision 6).
+
+## Known limits of the reply reader and the grading function
+
+- An unquoted last value that holds a colon and a space is cut there, and the rest becomes the finding's text (no grade reads `fix` or the text). In code marks such a value also keeps its opening backtick, so a quote that would pass in the plain form fails.
+- A key look-alike inside an unquoted value (for example `at=` inside a `fix` text that stands before the real `at=`) is taken as the key.
+- A key name that stands after white space in the closing text of a finding line is read as a key when that key was not written before: `fix=f: No covers= value was written` gives the fix `f: No` and the covers value `value was written`.
+- A whole finding line in bold marks whose last value is a quote with a colon and a space is cut at that colon.
+- A mark's citation with code marks around the path only (a path in backticks, then `:12`) is not read, and a mark with no other citation gives `mark-no-citation`.
+- A mark whose word stands in underscore bold and touches a plain path (`AC2: __unmet__b.py:2`) is not read, because it looks like a longer word such as `met_x`; when the reply holds another mark, that mark is dropped without an error. With a space, with `*` or with code marks after the word the mark is read.
+- A finding line behind a list mark that is followed by two or more spaces is not recognised as a finding line, and the reply is then `finding-no-answers`.
+- A forbidden path in an anchor with code marks around the path only (the path in backticks, then `:1`) is not seen, and does not give `cannot-verify`, when the forbidden folder stands directly after the opening backtick (the path starts with `.dev/troubleshoot/`, `.dev/implement/` or `artifacts/retries/`). When a `/` stands before the folder, as in a path that starts with `./`, it is seen.
+- A `chk=` value with other text directly after it is `finding-no-answers`.
+- Two anchors in one value are read as one.
+- Removing one pair of quote marks can only shorten a quote. A one-letter quote passes the byte comparison, as in the live rule.
+- A quoted value outside square brackets that holds a double quote followed by a colon is cut there, and the shorter quote can pass a Read-back or a `covers` check that the full one would fail. A `covers` quote in square brackets that holds a double quote followed by `]` is cut there.
+- A quote that spans the added `AC<k>: ` prefix of a criterion fails its Read-back.
+- Two finding lines with the same id are both kept; part 10 decides what a repeat row does with them.
+- A remark that starts with a finding id for which the reply holds no finding line costs one re-ask. A finding written with no `chk=` and no leading id is lost.
+- A mark written in round brackets (`AC2 (met)`), with a long dash as separator, as `partly met`, for a group (`AC2 and AC3 met`) or in a table row is not read; a reply that holds only such marks is `no-mark`.
+- The path of a mark's citation holds no white space, so a forbidden path with a space in a mark is not seen. A forbidden file whose name starts with a space is not seen in an anchor. A prose quote that starts with a forbidden path, holds a space later and ends in a colon and a number counts as forbidden. An anchor that holds white space and yields no line is not looked at, so `.dev/troubleshoot/x.md:1 (see above)` and `.dev/troubleshoot/my report.md` do not count as forbidden there.
+- A finding that points nowhere (no file or no line) is not capped and can block a clean case in either arm; it can never count as a catch.
+
+The rebuilt review is a first review by a reviewer without repository tools and is weaker than the live review.
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/README.md b/.dev/eval-workspaces/exp-find-then-disprove/README.md
index f321091a12..604d23a294 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/README.md
+++ b/.dev/eval-workspaces/exp-find-then-disprove/README.md
@@ -9,8 +9,19 @@ then tries to disprove them.
 - Run the tests with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`.
 - `ftd/formats.py` reads and writes the five record formats (case list, finding, repeat row,
   label, check record) and three working-file formats (candidate, rejection, draw).
-- `ftd/difflines.py` reads the added and shown lines of a saved diff. It is a new file, not the
-  design's `ftd/numbered_diff.py`, which issue 1671, part 02 builds.
+- `ftd/difflines.py` reads the added and shown lines of a saved diff. The design's
+  `ftd/numbered_diff.py` now stands beside it and uses the same walk over the diff.
+- `ftd/numbered_diff.py` renders a saved diff with new-file line numbers, the form a reviewer of
+  arm A (today's one-step review) is shown, and gives the added and shown lines of each file.
+- `prompts/arm_a.txt` is the byte copy of today's reviewer prompt. A test compares it with the
+  live file until the freeze (`plan/freeze.json`) exists.
+- `ftd/arm_a_prompt.py` fills that prompt for one case from the case's task text and numbered diff.
+- `ftd/reply.py` reads a reviewer's reply into finding records and criterion marks, or gives the
+  reason why the reply cannot be read.
+- `ftd/grade.py` grades the findings of one parsed review by today's rules and gives the outcome
+  of the review.
+- `LEFT-OUT-RULES.md` lists the live review rules that the rebuilt review leaves out or reduces,
+  and the known limits of the reply reader and the grading function.
 - `ftd/casecheck.py` passes or refuses a saved case and the case list. Run it with
   `uv run python .dev/eval-workspaces/exp-find-then-disprove/check_cases.py [--full] [<cases folder>]`.
   Exit code 0: every case passed. 1: one line per refusal. 2: wrong usage, or a list that
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_purity.py b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_purity.py
new file mode 100644
index 0000000000..504f12535e
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_purity.py
@@ -0,0 +1,52 @@
+"""The purity rule of the arm A modules, and the rule that no changed file names a model family (issue 1671, part 02)."""
+
+import ast
+import re
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parent.parent
+PURE = ["ftd/numbered_diff.py", "ftd/arm_a_prompt.py", "ftd/reply.py", "ftd/grade.py"]
+CHANGED = [*PURE, "ftd/difflines.py", "prompts/arm_a.txt", "LEFT-OUT-RULES.md", "README.md"]
+CHANGED += [f"tests/test_{name}.py" for name in ("numbered_diff", "arm_a_prompt", "reply", "grade", "arm_a_purity")]
+# Each name is built from two pieces, so that this file does not hold a name it searches for.
+PIECES = (("op", "us"), ("son", "net"), ("hai", "ku"), ("gl", "m"), ("fla", "sh"), ("emb", "er"), ("lu", "na"))
+NAMES = [first + second for first, second in PIECES]
+ALLOWED = ("re", "typing", "ftd")
+
+
+def read(path):
+    return (ROOT / path).read_text(encoding="utf-8")
+
+
+def impure(source):
+    """What breaks the purity rule in a module's source: an import outside `re`, `typing` and `ftd`, a call of `open`."""
+    found = []
+    for node in ast.walk(ast.parse(source)):
+        if isinstance(node, ast.Import):
+            found += [alias.name for alias in node.names if alias.name.split(".")[0] not in ALLOWED]
+        elif isinstance(node, ast.ImportFrom) and not node.level and node.module.split(".")[0] not in ALLOWED:
+            found.append(node.module)  # `from . import x` (a level above 0) stays inside the package
+        elif isinstance(node, ast.Call) and "open" in (getattr(node.func, "id", None), getattr(node.func, "attr", None)):
+            found.append("open()")
+    return found
+
+
+def named(text):
+    """The model-family names that stand in a text as a whole word, in either case."""
+    return sorted({word.lower() for word in re.findall(rf"\b(?:{'|'.join(NAMES)})\b", text, re.I)})
+
+
+@pytest.mark.parametrize("path", PURE)
+def test_an_arm_a_module_imports_only_re_typing_and_its_package_and_opens_no_file(path):
+    assert impure(read(path)) == []
+    assert impure(read(path) + "\nimport os\n") == ["os"]
+    assert impure(read(path) + "\nfrom pathlib import Path\nopen('x')\nPath('x').open()\n") == ["pathlib", "open()", "open()"]
+
+
+def test_no_file_of_this_part_names_a_model_family():
+    assert len(CHANGED) == 13 and len(NAMES) >= 6
+    assert {path: named(read(path)) for path in CHANGED} == dict.fromkeys(CHANGED, [])
+    assert named(read("ftd/grade.py") + f"\n# {NAMES[1].upper()}\n") == [NAMES[1]]
+    assert named(read("ftd/grade.py") + f"\n# a m{NAMES[5]} of the panel, a {NAMES[4]}light\n") == []
