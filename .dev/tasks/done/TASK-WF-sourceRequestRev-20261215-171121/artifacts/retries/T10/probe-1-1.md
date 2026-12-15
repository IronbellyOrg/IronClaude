cab214611d09604416c69ad0b477dbd40dd02b5c
# Family probe for review r1-1 (families table-b-hypothesis and reads-miscount)

defect form: a Table B or Table U item of verification-planning-2.md not checked against this branch's code for the refs of the task; a count written in a reads file that differs from its saved log
command: `grep -n -E "^\| (B|MS|AL|IA)" .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/tableBU-status.md` and `wc -l .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t10-hard-grep.log`
before-output: no status file existed; the log holds 10 lines while the reads file said 9
coupled sites: Table B and U items for the refs of tasks 6 to 9 were read against the code in those tasks (B4, B9, B15 and others); the file .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/tableBU-status.md now lists every item with its task, so Tasks 13 to 16 check the open ones; counts in the reads files of tasks 7 to 9 (t7-reads.md, t8-reads.md, t9-reads.md) were not counts of grep lines
after: tableBU-status.md exists; the reads file says 10 lines
