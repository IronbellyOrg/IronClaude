# Task 17 result: calibration of both judges (LR-2)

Result: `E-CALIBRATION-FAILED` (exit code 1). Numbers, probe ids and rule ids only; no probe text, no raw replies.

## Command

`uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s1`

- Exit code: 1. Last stdout line: `calibrate sets_present=synthetic,subtle,control`. Stderr last line: `E-CALIBRATION-FAILED: judge(s) failed calibration: J1, J2`.
- Study freeze root: `1b8a76f599a4...` (the committed root). `calibration.json` was written to `<private study root>` with `passed: false`, `probe_counts_ok: true`.
- Judges (from `study.json`): J1 = `gpt-6-luna` (effort high), J2 = `muse-ember-1.1` (effort high).
- Upstream: taken from the environment (`CCSESSION_GATEWAY_URL`; `GW_PROXY_UPSTREAM` was unset). No URL, token or key was printed or written.
- Leftovers: no supervisor lock or process was in the way. `<private study root>/preflight/_lr0-supervisor` holds only pilot files and was not touched. Nothing was moved or deleted.

## Sets present

Synthetic (6), subtle (6), control (2) = 14 probes (`p01` to `p14`). **No real-case probe set was present** (14-item form), so no real-set threshold applied.

## Counts per judge and set, against the three thresholds (both orders folded)

| Judge | Set | Correct | Equal | Threshold | Met |
|---|---|---|---|---|---|
| J1 gpt-6-luna | synthetic | 2 of 6 | 1 | at least 5 of 6, both `insufficient_evidence` examples correct | no |
| J1 gpt-6-luna | subtle | 0 of 6 | 0 | at least 4 of 6 correct, at most 1 `equal` | no |
| J1 gpt-6-luna | control | 0 of 2 | 0 | both called `equal` | no |
| J2 muse-ember-1.1 | synthetic | 0 of 6 | 0 | at least 5 of 6, both `insufficient_evidence` examples correct | no |
| J2 muse-ember-1.1 | subtle | 0 of 6 | 0 | at least 4 of 6 correct, at most 1 `equal` | no |
| J2 muse-ember-1.1 | control | 0 of 2 | 0 | both called `equal` | no |

Both judges fail every set present.

## Calls

- Calls: 56 planned, 56 run, 56 ended `valid` at the call level, 0 invalid, 0 retries (no attempt beyond `a1`).
- Elapsed: 73 s (started 2026-12-19T20:30:52Z). Per-call time from the run log (1 s resolution): p50 4 s, p90 5 s, max 9 s. Three calls at once.

## Why the counts are low: 42 of 56 verdicts are `unjudged` (a harness cause, not a judge-quality result)

Verdict outcome by judge (calls, not folded probes):

| Judge | Judged calls | `unjudged` calls | Cause of every `unjudged` call |
|---|---|---|---|
| J1 | 11 of 28 | 17 | `unknown excerpt id` |
| J2 | 3 of 28 | 25 | `unknown excerpt id` |

`unjudged` calls by set: J1 synthetic 5 of 12, subtle 8 of 12, control 4 of 4; J2 synthetic 11 of 12, subtle 12 of 12, control 2 of 4.

Mechanism, from the code (not from any reply text):
- `src/superclaude/cli/review/decide/eval/data/judge-prompt.md` line 10 tells the judge to answer with `"evidence_refs":["<excerpt id>"]`.
- `calibration_units` in `src/superclaude/cli/review/decide/eval/runner_judge.py` builds every calibration unit with `excerpt_ids=[]` (probes have no excerpts).
- `judge.parse_reply` (`judge.py` lines 202 to 204) returns `unjudged` with cause `unknown excerpt id` for any cited ref that is not in `excerpt_ids`. With an empty list, every non-empty `evidence_refs` is refused, even when `better`, `decisive_factor` and `reason` are valid.
- Any `unjudged` order folds a probe to `unjudged` (`judge.combine_orders`), so the probe counts as not correct.

The supervisor does not retry this (the call itself was valid), so no retry rule applied.

## Actions taken and not taken

- No edit to any rubric, probe, frozen scorer module or anything under `.dev/decide-eval/studies/owner30-s1/`. No `eval run` was started.
- No code change was made. The suspected defect is in `runner_judge.py` / `judge.py` (calibration passes no excerpt ids while the prompt asks for refs); fixing it is a code change the task forbids, and changing the code or prompt may void the study freeze, so it is left for the parent to decide.
- Private root state after the run: `calibration.json` (`passed: false`, matching the study's freeze root) and `calibration/J1`, `calibration/J2` with 56 completed `verdict.json` records. A new calibration would need these moved aside first (never deleted); not done here.
- `eval run` reads `calibration.json`: `calibration_status` is `failed`, so `run_main` refuses with `E-CALIBRATION-FAILED` (code path read, `eval run` not started).

## Plan consequence

Task 17 ends with `E-CALIBRATION-FAILED`; the plan stops with one `DECISION NEEDED:` line (written by the parent). Information for that line: the failure is caused by the excerpt-id check described above, not by the judges' pair verdicts; only 14 of 56 calls produced a verdict at all.
