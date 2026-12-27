# The draw on the saved data

## In plain words

Background: the 40 past commits were drawn from 863 eligible ones, without reading severity.
What each answer does: see the coordinator question sent with this record.
Risks: the 40 hold 1 mistake of today's flow, and the first pass line needs at least 5.

## Counts

- Freeze commit made before the draw: 89f0cbc81a.
- Eligible commits: 863 (859 outside the three extra pull requests).
- Drawn: 40. With a review arriving after tA: 10. Extra rows: 4. Never-answered reviews listed: 428.
- A-wrong inside the 40, any reviewer: 1. Only from a reviewer still unanswered at tA: 0.
- Both runs gave `draw/cases.json` with sha256 ac1ad433398037993a13515677cb708b1ef3d735afec019a1aaa3d5cf27fad4e.

The pass rule cannot be met as written: B must have at least 5 fewer wrong readies than A, and A has 1.

## Over the whole pool, information only

859 commits: 155 with a late review, 17 A-wrong from any reviewer, 8 from a silent one. At that rate a draw of 40 is expected to hold about 1.
