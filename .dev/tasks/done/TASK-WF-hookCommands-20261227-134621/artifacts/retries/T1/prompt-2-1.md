83ce48ba58114faf07a9e17b0467d01c69280320
Review one task for spec compliance.

Task brief: Task T1 of /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-hookCommands-20261227-134621/TASK-WF-hookCommands-20261227-134621.md (the section "Task 1: Put the rules in the rule file and build the command set of one hook at one commit", with its four acceptance criteria bullets, AC ids T1.AC1 to T1.AC4 in order).
Global constraints: the "## Constraints" section of the same plan file.
Start sha: 83ce48ba58114faf07a9e17b0467d01c69280320
Diff against the start snapshot: read /tmp/sc1672/t1.diff, and the changed files under /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/. The .dev/tasks files are the plan package, not part of the diff. Codegraph context: none; use Grep and Read only.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC1 at=.dev/eval-workspaces/exp-proof-checks/hook_replay/commands.py:17 anchor="a command naming the guarded program is taken however many ordinary ones there are" chk=y,n,n,n family=fence-length fix=match an opening fence of three or more backticks and close on the same run first=A1 origin=unknown: shell blocks opened with four backticks are never read (docs/testing/v6.4.0/user/D14-review-cli.md:255 and :298).
Saved-probe re-check hit locations (may be empty): docs/testing/v6.4.0/user/D14-review-cli.md:255, docs/testing/v6.4.0/user/D14-review-cli.md:298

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
