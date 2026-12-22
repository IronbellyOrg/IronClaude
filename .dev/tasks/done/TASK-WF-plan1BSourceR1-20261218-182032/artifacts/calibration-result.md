# Task 17 result: calibration of both judges (LR-2), fourth run, study owner30-s4: PASSED

Result: `calibrate` exit code 0, `calibration.json` `passed: true`. Numbers, probe ids and rule ids only; no probe text, no raw replies, no reasons.

Earlier runs, kept as records: `calibration-result-run1-study1.md` (harness defect), `calibration-result-run2-study2.md` (both judges missed the `insufficient_evidence` probes), `calibration-result-run3-study3.md` (both judges missed `p06`; same file also in `restart-20261220/`).

## Command

`uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s4`

- Study `owner30-s4`, freeze root prefix `e7f284a62f28...`, committed locally in 41c527b03 (2026-12-20T20:18:13Z) before the run; `eval verify --require-committed` exit 0 (`restart-20261220/s4-committed.md`). Last stdout line: `calibrate sets_present=synthetic,subtle,control`.
- 56 of 56 calls valid, 0 invalid, 0 unjudged, 0 retries; 20:18:24Z to 20:19:35Z (about 71 seconds). Raw run output: `restart-20261220/s4-calibrate.out` and `.err`.
- Judges: J1 `gpt-6-luna`, J2 `muse-ember-1.1`, both effort high. The only change from study 3 is the reworded `equal` / `insufficient_evidence` sentences of `data/judge-prompt.md` (owner ruling "917 b") and the fresh probes. No `eval run` was started; no scored call exists.

## Counts per judge and set (both orders folded)

| Judge | Synthetic (needs 5 of 6, both `insufficient_evidence` right) | Subtle (needs 4 of 6, at most 1 `equal`) | Control (both `equal`) |
|---|---|---|---|
| J1 `gpt-6-luna` | 6 of 6, 0 `equal`. Passes. | 6 of 6, 0 `equal`. Passes. | 2 of 2. Passes. |
| J2 `muse-ember-1.1` | 6 of 6, 0 `equal`. Passes. | 6 of 6, 0 `equal`. Passes. | 2 of 2. Passes. |

No probe was missed by either judge. No real-case probe set was present (14-item form).

Caveat: the prompt wording and the probes changed together, so the pass cannot say which change fixed the earlier misses; and the probes were written after three failures, though never tuned against a judge reply.
