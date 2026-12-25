12b0b30f593014395e590a00c4087953ab0538ce
Review one task for spec compliance.

Task brief: Task 6 (ledger id T6) of the task plan /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-155530/TASK-WF-subIssue1855Part-20261225-155530.md, lines 125-142: read those lines there. Its AC ids are T6.AC1, T6.AC2 and so on: the bullets under its `Acceptance criteria:` line, in order.
Global constraints: the `## Constraints` section of the same task plan, lines 17-27: read those lines there.
Start sha: 12b0b30f593014395e590a00c4087953ab0538ce
Diff against the start snapshot: The task changed exactly one product file, /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/plan.md (untracked, so plain `git diff` does not show it). Against the start snapshot the hunks are: @@ -265 +265,128 @@ . Each hunk replaces one placeholder line `(written by a later task)` with new lines; the hunk header gives the new line range in the current file. Read those lines there; no other line of the file changed. To see the start version run `git show 12b0b30f593014395e590a00c4087953ab0538ce:.dev/eval-workspaces/exp-claim-preflight/plan.md` from /home/coder/workspaces/worktrees/IronClaude/issue-1673. The file the text is copied from is /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md (opening rule of its section 4 at line 63, part 4.1 lines 67-88, 4.2 lines 92-105, 4.3 lines 109-111, 4.4 line 115, 4.5 lines 119-121, 4.6 line 125, 5.2 lines 149-171, 5.3 constants line 181 and time rule line 183). Codegraph context: index_state: fresh; checked_at: 2026-12-25T16:01:32Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1673; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1673; call codegraph only when index_state: fresh, never to widen scope; the task changed no code symbol, so there are no dependents.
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
