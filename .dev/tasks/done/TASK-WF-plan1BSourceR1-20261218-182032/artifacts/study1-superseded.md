# Study owner30-s1 is superseded by owner30-s2

Date: 2026-12-19. Numbers, opaque ids and file names only.

- Superseded study: `owner30-s1` (freeze root prefix `1b8a76f599a4...`, committed in e5ab0cf85).
- Superseding study: `owner30-s2` (freeze root prefix `45cdf3babd18...`); its `study.json` states `"supersedes": "owner30-s1"`.
- Why: the judge calibration of `owner30-s1` ended `E-CALIBRATION-FAILED` (both judges, every probe set) through a harness defect, not a judge result. `judge.parse_reply` turned any cited `evidence_refs` entry into `unjudged` ("unknown excerpt id") although a calibration probe has no excerpts (and none of the 15 built cases has one); 42 of 56 calibration calls ended `unjudged` for that cause alone (details in `calibration-result.md`). The coordinator's Ruling (last `T17: Ruling:` line of `progress.md`) ordered the fix, a new study id with fresh probes, and this marking.
- The fix is in code frozen by `owner30-s2` (`judge.py` and, for the probes folder, `leak.py`), so the study 1 freeze could not be kept.
- No scored call was made in `owner30-s1`: there is no `runs/` folder and no `scores`; the 56 calls of `calibration-result.md` were calibration calls on invented probes only.
- What stays as the record, untouched: the committed folder `.dev/decide-eval/studies/owner30-s1/` (9 files, nothing edited), the private `calibration.json` (`passed: false`), the private `calibration/J1` and `calibration/J2` folders (56 `verdict.json` files), the private `frozen/` copy, `preflight/`, `comments.json`, `study.key`, and the old `probes/` folder (14 probes), none moved, edited or deleted.
- One marker file was added inside the private root of `owner30-s1`: `SUPERSEDED.md` (a short note; it is not read by the freeze). `eval verify --study .dev/decide-eval/studies/owner30-s1` exits 0 before and after it (the only reported environment changes are the repository head and the launcher `runner.py` digest).
- Do not run `eval run`, `judge` or `score` on `owner30-s1`; it cannot start anyway (`calibration.json` says failed).
