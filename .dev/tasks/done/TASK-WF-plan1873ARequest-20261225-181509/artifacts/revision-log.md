# Revision 3 log

- old package: TASK-WF-plan1873ARequest-20261225-181219
- new package: TASK-WF-plan1873ARequest-20261225-181509
- old plan sha256: 2ddd9ff4e2cd7bcfab7ca3e24d220ea9b85e3900883c6b408e15528bea617463
- review report: .dev/reflect/rereview-plan1873ARequest-20261225180620/review-4.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 7, "note": 0}
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired all seven listed Medium findings in the candidate plan (11 edits, no review verdict claimed). |
| NEXT | The team lead runs the final review. |

Candidate: `/tmp/sc-workflow-revise.hs6ihae9/TASK-WF-plan1873ARequest-20261225-181509/TASK-WF-plan1873ARequest-20261225-181509.md`

Bytes, counted by hand:

| Finding | Added | Deleted |
|---|---|---|
| R2:F2 | 36 | 1 |
| R2:F3 | 181 | 3 |
| R3:M5 | 260 | 0 |
| R3:M6 | 105 | 19 |
| R3:M7 | 104 | 0 |
| R3:M8 | 333 | 0 |
| R3:M9 | 278 | 0 |
| **Total** | **1297** | **23** |

- **One new format choice:** `invalid_attempt_tokens` (the token count of failed attempts) is now "an integer, or null when unknown". The request gave it no type, so the coordinator should see this with the approval request.
- **Not checked:** I added no test for the new field types (the second-to-last finding, R3:M8, asked only for types), and I did not re-estimate the plan's line budget after adding test cases.
- A guard on this session blocked my copy of this to the team lead through `SendMessage`, so this reply is the only copy. I did not retry.

## Fix map

```fixmap-v1
{"id": "R2:F2", "action": "applied", "reason": "The failed-row test now names the listed string `blocks` as the refused `outcome`."}
{"id": "R2:F3", "action": "applied", "reason": "A test now accepts null in the short finding's `outcome`, and the reasons for null now cover a failed repeat that got no disprove answer."}
{"id": "R3:M5", "action": "applied", "reason": "One table-driven test on arm `B` rows now refuses a set `place_match` or `b_today` value on a failed row and a null one on a valid row."}
{"id": "R3:M6", "action": "applied", "reason": "The U+2028 test now writes the file by hand with the raw character."}
{"id": "R3:M7", "action": "applied", "reason": "The short-finding tests now refuse an empty `file` text and accept null."}
{"id": "R3:M8", "action": "applied", "reason": "All eight fields now have a stated type."}
{"id": "R3:M9", "action": "applied", "reason": "The missing-field rule now reaches every level, and a test refuses the missing nested keys."}
```
