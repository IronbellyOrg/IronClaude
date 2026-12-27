# Second plan review: the command for the scored run

**Result: FAIL.** The design fixes for the first review mostly work. There are four blocking faults: one false statement about killed runs, and three acceptance criteria that pass even when the behaviour is wrong. All four are text changes to the plan. I read the code and ran nothing.

Paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`. Short names:

- **Plan:** `.dev/tasks/to-do/TASK-WF-part10C3Request-20261227-194051/TASK-WF-part10C3Request-20261227-194051.md`
- **F:** `.dev/eval-workspaces/exp-find-then-disprove/`
- **SUP** (the existing code that launches, retries and records each model call): `src/superclaude/cli/review/decide/eval/runner_supervisor.py`

## The earlier findings

| # | Earlier finding | Status | Why |
|---|---|---|---|
| 1 | A keyboard stop left the study stuck for good | **Resolved** | Plan:29 and 45 make a stopped call always "reply arrived but not recorded", so the run goes on. The new sentence also covers killed runs, wrongly (new finding A). Its test is weak (B). |
| 2 | A failed start used up one of the three attempts | **Resolved** | SUP:463-467 and 492 only see folders named `attempt-*`, so the number is reused. |
| 3 | Any refused start permanently failed the study | **Resolved** in the text | Plan:35. Its criterion is weak (D). |
| 4 | The check at run start and a change between runs were untested | **Resolved** | Plan:83-84. A related gap remains (C). |
| 5 | A carriage return made a step impossible to resume | **Resolved** | Plan:39 and 53. |
| 6 | Files written before the study lock | **Resolved, except one write** | The refused-start record is not covered (E). |
| 7 | Wrong exit code for a failed check | **Resolved** | Plan:37 and 67. |

## Your three questions

**(a) Renaming the attempt folder works.**
- The same attempt number launches again.
- The state entry for that number is simply replaced (`src/superclaude/cli/review/decide/eval/calls.py:305-311`).
- The unit's timing file is kept (SUP:574), and the saved prompt still matches (SUP:537-549).
- A new supervisor clears the temporary work folder before launching (SUP:257).
- The renamed folder gets included in the completion record's file hashes (SUP:402-422). That is harmless because nothing changes it later.
- I found no realistic way for the rename to repeat a call that reached a model. A killed run can, through existing behaviour (A).

**(b) The line-ending change breaks no saved hash or completion record.** The only hash of the prompt is computed from the converted text (SUP:524-532). Case file hashes and finding hashes do not use the prompt.

**(c) The criteria can all be tested with a fake process.** Three of them can pass while the behaviour is wrong (B, C, D).

## Findings

### A. Blocking (Decision): the statement about killed runs is false
- **Evidence:** Plan:29 says a stop or a kill before the first byte is "always `reply_not_recorded`" and is not launched again.
- A kill skips the cleanup that renames the partial reply file (SUP:632-634). The empty `stdout.jsonl.part` stays, and SUP:477-491 **launches the step again** as a new attempt.
- The new wording in the reason function is never reached for this case.
- The existing test at `F/tests/test_run_call.py:172-191` expects the relaunch after a kill, and Plan:52 requires that test to pass unchanged.
- **Affected action:** whether a resumed run may send a possibly sent request a second time.
- **Change:** in P2, replace the sentence starting "Separately, a step found stopped" with:
  > "Separately, a step the supervisor reports as interrupted (a keyboard stop leaves an empty `stdout.jsonl`) is always `reply_not_recorded`, never `program_not_started`, and is not launched again. A kill leaves an empty `stdout.jsonl.part`; the supervisor launches that step again as a new attempt, as today. It may have sent a request; this is a known limit."

### B. Blocking (Decision): the keyboard-stop criterion passes without the fix
- **Evidence:** Plan:50. The fake process writes a "served model" line into the proxy log by default (`F/tests/test_run_call.py:39`).
- With that line, today's code already answers `reply_not_recorded` (`F/ftd/calls.py:181-182`), even with an empty reply.
- **Affected action:** the guard against earlier finding 1.
- **Change:** "A keyboard stop with an empty reply **and an empty `proxy.log`** gives `reply_not_recorded` on the next run and launches nothing."

### C. Blocking (Missing): nothing requires a failed study to stay refused
- **Evidence:** Plan:82 says "a further run is refused". If the changed file is still changed, the ordinary start check refuses it anyway (`F/ftd/freeze.py:364-366`).
- Plan:84 restores the file but only checks the scorer's result.
- A run command that never looks for an earlier failed record therefore passes everything. After the file is restored, it would launch paid calls in a dead study.
- **Affected action:** the refusal in P7.
- **Change:** in Plan:82, write "a further run, **after the file is put back**, is refused with nothing launched". Add the same sentence to Plan:84.

### D. Blocking (Decision): the other-refusal criterion passes without the fix
- **Evidence:** Plan:85. On a new study, P8 writes nothing for any refusal (Plan:35), so "check file unchanged" is automatically true.
- An implementation that writes a failed record for every refusal after the first call would pass.
- **Affected action:** earlier finding 3, where a wrong Python environment permanently fails the study.
- **Change:** start Plan:85 with "**After a stopped run that launched at least one call,** a start refused for a reason other than a differing frozen file..."

### E. Medium: the refused-start record is written without the lock
- **Evidence:** Plan:75 puts the start check (P8) before the supervisor exists. P8 appends to the check file, but P11 (Plan:38) says nothing is written before the lock.
- **Change:** in Task 3, add "the failed `start` record of P8 is also written only after the study lock is taken". The lock needs the root hash from the marker file.

### Notes (not blocking)
- **"Request line" (Plan:29):** say it means the `REQUEST alias=` count, the second value of `read_log`. The reason function only reads the first value. The proxy writes that line only for alias names.
- **Row start time:** after a repaired failed start, the row's `started` time is the time of the failed launch (SUP:574-575, `F/ftd/rows.py:120-123`). Nothing I found scores on it. List it as a known limit.
- **Lone carriage return (P12):** turning it into a new line splits a diff line that contains one. List it as a known limit.
- **"Behave as before" (Plan:52):** a stop with an empty reply file now behaves differently. Say "a killed stop with no reply file".
- **Lock already held:** P10 gives exit code 2, although it reads like a refusal (exit code 1). Say which is intended.

I did not run any test or code, and did not check the line estimate or whether a made-up study of a few cases can reach both PASS and FAIL.

FAIL
