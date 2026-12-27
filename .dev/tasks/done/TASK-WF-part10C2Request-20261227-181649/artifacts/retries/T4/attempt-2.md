argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1671 diff --no-renames --patch-with-stat a5c37df2c2d1d85a2303dbe85acabb380a312e8b 098c497a51f55a84791c95df2922f63e27adbbaa -- ':(literal).dev/eval-workspaces/exp-find-then-disprove/README.md' ':(literal).dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md' ':(literal).dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=80 of=80 truncated=no
raw: .dev/evidence/TASK-WF-part10C2Request-20261227-181649/attempt-2-20261227T185337Z-17288af1.log sha256=17288af124d3b41f0138697cc549094e5c7b612b20c35b1ac6233206c3ae5af9 bytes=5689 lines=80 redactions=0
@@ raw 1-80 sha256=17288af124d3b41f0138697cc549094e5c7b612b20c35b1ac6233206c3ae5af9
 .../exp-find-then-disprove/LEFT-OUT-RULES.md       | 24 ++++++++++++++++++++++
 .../exp-find-then-disprove/README.md               |  6 ++++++
 .../exp-find-then-disprove/tests/test_rows.py      | 11 ++++++++++
 3 files changed, 41 insertions(+)

diff --git a/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md b/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
index 2eeedde622..82ecebe554 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
+++ b/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
@@ -190,3 +190,27 @@ Known limits:
 - The row in `models.jsonl` is written before the missing counter is judged, so it does not show that fault.
 - Closing a finished unit without a further call uses three private functions of the supervisor.
 - Each proxy start leaves one empty folder in the temporary directory.
+
+## The repeat rows
+
+These are the decisions P2 to P12 of the plan of part 10, second change. They are not owner rulings.
+
+- P2: a row lists, for each ask, the attempt the repeat used (the last one of an ask that was valid, unreadable or lost to the time limit). The tokens of every other attempt are summed in `invalid_attempt_tokens`, which is null when one counter is unknown.
+- P3: a failed repeat stores null results. Its findings are empty, except when the find reply was read and the disprove step then failed: the row keeps those findings with no ruling.
+- P4: `started` is the start time of the repeat's first call, so a row built again from finished calls is the same.
+- P5: two findings of one id are both kept; the later one gets the lowest free number.
+- P6: `claim_sha256` covers the claim text, a newline and the place.
+- P7: the claim, place and fix of each finding are saved in `findings/<case>-<arm>-r<repeat>.json` under the private study folder.
+- P8: the disprove step gets the acceptance criteria of the task brief.
+- P9: a disprove prompt that would hold an answer or a safety tag is refused and stops the run.
+- P10: each row function takes the reply identifiers already seen and returns those of its own calls.
+- P11: in today's review, the lines after a finding line belong to its claim, up to the next finding line, mark line or line of wrapped finding ids.
+- P12: the safety tag is removed from the claim and fix texts before they are hashed or saved.
+
+Known limits:
+
+- Removing the tag also cuts ordinary words of the same shape, such as `thread safety: no lock is held`.
+- A tag whose value is quoted or in angle brackets is not removed.
+- Closing text after the last finding of today's review becomes part of that claim.
+- Runs of spaces in a claim or fix are collapsed, also where there was no tag.
+- The criteria start at the first place the words `Acceptance criteria:` appear in the brief.
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/README.md b/.dev/eval-workspaces/exp-find-then-disprove/README.md
index 865d372b89..51824c27fd 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/README.md
+++ b/.dev/eval-workspaces/exp-find-then-disprove/README.md
@@ -62,6 +62,12 @@ then tries to disprove them.
     reply cannot be read, and returns the call entries with the reason when the step failed.
   - Its tests are `tests/test_calls.py`, `tests/test_run_call.py` and `tests/test_run_step.py`. They use
     a made-up process and proxy; no model is called.
+- The repeat rows, issue 1671, part 10, second change.
+  - `ftd/rows.py` builds the result row of one repeat of one case: `review_row` for today's review and
+    `disprove_row` for find, then disprove. It saves each finding's claim and fix in the private folder.
+    There is no command for it yet.
+  - Its tests are `tests/test_rows.py` and `tests/test_rows_review.py`. They use the same made-up process
+    and proxy; no model is called.
 - `ftd/casecheck.py` passes or refuses a saved case and the case list. Run it with
   `uv run python .dev/eval-workspaces/exp-find-then-disprove/check_cases.py [--full] [<cases folder>]`.
   Exit code 0: every case passed. 1: one line per refusal. 2: wrong usage, or a list that
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py
index e9d9e80ee4..bb70a90e08 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py
+++ b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py
@@ -5,6 +5,8 @@ import pytest
 from ftd import calls, formats, numbered_diff, passrule, robustness, rows
 from ftd.reply import parse_find, parse_review
 from sample import DIFF
+from test_arm_a_purity import named
+from test_arm_a_purity import read as source
 from test_calls import served
 from test_counts import ROOT, STUDY, Made, clean, planted
 from test_rows_review import BLOCKS, CLEAN, FINDING, build, case, results
@@ -258,3 +260,12 @@ def test_a_failed_disprove_step_keeps_the_protected_finding_for_its_label(tmp_pa
     assert "hush" in (tmp_path / "private/findings/c1-B-r1.json").read_text()
     with pytest.raises(robustness.NoVerdict, match="label: c1 F1.2"):
         scored(cases, made)
+
+
+def test_the_row_files_name_no_model_family_and_the_documents_name_them():
+    new = ["ftd/rows.py", "tests/test_rows.py", "tests/test_rows_review.py"]
+    changed = [*new, "README.md", "LEFT-OUT-RULES.md"]
+    assert {path: named(source(path)) for path in changed} == dict.fromkeys(changed, [])
+    assert [path for path in new if f"`{path}`" not in source("README.md")] == []
+    rules = source("LEFT-OUT-RULES.md").partition("## The repeat rows")[2]
+    assert [n for n in range(2, 13) if f"\n- P{n}: " not in rules] == []
