# Evidence validation (Wave 5, evidence-validator agent, full re-read)

Input: `adversarial/merged-output.md` rows 1-21 and the Correctness gaps row; `artifacts/coverage-matrix.json` rows INF-001 to INF-018. The agent has no Write tool; the orchestrator saved its returned result here.

## Totals

- citations_total: 134 (row citations; the 18 INF quotes are counted separately)
- citations_revalidated: 133
- citations_dropped: 1
- line_off_count: 2
- rows that lose all load-bearing evidence: none
- INF rows: 18 of 18 MATCH against `source.md` (whitespace-normalised)

## Dropped

| Row | Citation | Reason |
|---|---|---|
| 17 | plan `:24` | Line 24 is the "Not edited" list (`record.sh`, `human_rows`, the design doc); it says nothing about Tier A and B waiting or about SKIP. Not load-bearing; row 17 stands on `common.sh:427-442`, `refs/run.md:12`, `:17` and plan 30, 86, 111. |

## Line off (Note, kept)

| Row | Cited | Actual | Content |
|---|---|---|---|
| 20 | `design.md:62` | 64 | "only when no live session is open" prose |
| 20 | `design.md:95` | 97 | "Wave 3 runs `ready` ... only after every live session ... is closed" |

## Kept

Every other citation of rows 1-21 and the Correctness gaps row was re-read at its cited lines and KEPT. Key confirmations: `refs/promote.md:71` and test pin `test_release_testing_protocol.py:1086` (row 1); `refs/run.md:33` and pins `:1032-1035` (row 2); the exact 7-script list at `test_release_testing_e2e_install.py:849-857` and the G01 presence-loop assert at `test_release_testing_build_template.py:1772-1777` with `G01-routing-help.md:68` (row 3); `design.md:94` clone-and-run block absent from the plan (row 4); `XC-cross-cutting.md:289-291`, `:364-366` (row 5); `source.md:1` "one implementation task" (row 6); plan 121 and 143 are the only `--path-first ../bin` uses, `design.md:46`, `XC-cross-cutting.md:276`, `:285`, `:289`, `proof/typing-2.txt:28`, `:46` (row 12); `G07-issue-pipeline.md:158`, `G10-eval.md:67`, `:101` (row 14); `D05:168`, `:171`, `D14:13`, `:407`, `D09:441`, `:466` (row 15); `SKILL.md:104` (row 16); the six file-tests tests at `test_release_testing_file_tests.py:887`, `:1288`, `:1335`, `:1348`, `:1363`, `:1365`, `:1484-1486`, `:1529-1533` (row 18).

## Wording notes (not citation failures)

- Row 19: "survives template moves" is not stated by a cited line; plan 22 only says `/tmp` is emptied.
- Row 21: "only the promote test scans every script" is loose; the protocol test at `:135-140`, `:596` also scans scripts through `rglob`.
- Row 13: "every Tier C setup ends with a `cd`" is a generalisation; other groups were not all checked.
- Row 17: "16 rows" comes from `design.md:7`, which the row does not cite.

## Not checked

`tests/skills/test_release_testing_templates.py` and `tests/commands/test_release_testing_command.py` pins (the merged card flags them as unread).
