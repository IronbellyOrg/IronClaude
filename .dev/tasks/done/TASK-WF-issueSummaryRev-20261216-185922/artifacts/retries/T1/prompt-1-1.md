7decdeb6c3bb00a2ad5910e874edcb2152094be7
Review one task for spec compliance.

Task brief: Task 1 of the plan /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/TASK-WF-issueSummaryRev-20261216-185922.md (the section "## Task 1: Require the staged-file recheck line between the stage line and the commit line"; read that section in the file, it is the task text). AC ids: T1.AC1 = "The new test passes on the real `SKILL.md` and fails on a private copy from which only the recheck bullet (the line starting `- then run the same check again`) was removed, and also fails on a copy where that bullet is moved above the `git add` line. Both outputs and the exact mutations are in `./artifacts/t1-proof.log`." T1.AC2 = "The existing `test_check_runs_before_commit` still passes unchanged on the real source, and `uv run pytest tests/skills/test_release_prep_protocol.py -q` passes." T1.AC3 = "`uv run ruff check tests/skills/test_release_prep_protocol.py` passes." Task text: add `test_the_check_runs_again_after_staging_and_before_the_commit` to `tests/skills/test_release_prep_protocol.py`; it finds the first line holding a backtick then `git add ` and the first line holding a backtick then `git commit `, and requires a line strictly between them that holds `release_prep.py check` and the word `staged`. Reuse `TEXT` and the style of the neighbouring tests; add no helper framework. `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/ (files t1-proof.log and t1-extras.log).
Global constraints: Plan "## Constraints" section of the plan file named above (read it). In short: owner-gated work is not done; `CLAUDE.md` and `tests/core/test_project_claude_md_absolute_rules.py` stay out of the diff; new tests read only tracked files; no line cap or size check is added; the proof method uses a private `mktemp -d` copy, deletes nothing with `rm`, never edits the real tracked source for a proof; the work makes no commit, push or merge.
Start sha: 7decdeb6c3bb00a2ad5910e874edcb2152094be7
Diff against the start snapshot: Output of `git diff 7decdeb6c3bb00a2ad5910e874edcb2152094be7 -- tests/skills/test_release_prep_protocol.py` (the only product file touched; the untracked package files under .dev/tasks/ are the ledger and artifacts):
```
@@ -78,6 +78,15 @@ def test_check_runs_before_commit():
     assert check < stage < commit
 
 
+def test_the_check_runs_again_after_staging_and_before_the_commit():
+    # the first check runs before anything is staged, so only a second check can catch a stray staged path
+    lines = TEXT.splitlines()
+    stage = next(i for i, ln in enumerate(lines) if "`git add " in ln)
+    commit = next(i for i, ln in enumerate(lines) if "`git commit " in ln)
+    between = lines[stage + 1 : commit]
+    assert any("release_prep.py check" in ln and "staged" in ln for ln in between)
+
+
 def test_the_stage_line_names_the_five_paths_and_the_commit_line_the_fixed_title():
```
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
