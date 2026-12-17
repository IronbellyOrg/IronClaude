d030b2c18bde8f36f996507fe9a8e7c9578c2cff
Review one task for spec compliance.

Task brief: Task 6 of the plan /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/TASK-WF-issueSummaryRev-20261216-185922.md (the section "## Task 6: Complete the owner hand-off for the CLAUDE.md patch with the test pin and its new hash"; read that section in the file, it is the task text). AC ids: T6.AC1 = "The R-20 row and the new owner-step file both carry the old hash, the new hash (recomputed in this task; on 2026-12-16 the readers found `c2d2576872fcd877220616c7209d0c117d32ced673556ad6f8cb58432570f207` and `3daf2eb224c7f2a51a86fb4b84aa0bb830cf3f55447012244f6376c3b317a47b`), the pin file and line, and the words \"same step\"; the recomputation commands and their output are in `./artifacts/t6-hashes.log`." T6.AC2 = "The owner-step file states that the two pull-request-body copies are historical and unchanged, with the reason; `git diff --stat` and `git status --short` show no change to `CLAUDE.md`, to `tests/core/test_project_claude_md_absolute_rules.py`, to the patch itself or to the two body copies." `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/ (files t6-hashes.log and t6-checks.log). The edited files are under /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/: the R-20 row (line 33) of findings-ledger-snapshot.md was extended, and claudemd-promote.owner-step.md is a new file. Known addition beyond the plan's wording: while recomputing, the implementer found that applying only the patch also fails `test_claude_md_does_not_grow` (the size ceiling `_MAX_CLAUDE_MD_BYTES`, patched file 18664 bytes against a ceiling of 18563), so the hand-off also names that ceiling; judge whether that is true and whether it breaches any constraint.
Global constraints: Plan "## Constraints" section of the plan file named above (read it). In short: owner-gated work is not done (a hand-off text may be completed; the action it describes is not taken; `CLAUDE.md` and `tests/core/test_project_claude_md_absolute_rules.py` stay out of the diff); a ledger or hand-off edit keeps what the file already says honestly; a cited line number is checked against the live file; no line cap or size limit is added as a limit of this work; the work makes no commit, push or merge. Task 6 also says the row stays OWNER-GATED and still says no `CLAUDE.md` file is in any diff, and that the two pull-request body copies are left unchanged.
Start sha: d030b2c18bde8f36f996507fe9a8e7c9578c2cff
Diff against the start snapshot: Output of `git diff d030b2c18bde8f36f996507fe9a8e7c9578c2cff -- .dev/tasks/done/TASK-WF-review-20261215-052458/` (read it yourself; one tracked file changed on one line, the R-20 row) plus the full contents of the new untracked file claudemd-promote.owner-step.md. Verify the hashes and sizes yourself with the test file's own section rule on a private copy (do not edit the repository). Untracked package files under .dev/tasks/to-do/ are the ledger and artifacts.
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
