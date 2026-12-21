# Task 17 result: calibration of both judges, third run, study owner30-s3

Result: `E-CALIBRATION-FAILED` (exit code 1). Numbers, probe ids and rule ids only; no probe text, no raw replies, no reasons.

## Command

`uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s3`

- Study `owner30-s3`, freeze root prefix `f04699e35b64...`, committed locally in 77a2948d5 (2026-12-20T18:25:32Z) before the run; `eval verify --require-committed` exit 0 (`s3-committed.md`).
- Last stderr line: `E-CALIBRATION-FAILED: judge(s) failed calibration: J1, J2`. 56 of 56 calls valid, 0 invalid, 0 unjudged, 0 retries; the run took about 77 seconds (18:25:43Z to 18:27:00Z).
- Judges: J1 `gpt-6-luna`, J2 `muse-ember-1.1`, both effort high. Judge prompt and all frozen code unchanged. Nothing was edited, moved or deleted. No `eval run` was started.

## Counts per judge and set (both orders folded)

| Judge | Synthetic (needs 5 of 6, both `insufficient_evidence` right) | Subtle (needs 4 of 6, at most 1 `equal`) | Control (both `equal`) |
|---|---|---|---|
| J1 `gpt-6-luna` | 5 of 6, 1 `equal`. Fails: `p06` folded to `equal` (both orders `equal`). `p05` right (one order `equal`, one `insufficient_evidence`). | 6 of 6, 0 `equal`. Passes. | 2 of 2. Passes. |
| J2 `muse-ember-1.1` | 5 of 6, 1 `equal`. Fails: `p06` folded to `equal` (both orders `equal`). `p05` right. | 6 of 6, 0 `equal`. Passes. | 2 of 2. Passes. |

The rule "both `insufficient_evidence` examples must be right" is what fails each judge. Compared with `owner30-s2` (J1 5 of 6, J2 4 of 6, both missing `p05`), the clearer wording fixed `p05` for both judges and J2's count rose to 5 of 6, but `p06` is still read as `equal` by both judges in both orders. The four clear synthetic items, all six subtle items and both controls are right for both judges. No judge reply or reason was read.

## Reading (hypothesis, not verified)

Three runs, two probe sets, and the same kind of miss on the `insufficient_evidence` label. The prompt's rule line for `equal` and `insufficient_evidence` is the next suspect (the earlier agent expected the same). Option B (rewording `data/judge-prompt.md`) is not approved, so Task 17 stays failed and Tasks 18 to 20 do not run until the owner rules.
