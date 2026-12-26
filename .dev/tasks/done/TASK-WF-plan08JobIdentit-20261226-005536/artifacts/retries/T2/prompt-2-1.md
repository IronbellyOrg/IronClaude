ccba5a81e2fc932fa40c9007f8ddf827f978a0a9
Review one task for spec compliance.

Task brief: Task 2 of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/TASK-WF-plan08JobIdentit-20261226-005536.md: the whole section that starts at the heading '## Task 2:' and ends before '## Phase 3'. Read it in full. Its AC ids are T2.AC1 to T2.AC5, the five bullets under 'Acceptance criteria:' in order. Paths in the task that start with ./artifacts/ are relative to the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536 (the retries folder inside it stays forbidden). The checkout root is /home/coder/workspaces/worktrees/IronClaude/issue-1775. Line numbers in the task text are those of the script at the start sha.
Global constraints: The section '## Constraints' of the same plan file. Read it in full.
Start sha: ccba5a81e2fc932fa40c9007f8ddf827f978a0a9
Diff against the start snapshot: The complete output of git diff against the start sha for the one file this task touched, src/superclaude/hooks/scripts/launch-job-identity.sh, is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/t2-diff-2.patch (read it in full; the live file is /home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-job-identity.sh). The test file tests/hooks/test_launch_job_identity.py was changed by Task 1, already reviewed, and is not touched by this task. The untracked file this task wrote is ./artifacts/t2-tests.log in the package folder (run again after the fix); ./artifacts/t1-red.log is the Task 1 run it is compared with.
Codegraph context: index_state=fresh checked_at=2026-12-26T01:03:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1775 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1775. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (a shell script has no graph symbols): dependents of the script outside the diff are src/superclaude/hooks/hooks.json:160 (the launch line, unchanged), the plugin copy plugins/superclaude/hooks/scripts/launch-job-identity.sh (copied in Task 4, not in this task) and the tests that cut the Python text at the first here-document line (tests/hooks/test_launch_job_identity.py:1026 and :1124).
Delta diff from the previous reviewed tree (empty on the first review): 2c2
< index 752930a31..d2c197f06 100755
---
> index 752930a31..f2fdf0494 100755
14c14
< @@ -52,6 +54,35 @@ if ! command -v uv >/dev/null 2>&1; then
---
> @@ -52,6 +54,37 @@ if ! command -v uv >/dev/null 2>&1; then
21a22,23
> +    # The empty local TMOUT keeps an inherited read time limit from cutting
> +    # the input short.
23c25
< +        local LC_ALL=C piece left=1048577
---
> +        local LC_ALL=C TMOUT= piece left=1048577
50c52
< @@ -587,4 +618,7 @@ except (OSError, ValueError, IndexError, TypeError, RecursionError, AttributeErr
---
> @@ -587,4 +620,7 @@ except (OSError, ValueError, IndexError, TypeError, RecursionError, AttributeErr
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-job-identity.sh:66 anchor="No change may make a guard refuse less." chk=n,n,n,y family=read-timeout fix=add an empty local TMOUT on line 63 (`local LC_ALL=C TMOUT= piece left=1048577`) covers="No change may make a guard refuse less" first=A1 origin=unknown: bash's `read` obeys an inherited `TMOUT` variable (a read time limit in seconds). If it runs out, the loop keeps the partial piece, stops at lines 75-76 and passes cut-off input to Python with no message. Python returns 0 for input it cannot parse (lines 475-478), so a call that should be wrapped is let through unwrapped. The old script read to the end of the input.
Saved-probe re-check hit locations (may be empty): src/superclaude/hooks/scripts/launch-job-identity.sh:61, :64, :68, :88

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
