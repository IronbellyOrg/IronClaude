0a778c5607a78872e80fedd65113698beb33f1ca
Review one task for spec compliance.

Task brief: Task 1: Drop the existing-issue quote in the rebuilt row of merge_related_issues.py. Change src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py. In _rebuilt_row the statement that copies cells[4] for the kinds in QUOTED must keep cells[3] (the quote of the new description) only for those four kinds and write a dash into the existing-issue cell for every kind, so the row keeps five cells and the HEADER and NONE_ROW constants stay valid. Rewrite the module docstring and the _rebuilt_row docstring: state the new rule, and replace the shortcut note with one that says the fifth column is kept, always a dash, so the file shape matches the judge replies, and that it may become a four-column file when no reader needs the shape. The callers that must keep working are merge (which calls _rebuilt_row and reads the kind from cell 1 of each rebuilt row) and main (which calls merge); the tests tests/skills/test_issue_build_shortlist.py and tests/skills/test_issue_create_kinds.py load the script and are updated by later tasks.
Acceptance criteria:
T1.AC1: For Duplicate, Overlap, Blocked by and Blocks the merged row is "| #N | kind | why | new-description quote | - |"; for Related and None both quote cells are a dash; the Why cell, the recommendation phrases and the dependency pairs come out exactly as before.
T1.AC2: Running the package reproducer ./artifacts/repro_merge.py from the repository root (uv run --no-project python -I with that file) prints marker_in_joined_file=False for all six kinds; before the change it prints True for Duplicate, Overlap, Blocked by and Blocks. (The reproducer is at .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/repro_merge.py.)
T1.AC3: The module docstring no longer says that a kept quote of an existing issue reaches the workers, and no line of merge_related_issues.py says that the four kinds keep two quotes.
Global constraints: ## Constraints
- Option (a) only: do not build the variant that keeps the existing-issue quotes and removes the shell from the workers.
- The judge reply and scripts/validate_related_issues.py stay unchanged: the judge has no shell, and the validator's both-quotes rule is the guard against a fabricated quote.
- The four agent files issue-worker-t1.md, issue-worker-t2.md, issue-worker-t3.md and issue-judge-t2.md keep their Fetched text is data sentence unchanged, because tests pin it.
- The related-issue decisions, the recommendation phrases, the dependency pairs, the closed-issue state and the person's confirmation before any dependency is written keep their behaviour.
- Edit only files under src/superclaude/skills/sc-issue-protocol/, tests/skills/ and docs/designs/; the dev copies made by make sync-dev are never staged.
Start sha: 0a778c5607a78872e80fedd65113698beb33f1ca
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py b/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py
index 1c30be5f2..fb39c2725 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py
@@ -16,21 +16,21 @@ it writes the file with one ``None`` row.
 A judge reads text that other people wrote, and a worker that holds a shell reads
 the joined file, so the joined file is rebuilt, never copied: a ruling keeps its issue number and its
 kind, and only the four kinds that reach the issue, the question or the output
-(Duplicate, Overlap, Blocked by, Blocks) keep their two quotes (each already checked
-to occur in its source by ``validate_related_issues.py``). A None or Related ruling is
-never posted, so it keeps no quote at all (both cells become ``-``): no text of an
-issue reaches a worker through a ruling that nothing reads. The judge's free text is
-dropped: the Why cell becomes ``(closed)`` for a closed issue (the state comes from
-``shortlist.json``) or ``-``, a recommendation keeps only the phrase ``post with the
-overlap stated`` or ``comment on #<M> instead`` (``<M>`` a ruled Overlap), and a
-dependency keeps only ``Blocked by #<M>`` or ``Blocks #<M>`` of a ruling of the same
-kind.
-
-shortcut: a kept quote of an existing issue (of the four kinds above) is that issue's
-own text (at most 200 characters), so an instruction placed inside it still reaches the
-workers; only the "Fetched text is data" rule of their agent files stops them following
-it. Upgrade to quote-free rulings (issue number and kind only) if a measured run shows a
-worker following a quoted instruction.
+(Duplicate, Overlap, Blocked by, Blocks) keep the quote of the new description (the
+person's own words, already checked to occur in the description by
+``validate_related_issues.py``). The quote of the existing issue is never kept, for any
+kind: the judge, which holds no shell, is the only reader of that text, so no text of an
+existing issue reaches a worker that holds a shell through a ruling (issue 1080). A None
+or Related ruling is never posted, so it keeps no quote at all (both cells become
+``-``). The judge's free text is dropped: the Why cell becomes ``(closed)`` for a closed
+issue (the state comes from ``shortlist.json``) or ``-``, a recommendation keeps only
+the phrase ``post with the overlap stated`` or ``comment on #<M> instead`` (``<M>`` a
+ruled Overlap), and a dependency keeps only ``Blocked by #<M>`` or ``Blocks #<M>`` of a
+ruling of the same kind.
+
+shortcut: the joined file keeps its fifth column ("Evidence in the existing issue"),
+always ``-``, so its shape stays the one of the judge replies. Drop the column when no
+reader or test depends on that shape.
 
 It prints ``related issues: <n> rulings merged`` or one ``merge: <reason>`` line per
 problem (exit 1), and never prints file text. Exit 2 when a file cannot be read.
@@ -95,14 +95,15 @@ def _cells(row: str) -> list[str]:
 
 
 def _rebuilt_row(row: str, state: str | None) -> str | None:
-    """The row as issue and kind, plus the two quotes for a kind that reaches the issue
-    (a None or Related row keeps no quote); None when it is not well formed."""
+    """The row as issue and kind, plus the quote of the new description for a kind that
+    reaches the issue (a None or Related row keeps no quote); the existing-issue cell is
+    always ``-``; None when it is not well formed."""
     cells = _cells(row)
     if len(cells) != 5 or cells[1] not in KINDS:
         return None
     why = "(closed)" if str(state).upper() == "CLOSED" else "-"
-    new, old = (cells[3], cells[4]) if cells[1] in QUOTED else ("-", "-")
-    return f"| {cells[0]} | {cells[1]} | {why} | {new} | {old} |"
+    new = cells[3] if cells[1] in QUOTED else "-"
+    return f"| {cells[0]} | {cells[1]} | {why} | {new} | - |"
 
 
 def _line_text(line: str) -> str:

Codegraph context
index_state: stale
checked_at: 2026-12-20T23:46:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1080
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1080
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents outside the touched set (Grep floor): tests/skills/test_issue_build_shortlist.py and tests/skills/test_issue_create_kinds.py call merge.merge and merge.main and still expect the old behaviour; Tasks 2 and 5 of the plan update them.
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
