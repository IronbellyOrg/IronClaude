# Revision 4 log

- old package: TASK-WF-part04Source-20261227-071941
- new package: TASK-WF-part04Source-20261227-073112
- old plan sha256: a4416d728f5c6e609e8fa5cf1544d01061cf057881d8d755406e55df441b157c
- review report: .dev/reflect/external-part04Source-20261227-coordinator/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 0, "note": 0}
- changed sections: Constraints, Task 1, Task 2

## Fix map

The three blocking findings (F27, F28, F29) are applied to the candidate plan, but the designed F27 fix may still be too slow in one case. This is not a PASS. A launch guard hook blocked my `SendMessage` to you, so this reply is the return; I did not try another way.

Candidate: `/tmp/sc-workflow-revise.sk1j471g/TASK-WF-part04Source-20261227-073112/TASK-WF-part04Source-20261227-073112.md`

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| F27, second check too slow | 954 | 139 |
| F28, three documents missing | 366 | 17 |
| F29, three test files not run, and the old evidence owner | 189 | 6 |

The plan was 9767 bytes before and is 11114 after (+1347). `source.md` is untouched.

**Check these two before approving (nothing was run or measured):**
- **The cut may be slow.** `rest=${C#*"${BASH_REMATCH[0]}"}` may take too long when `gh >` sits late in a long command. The guard script says at line 253 that "pattern removal is quadratic on a long line". None of the three designed tests puts a match late. A fourth test would: `echo auth `, about 65,000 filler characters, then `; gh >f; git push --force origin master`. I did not add it or change your design.
- **The first timed test has little headroom.** Your figure for today's guard is 3.3 s, and the test file's limit is 3.5 s (`tests/hooks/test_launch_level_guard.py`, line 1070). The test could fail at random.

## Fix map

```fixmap-v1
{"id":"F27","action":"applied","reason":"Task 1: the second-check bullet is now the two-step form run only when C holds gh and auth, the intro says 'the patterns' instead of 'the two patterns', and a new timed-test paragraph with the three cases follows the added refused commands."}
{"id":"F28","action":"applied","reason":"The first Constraints bullet adds the three documents, the Task 2 text says each changes to version 9, and the Task 2 version-search criterion now covers docs/."}
{"id":"F29","action":"applied","reason":"The Task 2 test-run criterion adds the worker, speed and install-hooks test files as run only, and the Constraints evidence owner is now TASK-WF-part04Source-20261227-073112."}
```
