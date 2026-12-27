dd8382ae437198e7fa4b1a71373a3fb6cd5399db
Review one task for spec compliance.

Task brief: T3, the section "## Task 3: Add the superclaude secret-scan command" of /home/coder/workspaces/worktrees/IronClaude/issue-1854/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/TASK-WF-issueSummary-20261227-080434.md (lines 55-84), read it in full. AC ids T3.AC1 to T3.AC13 are its "Acceptance criteria" bullets in order.
Global constraints: the "## Constraints" section of the same plan file (lines 17-25). Added by the plan approval, in the words of the coordinator: "make git diff run with --no-ext-diff and --no-textconv so no other program starts. No local full test run; the hosted checks are the full gate."
Start sha: dd8382ae437198e7fa4b1a71373a3fb6cd5399db
Diff against the start snapshot: src/superclaude/cli/secret_scan.py (new, now with a first-call scan of the whole reviewed version), tests/commands/test_auggie_review_secret_scan_command.py (new), three lines at the end of src/superclaude/cli/main.py. Test summary: artifacts/t3-test-2.md (20 passed). Timing of a first call on this repository: 8 seconds.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F1.1 (a value found by a later call stayed unmasked in an earlier saved file); F1.2 (outputs reported clean for a folder it could not list); F1.3 (a work tree diff could start a filter program). Minor earlier findings, also claimed fixed: F1.4 to F1.7.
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
