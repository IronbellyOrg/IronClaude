dcde61baae3b59a4be2bab779013f19e35bfa88d
Review one task for spec compliance.

Task brief: ## Task 2: Split the "Could not determine" section into two tables

Depends on: Task 1, and the owner's confirmation in chat of the wording choice (B1)

Wording not retained (B1): if the owner does not confirm the separate group, Tasks 2, 3 and 4 are skipped and Task 6 omits the group-size column (B1).

In `src/superclaude/cli/sweep/report.py`, change `_could_not_determine` (the only caller is the `SECTIONS` tuple) so rows whose `classification.notes` contain the missing-contract note are printed in a second table under the heading `### Settled workers with no contract read (N)`, with a one-line plain explanation that the worker has settled in Orca but no parsed contract was read, so it is not counted as finished and nothing is implied about safe closure. Match the note with a local literal in `report.py` next to `COULD_NOT_JOIN` (`report.py:40`), the same pattern that file already uses; the value must equal `NOTE_NO_CONTRACT` in `src/superclaude/cli/sweep/classify.py:87`. All other unknown rows stay in the first table, and the existing distinct-id line at the end covers both tables. Do not change `classify.py`, `models.py`, `to_json` or the JSON `summary` keys.

Acceptance criteria (ids Ti.ACk in order):
T2.AC1: A report with one unknown row carrying the missing-contract note and one without prints the first row only under the new `### Settled workers with no contract read` heading and the second only in the original table; a report with no such row prints no new heading.
T2.AC2: `shift brief` and the counts of the `could not determine` class are unchanged (the group is a subset of that class).
T2.AC3: `render` output for a result with no missing-contract rows is byte-identical to before for the `## Could not determine` section, so `tests/sweep/test_report.py::test_sp16_literal_is_printed_under_could_not_determine` still passes unchanged.

Global constraints: - Scope is the sweep subsystem only (`src/superclaude/cli/sweep/`, `tests/sweep/`, the sweep command and skill text). Do not build contract storage or retention; that is open issue 954.
- Do not reimplement the delivered fixes of PRs 937, 945 and 948 (paged worker list, demand-sized reads, relative contract paths, removed-worktree reason). Reuse their tests.
- Keep the eight class names in `src/superclaude/cli/sweep/models.py` (`CLASSES`) and the JSON `summary` key set unchanged: `tests/sweep/test_cli_contract.py` pins both exactly. A settled worker without a parsed contract stays classed "could not determine" and is never reported as finished.
- The sweep stays read-only. Keep the five-minute minimum between coordinator sweeps and no cleanup or retry from a label (WC-16).
- Accepted limitations FIN-F7 and D-01 on parent issue 534 and the 194 contracts accepted as lost on issue 766 stay out of scope.
- Edit `src/superclaude/` sources only, then run `make sync-dev`; never stage `.claude/` mirrors. Primitive text names installed paths, not `src/superclaude/...`.
Start sha: dcde61baae3b59a4be2bab779013f19e35bfa88d
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 05e5a45bf..f14c67d1c 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -38,6 +38,13 @@ WORKTREES_PS_LINE = (
     "worktree count is a lower bound]"
 )
 COULD_NOT_JOIN = "could not join Orca workers to transcripts (tab map empty or stale)"
+# Must equal ``classify.NOTE_NO_CONTRACT``.
+NO_CONTRACT = "no contract read for this row; finished needs a parsed contract"
+NO_CONTRACT_HEADING = "### Settled workers with no contract read ({n})"
+NO_CONTRACT_LINE = (
+    "These workers have settled in Orca but no parsed contract was read for them, so "
+    "they are not counted as finished and nothing here says it is safe to close them."
+)
 WC13_NOTE = "WC-13 violation, review"
 SP24_LINE = (
     "Stalled and fenced are not observed in Phase 1; a zero count does not mean "
@@ -331,8 +338,11 @@ def _could_not_determine(result: SweepResult, ctx: SweepContext) -> str:
     if not rows:
         out.append(NO_RECORDS)
         return "\n".join(out)
-    out.append(
-        _table(
+    unread = [r for r in rows if NO_CONTRACT in r.classification.notes]
+    others = [r for r in rows if NO_CONTRACT not in r.classification.notes]
+
+    def table(group: list[ClassifiedRow]) -> str:
+        return _table(
             ("ID", "Rule", "Evidence", "Notes"),
             [
                 (
@@ -341,12 +351,22 @@ def _could_not_determine(result: SweepResult, ctx: SweepContext) -> str:
                     r.classification.evidence,
                     "; ".join(r.classification.notes),
                 )
-                for r in rows
+                for r in group
             ],
         )
-    )
+
+    out.append(table(others) if others else NO_RECORDS)
     if any(COULD_NOT_JOIN in r.classification.notes for r in rows):
         out += ["", COULD_NOT_JOIN]
+    if unread:
+        out += [
+            "",
+            NO_CONTRACT_HEADING.format(n=len(unread)),
+            "",
+            NO_CONTRACT_LINE,
+            "",
+            table(unread),
+        ]
     out += ["", _distinct(r.row.row_id for r in rows)]
     return "\n".join(out)
 

Codegraph context: index_state: fresh, checked_at: 2026-12-01T21:33:31Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-590, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-590. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (the only reference to _could_not_determine is the SECTIONS tuple in the same file). Extras: ruff check passes; tests/sweep/test_report.py, test_cli_contract.py and test_classify.py: 341 passed before the one-line comment repair.

Delta diff from the previous reviewed tree (empty on the first review): Task 2 repair: one comment line reworded in src/superclaude/cli/sweep/report.py
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index c08d0908e..f14c67d1c 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -38,7 +38,7 @@ WORKTREES_PS_LINE = (
     "worktree count is a lower bound]"
 )
 COULD_NOT_JOIN = "could not join Orca workers to transcripts (tab map empty or stale)"
-# Must equal ``classify.NOTE_NO_CONTRACT``; a test pins that.
+# Must equal ``classify.NOTE_NO_CONTRACT``.
 NO_CONTRACT = "no contract read for this row; finished needs a parsed contract"
 NO_CONTRACT_HEADING = "### Settled workers with no contract read ({n})"
 NO_CONTRACT_LINE = (

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/sweep/report.py:41 anchor=src/superclaude/cli/sweep/report.py:41 "a test pins that" chk=n,y,n,n family=comment-claim fix=reword the comment so it makes no claim about a test until Task 3 adds one first=A1 origin=new: the comment says a test pins NO_CONTRACT equal to classify.NOTE_NO_CONTRACT but no test references report.NO_CONTRACT yet
Saved-probe re-check hit locations (may be empty): family comment-claim re-run: grep -n -F -e "a test pins" report.py -> no matches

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
