# Evidence Validation Report (round 1, superseded by evidence-validation.md)

**Report under validation**: REPORT.md.draft (first draft)
**Total citations**: 19 (12 evidence items and 7 citations elsewhere in the draft)
**Verified**: 18
**Dropped**: 1
**Suggested report status**: partial

Reasons given by the validator: one quoted test result is not in the log the draft names; the draft states as fact that the proxy got the built-in fallback model list, which no captured output shows.

## Per-citation table

| item | citation | verdict | reason |
|---|---|---|---|
| Evidence 1 | .dev/issues/1104/research/run.py:87 | VERIFIED | Exact match, inside load_module. |
| Evidence 2 | .dev/issues/1104/research/run.py:581 | VERIFIED | Exact match, inside seat_request. |
| Evidence 3 | tests/skills/test_issue_research_runner.py:640 (640-650) | VERIFIED | Lines match. The remark "no JSON data file is copied" is too broad (line 644 copies a folder that holds data/estimate-table.json). |
| Evidence 4 | tests/skills/test_issue_research_runner.py:35 (35-38); tests/skills/test_issue_research_jev.py:24 | VERIFIED | Both match. |
| Evidence 5 | src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:212 | VERIFIED | Exact match. |
| Evidence 6 | src/superclaude/skills/ccsession-tag/models.py:243 | VERIFIED | Exact match. |
| Evidence 7 | tests/unit/test_ccsession_tiers.py:4737 (also 4737-4738, 4953) | VERIFIED | Match. |
| Evidence 8 | probe-run-67s.log | DROPPED | The log does not contain "1 failed, 106 passed in 67.44s"; it holds 24 lines of module-change records and no test summary. The switch to the temporary copy is supported (lines 10-11); "never restored" only partly (last record cut off). |
| Evidence 9 | repro-min-before.log | VERIFIED | Line 5 matches. |
| Evidence 10 | repro-three-files-before.log | VERIFIED | Line 59 matches; lines 50-58 give the same nine names as /tmp/ic1671/impl/make-test-clean.log:2078-2086. |
| Evidence 11 | control-two-files-alone.log | VERIFIED | Lines 20-21 match. |
| Evidence 12 | tenth-alone.log | VERIFIED | Line 10 matches; the log does not print the test's name. |
| Other citations (7) | RUNBOOK.md:91; runner test file 35-38; jev test file :24; models.py:243; run.py:87; test_ccsession_tiers.py:4737; make-test-clean.log | VERIFIED | All match. |

## Structural assertions

| rule | fired | reason | status contribution |
|---|---|---|---|
| A1 | yes | Summary and Diagnosis say the proxy falls back to the "built-in minimum" list; no captured log contains it. | partial |
| A2 | skipped | diff_path is null. | none |
| A3 | no | Timestamps within limits. | none |
| A4 | no | audit.log records not_applicable. | none |
| A5 | no | The debate was run; no calibration rates the evidence as static or none. | none |
| A6 | skipped | No Reference-context value present. | none |
| A7 | no | Run location is concrete. | none |
| A8 | no | Output was read in the same shell; no CI job is the failing case. | none |
| A9 | skipped | No Reference-context value to compare. | none |
| A10 | no | Measurement not marked blocked; one capture route listed. | none |

## Notes from the validator

- Grounding Gaps should say no run captured what load() returned in the failing process.
- The probe log is a filtered, shortened copy.
- "empty or short lists" was loosely supported (six of nine failures in the three-file log are KeyError: 'modelPicker').
- "Runs before the leaking file" was cited to an item that only shows the test passes alone.
- The top caveat points to pending evidence while Next Steps said none is pending.

## Disposition by the parent

Each point was applied to the draft. The missing observation was then captured with two short runs (source-probe-failing.log, source-probe-reference.log), the dropped quote was removed, and the draft was validated a second time (evidence-validation.md).
