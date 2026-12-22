# Study owner30-s2 is superseded by owner30-s3

Date: 2026-12-20. Numbers, opaque ids and file names only.

- Superseded study: `owner30-s2` (freeze root prefix `45cdf3babd18...`, committed in ce295b90d).
- Superseding study: `owner30-s3` (freeze root prefix `f04699e35b64...`); its `study.json` states `"supersedes": "owner30-s2"`.
- Why: the judge calibration of `owner30-s2` ended `E-CALIBRATION-FAILED` as a real judge result: 56 of 56 calls valid; J1 `gpt-6-luna` 5 of 6 synthetic (missed `p05`), J2 `muse-ember-1.1` 4 of 6 synthetic (missed `p05` and `p06`); both pass the subtle (6 of 6) and control (2 of 2) sets. The record is `calibration-result-run2-study2.md` (a copy of the result file as it stood after that run).
- Ruling: the last `T17: Ruling:` line of `progress.md` (Option A: fresh probes, judge prompt unchanged).
- What changed in `owner30-s3`: 14 fresh invented probes in a new private folder; the two `insufficient_evidence` probes now state one requirement and say that the context gives no fact on whether either option meets it (in `owner30-s2` they said the options were identical, which reads as `equal`). Cases, arms, judges, repeats, thresholds, `judge.py`, `data/judge-prompt.md` and every frozen scorer are unchanged; no source or test file was edited in this pass.
- No scored call was made in `owner30-s2`: the 56 calls were calibration calls on invented probes only.
- Record kept untouched: the committed folder `.dev/decide-eval/studies/owner30-s2/` (9 files), the private `calibration.json` (`passed: false`), the private `calibration/J1` and `calibration/J2` folders, `frozen/`, `preflight/`, `study.key` and the old `probes-owner30-s2/` folder. One marker file `SUPERSEDED.md` was added inside the private root of `owner30-s2` (not read by the freeze); `eval verify` of `owner30-s2` exits 0 after it.
- Do not run `eval run`, `judge` or `score` on `owner30-s2`.
