a81761600ee65395c50ad491ea0ad757e0fbc31f
family: state-reason-mixup
defect form: a table row or total names `waiting-on-person` as a reason or `waiting` as the state of a mark that waits on a person; the contract makes `waiting-on-person` the state and `shared-handle` or `other-run` the reason
command: grep -n -F -e 'waiting-on-person' -e 'state `waiting`' .dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/paper-run.md
before:
11:| E | Issue E closed now, merged, another row is active on the same terminal handle | `terminal-pending` in state `waiting`, reason `waiting-on-person` with `shared-handle`; nothing released; returns to `waiting` when the other row ends | a shared terminal handle waits |
19:- waiting: 1 (`waiting-on-person`, `shared-handle`)
coupled sites: paper-run.md line 11 (row E) and line 19 (the waiting total, which names the state and then the reason and is correct)
after:
11:| E | Issue E closed now, merged, another row is active on the same terminal handle | `terminal-pending` in state `waiting-on-person`, reason `shared-handle`; nothing released; returns to state `waiting` when the other row ends | a shared terminal handle wa
19:- waiting: 1 (`waiting-on-person`, `shared-handle`)
