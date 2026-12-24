06094ccfc2937e3ff408fded879913d68325794c
Review one task for spec compliance.

Task brief: ## Task 4: Escape the vertical bar in file names

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py`, change `render_block` (used by `merge_into_summary`, and so by every claim) to escape `|` in the path as it already does in the reason; `_cells` already turns `\|` back into `|`. Add a test to `tests/skills/test_issue_allowed_files.py`. Source: "Escape `|` when the table is written, with a test that writes and reads back such a path".

Acceptance criteria:
- A test writes an entry whose path holds `|` with `render_block` and reads the same path, category and reason back with `parse_list`; it fails without the change.
- `uv run pytest tests/skills/test_issue_allowed_files.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py:249

AC ids:
T4.AC1: A test writes an entry whose path holds `|` with `render_block` and reads the same path, category and reason back with `parse_list`; it fails without the change.
T4.AC2: `uv run pytest tests/skills/test_issue_allowed_files.py` passes.
T4.AC3: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py:249
Global constraints: - Change code, text and tests only. Run no model eval, no `eval_allowed_files.py run` without `--dry-run`, and no other paid model call.
- The study folder `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/` is read only: do not edit, re-lock or re-score anything in it. Its lock check failing after this change is expected.
- The three leftovers are in scope. Coordinator direction of 2026-12-24, word for word: "The three leftovers of issue 1616 are part of this work: do them without asking again. For the time limit of the list builder use 20 minutes (it took about 9 per issue in the test); on a timeout the claim goes on without the list and says so. The finished study of 1616 stays locked and unedited."
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`. Never edit or stage `.claude/`, never run `superclaude install` and never copy files into `~/.claude`.
- Do not change `src/superclaude/agents/issue-allowed-files.md` (its body is pinned by a hash) or `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md`.
Start sha: 06094ccfc2937e3ff408fded879913d68325794c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py
index 5e8efb181..98b532486 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py
@@ -144,7 +144,11 @@ def parse_list(text: str, root: str | os.PathLike[str] | None = None) -> list[En
 def render_block(entries: list[Entry]) -> str:
     """The marked block: heading, ``SCOPE_NOTE`` and the canonical table."""
     rows = [
-        "| " + " | ".join((e.path, e.category, e.reason.replace("|", "\\|"))) + " |"
+        "| "
+        + " | ".join(
+            (e.path.replace("|", "\\|"), e.category, e.reason.replace("|", "\\|"))
+        )
+        + " |"
         for e in entries
     ]
     lines = [
diff --git a/tests/skills/test_issue_allowed_files.py b/tests/skills/test_issue_allowed_files.py
index 8a66b5041..b211b82c2 100644
--- a/tests/skills/test_issue_allowed_files.py
+++ b/tests/skills/test_issue_allowed_files.py
@@ -209,6 +209,11 @@ def test_the_summary_after_append_holds_every_path_category_and_reason(tmp_path)
     assert [(e.path, e.category, e.reason) for e in iaf.parse_list(text)] == FIVE_ROWS
 
 
+def test_a_path_with_a_vertical_bar_is_read_back_from_the_written_block():
+    entry = iaf.Entry("src/a|b.py", "touched", "Holds a | bar.")
+    assert iaf.parse_list(iaf.render_block([entry])) == [entry]
+
+
 def test_append_replaces_an_existing_block_in_place(tmp_path):
     old = iaf.render_block([iaf.Entry("old.py", "touched", "Old.")])
     summary = f"# Head\n\n{old}\n## Tail\nkept text\n"

Codegraph context
index_state: stale
checked_at: 2026-12-24T19:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1694
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1694
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no dependent outside the touched files needs a change.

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
