# Evidence Validation Report (run 1; persisted by the parent on receipt, condensed)

**Report under validation**: REPORT.md.draft as of 2026-12-01T22:17:57Z (first draft)
**Timestamp**: 2026-12-01T22:18:16Z
**Total citations**: 21 (12 numbered Evidence items plus 9 groups of other cited lines)
**Verified**: 21; **Dropped**: 0; **Passed through (command)**: 0
**Suggested report status**: partial (A5 fired)

All 12 Evidence citations were verified against the source (settle.sh :763-765, :801, :875, :947, :956, :1040, :1089-1096, :1103-1110, :1108, :1160, :1247, :583, :792, :869, :940, :1103, :1183; SKILL.md:62-63; refs/settle.md:32; tests/skills/test_closeout_protocol.py :2607, :4129-4136, :4106-4109; behaviour-definitions.md row 1). The other cited lines (entry call lines `:2886`, `:2894`, `:2901`, `:2905`, `:3099`, `:3118`, `:3134`, `:3173`, `:3628`, `:3784` in the test file, refs/settle.md `:25`, `:28`, `:32`, `:36`, refs/result.md:27, templates/result.md:12, SKILL.md:63-67 and :89, docs/designs/sc-closeout.md :187, :235, :285, :412, tests/commands/test_closeout_command.py:135) were verified; one minor offset: `tests/commands/test_closeout_command.py:135` is the `def` line and the docstring sentence is at :139.

## Structural assertions
| id | fired | flag | consequence | note |
|---|---|---|---|---|
| A1 | no | none | none | headline is a static missing-guard claim; max calibrated 0.75 |
| A2 | skipped | none | none | no diff_path |
| A3 | no | none | none | Date 22:17:13Z within 5 minutes of the supplied artifact mtimes |
| A4 | no | none | none | verdict `blocked` is in the allowed set |
| A5 | yes | `consensus_on_unobserved` | partial | candidate-fixes.md said consensus and adversarial was not invoked; the calibration files state `source_static` |
| A6 | skipped | none | none | no Reference-context value authored |
| A7 | no | none | none | RUN-SITE names a concrete site |
| A8 | no | none | none | OBSERVE-VIA is same-shell |
| A9 | skipped | none | none | no reference-arm capture |
| A10 | no | none | none | capability-verdict n/a, usable-capture-routes 1 |

## Parent disposition (step 3.25)
A5 fired: status contribution partial. Cause: the first candidate-fixes.md classed the cards as consensus although they differed on gate placement. Remedy taken: Wave 4 was run (adversarial protocol, quick depth, 3 advocates), candidate-fixes.md was corrected to `competing placements`, the report was rewritten from the merged proposal, and the report is revalidated (run 2). Status is not set to success until run 2 says so.
