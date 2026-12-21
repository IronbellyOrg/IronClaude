# Limits text at n = 15: what changed and why (Task 14)

Files: `src/superclaude/cli/review/decide/eval/data/limits-text-n15.md` and
`.dev/issues/917/tracks/track-a/section-10-n15.md` (byte-identical). Made by the method of
`limits-n16-changes.md` (Task 5). The n = 30 and n = 16 files are untouched. Numbers and rule ids only.
Reason for n = 15: the case audits left 15 of 16 study cases (one dropped, rule id `E-MAP`).

The n = 15 file differs from the n = 30 text only in lines 8 and 21 (the same two lines as n = 16).

## Changed figures

| # | Where | n = 16 text | n = 15 text | Computation |
|---|---|---|---|---|
| 1 | "Equivalence." bullet, interval width | about ±0.22 at 8 of 16 (0.28 to 0.72) | about ±0.23 at 8 of 15 (0.30 to 0.75) | `stats.wilson(8, 15)` = 0.301 to 0.752; half-width 0.2254, printed 0.23; 8 is round(15 / 2) |
| 2 | same bullet, second interval | the interval for 11 of 16 is 0.44 to 0.86 | the interval for 10 of 15 is 0.42 to 0.85 | `stats.wilson(10, 15)` = 0.417 to 0.848; 10 of 15 (0.67) is the counterpart of 20 of 30 |
| 3 | "Too small to call", rate gap | about 0.20 (3 cases of 16) | about 0.20 (3 cases of 15) | round(0.20 x 15) = 3 |
| 4 | "Too small to call", last sentence | totals 6 to 16, ends 12-3 and 13-3 | "At n = 15 ... by discordant total from 6 to 15, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2 and 12-3." | `stats.min_split(total)` for total 6 to 15; `stats.min_split(5)` is None, so 6 stays the floor |

## Kept figures

Every sign-test p value, the "6 discordant cases" floor, the "at least 6 to 9 times one way" range, the
FR-A-073 differing-count rule and the sentence "two arms 2 or 3 cases apart cannot be told apart" are
unchanged: none of them takes n as an input. At n = 15 a gap of 2 or 3 cases is 0.13 to 0.20, inside the
±0.23 width of figure 1, so the last claim still holds.

## Code and tests

No code changed: `report.limits_file(n)` finds `limits-text-n<n>.md` by name and `limits_heading(15)` gives
"What the eval can and cannot show at n = 15". Tests added to `tests/review/decide/eval/test_report.py`:
`test_n15_limits_file_is_pinned_and_served`, `test_n15_text_figures_are_recomputed_with_the_stats_module`,
`test_n15_text_differs_from_the_n30_text_only_in_the_two_n_dependent_lines`, and a `(15, 3)` case in
`test_the_range_sentence_gives_the_case_count_of_the_studys_n`. The existing
`test_every_packaged_n_text_equals_its_section_10_file` covers the copy. sha256 of the n = 15 file:
`9817936c371ce30b43f6b4595b5551d4a46fd9ae87c145f35ae5d2a394658594`.
