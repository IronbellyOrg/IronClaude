# Evidence Validation Report (returned by evidence-validator, persisted by the parent)

**Report under validation**: REPORT.md.draft
**Timestamp**: 2026-12-03T10:15:07Z
**Total citations**: 12 (5 Evidence items, 7 elsewhere in the draft)
**Verified**: 10   **Dropped**: 0   **Passed through (command, no re-execution)**: 2 (both also checked against their logs)
**Suggested report status**: success

## Verified citations

| # | Location | Verdict |
|---|---|---|
| 1 | branch-landed.sh:171 (Evidence 1) | verified, executable code in rebase_pairs, snippet matches |
| 2 | branch-landed.sh:173 (Evidence 2) | verified, `if [ -z "$a" ] || [ "$a" != "$b" ]; then`, line 174 returns 1 |
| 3 | docs/designs/sc-closeout.md:282 (Evidence 3) | verified, sentence present word for word, "never passes" twice |
| 4 | tier1-collision-run.log:1 (Evidence 4) | verified, `LINE: MERGED pr=70 ... match=same`; mtime 10:11:21Z matches the cited run; rc=0 and 1 passed at lines 4-5 |
| 5 | tier1-pytest-run.log:14 (Evidence 5) | verified, `4 passed, 308 deselected`; lines 9-12 list the four tests named by -k; the four test functions exist at test_closeout_protocol.py lines 1008, 1018, 1030, 1044 |
| 6 | branch-landed.sh lines 171-173, empty test at 173 | verified |
| 7 | branch-landed.sh header lines 33-34 | verified (the quoted phrase breaks across the line wrap after "pull": whitespace only) |
| 8 | plugin copy lines 33-34 | verified, identical to the src copy |
| 9 | docs/designs/sc-closeout.md:282 sentence "A squash merge never passes ... stays `differs`." | verified |
| 10 | design 4.4 step 4 = line 282 | verified |

## Dropped citations

None. Soft points (no drops): the log at line 1 shows only `match=same`; the "squash that lost old.txt" scenario comes from the scratch test in /tmp/ic1120/ (outside the repository), already stated in Grounding Gaps. The audit.log and tier1-hypothesis.md paths are file references, not line citations; both exist.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | none | none | producers.md:1 observation kind is string; the status-like token `match=same` is present in captured failing-run output (tier1-collision-run.log:1-2); calibrated confidence 1.00 |
| A2 | skipped | none | none | input absent: diff_path |
| A3 | no | none | none | Date 10:15:07Z is not later than the latest artifact mtime (10:11:21Z) + 5 min and is not T00:00:00Z |
| A4 | no | none | none | "Pipeline hardening not applicable" maps to not_applicable |
| A5 | skipped | none | none | candidate-fixes.md absent (Tier 1 only) |
| A6 | skipped | none | none | input absent: tasklist_path |
| A7 | no | none | none | execution-locus.md:4 gives a concrete RUN-SITE; producers.md has no producer rows |
| A8 | no | none | none | OBSERVE-VIA is same-shell; the locus is a local run, not a CI job |
| A9 | skipped | none | none | no reference-arm data, tasklist_path null |
| A10 | skipped | none | none | input absent: tasklist_path |

## Notes

- The calibration caveats (the "does not pass in practice" squash wording is unsupported; the K-commit name comparison can hide a lost file) are reflected in the draft's Proposed Fix, which says "fails the first pair unless ...".
- No repository-rule violation seen in the draft (it proposes edits to the src script, the plugin copy and the design document only).
