3c5656459e099844b4e7e8a64a5b31e6942a00e9
Review one task for spec compliance.

Task brief: Task 3 (ledger id T3) of the task plan /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-155530/TASK-WF-subIssue1855Part-20261225-155530.md, lines 68-86: read those lines there. Its AC ids are T3.AC1, T3.AC2 and so on: the bullets under its `Acceptance criteria:` line, in order.
Global constraints: the `## Constraints` section of the same task plan, lines 17-27: read those lines there.
Start sha: 3c5656459e099844b4e7e8a64a5b31e6942a00e9
Diff against the start snapshot: The task changed exactly one product file, /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/plan.md (untracked, so plain `git diff` does not show it). Against the start snapshot there are three hunks, each replacing one placeholder line `(written by a later task)`: `@@ -116 +116,18 @@` (under `### 2.6 Readers and labels`, now lines 116-133), `@@ -138 +155,16 @@` (under `## 3. Wasted start and good start`, now lines 155-170) and `@@ -142 +174,21 @@` (under `## 4. Cases, seed, dates and reader models`, now lines 174-194). Read those lines there; no other line of the file changed. To see the start version run `git show 3c5656459e099844b4e7e8a64a5b31e6942a00e9:.dev/eval-workspaces/exp-claim-preflight/plan.md` from /home/coder/workspaces/worktrees/IronClaude/issue-1673. The file the text is copied from is /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md (part 2.6 is its lines 114-134, section 3 its lines 156-174, section 4 its lines 176-194). Codegraph context: index_state: fresh; checked_at: 2026-12-25T16:01:32Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1673; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1673; call codegraph only when index_state: fresh, never to widen scope; the task changed no code symbol, so there are no dependents.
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
