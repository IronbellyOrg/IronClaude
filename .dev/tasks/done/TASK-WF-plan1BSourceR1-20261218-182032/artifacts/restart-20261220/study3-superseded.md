# Study owner30-s3 is superseded by owner30-s4

Date: 2026-12-20. Numbers, opaque ids and file names only.

- Superseded study: `owner30-s3` (freeze root prefix `f04699e35b64...`, committed in 77a2948d5).
- Superseding study: `owner30-s4` (freeze root prefix `e7f284a62f28...`); its `study.json` states `"supersedes": "owner30-s3"`.
- Why: the calibration of `owner30-s3` ended `E-CALIBRATION-FAILED` as a real judge result (record: `calibration-result-run3-study3.md`): 56 of 56 calls valid; both judges 5 of 6 synthetic, both answering `equal` on the `insufficient_evidence` probe `p06` in both orders; subtle 6 of 6 and control 2 of 2 for both.
- Ruling: the last `T17: Ruling:` line of `progress.md` (Option B, owner words "917 b" relayed by the coordinator on 2026-12-20).
- What changed in `owner30-s4`: the `equal` and `insufficient_evidence` sentences of `data/judge-prompt.md` (line 8) are reworded and nothing else in the prompt; the prompt sha256 is now `96063b40b9a1...` (was `34dfb839851e...`; the pin in `tests/review/decide/eval/test_judge.py` is updated); 14 fresh invented probes in a new private folder (new scenarios; the two `insufficient_evidence` items again state one requirement and give no fact on whether either option meets it). Cases, arms, judges, repeats, thresholds, the judge-call bound and every frozen code module are unchanged.
- No scored call was made in `owner30-s3`.
- Record kept untouched: the committed folder `.dev/decide-eval/studies/owner30-s3/`, the private `calibration.json` and `calibration/` folders, `frozen/`, `study.key` and `probes-owner30-s3/`. One marker `SUPERSEDED.md` was added in the private root of `owner30-s3`.
- Do not run `eval run`, `judge` or `score` on `owner30-s3`.
