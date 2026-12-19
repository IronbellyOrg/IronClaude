# FR-040 decision (Task 23)

Verdict line of `.dev/issues/1298/coverage/summary.md` (section 8, line 179): **FR-040 not required**.

Reason (from the same section, lines 177-181): every observed file-borne ask form, announced-file-ask (3 asks) and unannounced-write (6 asks), was a `Write` record of a Markdown path in a session log, and the number of forms captured by neither an announcement nor a `Write`/`Edit` record is none. The sweep's `Write`/`Edit` route (Task 18) therefore sees every observed form, and the bounded scan of uncommitted changed files would add no observed form.

Limit of that verdict, quoted from the summary: the extractor only listed `Write`/`Edit` of Markdown paths, `AskUserQuestion`, marker lines, Orca asks and decision-keyword messages, so a file ask written by a Bash heredoc or by a non-Markdown path would not have reached the readers. That form is unobserved, not shown absent.

Effect: no change is made. `src/superclaude/cli/sweep/probes.py` is not edited by this task, and no scan-only row, `worktree:<path>` exclusion or `file1:` id is added.
