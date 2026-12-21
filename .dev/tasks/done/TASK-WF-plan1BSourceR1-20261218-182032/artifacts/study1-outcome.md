# Task 19 outcome: Phase 2 baseline, study owner30-s4

Numbers, arm ids and opaque case ids only. The study ran on n = 15 cases (E = 15; case `c16` was dropped by the case audit, so the plan's 16 became 15) with the weekly cap waived (10 of the 16 eligible cases come from one ISO week; owner approval of 2026-12-18). The plan text says `owner30-s1`; this study is `owner30-s4`, under the `T17: Ruling:` line of `progress.md` (owner words "917 b"). Freeze root prefix `e7f284a62f28...`. Full tables: `.dev/decide-eval/studies/owner30-s4/report-public.md` and `scores/scores.json`.

Not an equivalence result; offloading is the owner's call.

## Pre-registered comparisons

k+ is the number of comparable cases whose score is above 0 (the first-named arm scores higher in the case) and k- the number whose score is below 0; the rule is the `k_plus` and `k_minus` lines of `src/superclaude/cli/review/decide/eval/score.py` (`report-public.md` prints the counts and does not define them). Every comparison had 15 comparable cases or 14 with `c08` not comparable. Judge calls: 56 (bound 152); all VALID.

| Comparison | Outcome | k+ | k- | Sign-test p | Clopper-Pearson interval for k+/(k+ + k-) | Minimum significant split |
|---|---|---|---|---|---|---|
| `panel-small3` against `v0-t1b` (primary) | NOT SHOWN WORSE | 3 | 3 | 1.000 | 0.118 to 0.882 | 6 to 0 (6 discordant cases) |
| `panel-small2` against `v0-t1b` (secondary) | NO VERDICT (2 of 6 required pairs unresolved; worst case LEANS WORSE) | 2 | 5 | 0.453 | 0.037 to 0.710 | 7 to 0 (7 discordant) |
| `panel-small3` against `v0-t3` (secondary) | NO VERDICT (1 of 6 required pairs unresolved; `c08` not comparable; worst cases LEANS WORSE and NOT SHOWN WORSE) | 2 | 3 | 1.000 | 0.053 to 0.853 | none reaches p below 0.05 (5 discordant) |
| `panel-small2` against `v0-t3` (secondary) | NO VERDICT (2 of 7 required pairs unresolved; `c08` not comparable; worst cases LEANS WORSE) | 2 | 6 | 0.289 | 0.032 to 0.651 | 8 to 0 (8 discordant) |
| `panel-wonsol` | reported without an offload outcome (FR-A-047): not-worse rate Q 1.000, 15 valid cases, 0 INVALID | n/a | n/a | n/a | n/a | n/a |

Also in the report, read as panel-versus-model: `v0-t3` against `v0-t1b` is NO VERDICT (k+ 3, k- 1, p 0.625; 1 of 5 required pairs unresolved).

Not-worse rate Q per arm (95 percent bootstrap interval): `v0-t1b` 0.949 (0.872 to 1.000), `v0-t3` 0.976 (0.929 to 1.000), `panel-small3` 0.857 (0.667 to 1.000), `panel-small2` 0.810 (0.643 to 0.929), `panel-wonsol` 1.000.

## Reading, in plain terms

- No pre-registered comparison reached a result: with 15 cases and 5 to 8 discordant cases per comparison (6, 7, 5 and 8), none reached the minimum significant split. The primary one (`panel-small3` against `v0-t1b`) split 3 to 3, so no difference was detected and none is ruled out.
- `panel-small2` had more cases against it than for it in both comparisons with a single-model arm (2 to 5 against `v0-t1b`, 2 to 6 against `v0-t3`), but each has NO VERDICT because required pairs were unresolved, and neither reaches the 7-to-0 or 8-to-0 split needed.
- Seven chairs were not run after a failed seat (`panel-small2` 5, `panel-small3` 2), and `v0-t1b` had 2 unparseable replies; these count as failed rows (`panel-small2` 5, `panel-small3` 2, `v0-t1b` 2) in the report.

## Limits of this result

- Calibration passed on the fourth run, after the judge prompt wording and the probes changed together (`calibration-result.md`); the pass does not show which change fixed the earlier misses, and the reworded prompt may judge the real cases differently.
- The 6-word audit (`restart-20261220/s4-audit.log`) found 0 hits in 641 prompt files, but for all 15 cases the owner words are shorter than 6 words, so it could not search them (15 notes); this audit gives no evidence for those 15 cases. `eval leak-guard` also compares 6-word sequences, so its "0 hits" says nothing about those 15 cases either.
- `c08` is not comparable in three comparisons (`panel-small3` against `v0-t3`, `panel-small2` against `v0-t3`, and `v0-t3` against `v0-t1b`; too few resolved pairs).
- `eval score` ran once (`s4-score.log`: exit 0) and a second run is refused with `E-ALREADY-SCORED` (exit 1).
