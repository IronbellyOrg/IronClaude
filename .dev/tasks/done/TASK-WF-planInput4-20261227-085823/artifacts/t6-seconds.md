# Task 6: the seconds of one sender step

## Terminal calls of the fixed sequence

| # | Call |
|---|---|
| 1 | terminal show (check A, observation O9) |
| 2 | display read (check A) |
| 3 | Escape |
| 4 | display read |
| 5 | second Escape |
| 6 | display read |
| 7 | clearing |
| 8 | display read |
| 9 | the line, without Enter |
| 10 | display read before Enter |
| 11 | Enter |

11 calls at 4 s are 44 s. 5 settle waits of 2 s are 10 s. Calls and waits: 54 s at most. The plan's "at most 10 calls" did not count the `terminal show` call that observation O9 added.

## Log reads

Session log reads in the sequence: 6 (check A, after each Escape, after clearing, after the line, after Enter), plus one helper listing with the reads of recent helper logs, counted as a seventh.

Measured on 2026-12-27T10:01:30Z, load average about 21, on the five largest session logs of this machine (226 to 573 MiB, of which the last 32 MiB are read): one read and check took 0.50 to 0.61 s; a built 32.0 MiB log took median 0.499 s, longest 0.542 s over 5 runs. 7 x 0.61 s = 4.3 s, rounded up to 5 s.

## Result

- `UNSTICK_STEP_BUDGET_S` = 54 + 5 = 59
- margin before the sequence = 6
- `timeout_s` = 65, at the limit of 65 s
- tick: 100 (sweep) + 45 (asks) + 65 (unstick) + 60 (watcher) + 30 overhead = 300 s of 300 s. No job limit was lowered.

## Message work (Task 7)

Not part of the keyed sequence. Per message: one read of the repository name (up to 10 s), each page of the Run list (up to 20 pages, one call of at most 4 s each) and one send (4 s). A message there is no time for stays owed and goes on a later tick.

## Limits

The log read was not measured at the higher loads seen that morning (up to 87). A session with many large helper logs written in the last 2 hours costs more than the one read counted here. The 59 s test runs before check A, not again before the first Escape, so slow reads in check A can leave less than 59 s at that key. Nothing stops a job at its own deadline: only the kill of the whole tick cuts a step, and an incident cut after its first key is closed as `interrupted_not_resumed` on the next tick. In a tick over several projects with a short limit, the job's deadline includes the 5 s kill grace, so the job can see up to 5 s more than it has.
