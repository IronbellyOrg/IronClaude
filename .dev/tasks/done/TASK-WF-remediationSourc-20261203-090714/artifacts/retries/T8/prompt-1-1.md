ffcc0c44f698d28990c2d5832f94d890246b37d1
Review one task for spec compliance.

Task brief: Task 8 (T8): Update the design document to the new behaviour. In docs/designs/sc-closeout.md update the sentences that prescribe the old behaviour. Line 279 (the definition of merged) says the union of one diff-tree per commit; change it to the net change, git diff-tree -r --no-renames --name-only of merge~K against the merge commit. Line 282 (the K rule) says the script retries with K equal to the commit count when the sets differ; change it to say the retry runs only when the K newest base commits carry the same author time and subject as the pull request's own newest K commits (read with git diff-tree -s), and that otherwise match stays differs. Lines 284 and 296 (the note that the rebase second try is untested and the rebase row of the table) get a matching correction. Line 332 (the reopen guard, which says a reopened event later than the comment) changes to at or after the comment, with one sentence that an equal second counts and escalates without writing. Keep the match= vocabulary and the merge_differs rule as they are.
Acceptance criteria:
- T8.AC1: grep of docs/designs/sc-closeout.md shows no remaining sentence that says the second try uses the union of the K newest commits or that a reopen must be later than the comment.
- T8.AC2: make lint passes and make verify-sync passes; save the summary to ./artifacts/t8-green.log.
- T8.AC3: uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v still passes.
Global constraints: Scope: only the files named in the tasks (the two closeout scripts under src/superclaude/skills/sc-closeout-protocol/scripts/, their byte-identical copies under plugins/superclaude/skills/sc-closeout-protocol/scripts/, docs/designs/sc-closeout.md, tests/skills/test_closeout_protocol.py). Out of scope, stated by issue 1120: the per-finding reconciliation of issue 674, evidence caps and evidence-policy decisions. The match= values stay same, differs and unchecked. A differs result keeps escalating with why=merge_differs and writing nothing. Python commands use uv run. Never stage anything under .claude/ and never use git add -f on a .claude path. Task evidence goes under ./artifacts/ in this package (package-relative). No em dash or en dash in new text.
Start sha: ffcc0c44f698d28990c2d5832f94d890246b37d1
Diff against the start snapshot: The diff is the file /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-090714/artifacts/diffs/T8-r1-1.diff (Read it; it is `git diff ffcc0c44f698d28990c2d5832f94d890246b37d1 -- docs/designs/sc-closeout.md`, the only file this task changed; several lines of the document are very long, so read the diff, then check the live file with Grep -o). The saved lint, verify-sync and test summary named by AC2 and AC3 is /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-090714/artifacts/t8-green.log. The scripts the document describes are /home/coder/workspaces/worktrees/IronClaude/issue-1120/src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh and settle.sh (already changed by Tasks 5 and 6); judge whether the new document text states what those scripts now do.
Beyond the five lines named in the brief (279, 282, 284, 296, 332), the implementer also changed three more places that said the reopen must be after the note or comment (lines 77, 429 and 617 of the document: "at or after the note", "at or after the note", "at or after the marker comment (the same second counts)"), so the document does not contradict itself. Judge whether that is within the brief's intent (T8.AC1 asks that no sentence say a reopen must be later than the comment).
Codegraph context: index_state: error; checked_at: 2026-12-03T09:14:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1120; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1120. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the document is not read by any code; docs/designs/sc-closeout.md is cited by the scripts' comments only by name.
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
