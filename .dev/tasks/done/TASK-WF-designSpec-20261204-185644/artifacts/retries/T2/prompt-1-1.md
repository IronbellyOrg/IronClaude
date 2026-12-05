c8985c441737ae6b18513f40c6bf5926cba0786a
Review one task for spec compliance.

Task brief: 
## Task 2: Pin the form of the raised line and the phase 2 expectation

Depends on: Task 1

In `tests/skills/test_issue_estimate_apply.py`:
- Add `test_the_raised_line_has_the_form_the_brief_accepts` (T-10), a format test, not consumer coverage. Add `from superclaude.cli.issue_pipeline import brief` at the top of the file. Run a phase 3 apply on a summary whose route line is the raw string `r"- spec-route: design — has spec-route: design, a \1 and \g<word>"`. Assert the route line starts with `- spec-route: brainstorm — raised by the estimate: `, appears exactly once, the first word after `- spec-route:` (read with the test's own rule) is `brainstorm`, and `brief.build(1183, "spec", route=word)` returns without raising `brief.BriefRefused`. The docstring must say it proves the form of the line and that its word is one the brief accepts, not that the coordinator or a model reads it. `brief.build` and `ROUTES = ("design", "brainstorm")` are in `src/superclaude/cli/issue_pipeline/brief.py` (lines 25 and 139 to 176; any other route at stage `spec` raises `bad-route`).
- Update `test_phase_2_sets_the_total_and_a_complex_word` (T-11, line 1226; the assertion at line 1242): keep `text.count("- spec-route:") == 1` with the comment changed to `# one line: raised in place, never added`, and add the exact assertion that `_line(text, "spec-route")` equals the raised line for the fixture route `design - a reason`.

Acceptance criteria:
- T2.AC1: `uv run pytest tests/skills/test_issue_estimate_apply.py -v -k "raised_line or phase_2_sets_the_total"` passes.
- T2.AC2: The backslash text `\1 and \g<word>` appears unchanged inside the raised line (the substitution is a function, `_set_line` line 1319, so nothing is interpreted).
- T2.AC3: The new test's docstring states that it is a format test and not coverage of the model or coordinator that reads the line.

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: c8985c441737ae6b18513f40c6bf5926cba0786a
Diff against the start snapshot: 
diff --git a/tests/skills/test_issue_estimate_apply.py b/tests/skills/test_issue_estimate_apply.py
index 63abaaa26..87a3fe6d8 100644
--- a/tests/skills/test_issue_estimate_apply.py
+++ b/tests/skills/test_issue_estimate_apply.py
@@ -23,6 +23,7 @@ from types import SimpleNamespace
 import pytest
 
 from superclaude.cli.estimate import estimate_table
+from superclaude.cli.issue_pipeline import brief
 
 _REPO_ROOT = Path(__file__).resolve().parents[2]
 _SKILL = _REPO_ROOT / "src/superclaude/skills/sc-issue-protocol"
@@ -1239,7 +1240,8 @@ def test_phase_2_sets_the_total_and_a_complex_word(tmp_path):
     )
     assert "## Effort breakdown (worker estimate, not measured)" in text
     assert "not used for routing" not in text
-    assert text.count("- spec-route:") == 1  # never the lookup script's line
+    assert text.count("- spec-route:") == 1  # one line: raised in place, never added
+    assert _line(text, "spec-route") == _raised("design - a reason")
 
 
 @pytest.mark.parametrize(
@@ -1409,6 +1411,25 @@ def test_raise_route_is_a_pure_function():
     assert "\r" not in out
 
 
+def test_the_raised_line_has_the_form_the_brief_accepts(tmp_path):
+    """A format test, not consumer coverage.
+
+    It proves the form of the raised line and that its first word is one the brief
+    accepts. It does not prove that the coordinator or a model reads the line.
+    """
+    old = r"design — has spec-route: design, a \1 and \g<word>"
+    env = _write_env(
+        tmp_path, summary=_with_route(f"- spec-route: {old}"), word="complex"
+    )
+    _apply(env, 3)
+    line = _line(env.summary.read_text(), "spec-route")
+    assert line.startswith("- spec-route: brainstorm — raised by the estimate: ")
+    assert line == _raised(old)  # the backslash text is copied unchanged
+    word = re.match(r"- spec-route: ([A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)", line).group(1)
+    assert word == "brainstorm"
+    brief.build(1183, "spec", route=word)  # raises brief.BriefRefused otherwise
+
+
 def test_phase_3_without_an_adopted_arm_falls_back_to_the_total(tmp_path):
     env = _write_env(tmp_path)  # adopted_arm null, class Bug complex not thin
     result = _apply(env, 3)


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: this task changes only test code (tests/skills/test_issue_estimate_apply.py: one import, one new test, one assertion added to an existing test); no production symbol definition, signature or behaviour changed, so there are no dependents outside the touched set. `brief.build` and `ROUTES` in src/superclaude/cli/issue_pipeline/brief.py are read, not changed.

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
