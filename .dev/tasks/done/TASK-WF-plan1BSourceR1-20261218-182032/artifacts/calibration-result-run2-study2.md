# Task 17 result: calibration of both judges (LR-2), rerun on study owner30-s2

Result: `E-CALIBRATION-FAILED` (exit code 1). Numbers, probe ids and rule ids only; no probe text, no raw replies, no per-probe reasons.

The first run on study `owner30-s1` is kept in `calibration-result-run1-study1.md`; that run was superseded by this one (its failure was a harness defect, fixed in `judge.py` before study `owner30-s2` was frozen).

## Command

`uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s2`

- Exit code: 1. Last stdout line: `calibrate sets_present=synthetic,subtle,control`. Last stderr line: `E-CALIBRATION-FAILED: judge(s) failed calibration: J1, J2`.
- Study: `owner30-s2`, freeze root prefix `45cdf3babd18...` (committed locally in ce295b90d before the run). `calibration.json` was written to `<private study root>` with `passed: false`, `probe_counts_ok: true`, matching freeze root.
- Judges (from `study.json`): J1 = `gpt-6-luna` (effort high), J2 = `muse-ember-1.1` (effort high).
- Upstream: taken from the environment (`GW_PROXY_UPSTREAM` fallback to `CCSESSION_GATEWAY_URL`). No URL, token or key was printed or written.
- Nothing under `.dev/decide-eval/studies/`, no source file, no test file and no frozen scorer was edited. No `eval run` was started. Nothing in the private root was deleted or moved.

## Sets present

Synthetic (6, `p01` to `p06`), subtle (6, `p07` to `p12`), control (2, `p13`, `p14`) = 14 probes. **No real-case probe set was present** (14-item form), so no real-set threshold applied.

## Counts per judge and set, against the three thresholds (both orders folded)

| Judge | Set | Correct | Equal | Threshold | Met |
|---|---|---|---|---|---|
| J1 gpt-6-luna | synthetic | 5 of 6 | 1 | at least 5 of 6, both `insufficient_evidence` examples correct | no (`p05` folded to `equal`; the set's own pass flag is false, and `p05` is the only miss, so it is an `insufficient_evidence` example) |
| J1 gpt-6-luna | subtle | 6 of 6 | 0 | at least 4 of 6 correct, at most 1 `equal` | yes |
| J1 gpt-6-luna | control | 2 of 2 | 2 | both called `equal` | yes |
| J2 muse-ember-1.1 | synthetic | 4 of 6 | 2 | at least 5 of 6, both `insufficient_evidence` examples correct | no (`p05` and `p06` both folded to `equal`) |
| J2 muse-ember-1.1 | subtle | 6 of 6 | 0 | at least 4 of 6 correct, at most 1 `equal` | yes |
| J2 muse-ember-1.1 | control | 2 of 2 | 2 | both called `equal` | yes |

Both judges fail the synthetic set only. In every other set both judges meet the threshold. The misses are `insufficient_evidence` probes called `equal`. J1 gave `insufficient_evidence` in one order of `p06` and `equal` in the other, which folds to `insufficient_evidence` (correct).

## Calls

- Calls: 56 planned, 56 run, 56 valid and complete at the call level, 0 invalid, 0 retries (every call is attempt `a1`; no `retryable` record).
- Elapsed: 73 s (2026-12-19T20:55:13Z to 20:56:26Z). Per-call time from the run log (1 s resolution): p50 4 s, p90 5 s, max 7 s. Three calls at once.

## Unjudged

0 of 56 verdicts were `unjudged`; no `cause` is set on any record. Verdict words over calls: J1 10 `o1`, 10 `o2`, 7 `equal`, 1 `insufficient_evidence`; J2 10 `o1`, 10 `o2`, 8 `equal`, 0 `insufficient_evidence`. The harness defect of the first run (`unknown excerpt id`, 42 of 56 calls) is gone: this failure is a real judge result on the `insufficient_evidence` probes, not a parse defect.

## State after the run

- `<private study root>/calibration.json` (`passed: false`, freeze root equal to the study's) and `calibration/J1`, `calibration/J2` with 56 completed `verdict.json` records.
- `eval run` reads `calibration.json` through `calibration_status` (`runner.py`, `run_main`): the status is `failed`, so `run_main` refuses with `E-CALIBRATION-FAILED` (code path read; `eval run` not started).
- Per the plan, the rubric is never edited until a judge passes; a new study id with fresh probes is needed. The plan stops with one `DECISION NEEDED:` line (written by the parent).

Pass or fail: `E-CALIBRATION-FAILED`.
