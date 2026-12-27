# Task 6: counts, failed reads and check sample after the second run of round 1

## In plain words

Background: round 1 was run again with the repaired collector; this takes the counts and the check sample again.
What each answer does: No answer needed. No claim carries a read flag.
Risks: the pick of 30 claims from the first run is void; 37 reader files changed and have no fingerprint line until they are read again.

## The counts (`check-counts`, exit 0)

| Count | Number |
|---|---|
| claim comments | 389 |
| first claims | 380 |
| unreadable | 0 |
| too young | 131 |
| presumed good | 176 |
| to be read | 73 |

Sum check: 0 + 131 + 176 + 73 = 380, the first claims.

## Failed reads by flag and group

| Flag | unreadable | too young | presumed good | to be read | all |
|---|---|---|---|---|---|
| issue | 0 | 0 | 0 | 0 | 0 |
| timeline | 0 | 0 | 0 | 0 | 0 |
| blockers | 0 | 0 | 0 | 0 | 0 |
| pr_list | 0 | 0 | 0 | 0 | 0 |

Lines of `cases.jsonl` with a non-empty `read_failed`: 0 of 380. So no claim carries a flag, the pull-request rule is not used and no decision of the coordinator is needed. `is_pull_request` is false on all 380 lines.

## Replay of the saved timelines (`replay.py`)

```
issue: folders 380, events 10077, refused 0
blocker: folders 37, events 1150, refused 0
pr: folders 598, events 22380, refused 0
```

The blocking issues are read for the first time in this run: 37 `blocker` folders.

## The 33 claims that were unreadable in the first run

| Group now | Flags | Claims |
|---|---|---|
| presumed good | none | 339, 590, 611, 753, 757, 773, 774, 792, 799, 917, 998, 1000, 1001, 1002, 1003, 1004, 1006, 1007, 1009, 1010, 1011, 1188 |
| to be read | none | 695, 1077 |
| too young | none | 1041, 1402, 1469, 1470, 1471, 1472, 1476, 1479, 1554 |

## The check sample (`check-sample`, exit 0)

The count line: `presumed-good claims to read as a check: 30`. The 30 numbers, in the order printed:

599, 788, 879, 441, 610, 755, 757, 597, 773, 1269, 917, 394, 1094, 998, 881, 1004, 725, 361, 826, 792, 764, 719, 1321, 774, 1374, 1272, 440, 922, 1010, 1188

The pick of the first run of round 1 is void.

## Claims without a line in `reader-cases.sha256`

37 claims (343 lines for 380 claims): 339, 590, 611, 695, 753, 757, 773, 774, 775, 792, 799, 917, 998, 1000, 1001, 1002, 1003, 1004, 1006, 1007, 1009, 1010, 1011, 1041, 1077, 1188, 1402, 1469, 1470, 1471, 1472, 1476, 1479, 1554, 1671, 1766, 1779. The rerun removed the line of every claim whose reader file changed; no line is restored. No label existed, so none was removed.

## The generated files

The rule of section 4 of `plan.md`: a file may enter git with at most 1000 lines and at most 200000 bytes.

| File | Lines | Bytes | sha256 | Git |
|---|---|---|---|---|
| `cases.jsonl` | 380 | 388985 | `11dc21f05d351653ac9179ca99fdd4596de13d661a6f01532e46e1825bc827cd` | stays out |
| `prs.jsonl` | 598 | 296595 | `14cf8ea96648538918e0fc2f315a9c41e9125cd06f67a8fb889939829ffd7acd` | stays out |
| `raw.sha256` | 5371 | 516894 | `2f70cc1046708b6080c7bee630362b6dcd1781d9eb665a94c336337aa6fef258` | stays out |
| `reader-cases.sha256` | 343 | 31059 | `b6972d8453bbbe0519f1b99a5b79442a4fc98ab703b6898fc2ceeac3eda6fefa` | may enter git |

None of the four is in the git index (`git ls-files` lists none); the worker adds none of them.

No reader case file was opened for its text and no label was written.

## Replay run again after the PR 1977 review

`replay.py` now counts folders that were not read completely. On the saved data: issue 380 folders, blocker 37, pr 598, 0 not read completely in each, 0 refused events.
