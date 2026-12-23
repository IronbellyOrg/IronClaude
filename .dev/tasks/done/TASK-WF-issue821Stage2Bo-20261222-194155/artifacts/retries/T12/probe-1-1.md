e5a0e2d231073430520fe2f27e44359f108ec3fa
family: pr-body-claim-accuracy
defect form: a sentence of the pull request body that states a rule more narrowly or more broadly than the code
command: grep -n -E "launch evidence|governed|nothing is written" .dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-194155/artifacts/pr-body.md
before:
13: ... Nothing else is touched: `launched`, `unknown`, `pending`, `failed` and every record that carries launch evidence stay as they are.
15: ... In a dry run the record stays in memory and nothing is written.
30: ... then it is `governed` or `unadopted` as that line says. It is never missing from the list.
coupled sites: the Limits bullet at line 30 and the description bullet at line 13 of the same file
after:
13:- Above 1 MiB (1,048,576 bytes), at the end of a cycle and after the earlier trim, the watcher turns two kinds of finished record into rows: a tombstone (an issue that failed three times and was ne
15:- A row is never dropped. When a cycle examines the issue again, the row becomes its record again before any check runs, so every refusal and every re-arm works as before. In a dry run the record s
30:- A claimed row that is turned back carries no launch folder, prompt, operation id, launch times or approver fields. It keeps its approval event id, its claim time and its re-arm floor. The coordin
