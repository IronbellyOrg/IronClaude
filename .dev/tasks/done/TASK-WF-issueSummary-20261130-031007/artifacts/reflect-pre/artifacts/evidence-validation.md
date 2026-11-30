# Evidence Validation Report

**Report under validation**: ../REPORT.md
**Total citations**: 19 sampled of 62 occurrences
**Verified**: 19
**Dropped**: 0
**Passed through (command, no reexec)**: 0
**Suggested report status**: partial (retained from draft, not forced by a citation drop)
**Citation result**: PASS

## Verified citations

| Sample | Citation | Verdict |
|---|---|---|
| INF-001,004 | source.md:11 | verified, verbatim |
| INF-007 | source.md:18 | verified, verbatim |
| INF-010 | source.md:19 | verified, verbatim |
| INF-013 | source.md:21 | verified, verbatim |
| INF-016 | source.md:25 | verified, verbatim |
| INF-019 | source.md:28 | verified, verbatim |
| INF-022 | source.md:32 | verified, verbatim |
| INF-025 | source.md:38 | verified, verbatim |
| INF-028 | source.md:39 | verified, verbatim |
| INF-031,034 | source.md:40 | verified, verbatim; command is quoted source, not execution claim |
| INF-037 | source.md:47 | verified, verbatim |
| INF-040 | source.md:50 | verified, verbatim |
| INF-043 | source.md:52 | verified, verbatim |
| INF-046 | source.md:57 | verified, verbatim |
| Merged register | merge/merged-review-card.md:16-42 | verified; report's IDs, grades and summaries match |
| M-02 | merge/merged-review-card.md:32 | verified, historical Status and unscored-placement concern |
| M-05 | merge/merged-review-card.md:35 | verified, truthful deployed-slot distinction |

## Dropped citations

None. The separate audit sample verifies five other source rows, recorded in citation-spotcheck.md. Combined official sample: 24 distinct occurrences of 62, zero drops.

## Passed-through citations (command, allow_command_reexec=false)

None. INF-034 is a requirement quotation, not an observed run.

## Notes

- Independent evidence-validator read the source and merged card. It additionally checked retry.md:162, MODEL-TIERS.md:67-68, the package plan:49, source:53 and actual merge return-contract:3-17. These incidental checks do not increase the official sample count.
- The reported 0.79/0.60/0.83 calibration values and arithmetic mean 0.74 match the merged card and report. No confidence was regraded.
- No unsupported sampled claim or unresolved placeholder was found. The pending postscript/header counts are finalization fields, not claimed passes.
- No now_iso or assertions_path was supplied; structural assertions A1-A10 skipped. No commands reexecuted, no source writes, no tests, no product-completion claim.
- Suggested partial status was inherited from the draft's sparse coverage/follow-ups, not required by zero citation drops. Parent retains partial conservatively and records the precise reason in the final contract.
