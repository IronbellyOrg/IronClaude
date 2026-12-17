# Evidence Validation Report (run 2, final; persisted by the parent on receipt, condensed)

**Report under validation**: REPORT.md.draft as of 2026-12-01T22:31:01Z
**Timestamp**: 2026-12-01T22:31:09Z
**Total citations**: 26 (anchors grouped by claim; about 70 individual line anchors)
**Verified**: 26; **Dropped**: 0; **Passed through (command, no reexec)**: 0
**Suggested report status**: success

The validator read every cited file at the cited line or range. Verified groups: settle.sh :763-765, :801, :875, :947, :956, :1040, :1089-1096, :1103-1110, :1160, :1247, :583, :792, :869, :940, :1103, :1183, :956-958, :1194-1197, :17, :21-22, :36; SKILL.md :62-63, :63-67, :89; refs/settle.md :25, :28, :32, :36, :61; refs/result.md :27, :66; templates/result.md:12; docs/designs/sc-closeout.md :180, :187, :232, :235, :285, :359, :412; tests/skills/test_closeout_protocol.py :2548-2559, :2607, :4129-4136, :4106-4109, :4026-4034, :4097-4109, :2886, :2894, :2901, :3099, :3118, :3173, :3628, :3784, :2905, :3134, :3013-3019; tests/commands/test_closeout_command.py:135 (the `def` line; the docstring is at :136-141); behaviour-definitions.md row 1 (checked against the in-repo artifact only, the upstream cli/cli source was not re-fetched).

The load-bearing negative claim was checked directly: `mergedAt`, `MERGED` and `.state` appear in settle.sh only at `:583`, `:728`, `:745`, `:763`, `:956`, `:962`, `:977-988`, `:1024-1040` and the issue-state reads, none a branch on the target PR's merge state.

## Structural assertions
| id | fired | flag | consequence | note |
|---|---|---|---|---|
| A1 | no | none | none | static missing-guard headline, no enum token; observation-corpus clause skipped (observation_paths empty) |
| A2 | skipped | none | none | input absent: diff_path |
| A3 | no | none | none | Date within 5 minutes of the supplied mtimes; not T00:00:00Z |
| A4 | no | none | none | verdict `blocked` is in the allowed set |
| A5 | no | none | none | candidate-fixes.md says competing placements and records that Wave 4 ran; adversarial artifacts exist; the conjunctive condition (static evidence together with consensus and no adversarial run) is not met |
| A6 | skipped | none | none | no Reference-context value authored |
| A7 | no | none | none | RUN-SITE names a concrete path |
| A8 | no | none | none | OBSERVE-VIA is same-shell |
| A9 | skipped | none | none | no reference-arm observation |
| A10 | no | none | none | capability-verdict n/a |

## Notes
- A5 judgement call: read literally, the second A5 clause ("or the calibration file states the evidence class is none/static") would fire on any `source_static` calibration. The validator applied the conjunctive reading it was given (static evidence together with consensus and no adversarial run). Under the literal reading the status would be `partial`. The report states the runtime half as unobserved and lists the five pending measurements and the pending live `mergedAt` check under Grounding Gaps and Next Steps.
- Unverified claims outside the citation set (not cited as file:line): the 5-file plugin drift (marked inferred in the report) and the counts "at least ten entry calls and about twenty task calls" (marked "to be counted").
- Minor: `tests/commands/test_closeout_command.py:135` is the function line; the docstring text is at :136-141.
