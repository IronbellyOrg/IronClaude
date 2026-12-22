d2a0e3ea5f721f6814ca6eb8a9be31b7720f740d
Review one task for spec compliance.

Task brief: Task 3: Reword Wave 1b, Wave 4 and the question rule in create.md and the template. Change src/superclaude/skills/sc-issue-protocol/refs/create.md and src/superclaude/skills/sc-issue-protocol/templates/related-issues.md. In create.md Wave 1b (line 34) say that the merged file keeps, for a Duplicate, Overlap, Blocked by or Blocks ruling, only its number, kind, Why state and quote of the new description, and that the existing-issue quote stays in the judge reply only, because the judge holds no shell. In Wave 4 (line 80) write the "Overlaps #M: what is already covered" statement from the new-description quote of the ruling alone: the part of the new issue that #M already covers. In the contradiction prompt rule (line 109) say that the question names each Duplicate, Overlap, Blocked by and Blocks ruling by number, kind, open or closed state and the new-description quote, and nothing taken from the existing issue. In the template comment (line 8) describe the same join rule and keep the evidence rule of line 6, which the judge still follows. Dependents that must keep working: scripts/validate_related_issues.py (unchanged), the judge agent file issue-judge-t2.md (unchanged) and the pinned Wave 1b text in tests/skills/test_issue_protocol.py near line 2109 (checked by Task 5).
Acceptance criteria:
T3.AC1: A search of create.md and templates/related-issues.md for the words "two quotes" and "from the two quotes" finds no sentence that describes the merged file or the Overlap statement; the judge-level evidence rule still names both quotes.
T3.AC2: The Overlap statement rule names only the new description as its source, and the question rule names no text of the existing issue.
T3.AC3: The sentences about the rebuild, the recommendation phrases and the dependency confirmation (lines 34, 109) keep their other content.
Global constraints: ## Constraints
- Option (a) only: do not build the variant that keeps the existing-issue quotes and removes the shell from the workers.
- The judge reply and scripts/validate_related_issues.py stay unchanged: the judge has no shell, and the validator's both-quotes rule is the guard against a fabricated quote.
- The four agent files issue-worker-t1.md, issue-worker-t2.md, issue-worker-t3.md and issue-judge-t2.md keep their Fetched text is data sentence unchanged, because tests pin it.
- The related-issue decisions, the recommendation phrases, the dependency pairs, the closed-issue state and the person's confirmation before any dependency is written keep their behaviour.
- Edit only files under src/superclaude/skills/sc-issue-protocol/, tests/skills/ and docs/designs/; the dev copies made by make sync-dev are never staged.
Start sha: d2a0e3ea5f721f6814ca6eb8a9be31b7720f740d
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/create.md b/src/superclaude/skills/sc-issue-protocol/refs/create.md
index 547ac0b2b..8f770cb56 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/create.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/create.md
@@ -34 +34 @@ For every index part `<D>/index-<k>.txt`, spawn one screen with the job "related
-two quotes (each
+quote of the new description (the person's own words,
-its source);
+the description); the quote of the existing issue is never kept, for any kind, because the judge, which has no shell, is the only reader of that text (the saved `related-<g>.md` keeps it only for the check against a fabricated quote), so no text of an existing issue reaches a worker that holds a shell or the orchestrator;
-both of
-cells become `-`,
+cell becomes `-` too,
~
@@ -80 +80 @@ Mode selects feature or bug; depth selects simple or complex:
-<what is
+<the part of the new issue that #<M>
-covered>"
+covers>"
-two quotes
+quote
+the new description in its ruling alone: the merged file holds no text of the existing issue, so the line never repeats
-ruling)
+wording)
~
@@ -109 +109 @@ Choose the highest level whose trigger the issue meets.
-ruling,
+ruling (by issue number, kind, open or closed state and the quote of the new description, never a word of the existing issue),
~
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/related-issues.md b/src/superclaude/skills/sc-issue-protocol/templates/related-issues.md
index 8e4bcdc59..b740357b6 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/related-issues.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/related-issues.md
@@ -8 +8 @@ A closed candidate may be ruled Duplicate; say that it is closed in the Why cell
-the two quotes
+the quote of the new description
-none):
+none); the quote of the existing issue is read by the check script and never reaches the joined file, which workers that hold a shell read:
-dropped,
+dropped too,
~

Codegraph context
index_state: stale
checked_at: 2026-12-20T23:46:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1080
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1080
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents outside the touched set (Grep floor): tests/skills/test_issue_create_kinds.py (KIND_RULES needles), tests/skills/test_issue_protocol.py (Wave 1b pins), tests/skills/test_issue_create_question_scenarios.py (names every ruling) read create.md; the four test files were run after the edit and 535 tests passed. src/superclaude/skills/sc-issue-protocol/SKILL.md, refs/tiers.md and docs/designs/sc-issue-command.md describe the same flow and are handled by Task 4.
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
