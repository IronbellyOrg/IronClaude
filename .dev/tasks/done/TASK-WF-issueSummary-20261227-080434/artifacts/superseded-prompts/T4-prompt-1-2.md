9ff968863146264fa01eba1043d8d3b3306688eb
Review one task for spec compliance.

Task brief: T4, the section "## Task 4: Connect the scan to the review" of /home/coder/workspaces/worktrees/IronClaude/issue-1854/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/TASK-WF-issueSummary-20261227-080434.md (lines 88-114), read it in full. AC ids T4.AC1 to T4.AC7 are its "Acceptance criteria" bullets in order (T4.AC7 is the "Start state" bullet).
Global constraints: the "## Constraints" section of the same plan file (lines 17-25). Added by the plan approval, in the words of the coordinator: "make git diff run with --no-ext-diff and --no-textconv so no other program starts. No local full test run; the hosted checks are the full gate." This replaces the full-suite run of T4.AC5.
Start sha: 9ff968863146264fa01eba1043d8d3b3306688eb
Diff against the start snapshot: .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/artifacts/review-t4.diff, plus the new file tests/commands/test_auggie_review_secret_scan_skill.py (read it in full), plus a one-word wording change in tests/commands/test_auggie_review_secret_scan.py's last line. Test summaries: artifacts/t4-test-1.md (the T4.AC4 command, 13006 passed) and artifacts/t4-test-2.md (rerun of tests/commands after a later one-sentence skill edit, 2451 passed). Live run record: artifacts/t4-live.md. Lint: make lint and make verify-sync passed (run by the orchestrator).
Delta diff from the previous reviewed tree (empty on the first review): in src/superclaude/skills/sc-auggie-review-protocol/SKILL.md, the "Output check", "Comparison" and "reviewed content is the numbered copies" bullets of the "Secret scan" section gained sentences; tests/commands/test_auggie_review_secret_scan_skill.py gained three needles. artifacts/review-t4.diff is refreshed; artifacts/t4-test-3.md (2454 passed).
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:114 chk=n,y,n,n family=inline-check-order: the output check is said to cover the inline comment files and to run before posting, but Wave 4 writes those files after the summary comment is posted, so followed in order they are posted unscanned.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:114,484-491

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

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt. Edit no file, and never print or copy any token or key value.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
