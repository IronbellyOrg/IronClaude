c2ff4955f78b11d3ae58c854e397f91327a405a3
Review one task for spec compliance.

Task brief: Task 3: Add caller tests for finding selection and review-thread reporting on the Security Review layout.
Depends on: Task 1.
Edit `tests/pr_submit/test_codex_reviews.py`, in the Codex gate-state section near `test_pr336_shape_has_three_p2_findings`. Using the `findings336` fixture, replace the root body of one of the three Codex-authored threads (any one of them may be the one edited; `findings336["threads"][i]["comments"]["nodes"][0]["body"]`, the author login is `CODEX`) with the P1 security-layout body from Task 2, leaving the other two Codex threads as they are. Assert `classify_codex(findings336, CONTRACT) == "findings"`, that `codex_finding_comments(findings336, CONTRACT)` returns the changed root with `codex_priority == "P1"` and `severity_hint == "high"` while the other two keep `("P2", "medium")`, and that `route(remap_severity(finding_from_comment(root)))` for the changed root is `--depth deep --fix`. Then call `list_review_threads(findings336, CONTRACT)` (exported from `superclaude.pr_submit`; no test in `tests/` calls it today) and assert the row for the changed thread has `priority == "P1"` and `severity == "High"` while the other two rows with reviewer "codex" have `priority == "P2"` and `severity == "Medium"`, and the 4 Augment rows (7 rows in all) keep `priority is None` and `severity == "Medium"`. Import `list_review_threads` in the existing import block of the file.
Acceptance criteria:
T3.AC1: `_codex_selection` through `codex_finding_comments`, and `list_review_threads`, are both exercised on a Security Review body and both report the P1 priority and its High severity, so a regression in either caller of `parse_codex_priority` fails a test.
T3.AC2: The two unchanged Codex threads still report priority `"P2"`, hint `"medium"` and severity Medium, and the 4 Augment rows from `list_review_threads` keep priority None and severity Medium.
T3.AC3: `uv run pytest tests/pr_submit/test_codex_reviews.py -q` passes, then `uv run pytest tests/pr_submit -q` passes in full (no other reviewer's grading changes), and `uv run ruff check tests/pr_submit/test_codex_reviews.py` passes.
Global constraints: - Only the Codex badge reader changes. `codex_severity_hint`, the `_CODEX_HINTS` table, `src/superclaude/pr_submit/severity_router.py`, the merge guard and the package exports in `src/superclaude/pr_submit/__init__.py` stay as they are, and `parse_codex_priority` keeps its signature `parse_codex_priority(body: Any) -> str | None`.
- `src/superclaude/pr_submit/reviewers.py` holds no shell or version-control command tokens (its module docstring says so); added code and comments follow that.
- No unrestricted search of the whole comment body for a badge is added: the badge must be the leading construct of its line.
- Edit only the repo-relative paths named by each task; copies under `.claude/` are not edited.
Start sha: c2ff4955f78b11d3ae58c854e397f91327a405a3
Diff against the start snapshot: Output of `git diff c2ff4955f78b11d3ae58c854e397f91327a405a3 -- tests/pr_submit/test_codex_reviews.py` (the one product file the task touched; the Task 1 and Task 2 changes are already in the start snapshot). The live file is `/home/coder/workspaces/worktrees/IronClaude/issue-1327/tests/pr_submit/test_codex_reviews.py`, which you may Read.

```
@@ -36,2 +36,3 @@ from superclaude.pr_submit import (
     has_augment_activity,
+    list_review_threads,
     merge_wait,
@@ -253,2 +254,47 @@ def test_pr336_shape_has_three_p2_findings(findings336):
 
+def test_security_layout_p1_reaches_both_callers_of_the_parser(findings336):
+    # Any one of the three Codex threads can carry the Security Review layout.
+    changed = next(
+        t
+        for t in findings336["threads"]
+        if t["comments"]["nodes"][0]["author"]["login"] == CODEX
+    )["comments"]["nodes"][0]
+    changed["body"] = security_body(security_badge_line("P1", "P1"))
+    changed_id = changed["databaseId"]
+
+    assert classify_codex(findings336, CONTRACT) == "findings"
+    roots = {
+        finding_from_comment(r).comment_id: r
+        for r in codex_finding_comments(findings336, CONTRACT)
+    }
+    assert len(roots) == 3
+    root = roots[changed_id]
+    assert (root["codex_priority"], root["severity_hint"]) == ("P1", "high")
+    assert {
+        (r["codex_priority"], r["severity_hint"])
+        for comment_id, r in roots.items()
+        if comment_id != changed_id
+    } == {("P2", "medium")}
+    assert route(remap_severity(finding_from_comment(root))) == "--depth deep --fix"
+
+    rows = list_review_threads(findings336, CONTRACT)
+    assert len(rows) == 7
+    by_comment = {row["comment_id"]: row for row in rows}
+    assert (by_comment[changed_id]["priority"], by_comment[changed_id]["severity"]) == (
+        "P1",
+        "High",
+    )
+    other_codex = [
+        row
+        for row in rows
+        if row["reviewer"] == "codex" and row["comment_id"] != changed_id
+    ]
+    assert [(row["priority"], row["severity"]) for row in other_codex] == [
+        ("P2", "Medium")
+    ] * 2
+    augment = [row for row in rows if row["reviewer"] == "augment"]
+    assert len(augment) == 4
+    assert {(row["priority"], row["severity"]) for row in augment} == {(None, "Medium")}
+
+
 def test_resolved_codex_threads_with_review_on_head_are_clean(findings336):
```

Task-owned evidence files (new, untracked, in the package; Read them by path):
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t3_fail_before.py (a read-only script that runs the new test with the earlier first-line rule patched into `superclaude.pr_submit.reviewers`, and prints the `list_review_threads` row of the changed thread under each rule)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t3-fail-before.log (its output)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t3-test.log (`81 passed` for tests/pr_submit/test_codex_reviews.py)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t3-full-test.log (`2727 passed, 1 skipped, 6 xfailed` for tests/pr_submit)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t3-lint.log (ruff check and ruff format --check output)

Codegraph context
index_state: fresh
checked_at: 2026-12-20T22:53:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1327
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1327
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Dependents: this task changes only test code; no production symbol changed, so Q2b found no dependents to list.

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
