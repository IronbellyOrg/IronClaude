# Revision 5 log

- old package: TASK-WF-part04Source-20261227-073112
- new package: TASK-WF-part04Source-20261227-074200
- old plan sha256: 282f753835e50adfad63fcb6b382226c315b0e3d37e1427b9bcdaadbf03cc1b8
- review report: .dev/reflect/rereview-part04Source-20261227-5/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 0, "note": 1}
- changed sections: Task 1

## Fix map

| Status | Result |
|---|---|
| DONE | Fixed both blocking problems in the candidate plan: the slow text cut (F30) and the timed test with almost no spare time (F31). |
| NEXT | Team lead sends the candidate for its next review. I have not graded it. |

**Candidate:** `/tmp/sc-workflow-revise.i3ad55nz/TASK-WF-part04Source-20261227-074200/TASK-WF-part04Source-20261227-074200.md`. I edited only this file, not `source.md`.

**Changes**
- **Line 36 (F30):** the first search pattern now captures the text after its match, and the second step reads that captured text. The plan says no pattern-based text cutting is used.
- **Line 40 (F31):** there are now four timed cases at about 64,000 characters, including the late-match case. The old sentence about testing against a single joined pattern is replaced by recording results before and after the change.
- The new case with a quote-filled command expects exit code 0 (allowed). This also answers the review's medium note that this case had no expected result (F32).

**Bytes** (counted by hand, since I have no shell)

| Finding | Added | Deleted |
|---|---|---|
| F30 | 225 | 24 |
| F31 | 342 | 402 |

**Not checked:** I ran nothing. The timings, and the claim that the late-match command is allowed today, rest on your measurements.

The launch guard, the hook that limits what this session may do, blocked my message to `team-lead`, so this reply is the only copy. I did not try another way to send it.

## Fix map

```fixmap-v1
{"id":"F30","action":"applied","reason":"Step 1 now ends with (.*), step 2 reads BASH_REMATCH[3] with no pattern removal, and timed case (c) covers the late match."}
{"id":"F31","action":"applied","reason":"The timed cases now repeat =gh > at about 64,000 characters, case (d) states exit code 0, and the single-pattern sentence is replaced by before-and-after recording."}
```
