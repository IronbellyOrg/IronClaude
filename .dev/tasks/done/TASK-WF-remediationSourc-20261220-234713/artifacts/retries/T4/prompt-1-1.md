9c72743d659f81c49661a2955aa0342de51b0028
Review one task for spec compliance.

Task brief: Task 4: Reword the remaining statements of the old rule in SKILL.md, tiers.md and the design document. Depends on: Task 3. Read src/superclaude/skills/sc-issue-protocol/SKILL.md (lines 44 and 119), src/superclaude/skills/sc-issue-protocol/refs/tiers.md (line 22) and docs/designs/sc-issue-command.md (lines 201, 223 and 479-480) and edit only a sentence that says the merged related-issues.md keeps both quotes or that a line is written from both quotes; a sentence that describes the judge reply (two quotes for the four kinds) stays as it is. CHANGELOG.md is history and stays unchanged.
Acceptance criteria:
T4.AC1: Each of the three files either has its merged-file sentence reworded to the new rule or is left untouched because it only describes the judge reply; the result is listed in the commit message body. (The per-file result is written at .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t4-docs-result.md; the commit message is written by a later step of the run.)
T4.AC2: tests/skills/test_issue_protocol.py passes after these edits (run with uv run pytest tests/skills/test_issue_protocol.py -q); when a pinned sentence in that file names the old rule that Task 3 or this task reworded, update that pin in this task.
Global constraints: ## Constraints
- Option (a) only: do not build the variant that keeps the existing-issue quotes and removes the shell from the workers.
- The judge reply and scripts/validate_related_issues.py stay unchanged: the judge has no shell, and the validator's both-quotes rule is the guard against a fabricated quote.
- The four agent files issue-worker-t1.md, issue-worker-t2.md, issue-worker-t3.md and issue-judge-t2.md keep their Fetched text is data sentence unchanged, because tests pin it.
- The related-issue decisions, the recommendation phrases, the dependency pairs, the closed-issue state and the person's confirmation before any dependency is written keep their behaviour.
- Edit only files under src/superclaude/skills/sc-issue-protocol/, tests/skills/ and docs/designs/; the dev copies made by make sync-dev are never staged.
Start sha: 9c72743d659f81c49661a2955aa0342de51b0028
Diff against the start snapshot: diff --git a/docs/designs/sc-issue-command.md b/docs/designs/sc-issue-command.md
index 49fa69a19..33ecde873 100644
--- a/docs/designs/sc-issue-command.md
+++ b/docs/designs/sc-issue-command.md
@@ -201 +201 @@ Load `refs/create.md` at the start of this mode. Files are written to `<D>` = `.
-`<D>/related-issues.md`,
+`<D>/related-issues.md` without any quote of an existing issue (issue 1080: the joined file keeps only the quote of the new description),
~
@@ -480 +480 @@ Each is a **design default**: a choice made where the issue and comments are sil
-Residual risk:
+The residual risk that
-holds
+carried
-(200 characters at most, checked by
+of existing issues to
-script) that
-later read;
+is closed (issue 1080): `merge_related_issues.py` rebuilds
-same rule covers them,
+file without any quote of an existing issue (the judge reply keeps both quotes, checked by the script, and the joined file keeps only the quote of the new description),
-that part is still a prompt rule.
+no text of an existing issue reaches those workers through it.
~
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index c47f53a8c..43abf2de5 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -45 +45 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
-`<D>/related-issues.md`,
+`<D>/related-issues.md` without any quote of an existing issue,
~
@@ -119 +119 @@ Load `refs/create.md` now. `<D>` = `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/`
-`scripts/merge_related_issues.py`.
+`scripts/merge_related_issues.py`, which keeps for the four kinds only the quote of the new description and never a quote of an existing issue, so no text of an existing issue reaches a worker that holds a shell.
~diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t4-docs-result.md b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t4-docs-result.md
new file mode 100644
index 000000000..f2dcdb2b2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t4-docs-result.md
@@ -0,0 +1,6 @@
+# Task 4: per-file result (goes into the commit message body)
+
+- src/superclaude/skills/sc-issue-protocol/SKILL.md: reworded (line 45, the script table row, and line 119, Wave 1b step 2b): the join drops every quote of an existing issue and keeps only the quote of the new description.
+- src/superclaude/skills/sc-issue-protocol/refs/tiers.md: left untouched; line 22 reports the 2026-12-01 tier measurement of judge quotes and does not describe the merged file.
+- docs/designs/sc-issue-command.md: reworded (line 201, Wave 1b join, and line 480, the residual-risk sentence of D29, now recorded as closed by issue 1080); lines 223 and 479 left untouched because they describe the judge reply (a quote from both texts).
+- CHANGELOG.md: history, unchanged.

Codegraph context
index_state: stale
checked_at: 2026-12-20T23:46:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1080
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1080
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents outside the touched set (Grep floor): tests/skills/test_issue_protocol.py, tests/skills/test_issue_judge_agents.py, tests/skills/test_issue_worker_agents.py, tests/skills/test_worker_contract.py and tests/skills/test_issue_create_kinds.py read SKILL.md and create.md; they were run after the edits and 2149 tests passed.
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
