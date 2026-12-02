34c5f55125f5f0dfc80c35016ce5a1005b4e0fad
Review one task for spec compliance.

Task brief: ## Task 5: Correct gaps 1, 4, 5, 6 and 7 for the contract, claim and CLI text that changed
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md, lines 92 to 104 (the heading above to the line before the next heading); read it there. Writes: `gap-1`, `gap-4`, `gap-5`, `gap-6`, `gap-7`, `gap-16` (MC-01), `simplification` (the rows for gaps 1 and 7 and the gap 7 summary line only), `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T5.AC1: Each of gaps 1, 4, 5, 6 and 7 has either a correction with a read at pin 2 (path and line) or a `no change` record naming the moved paths it was checked against.
T5.AC2: Any entry that changed has a roll-up equal to the mechanical roll-up of its claim rows.
T5.AC3: Rows 1a to 1d and 7a to 7j and the gap 7 summary line agree with the `simplification` fields of gaps 1 and 7, and the rows of gaps 2 and 3 are byte-equal to before.
T5.AC4: Every section other than the five gap sections, `gap-16`, `simplification` and `register` is byte-equal to its previous hash line.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 32 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: 34c5f55125f5f0dfc80c35016ce5a1005b4e0fad
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/review-inputs/T5-diff-1-1.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761 A = .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts. Rows of A/evidence-moved.md and the rows named in A/open-findings-t2.md (F9.1) are UNVERIFIED leads; do not accept a claim only because it appears there. Pin 2 is 6cc2e8291258e25d6fce531a72137ee8a7b0002e: read pin 2 text with git show and git grep -n, check every quoted fragment, line number and pull request credit (git blame at the pin) yourself. For AC checks of byte-equality run bash A/section-hashes.sh on the draft and compare with the D<n> lines of A/draft-hashes.txt (the label of this task's own line and the line before it). Also check that each pull request credit follows one pull request per clause, that each GitHub fact carries its register row, that every register row and claim-table row the diff changes has the cell count of its own table header (count pipes after removing each backslash-pipe), and that every negative or search statement the diff adds says command, scope, whole-word or substring, limit, count, total and read time (plan Constraints, defect check (b)).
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
