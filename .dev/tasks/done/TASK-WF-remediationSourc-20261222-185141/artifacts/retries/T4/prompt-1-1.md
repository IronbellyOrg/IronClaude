eff86e0677cfd64debeca5c5e46d7a9200bb55b0
Review one task for spec compliance.

Task brief: T4 (Task 4: Add tests for line endings, a final unterminated record and a separated record). Package folder: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-185141/ (plan file TASK-WF-remediationSourc-20261222-185141.md, lines 66-75 hold Task 4; `./artifacts/` in the AC means that folder's artifacts/ subfolder).
Task text: In `tests/skills/test_issue_criteria.py`, add `test_append_replaces_a_crlf_record_run_after_the_block`, `test_append_handles_a_last_record_line_without_a_newline` and `test_a_record_separated_from_the_block_by_a_blank_line_is_kept`. The first writes a target with the old block followed by a header line and a record line ending in `\r\n`, appends a source that carries one valid record, and asserts the target ends with the new block, the header and exactly one copy of the carried record. The second writes a target whose last line is a record directly after the old block with no trailing newline, appends a source without records, and asserts the record is gone and the file passes `verify`. The third writes a target with a blank line between the old block and a record, appends a source without records, and asserts the record line is still there (a record that is not directly after the block is user text), documenting the narrower rule.
Acceptance criteria:
T4.AC1: The three tests exist and pass with `uv run pytest tests/skills/test_issue_criteria.py -v`; the output is saved to `./artifacts/t4-test.log`.
T4.AC2: A repeated append of a source with a record leaves one copy of the header and one copy of each record after the block (the idempotence the existing carry test relies on is still true for CRLF input).
T4.AC3: No product file is changed by this task.
Evidence available: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-185141/artifacts/t4-test.log` (59 passed).
Global constraints: ## Constraints (plan lines 17-21)
- The only product file changed is `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`; the only test file changed is `tests/skills/test_issue_criteria.py`. The development copy under `.claude/` is refreshed by `make sync-dev` and is never staged or edited by hand.
- `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, the record format and the JSON summary printed by `append` (`status`, `items`, `replaced`, and `handed_off` when a record is carried) stay unchanged.
- The tests run the real script through the `run(...)` helper of `tests/skills/test_issue_criteria.py` and build criteria files with its `_block(tmp_path)` helper, which gives three items with ids `REQ-899001` to `REQ-899003`.
Start sha: eff86e0677cfd64debeca5c5e46d7a9200bb55b0
Diff against the start snapshot: diff --git a/tests/skills/test_issue_criteria.py b/tests/skills/test_issue_criteria.py
index baaa31f64..1239ad019 100644
--- a/tests/skills/test_issue_criteria.py
+++ b/tests/skills/test_issue_criteria.py
@@ -454,6 +454,50 @@ def test_append_removes_the_record_run_after_each_replaced_block(tmp_path):
     assert target.read_text(encoding="utf-8") == f"before\n{block}middle\nafter\n"
 
 
+def test_append_replaces_a_crlf_record_run_after_the_block(tmp_path):
+    crit = _block(tmp_path)
+    block = crit.read_text(encoding="utf-8")
+    ids = re.findall(r"^- (REQ-\d+):", block, re.M)
+    good = f"Handed off to Acme/other-repo: {ids[0]} (split file /w/d/split.md)"
+    with crit.open("a", encoding="utf-8") as stream:
+        stream.write(f"{good}\n")
+    old = "Handed off to Acme/other-repo: REQ-899002 (split file /w/d/old.md)"
+    target = tmp_path / "design.md"
+    target.write_bytes(
+        f"before\n{block}{ic._HANDED_HEADER}\r\n{old}\r\n".encode("utf-8")
+    )
+    first = run("append", "--criteria", crit, "--to", target)
+    assert json.loads(first.stdout)["handed_off"] == 1
+    text = target.read_text(encoding="utf-8")
+    assert text.endswith(f"<!-- /sc:issue:criteria -->\n{ic._HANDED_HEADER}\n{good}\n")
+    assert text.count(ic._HANDED_HEADER) == 1 and old not in text
+    run("append", "--criteria", crit, "--to", target)
+    assert target.read_text(encoding="utf-8") == text
+
+
+def test_append_handles_a_last_record_line_without_a_newline(tmp_path):
+    crit = _block(tmp_path)  # a source with no handed-off records
+    block = crit.read_text(encoding="utf-8")
+    record = "Handed off to Acme/other-repo: REQ-899001 (split file /w/d/split.md)"
+    target = tmp_path / "design.md"
+    target.write_text(f"before\n{block}{record}", encoding="utf-8")
+    result = run("append", "--criteria", crit, "--to", target)
+    assert json.loads(result.stdout)["replaced"] == 1
+    assert target.read_text(encoding="utf-8") == f"before\n{block}"
+    assert run("verify", "--document", target).returncode == 0
+
+
+def test_a_record_separated_from_the_block_by_a_blank_line_is_kept(tmp_path):
+    crit = _block(tmp_path)  # a source with no handed-off records
+    block = crit.read_text(encoding="utf-8")
+    record = "Handed off to Acme/other-repo: REQ-899001 (split file /w/d/split.md)"
+    target = tmp_path / "design.md"
+    # a record that is not directly after the block is the author's text
+    target.write_text(f"before\n{block}\n{record}\n", encoding="utf-8")
+    run("append", "--criteria", crit, "--to", target)
+    assert target.read_text(encoding="utf-8") == f"before\n{block}\n{record}\n"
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
