71a5c28662e82fcb03d98f623553fb75e42e52f5
Review one task for spec compliance.

Task brief: T1 (Task 1: Add the failing regression test for a fenced example and an unrelated record). Package folder: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-185141/ (plan file TASK-WF-remediationSourc-20261222-185141.md, lines 25-34 hold Task 1; `./artifacts/` in the AC means that folder's artifacts/ subfolder).
Task text: In `tests/skills/test_issue_criteria.py`, after `test_a_block_inside_fenced_code_is_left_alone`, add a test named `test_append_keeps_a_fenced_handed_off_example_and_an_unrelated_record`. It builds a criteria file with `_block(tmp_path)` (a source with no handed-off records) and writes a target with no criteria block that holds a text fence containing the line `Handed off to Acme/other-repo: REQ-899001 (split file /w/d/split.md)`, a plain line `Handed off to Acme/x: REQ-899002 (split file /w/y.md)` outside any fence, and the fixed `Handed-off criteria (...)` header text taken from `ic._HANDED_HEADER`, placed once inside the fence. It runs `append`, asserts `replaced` is 0 and `handed_off` is absent from the summary, and asserts that all three lines are still in the target and the file still passes `verify`. Run the new test against the unfixed script and save the failing output to `./artifacts/t1-prefix.log`.
Acceptance criteria:
T1.AC1: The new test exists in `tests/skills/test_issue_criteria.py` and asserts that the fenced record line, the unrelated record line and the fenced header line survive an append whose source has no handed-off records.
T1.AC2: Run on the unfixed script, `uv run pytest tests/skills/test_issue_criteria.py -k fenced_handed_off_example -v` fails because those lines are missing, and the output is saved to `./artifacts/t1-prefix.log` (this is the proof for the criterion that the new test fails on today's code).
T1.AC3: Every other test in the file still passes on the unfixed script (evidence: `./artifacts/t1-others.log`).
Task order note: Task 3 (a later task) is the one that changes the script; Task 1 must not change it.
Global constraints: ## Constraints (plan lines 17-21)
- The only product file changed is `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`; the only test file changed is `tests/skills/test_issue_criteria.py`. The development copy under `.claude/` is refreshed by `make sync-dev` and is never staged or edited by hand.
- `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, the record format and the JSON summary printed by `append` (`status`, `items`, `replaced`, and `handed_off` when a record is carried) stay unchanged.
- The tests run the real script through the `run(...)` helper of `tests/skills/test_issue_criteria.py` and build criteria files with its `_block(tmp_path)` helper, which gives three items with ids `REQ-899001` to `REQ-899003`.
Start sha: 71a5c28662e82fcb03d98f623553fb75e42e52f5
Diff against the start snapshot: diff --git a/tests/skills/test_issue_criteria.py b/tests/skills/test_issue_criteria.py
index a5767ed81..014892838 100644
--- a/tests/skills/test_issue_criteria.py
+++ b/tests/skills/test_issue_criteria.py
@@ -399,6 +399,29 @@ def test_a_block_inside_fenced_code_is_left_alone(tmp_path):
     assert target.read_text(encoding="utf-8").count("<!-- sc:issue:criteria v1") == 2
 
 
+def test_append_keeps_a_fenced_handed_off_example_and_an_unrelated_record(tmp_path):
+    crit = _block(tmp_path)  # a source with no handed-off records
+    fenced = "Handed off to Acme/other-repo: REQ-899001 (split file /w/d/split.md)"
+    unrelated = "Handed off to Acme/x: REQ-899002 (split file /w/y.md)"
+    original = (
+        "# Design\n\n"
+        "```text\n"
+        f"{ic._HANDED_HEADER}\n"
+        f"{fenced}\n"
+        "```\n\n"
+        f"{unrelated}\n"
+    )
+    target = tmp_path / "design.md"
+    target.write_text(original, encoding="utf-8")
+    result = run("append", "--criteria", crit, "--to", target)
+    summary = json.loads(result.stdout)
+    assert summary["replaced"] == 0 and "handed_off" not in summary
+    text = target.read_text(encoding="utf-8")
+    assert text.startswith(original)
+    assert {ic._HANDED_HEADER, fenced, unrelated} <= set(text.splitlines())
+    assert run("verify", "--document", target).returncode == 0
+
+
 def test_append_refuses_a_criteria_file_with_a_wrong_items_hash(tmp_path):
     crit = _block(tmp_path)
     text = crit.read_text(encoding="utf-8")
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
