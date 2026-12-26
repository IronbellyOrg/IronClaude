# Evidence Validation Report (round 2)

**Report under validation**: REPORT.md.draft (after the round 1 corrections and two new captured runs)
**Timestamp**: 2026-12-25T23:05:37Z
**Total citations checked**: 29. **Verified**: 26. **Dropped**: 3. No commands were re-run; quoted results were compared with the saved logs.
**Suggested report status**: partial

Validator's summary: the main cause and the repair are supported. Three statements are not supported by the sources they rest on. There is also a list numbering fault.

## Per-citation table

| item | citation | verdict | reason |
|---|---|---|---|
| 1 | .dev/issues/1104/research/run.py:87 | VERIFIED | Exact match. |
| 2 | run.py:581 | VERIFIED | Exact match. |
| 3 | tests/skills/test_issue_research_runner.py:640 (640-650) | VERIFIED | Copies models.py; no model data file is put beside it. |
| 4 | runner test file :35 (35-38); test_issue_research_jev.py:24 | VERIFIED | Both match. |
| 5 | local-gateway-alias-proxy.py:212 | VERIFIED | Exact match. |
| 6 | models.py:243 | VERIFIED | Exact match. |
| 7 | tests/unit/test_ccsession_tiers.py:4737 (also 4738, 4953) | VERIFIED | Match. |
| 8 | probe-run-67s.log | VERIFIED | Entries from line 11 on are temporary paths; the log has no test result line. Each shortened line shows the value before that test's change. |
| 9 | repro-min-before.log | VERIFIED | Line 5 matches. |
| 10 | repro-three-files-before.log | VERIFIED | Line 59 matches. The nine names match the issue's list. |
| 11 | control-two-files-alone.log | VERIFIED | Lines 20-21 match. |
| 12 | tenth-alone.log | VERIFIED | Line 10 matches. |
| 13 | source-probe-failing.log, .stdout.log | VERIFIED | Lines 2-3 and 26-27 match. The command matches captured run 8. |
| 14 | source-probe-reference.log, .stdout.log | VERIFIED | Both probe lines, the result and the exit code match. |
| 15 | /tmp/ic1671/impl/make-test-clean.log:2077 (2078-2086) | VERIFIED | Match, and the file name order is right. |
| Documentation Context; Alternatives | RUNBOOK.md:91 | VERIFIED | Line 91 says what the draft says. |
| Diagnosability Context | diagnosability card and task list | VERIFIED | Verdict, complexity and the temporary probe match. |
| Diagnosis | "From the first such test on, the entry is the temporary copy (evidence 8, 13)" | DROPPED | Many tests using the `ready` fixture run earlier in the file and the probe log shows no temporary copy from them; it first appears at test_the_panel_judges_the_union_and_combines_the_kinds. Name that test instead. |
| Proposed Fix | runner file 35-38 and imports; jev test file :24 | VERIFIED | sys, Path and ROOT exist; the second test file imports the fixture by name. |
| Alternatives | scores 22 and 23 of 30; 5 of 7 points, 71% | VERIFIED | base-selection.md. |
| Follow-ups | models.py:243; run.py:87; tiers:4737 | VERIFIED | Match. |
| Grounding Gaps | 10 failed, 53749 passed | VERIFIED | Log line 2087. |
| Grounding Gaps | the two open debate points described as "whether a guard test belongs in this change; how much the guard proves outside a whole-file run" | DROPPED | debate-transcript.md lists the open points as S-001 (layout, presentation only) and C-002 (wording of the remaining risk); adding the guard test (C-001) was settled at 90%. The error was copied from base-selection.md. |
| Grounding Gaps | what the first validation found | VERIFIED | Matches the round 1 file. |
| Grounding Gaps | models_count reads 0 and is not evidence | VERIFIED | The model data has no `models` key. |
| Grounding Gaps | which tenth test ran "rests on the command recorded in tier1-observation.md" | DROPPED | No command is recorded there. The log's printed line matches tests/skills/test_api_error_recovery_run.py:541-542, inside the named test; cite that instead. |
| Grounding Gaps; Audit | review verdict FAIL, four findings applied | VERIFIED | self-review.md. |
| Audit; Pipeline Hardening | listed files; "not applicable" | VERIFIED | Files exist; audit.log agrees. |
| Next Steps | the one core measurement was observed | VERIFIED | diagnosability-tasklist.md. |

## Structural assertions

| rule | fired | reason | status contribution |
|---|---|---|---|
| A1 | no | "built-in minimum" now appears in the failing run's probe log (lines 2-3); confidence is 0.92. | none |
| A2 | skipped | No diff was written (diff_path is null). | none |
| A3 | no | The draft's date is earlier than its file time. | none |
| A4 | no | The verdict is not_applicable, which is allowed. | none |
| A5 | no | The debate ran; no confidence review rates the evidence as source-only or none. | none |
| A6 | skipped | Neither the task list nor the hypothesis cards have that field. | none |
| A7 | no | execution-locus.md names the run location. | none |
| A8 | no | The failing run is local. | none |
| A9 | skipped | There is no expected value to compare. | none |
| A10 | no | Nothing is marked blocked; one capture route is listed. | none |

## Notes from the validator

1. Evidence list was typed out of order (1-8, 13, 14, 15, 9-12); Markdown would renumber it. Reorder as 1-15.
2. A missing bundled data file is not enough for the built-in minimum: a downloaded copy must also be unavailable (models.py:236-243). source-probe-failing.log:1 shows the same temporary copy returning 'downloaded' after the planting test; the two victim tests did get 'built-in minimum'.
3. The first probe log shows old values (each shortened line is cut before the arrow).
4. The data source was captured for two of the nine; for the other seven it is inferred.
5. The three tests took 2.25 s without the second probe and 86.46 s with it; unexplained, no result depends on it.
6. The draft header said success; with three drops it should say partial.

Not checked by the validator: no command was run; the hypothesis cards were not read in full; the proposed repair was not tested.

## Disposition by the parent (step 3.25)

- The three dropped statements were removed and replaced by the statements the validator named as supported; the two replacement citations (debate-transcript.md open points; tenth-alone.log line 2 against tests/skills/test_api_error_recovery_run.py:541) were read by the parent before use.
- Notes 1 to 5 were applied to the report (order of the evidence list, the extra condition, the old-value remark, the two-of-nine coverage, the timing).
- Status contribution: partial. Final merged status: partial. No structural rule fired.
- The wrong sentence in adversarial/adversarial/base-selection.md was corrected.
