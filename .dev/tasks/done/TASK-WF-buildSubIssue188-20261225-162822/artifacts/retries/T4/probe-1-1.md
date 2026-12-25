2e1aaacfd8119f9979b992553e232b52c012c865

## family=kept-entry-dropped
defect form: the save command removes an entry of snapshots.json that it had just confirmed as kept.
command: grep -n -F -e "done.pop" .dev/eval-workspaces/exp-subtract-first/run.py
before:
85:            done.pop(case_id, None)
coupled sites: none. `done` is removed from nowhere else in run.py; the kept entries are built once at run.py:76.
after: (no line: the search returns nothing)

## family=additions-note-wording
defect form: the Risks line of the additions note says no addition changes what a command writes, but three do.
command: grep -n -F -e "none changes what a command writes" .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md
before:
7:Risks: none known; each addition is a test or a check, and none changes what a command writes.
coupled sites: none. The sentence appears once.
after: (no line: the search returns nothing)
