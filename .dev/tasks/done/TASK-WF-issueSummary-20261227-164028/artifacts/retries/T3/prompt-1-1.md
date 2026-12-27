7cd8307be56f952d92362542666aa731b82e74de
Review one task for spec compliance.

Task brief: ## Task 3: Refuse a piece id that forges a headline line

In `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, `parse_piece` (line 360) accepts any token as piece id (`_TOKEN`, line 304), and `_piece_line` writes it at the start of a bullet, so the id `Complexity:` or `spec-route:brainstorm` creates a line that `_COMPLEXITY_LINE` or the spec-route pattern matches. Refuse a piece id that contains a colon, with a cause that names the line number. State that a piece id has no colon in the input grammar of that script's docstring (line 37) (M4).

Covers: REQ-1777002

Acceptance criteria:
- `parse_breakdown` reports invalid for the ids `Complexity:`, `spec-route:brainstorm` and `Type:` (M3); these tests (in `tests/skills/test_issue_estimate_lookup.py`) fail without the fix.
- Ids of the form used by `src/superclaude/agents/issue-estimator.md` (`p1`) stay valid.
- The `validate-breakdown` callers still pass: `tests/skills/test_issue_estimate_agent.py` and `tests/skills/test_issue_estimate_apply.py`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:360
- `uv run pytest tests/skills -q -k issue_estimate` passes.


AC ids in order:
T3.AC1: `parse_breakdown` reports invalid for the ids `Complexity:`, `spec-route:brainstorm` and `Type:` (M3); these tests (in `tests/skills/test_issue_estimate_lookup.py`) fail without the fix.
T3.AC2: Ids of the form used by `src/superclaude/agents/issue-estimator.md` (`p1`) stay valid.
T3.AC3: The `validate-breakdown` callers still pass: `tests/skills/test_issue_estimate_agent.py` and `tests/skills/test_issue_estimate_apply.py`.
T3.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:360
T3.AC5: `uv run pytest tests/skills -q -k issue_estimate` passes.
Global constraints: 

- This plan is Part 1 of 4 inside issue 1777, one pull request per part. The other parts are not implemented here and no follow-up issue is filed for them.
- Part 2, input checks: C-0797, C-0798, C-0799, C-0800, C-0801, C-0806, C-0813, C-0815.
- Part 3, per-script correctness: C-0802, C-0803, C-0804, C-0805, C-0807, C-0808, C-0809, C-0810, C-0812, C-0814, C-0816, C-0817, C-0818.
- Part 4, cross-script cleanup: C-0856, C-0857, C-0858, C-0859, C-0860.
- C-0811 is already fixed by PR 1835 (commit 19739c3ac8).
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Open pull request 2025 also edits `orca_worktree.py` near line 1019; keep the change there small.


Start sha: 7cd8307be56f952d92362542666aa731b82e74de
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index 9625640caa..580b0bef46 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -35,7 +35,8 @@ Input grammar (every other line, such as a heading or prose, is ignored):
     - <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>
     - Total: <hours> hours
 Fields are separated by ``|`` with optional spaces around it. ``<id>`` and
-``<kind>`` are non-empty tokens without ``|`` or spaces. ``<hours>`` is a
+``<kind>`` are non-empty tokens without ``|`` or spaces; ``<id>`` also has no
+``:``, so it cannot forge a ``- <label>:`` line of the summary. ``<hours>`` is a
 decimal number (digits, optionally one ``.`` and more digits) followed by the
 word ``hours``. The text is the rest of the line. A file holds exactly one
 ``Total`` line.
@@ -376,6 +377,8 @@ def parse_piece(line: str, number: int) -> tuple[dict | None, str | None]:
     piece_id, kind, hours_field, paths_field, text = fields
     if not _TOKEN.match(piece_id) or not _TOKEN.match(kind):
         return None, f"line {number}: piece id and kind must be non-empty tokens"
+    if ":" in piece_id:
+        return None, f"line {number}: a piece id must not contain ':'"
     hours, reason = parse_hours(hours_field)
     if hours is None:
         return None, (
diff --git a/tests/skills/test_issue_estimate_lookup.py b/tests/skills/test_issue_estimate_lookup.py
index 0736393365..34a62ff62f 100644
--- a/tests/skills/test_issue_estimate_lookup.py
+++ b/tests/skills/test_issue_estimate_lookup.py
@@ -253,6 +253,14 @@ def test_duplicated_id():
     assert result["cause"] == "duplicate piece id a1"
 
 
+@pytest.mark.parametrize("piece_id", ["Complexity:", "spec-route:brainstorm", "Type:"])
+def test_a_piece_id_that_forges_a_headline_line_is_refused(piece_id):
+    line = f"- {piece_id} | code | 1 hours | a.py | x"
+    result = _validate(_breakdown([line], "- Total: 1 hours"))
+    assert result["valid"] is False
+    assert result["cause"] == "line 4: a piece id must not contain ':'"
+
+
 def test_malformed_piece_line_is_a_result():
     result = _validate(_breakdown(["- a | code | 2 hours"], "- Total: 2 hours"))
     assert result["valid"] is False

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
