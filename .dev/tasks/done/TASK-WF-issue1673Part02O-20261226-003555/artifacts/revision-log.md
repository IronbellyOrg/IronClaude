# Revision 3 log

- old package: TASK-WF-issue1673Part02O-20261226-003219
- new package: TASK-WF-issue1673Part02O-20261226-003555
- old plan sha256: 0f08c1b2a1c46b9e0740b2229be38f60392e11aeaa374525333c60d828229b25
- review report: .dev/reflect/re4-issue1673Part02O-20261226003500/review-4.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 11, "note": 0}
- route: medium

## Fix map

## Fix map

<!-- The reviser returned these eleven lines as "<id> applied: <reason>"; the coordinator saved them as JSON objects with the same ids, actions and reasons, unchanged. -->

```fixmap-v1
{"id": "R1:G1", "action": "applied", "reason": "The collector now prints, after the listed claims, which line to append, with its path, to which file, and the rerun test checks that it prints it."}
{"id": "R2:M2", "action": "applied", "reason": "The filter stop now comes before the missing-label stop, and the test uses an unlabelled claim from the group still to be read."}
{"id": "R2:M4", "action": "applied", "reason": "A commit is now dated by the main-line commit that brought it into `integration`, parents and committer date are saved, a test covers late arrival, and the frozen plan's silence is recorded."}
{"id": "R2:M5", "action": "applied", "reason": "Round 2 and trial reads now have their own key prefixes, round 2 fields come only from round 2 reads, and a first-round rerun removes them, with tests."}
{"id": "R2:M6", "action": "applied", "reason": "The plan now states which end of an open interval counts and tests opening and closing exactly at the claim moment."}
{"id": "R2:M7", "action": "applied", "reason": "The reader case file now marks a failed or cut-off pull request read from first-round records only, with a test."}
{"id": "R2:M8", "action": "applied", "reason": "The draw now runs the label completeness check itself before drawing, with a test for an unconfirmed wasted label."}
{"id": "R2:M9", "action": "applied", "reason": "The first collection command now compares GitHub's latest `integration` commit with the local one and stops on a difference, and the fetch is noted as part 03's job."}
{"id": "R2:M10", "action": "applied", "reason": "The draw marks are now removed before the first read, and the test covers a rerun that stops midway."}
{"id": "R2:M11", "action": "applied", "reason": "The second timing is now rebuilt into each scored case, the timing used in the total is named and recorded as a plan fault, and a test checks both keys."}
{"id": "R3:F2", "action": "applied", "reason": "The test now requires no entry at all in the pull request block for a pull request opened after the cutoff."}
```
