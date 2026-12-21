# Limits text at n = 16: what changed and why (Task 5)

Files: `src/superclaude/cli/review/decide/eval/data/limits-text-n16.md` and
`.dev/issues/917/tracks/track-a/section-10-n16.md` (byte-identical). The n = 30 file
`data/limits-text.md` and requirements section 10 are untouched. Numbers and rule ids only.

The pinned test `test_n16_text_figures_are_recomputed_with_the_stats_module` in
`tests/review/decide/eval/test_report.py` recomputes every figure below with
`stats.wilson`, `stats.sign_test` and `stats.min_split` and finds it in the text.
`test_n16_text_differs_from_the_n30_text_only_in_the_two_n_dependent_lines` shows only lines 8 and 21
differ from the n = 30 text.

## Changed figures

| # | Where | n = 30 text | n = 16 text | Computation |
|---|---|---|---|---|
| 1 | "Equivalence." bullet, interval width | at n = 30 is about ±0.17 at 15 of 30 (0.33 to 0.67) | at n = 16 is about ±0.22 at 8 of 16 (0.28 to 0.72) | `stats.wilson(8, 16)` = 0.280 to 0.720; half-width (0.720 - 0.280) / 2 = 0.22; the point is the middle rate (k/n = 0.5), as 15 of 30 was at n = 30 |
| 2 | same bullet, second interval | the interval for 20 of 30 is 0.49 to 0.81 | the interval for 11 of 16 is 0.44 to 0.86 | `stats.wilson(11, 16)` = 0.444 to 0.858, rounded to two places; 11 of 16 (0.69) is the n = 16 counterpart of 20 of 30 (0.67) |
| 3 | "Too small to call", rate gap | about 0.20 (6 cases of 30) | about 0.20 (3 cases of 16) | round(0.20 x 16) = round(3.2) = 3 |
| 4 | "Too small to call", new sentence at the end | none | "At n = 16 a paired comparison needs at least 6 discordant cases to reach p below 0.05 at all; the least lopsided split that does, by discordant total from 6 to 16, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2, 12-3 and 13-3." | `stats.min_split(total)` for total 6 to 16 gives (6,0) (7,0) (8,0) (8,1) (9,1) (10,1) (10,2) (11,2) (12,2) (12,3) (13,3); `stats.min_split(5)` is None, so 6 is the floor |

Two arms "2 or 3 cases apart" is a case count, not a rate, so it is kept (see below).

## Kept figures and the reason each does not depend on n

| Sentence or figure | Reason it does not depend on n |
|---|---|
| 6 to 0 gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021 | `stats.sign_test(a, b)` takes the two counts only; n is not an input |
| 7 to 1 gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039 | same: `stats.sign_test(7, 1)` and `stats.sign_test(10, 2)` |
| "with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077)" | the floor of 6 discordant cases comes from `stats.min_split(5)` being None, not from n |
| "at least 6 to 9 times one way" | counts of discordant cases, a sign-test threshold |
| two arms 2 or 3 cases apart cannot be told apart | a case count; at n = 16 it is a gap of 0.125 to 0.19, inside the ±0.22 width of figure 1, so the claim still holds |
| any `b`, `w`, `e` rate when the repeat's differing count is below 10 (FR-A-073) | rule on the differing count, frozen as `per_repeat_min_differing` 10 |
| the thresholds above (paired differences) | refers to the sign-test splits, which do not depend on n |
| every other bullet (judge, truth, ex ante, context, generality, tokens and time, batched use, shared judge errors, write-up, serving, interactive v0) | no figure tied to the case count |

## Report changes tied to the same figure (code, not text)

- The report heading is `limits_heading(n)` = "What the eval can and cannot show at n = <n>"; the
  heading is added by the report, not stored in the data file.
- `render` prints "The range exceeds 0.20 (<c> cases)" with c = round(0.20 x n): 6 at n = 30, 3 at
  n = 16 (the same computation as change 3). Tests: `test_the_range_sentence_gives_the_case_count_of_the_studys_n`.

## Method to repeat for another n (Task 14)

1. Copy `data/limits-text.md` to `data/limits-text-n<n>.md` (the filename carries the new n).
2. Interval bullet: choose the two rates (the middle one, k = n/2 rounded, and the one near two
   thirds); compute each with `stats.wilson(k, n)`; print to two places; the "about ±" figure is
   half the width of the middle interval.
3. Rate gap: round(0.20 x n) cases of n.
4. Minimum splits: for each discordant total from 6 up to n, `stats.min_split(total)`; list `a-b`;
   confirm `stats.min_split(5)` is None (the floor of 6).
5. Change nothing else; compare with the n = 30 file line by line (only the two lines above differ).
6. Copy the file byte for byte to `.dev/issues/917/tracks/track-a/section-10-n<n>.md`
   (`test_every_packaged_n_text_equals_its_section_10_file` checks this), add a sha256 pin, and
   extend the recompute test with the new figures.

## Packaging

No packaging entry was needed: `pyproject.toml` builds the wheel with `include = ["src/**", ...]`
and `force-include "src"`, which carries every file in `data/`. `pyproject.toml` is unchanged.
