e8472978006836e9203f6b6ce310c3479d7d1a62

families of review r1-1: trial-note-missing-risk
search: grep -n -e '**Risk:**' .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/trials/S-05.md
before:
(no hit)
after:
7: - **Risk:** the two swarm lanes run without parallel test processes, and the shards run with them. After the real change the 191 tests would no longer run in parallel anywhere, so a fault that shows only in a parallel run would be missed.
