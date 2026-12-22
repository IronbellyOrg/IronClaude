# Restart of 2026-12-20/21: Task 17 to Task 20 of package TASK-WF-plan1BSourceR1-20261218-182032

Numbers and ids only. Full detail is in `progress.md` and the files named below, all in this folder unless a path says otherwise.

| Task | State | Evidence |
|---|---|---|
| T17 calibration | complete, compliant, on study `owner30-s4` (fourth run; owner words "917 b" approved Option B) | `../calibration-result.md`; earlier runs `../calibration-result-run1-study1.md`, `../calibration-result-run2-study2.md`, `../calibration-result-run3-study3.md`; `s3-freeze.log`, `s4-freeze.log`, `s4-committed.md` |
| T18 baseline run | complete, verdict `missing` under a scoped acceptance (`T18: Ruling:`): 578 of 585 calls VALID, 7 chairs not run after a failed seat, 0 INVALID, 0 retries, 47 min | `../study1-run-status.md`; `s4-run.out`, `s4-run.err` |
| T19 judge, score, report | complete, compliant: 56 judge calls, audit 0 hits in 641 files, one score, second score refused | `../study1-outcome.md`; `.dev/decide-eval/studies/owner30-s4/report-public.md` and `scores/scores.json` (staged, not committed); `s4-judge.err`, `s4-audit.log`, `s4-score.log`, `s4-leak-guard-t19.log` |
| T20 criteria map | complete, compliant | `.dev/issues/917/criteria-coverage.md` (in the untracked folder `.dev/issues/917/`) |

Decisions made by this worker, each with a `Ruling:` line in `progress.md`: Option A (study 3) on the coordinator's brief; Option B (study 4) on the owner's "917 b"; study owner30-s4 in place of owner30-s1 for Tasks 18 to 20; the scoped reading of the T18.AC2 folder clause (the coordinator told this worker to decide).

Open: the managed final review and archive of the package were not run (they move the package out of `to-do/`); `superclaude review safety-scan` not run; nothing committed since `41c527b03`. Staged and uncommitted: `.dev/decide-eval/studies/owner30-s4/report-public.md`, `scores/scores.json` and `.dev/tasks`. The untracked source tree `src/superclaude/cli/review/decide/` (including the reworded `data/judge-prompt.md`), `tests/review/decide/`, `.dev/issues/917/` and the three unrelated modified files are not in any commit.
