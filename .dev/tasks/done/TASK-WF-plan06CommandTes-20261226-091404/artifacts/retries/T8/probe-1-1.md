a3092e85e63d7a1f77cdc91717fe962eb146a77e
family: notes-added-tests
defect form: the notes list tests as added beyond the source's list that the source's own table names
command: grep -n -e "beyond the source" -- .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-pr-notes.md
before:
53:## Tests added beyond the source's list
coupled sites: none (one heading and its list)
after:
53:## Tests added beyond the source's list

family: notes-t7-clean-overclaim
defect form: the notes say t7-clean.md covers all three temporary edits; its search pattern has no text of the raising-executor edit
command: grep -n -e t7-clean -- .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-pr-notes.md
before:
51:The three temporary edits were undone; `t7-clean.md` shows the search for their text finds nothing.
coupled sites: none (one sentence)
after:
51:The three temporary edits were undone. `t7-clean.md` shows that the file then holds no `"--suites-dir"` and no `_run_one_spec` replacement; that search has no pattern for the raising-executor edit. For all three, the last run `t7-xfail-final.md` shows the expected counts again (11 passed, 1 xfailed).

family: files-list-absent
defect form: t8-files.md gives a count and a pattern in place of the list of new untracked lines
command: grep -n -e "78 lines" -e retries/T -- .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-files.md
before:
16:Found with `grep -vxFf <the '^?? ' lines of t1-untracked.txt> t8-untracked.txt`. Besides the six ` M` lines of the tracked files above, it printed 78 lines, all of the form
18:the evidence files `t1-*` to `t8-*` written after the first listing, and the files under `artifacts/retries/T1` to `T7` (saved reviewer prompts, notes, review and probe files, `q0-head`). All are in this package's folder and were written by this run.
coupled sites: the same summary sentence also holds the T1 to T7 range (family files-retries-range)
after:
19:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T1/notes.md
20:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T1/prompt-1-1.md
21:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T2/notes.md
22:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T2/prompt-1-1.md
23:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T2/q0-head
24:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T3/prompt-1-1.md
25:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T3/q0-head
26:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T4/notes.md
27:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T4/prompt-1-1.md
28:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T4/q0-head
29:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/notes.md
30:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/probe-1-1.md
31:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/prompt-1-1.md
32:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/prompt-2-1.md
33:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/q0-head
34:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/review-1.md
35:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T6/notes.md
36:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T6/prompt-1-1.md
37:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T6/q0-head
38:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/probe-1-1.md
39:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/prompt-1-1.md
40:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/prompt-2-1.md
41:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/q0-head
42:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/review-1.md
43:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T8/prompt-1-1.md
44:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T8/q0-head
45:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T8/review-1.md
103:Every one of them is in this package's folder and was written by this run: the evidence files `t1-*` to `t8-*` written after the first listing, and the files under `artifacts/retries/T1` to `T8` (saved reviewer prompts, notes, review and probe files, `q0-head`).
107:Written after this listing, in this package's folder, and so not in the list: `artifacts/retries/T8/probe-1-1.md`, `artifacts/retries/T8/prompt-2-1.md` (the prompt of the second review of this task) and, if that review leaves notes, `artifacts/retries/T8/notes.md`.

family: files-retries-range
defect form: the summary names retries/T1 to T7 while the listing also holds retries/T8
command: grep -n -e retries/T -- .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-files.md
before:
18:the evidence files `t1-*` to `t8-*` written after the first listing, and the files under `artifacts/retries/T1` to `T7` (saved reviewer prompts, notes, review and probe files, `q0-head`). All are in this package's folder and were written by this run.
coupled sites: the summary sentence of family files-list-absent
after:
19:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T1/notes.md
20:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T1/prompt-1-1.md
21:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T2/notes.md
22:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T2/prompt-1-1.md
23:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T2/q0-head
24:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T3/prompt-1-1.md
25:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T3/q0-head
26:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T4/notes.md
27:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T4/prompt-1-1.md
28:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T4/q0-head
29:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/notes.md
30:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/probe-1-1.md
31:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/prompt-1-1.md
32:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/prompt-2-1.md
33:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/q0-head
34:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/review-1.md
35:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T6/notes.md
36:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T6/prompt-1-1.md
37:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T6/q0-head
38:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/probe-1-1.md
39:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/prompt-1-1.md
40:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/prompt-2-1.md
41:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/q0-head
42:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/review-1.md
43:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T8/prompt-1-1.md
44:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T8/q0-head
45:?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T8/review-1.md
103:Every one of them is in this package's folder and was written by this run: the evidence files `t1-*` to `t8-*` written after the first listing, and the files under `artifacts/retries/T1` to `T8` (saved reviewer prompts, notes, review and probe files, `q0-head`).
107:Written after this listing, in this package's folder, and so not in the list: `artifacts/retries/T8/probe-1-1.md`, `artifacts/retries/T8/prompt-2-1.md` (the prompt of the second review of this task) and, if that review leaves notes, `artifacts/retries/T8/notes.md`.
