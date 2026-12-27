# Revision 1 log

- old package: TASK-WF-planInput4-20261226-231200
- new package: TASK-WF-planInput4-20261227-001722
- old plan sha256: 3f138c23b18dfa02f08135e2b3aa29e865a9c10bb570c0566dd4cfbadef7fb22
- review report: .dev/reflect/pre-issue1264-20261226231901/REPORT.md
- finding_counts: {"blocking": 19, "label_high": 0, "medium": 3, "note": 1}
- changed sections: Constraints, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 9

## Fix map

| Status | Result |
|---|---|
| DONE | All 19 blocking findings are repaired on the plan copy. None is rejected. I have not graded the result. |
| NEXT | Re-review the copy, and check the time-budget risk below first. |

**File changed:** `/tmp/sc-workflow-revise.hd9nv5lh/TASK-WF-planInput4-20261227-001722/TASK-WF-planInput4-20261227-001722.md`

**Size:** 44,746 bytes before, 53,260 after (up 8,514: 9,936 added, 1,422 deleted). The sizes and each finding's net change were measured. I counted the deleted bytes by hand from the replaced text.

| Finding | Added | Deleted |
|---|---|---|
| M-01 | 686 | 120 |
| M-02 | 590 | 91 |
| M-03 | 601 | 18 |
| M-04 | 686 | 353 |
| M-05 | 729 | 176 |
| M-06 | 287 | 0 |
| M-07 | 351 | 1 |
| M-08 | 767 | 0 |
| M-09 | 283 | 15 |
| M-10 | 815 | 175 |
| M-11 | 361 | 0 |
| M-12 | 381 | 3 |
| M-13 | 923 | 21 |
| M-14 | 599 | 153 |
| M-15 | 414 | 61 |
| M-16 | 717 | 62 |
| M-17 | 243 | 17 |
| M-18 | 163 | 141 |
| M-19 | 340 | 15 |

**Time-budget risk:** Task 6 (putting the sender on the 240-second scheduled run) will very likely end "blocked", after Tasks 1 to 5 are built.
- **If the resume line and Enter are sent as two commands:** it cannot fit. The sender needs at least 52 seconds, which leaves under 58 for the other two jobs (passing questions to a person, and waking the coordinator). The repair for M-06 makes them need more than 60.
- **If they are sent as one command:** it fits only if the log reads and the other two jobs' recorded times add up to about 4 seconds.
- **Basis:** this is arithmetic from the plan's own numbers. I did not measure any run times. Only the owner can raise the 240-second limit.

**Choices the re-review should check:**
- **M-01:** the test program itself opens the new terminal (the coordinator only runs it), so the rule that keys go only to a session the test program started still holds.
- **M-06:** the engine's logs record only whole run times, so where nothing finer exists the rule uses the whole run time. That is stricter than the finding asked.
- **M-09:** I also excluded the rows the sweep lists as left out of its question check (`excluded_rows`), because their questions are just as unknown.
- **M-13:** I chose the safer of the two offered repairs. A session is left alone if any helper log ends in an unanswered tool call, even from a helper that died long ago.

No tests or plan-format checker were run, because I have no command tool. Task and phase headings, "Depends on" lines and "Acceptance criteria" labels are unchanged. The Medium and Note findings are untouched.

```fixmap-v1
M-01 | applied | Task 2 has a new paragraph after the observation list (the test program starts the client in a terminal-program terminal without screen-reader mode), a rewritten O5 bullet, and a busy-check condition in "Decide from the run".
M-02 | applied | Task 2 O1 and the build condition now require two untrimmed reads and one empty-box rule, and Task 5 check A, the after-clearing step and two acceptance bullets use that rule instead of "a missing draft is unknown".
M-03 | applied | Task 3 adds the last_reply_at field and a test bullet, Constraints P8 counts only a real reply, and Task 4's proof.py paragraph and test list use that field.
M-04 | applied | Task 7 "Sweep report" replaces the Recovery column with a list of the last 24 hours, marked or not, and the sweep-test acceptance bullet covers an action followed by a cleared mark, with and without a coordinator Run.
M-05 | applied | Task 7 "Message" gives the Run lookup its own runner and time limit and keeps an unreadable result owed, Task 6 moves message work after the acting step and counts its calls, and Task 7 adds an acceptance bullet.
M-06 | applied | Task 6 "Seconds" adds a floor of 30 s plus the earlier recorded time for each lowered job limit, with a test per job that it still sends.
M-07 | applied | Constraints P4 treats a still-queued message as not proven, Task 2 adds observation O7 and its artifact now lists O1 to O9, and the Task 5 check A acceptance bullet covers it.
M-08 | applied | Constraints P4 and Task 5 check B except only the client's interrupt notice written after the sender's Escape, Task 2 adds observation O8 with the owner limit if unobservable, and Task 5 adds an acceptance bullet.
M-09 | applied | Task 4's proof.py paragraph and test list make rows in ask_coverage.unknown_rows or excluded_rows not a candidate, and Task 3's protected-states sentence about open asks is corrected.
M-10 | applied | Task 5 check B now tests busy first and then names three box states, clearing only the first two, Task 2 O2 adds slash command and paste, and Task 5 adds a test for a person's new text.
M-11 | applied | Task 2 O3 and the build condition require the clearing keys to do nothing on an empty box, and Task 5's limits and caps bullet count Escapes inside the clearing form.
M-12 | applied | Task 5 splits text and Enter into two recorded steps with a wait and log read between them and adds a test, and Task 6 corrects the ceiling to 46 s.
M-13 | applied | Constraints P7 and Task 5 check A list helper logs again and stop on a late write or unanswered tool call, Task 3 names the listing with workflow folders, and Task 5's test bullet and Task 9's limit sentence follow.
M-14 | applied | Task 5's budget check and Task 6 "Seconds" now include measured log-read time plus a 6 s margin, the fixed caps of 44 s and 50 s are removed, and Task 6 adds a test with the real job limit.
M-15 | applied | Task 6 "Switch" now takes the main checkout's absolute path instead of 1, its acceptance bullet tests two projects in one workspace, and Task 9's switch description says so.
M-16 | applied | Task 5 "Screen input" reads only the last non-empty line and requires a client status line, the acceptance bullet adds the shell-prompt case, and Task 2 adds observation O9.
M-17 | applied | Task 2 O1 moves to a run of its own, and O3 now requires an empty box before the Escape with a several-line request and a paste-sized one.
M-18 | applied | Task 7's missing-file sentence and its acceptance bullet now agree: a missing file is silent, an unreadable file gives one line, and only the new limit sentences differ.
M-19 | applied | Task 5, the Task 6 start-state line, and Task 7's "Message" paragraph and acceptance bullet now say that with the switch off the job sends neither keys nor messages.
```
