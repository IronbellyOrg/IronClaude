3ff0d2603f9b9308155b4f62fbdb5e11a8ddfcab
Review one task for spec compliance.

Task brief: 
## Task 3: Print the class median with at most two decimals

In LK, function `_headline` (line 1470), the class p50 branch (line 1484, the statement `hours, source = format_decimal(_dec(evaluated["active"]["p50"])), "class_p50"`) formats with `_show(_dec(evaluated["active"]["p50"]))` instead of `format_decimal`. `_show` (line 765) quantizes to two places, half up, and drops trailing zeros, so the headline and the `p50` shown by `_class_basis` (line 1264) print the same digits (5.079722 becomes `5.08`). The `Total:` branch above it keeps `format_decimal`, because the phase 2 rule is "equal to `Total:`" and the Total is an exact sum of worker pieces. Add no helper. Only `_apply` (line 1552) and `.dev/estimation/tools/launch_before_after.py:132` call `_headline`; neither changes, and that tool is not rerun.

Tests in `tests/skills/test_issue_estimate_apply.py`:
- Rename the test at line 1342 to `test_phase_3_with_a_non_integer_p50_prints_two_decimals` (T-20) and change its expectation from `- Effort estimate: 4.283611 hours` to `- Effort estimate: 4.28 hours`; the test body edits the p50 to 4.283611 and runs `_apply(env, 3)` with `adopted_arm="arm-a"`.
- Add `test_the_class_p50_headline_is_rounded_like_the_basis_line` (T-21), parametrized p50 `5.079722` to `5.08`, `6.736667` to `6.74`, `4.285` to `4.29`, `2.005` to `2.01`, `6` to `6`, `4.5` to `4.5`, phase 3, `adopted_arm="arm-a"`: the headline is `- Effort estimate: <expected> hours`, `result["headline"]["hours"] == <expected>` and `f"p50 {expected}" in result["basis"]`.
- Add `test_a_total_headline_is_never_rounded` (T-22): a thin class with worker pieces summing to `7.125` gives `- Effort estimate: 7.125 hours` and `- Total: 7.125 hours`.
- In `test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_shipped_constants` (line 739; the expected-value lines near 806 to 809) compute the expected value independently as `format(Decimal(str(p50)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP).normalize(), "f")` (import `ROUND_HALF_UP` from `decimal`) and assert `f"p50 {expected}" in basis` (T-23).

Acceptance criteria:
- T3.AC1: `uv run pytest tests/skills/test_issue_estimate_apply.py -v` passes; before the code change T-20 and the T-21 cases 5.079722, 6.736667, 4.285 and 2.005 fail (an unrounded headline), while T-22 and the T-21 cases 6 and 4.5 pass both before and after, because they pin behaviour the change keeps.
- T3.AC2: For every class of the shipped table the headline hours equal the `p50` printed in the `Estimate basis:` line.
- T3.AC3: The `Total:` branch still prints the exact sum (T-22), so no phase 2 test changed.

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: 3ff0d2603f9b9308155b4f62fbdb5e11a8ddfcab
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index 05551050a..9f1821f1e 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -1504,7 +1504,7 @@ def _headline(
         and not evaluated["thin"]
         and table["header"]["adopted_arm"] is not None
     ):
-        hours, source = format_decimal(_dec(evaluated["active"]["p50"])), "class_p50"
+        hours, source = _show(_dec(evaluated["active"]["p50"])), "class_p50"
     line = f"- Effort estimate: {hours} hours"
     text, hours_done = _set_line(text, _EFFORT_LINE, line)
     new_word = None
diff --git a/tests/skills/test_issue_estimate_apply.py b/tests/skills/test_issue_estimate_apply.py
index 87a3fe6d8..e6ac191b7 100644
--- a/tests/skills/test_issue_estimate_apply.py
+++ b/tests/skills/test_issue_estimate_apply.py
@@ -16,7 +16,7 @@ import re
 import shutil
 import subprocess
 import sys
-from decimal import Decimal
+from decimal import ROUND_HALF_UP, Decimal
 from pathlib import Path
 from types import SimpleNamespace
 
@@ -804,7 +804,13 @@ def test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_sh
                 if c["issue_type"] == row_type and c["complexity"] == word
             )
             entry = next(e for e in row["by_threshold"] if e["idle_seconds"] == idle)
-            p50 = el.format_decimal(Decimal(str(entry["active_hours"]["p50"])))
+            p50 = format(
+                Decimal(str(entry["active_hours"]["p50"]))
+                .quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
+                .normalize(),
+                "f",
+            )
+            assert f"p50 {p50}" in basis
             assert effort == f"- Effort estimate: {p50} hours"
             assert result["headline"]["source"] == "class_p50"
             assert result["headline"]["hours"] == p50
@@ -1486,7 +1492,7 @@ def test_phase_3_with_a_thin_class_falls_back_to_the_total(tmp_path):
     )
 
 
-def test_phase_3_with_a_non_integer_p50_prints_a_plain_decimal(tmp_path):
+def test_phase_3_with_a_non_integer_p50_prints_two_decimals(tmp_path):
     env = _write_env(tmp_path, adopted_arm="arm-a")
 
     def odd(data):
@@ -1497,8 +1503,50 @@ def test_phase_3_with_a_non_integer_p50_prints_a_plain_decimal(tmp_path):
     _apply(env, 3)
     assert (
         _line(env.summary.read_text(), "Effort estimate")
-        == "- Effort estimate: 4.283611 hours"
+        == "- Effort estimate: 4.28 hours"
+    )
+
+
+@pytest.mark.parametrize(
+    "p50,expected",
+    [
+        (5.079722, "5.08"),
+        (6.736667, "6.74"),
+        (4.285, "4.29"),
+        (2.005, "2.01"),
+        (6, "6"),
+        (4.5, "4.5"),
+    ],
+)
+def test_the_class_p50_headline_is_rounded_like_the_basis_line(
+    tmp_path, p50, expected
+):
+    env = _write_env(tmp_path, adopted_arm="arm-a")
+
+    def set_p50(data):
+        entry = data["families"][0]["classes"][1]["by_threshold"][1]
+        entry["active_hours"]["p50"] = p50
+
+    _edit_table(env, set_p50)
+    result = _apply(env, 3)
+    text = env.summary.read_text()
+    assert _line(text, "Effort estimate") == f"- Effort estimate: {expected} hours"
+    assert result["headline"]["hours"] == expected
+    assert f"p50 {expected}" in result["basis"]
+
+
+def test_a_total_headline_is_never_rounded(tmp_path):
+    env = _write_env(
+        tmp_path,
+        hours=(4.125, 3),
+        adopted_arm="arm-a",
+        summary=_summary_with_type("Feature"),
     )
+    result = _apply(env, 3)
+    text = env.summary.read_text()
+    assert result["headline"]["source"] == "total"
+    assert _line(text, "Effort estimate") == "- Effort estimate: 7.125 hours"
+    assert "- Total: 7.125 hours" in text
 
 
 def test_phase_3_with_the_owner_values_null_falls_back_to_the_total(tmp_path):


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep `\b_headline\b`, call sites read): `_headline` has two callers: `_apply` (estimate_lookup.py, in the touched file) and `.dev/estimation/tools/launch_before_after.py:132` (not in the touched set; Task 3 says it neither changes nor is rerun, and it only prints the hours string, which now has at most two decimals). `_show` is reused, not changed; its other uses are in `_class_basis` and the basis text. The `Total:` branch (`format_decimal(total)`) is unchanged.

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
