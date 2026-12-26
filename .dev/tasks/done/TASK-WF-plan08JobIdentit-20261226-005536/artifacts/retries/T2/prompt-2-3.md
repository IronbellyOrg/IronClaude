ccba5a81e2fc932fa40c9007f8ddf827f978a0a9
Review one task for spec compliance.

Task brief: Task 2 of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/TASK-WF-plan08JobIdentit-20261226-005536.md: the whole section that starts at the heading '## Task 2:' and ends before '## Phase 3'. Read it in full. Its AC ids are T2.AC1 to T2.AC5, the five bullets under 'Acceptance criteria:' in order. Paths in the task that start with ./artifacts/ are relative to the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536 (the retries folder inside it stays forbidden). The checkout root is /home/coder/workspaces/worktrees/IronClaude/issue-1775. Line numbers in the task text are those of the script at the start sha. Explicit task instruction added after the plan: the coordinator's order in /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/t2-coordinator-order.md (read it in full). It orders one more fix of this task with four conditions and two more tests, added at the end of tests/hooks/test_launch_job_identity.py (the two functions whose names start with test_p08_input_); where that order and the plan text about adding tests only in Task 1 differ, the order is the later instruction.
Global constraints: The section '## Constraints' of the same plan file. Read it in full.
Start sha: ccba5a81e2fc932fa40c9007f8ddf827f978a0a9
Diff against the start snapshot: The complete output of git diff against the start sha for src/superclaude/hooks/scripts/launch-job-identity.sh is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/t2-diff-4.patch (read it in full; the live file is /home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-job-identity.sh). The test file tests/hooks/test_launch_job_identity.py was changed by Task 1 (already reviewed) up to the line that reads 'assert not (job.root / "requests").exists()' at the end of test_p08_missing_uv_over_the_read_limit_still_blocks; everything after that line is new in this task (read it in the live file). Untracked files this task wrote, in the package folder: ./artifacts/t2-fix-red.log (the two new tests run before the fix), ./artifacts/t2-tests-2.log (the whole test file run after the fix), ./artifacts/t2-coordinator-order.md; ./artifacts/t1-red.log is the Task 1 run it is compared with.
Codegraph context: index_state=fresh checked_at=2026-12-26T01:03:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1775 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1775. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (a shell script has no graph symbols): dependents of the script outside the diff are src/superclaude/hooks/hooks.json:160 (the launch line, unchanged), the plugin copy plugins/superclaude/hooks/scripts/launch-job-identity.sh (copied in Task 4, not in this task) and the tests that cut the Python text at the first here-document line (tests/hooks/test_launch_job_identity.py:1026 and :1124).
Delta diff from the previous reviewed tree (empty on the first review): 2c2
< index 752930a31..f184e93bc 100755
---
> index 752930a31..313c48c3c 100755
5c5
< @@ -17,6 +17,8 @@
---
> @@ -17,6 +17,9 @@
9,10c9,11
< +# With UV present, hook mode reads its input once (at most the 1048577 bytes
< +# the Python code reads) and passes exactly those bytes on to it.
---
> +# With UV present and an input that waits for data, hook mode reads its input
> +# once (at most the 1048577 bytes the Python code reads) and passes exactly
> +# those bytes on to it; any other input goes to the Python code untouched.
14c15
< @@ -52,6 +54,40 @@ if ! command -v uv >/dev/null 2>&1; then
---
> @@ -52,6 +55,55 @@ if ! command -v uv >/dev/null 2>&1; then
46a48,58
> +    # A read on input that does not wait for data fails at once and loses
> +    # bytes. So the input is read here only when the flags of standard input
> +    # can be read and show that it waits; otherwise nothing is read and the
> +    # Python start gets standard input untouched.
> +    launch_hook_waits() {
> +        local TMOUT= key value flags=
> +        while read -r -u 3 key value; do
> +            [[ $key == flags: ]] && flags=$value
> +        done 3</proc/self/fdinfo/0
> +        [[ $flags =~ ^[0-7]+$ ]] && (( (8#$flags & 04000) == 0 ))
> +    } 2>/dev/null
50c62,66
< +    launch_hook_read
---
> +    launch_hook_kept=
> +    if launch_hook_waits; then
> +        launch_hook_read
> +        launch_hook_kept=1
> +    fi
55c71
< @@ -587,4 +623,7 @@ except (OSError, ValueError, IndexError, TypeError, RecursionError, AttributeErr
---
> @@ -587,4 +639,7 @@ except (OSError, ValueError, IndexError, TypeError, RecursionError, AttributeErr
59c75
< +if [[ $# == 0 || ( $# == 1 && $1 == hook ) ]]; then
---
> +if [[ ( $# == 0 || ( $# == 1 && $1 == hook ) ) && -n $launch_hook_kept ]]; then
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-job-identity.sh:66 anchor="No change may make a guard refuse less." chk=n,n,n,y family=read-timeout fix=add an empty local TMOUT on line 63 (`local LC_ALL=C TMOUT= piece left=1048577`) covers="No change may make a guard refuse less" first=A1 origin=unknown: bash's `read` obeys an inherited `TMOUT` variable (a read time limit in seconds). If it runs out, the loop keeps the partial piece, stops at lines 75-76 and passes cut-off input to Python with no message. Python returns 0 for input it cannot parse (lines 475-478), so a call that should be wrapped is let through unwrapped. The old script read to the end of the input.
F2.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-job-identity.sh:86 anchor="No change may make a guard refuse less." chk=n,n,n,y family=inherited-env fix=add `set +a` inside the hook branch before `launch_hook_read` (line 86) covers="No change may make a guard refuse less" first=A1 origin=unknown: if the hook inherits `SHELLOPTS=allexport` (a shell setting that passes every variable on to child programs), `launch_hook_last` (lines 70 and 77) holds the input and gets passed on too. Starting the program at line 624 then fails with "Argument list too long" (exit 126) once the input is over about 128 KiB. Claude Code lets the command run after that exit code. The old script reached Python, which refuses an oversized event for a recorded session with exit 2 (lines 503-504).
F2.4 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-job-identity.sh:68 anchor="No change may make a guard refuse less." chk=n,n,n,y family=read-error fix=skip the early read and the line 627 start when standard input is non-blocking (bit 04000 on the flags line of /proc/self/fdinfo/0, read with bash builtins through a spare file descriptor), so line 629 starts Python with the input untouched covers="No change may make a guard refuse less" first=A2 origin=unknown: When the hook's input pipe is non-blocking (a read returns at once with an error instead of waiting), the new block passes on nothing. I put `aaaa` in such a pipe before starting: the next program got 0 bytes, and bash printed `read error: 0: Resource temporarily unavailable`. Python reading the same pipe directly got `aaaa`. With no data yet it got `None`, which by the code (S:477-478, S:621-624) ends in exit 2, a refusal. Empty input instead ends in exit 0 (S:480-483), so the call runs unwrapped. Tested on the read block (S:57-90) plus a byte recorder, not the whole hook. Not checked: whether Claude Code ever gives a hook a non-blocking pipe, so the real-world chance is unknown.
Saved-probe re-check hit locations (may be empty): src/superclaude/hooks/scripts/launch-job-identity.sh:62, :65, :66, :67, :69, :71, :78, :91, :92, :95, :100, :101, :102, :103, :104, :642, :643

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
