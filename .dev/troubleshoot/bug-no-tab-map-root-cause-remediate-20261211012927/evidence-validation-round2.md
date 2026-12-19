# Evidence Validation Report, round 2 of 2 (persisted by the parent from the validator's returned text)

**Report under validation**: REPORT.md.draft as of 2026-12-11T01:35:51Z
**Total citations**: 17 (10 file:line, 7 command). Dropped 0. Suggested report status: partial (three claims without support or marker; the validator wrote that rewording them restores success).

## Verified
All 10 file:line citations hold, including the new `~/.claude/settings.json:337` (SessionEnd, `"timeout": 5`). Evidence item 9 matches this session's transcript exactly: 7 records with `"timedOut":true`, `timeoutMs":5000`; `session-start.sh` 5008 ms once, `session-name.sh` 5010 (x3), 5009, 5008, 5007. The probe-worker half (2 + 1 records) matches the observation file only. `cleanupPeriodDays` is absent from `~/.claude/settings.json`.

## Claims without support or marker, and what the parent did
1. "so nothing was pruned": only "nothing is stale now" is observed. Reworded to "nothing is prunable today" and (inference) for the growth.
2. "the map cannot shrink and the fault is permanent": a prediction, and the code has other removal routes (`ccsession:767-768`, `ccsession --prune`). Reworded and marked as inference.
3. "grows in a straight line": the four timings are uneven (7.3, 3.7, 6.9 ms per entry between points). Reworded to "roughly in proportion".
Minor: "on the real map" changed to "on a copy of the real map"; "the kill lands inside the loop" marked as an inference from item 5 and the code order.

## Structural assertions
A1 no, A2 skipped, A3 no, A4 no, A5 skipped, A6 skipped, A7 no, A8 no, A9 skipped, A10 no.

## Parent disposition
The three rewordings change wording only and add no citation, so no third validation pass was run (the protocol's two passes are used). Status merged: success, with the unrun agent waves recorded in Grounding Gaps.
