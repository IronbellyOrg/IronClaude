ae4527ad0993f0ae0620855d46651a03c3330529
Review one task for spec compliance.

Task brief: Task 9 of the plan /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/TASK-WF-issueSummaryRev-20261216-185922.md (the section "## Task 9: Correct the post-release ledger wording, refresh its citations and record the reader notes"; read that section in the file, it is the task text with its list of leads). AC ids: T9.AC1 = "Each edit above is present, each new or changed citation matches the live file, and the commands used to re-find them are listed in `./artifacts/t9-citations.log`." T9.AC2 = "`uv run pytest tests/docs/test_post_release_docs.py -q` passes, and no row's status changes." `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/ (file t9-citations.log; the checker files it names are in /tmp/t9chk/ and may be read and re-run). The edited files are /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/issue-1386/findings-ledger.md and extra-rows.md in the same folder. Do your own audit on the live repository, independent of the log: count lines only at newlines (grep -n, awk NR, sed -n; never a Unicode-aware line splitter); check every item of the plan section's list (B1, M1, N7, the stale citations, the guard marks for three tests, the reader notes for M7, M8 and N2, and the dated line under the header sentence about line numbers); re-read each new or changed citation against the live file; check the facts the new text states (the live N7 branch with `git ls-remote origin refs/heads/clayphi/release-post-release-update`, the length of the long line of SKILL.md, what the command test reads); check that the text `.dev/issues/1386/` does not appear in either file; and run the docs test.
Global constraints: Plan "## Constraints" section of the plan file named above (read it). In short: owner-gated work is not done; editing other owners' design files or issue bodies is out of scope; a ledger edit keeps what the file already says honestly (a historical account stays, labelled as historical; a limit the file already states stays stated); a cited line number is checked against the live file before it is written; no line cap or size limit is added; the work makes no commit, push or merge. Task 9 also says edit those two files only and do not write the text `.dev/issues/1386/` in either.
Start sha: ae4527ad0993f0ae0620855d46651a03c3330529
Diff against the start snapshot: Output of `git diff ae4527ad0993f0ae0620855d46651a03c3330529 -- .dev/tasks/done/TASK-WF-review-20261215-062601/` (read it yourself; two tracked files changed: the header paragraph and eight rows of findings-ledger.md, and one citation of extra-rows.md). Note: files created by earlier tasks and still untracked show as deleted when diffed against the snapshot tree; ignore that, it is not part of this task. Untracked package files under .dev/tasks/to-do/ are the ledger and artifacts.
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
