# Evidence validation (Wave 5, evidence-validator agent, full re-read)

Input: `adversarial/merged-output.md` rows 1-17 and `artifacts/coverage-matrix.json` rows INF-001 to INF-038. The agent has no Write tool; the orchestrator saved its returned result here.

## Totals

- citations_total: 126 (88 in Deviations rows 1-17, 38 INF quotes)
- citations_revalidated: 126
- citations_dropped: 1
- line_off_count: 1
- rows that lose all load-bearing evidence: 0
- INF rows: 38 of 38 MATCH (whitespace-normalised substrings of the cited source lines)

## Dropped

| Row | Citation | Reason |
|---|---|---|
| 12 | design.md:128 | Line 128 says only that the `orca terminal read` field for "exited" is UNVERIFIED; it says nothing about `close` on an already-exited terminal. Row 12 keeps its plan citations (plan:65, :70, :190). |

## Line off (Note, kept)

| Row | Cited | Actual | Content |
|---|---|---|---|
| 9 | `test_release_testing_protocol.py:1344-1347` (delete range) | 1344-1346 | Line 1347 is a different assert ("rows of the other runners do not wait for it"), which `SKILL.md:82` still satisfies. |

## Wording defects (not drops)

1. Row 5: "holds none of the script's flags" is false; `--head` and `--file` are in the fixed list (`common.sh:92`). The conclusion holds because `--workspace`, `--environment`, `--version`, `--terminal`, `--line`, `--out`, `--folder`, `--shell`, `--source` and `--path-first` are missing. Read "most", not "none".
2. Row 9: the delete range is 1344-1346.
3. Row 6: `/tmp/d08` is not on G17 133-137; G17:209 and the design name it.

## Kept

Every other citation of rows 1-17 was re-read and KEPT, including: `test_release_testing_build_template.py:1770` and `G01-routing-help.md:68` (row 1); `G01-routing-help.md:28` (row 2); `G06-pr-git-closeout.md:5`, `:17`, `:171`, `:295`, `:305` (row 3); `test_release_testing_protocol.py:1048-1051` and `refs/run.md:12` (row 4); `common.sh:92-93`, `:106`, `:167`, `:77-80` and design.md:36, :41-58, :48, :51 (row 5); the four reuse-only fixture steps, `run-test.sh:51`, `:228`, `:150-157`, D05:107-108, :300 (row 6); D05:174-175 and design.md:56 (row 7); D05:168, :171 and `G17-session-ccsession.md:207` (row 8); `SKILL.md:82` (row 9); source.md:25, design.md:47, :102, :121 and `proof/before.txt:5-6` (row 10); plan:66, :68, :105, :182 (row 11); `proof/typing-3.txt:1`, `proof/home-env.txt:8` (row 16).

## Unchecked

Claims with no file:line (for example "`gh repo view` prints `PUBLIC`" in row 17) were not re-run.
