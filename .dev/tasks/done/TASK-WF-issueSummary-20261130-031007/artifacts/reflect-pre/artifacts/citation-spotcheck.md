# Evidence Validation Report

**Verdict:** PASS. Total sampled citations 5; verified 5; dropped 0; passed-through commands 0. Suggested status: success for this sample only. Parent persists read-only audit-validator's result.

## Verified citations

| Row | Package-relative source | Verdict | Returned reason |
|---|---|---|---|
| INF-002 | source.md:11 | verified | Exact current-description and historical-boundary quote present mid-paragraph. |
| INF-008 | source.md:19 | verified | Exact lower-case update-current-membership quote present after MIXED. |
| INF-014 | source.md:22 | verified | Exact package-dependent fixture/expectation quote present. |
| INF-020 | source.md:29 | verified | Exact unrelated-example exclusion quote present. |
| INF-026 | source.md:39 | verified | Exact named-ID-not-pin and INVALID quote, including bold markup, present. |

## Dropped citations

None.

## Passed-through citations (command, allow_command_reexec=false)

None in this sample.

## Notes

- The independent reader compared the five source spans with the report. No shell, tests or writes ran in that agent. No assertions_path or now_iso supplied.
- The agent did not verify membership in the remainder frame because it did not receive the main sample list. Parent confirms main sample INF IDs 001,004,007,010,013,016,019,022,025,028,031,034,037,040,043,046 and three merge citations do not overlap these five.
- 62 total occurrences minus main sample19 leaves43; ceil(43*0.10)=5. Zero drops is valid for these verbatim spans, not a whole-report or product-completion result.
