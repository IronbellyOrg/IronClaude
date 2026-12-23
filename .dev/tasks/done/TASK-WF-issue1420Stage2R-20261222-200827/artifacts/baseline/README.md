# Baseline runs of the unchanged workflow

Job measured: "Test on Python 3.10" (job id `test`) of the workflow "Tests" (`.github/workflows/test.yml`), branch `integration`, event push. No hosted run was started to produce these numbers; only `gh run list`, `gh run view` and (by the coordinator, for the record folder) `gh run download` were used.

## Kept runs

Each kept run succeeded, shows the job with conclusion success, and has at its head commit the same blob of `.github/workflows/test.yml` as this checkout (`0d8076a5bccf207ef5cd15f5b2407b133eb0fea2`). The saved jobs file is `run-<id>.json` in this folder.

| Run id | Link | Commit | Created (UTC) | Job time (s) |
|---|---|---|---|---|
| 51099058235 | https://github.com/IronbellyOrg/IronClaude/actions/runs/51099058235 | cff812cbc | 2026-12-22 15:41 | 1,160 |
| 51100402816 | https://github.com/IronbellyOrg/IronClaude/actions/runs/51100402816 | 628827f41 | 2026-12-22 15:47 | 1,305 |
| 51100472626 | https://github.com/IronbellyOrg/IronClaude/actions/runs/51100472626 | bdb0566f9 | 2026-12-22 15:47 | 880 |
| 51107778792 | https://github.com/IronbellyOrg/IronClaude/actions/runs/51107778792 | b8cadc261 | 2026-12-22 16:19 | 1,274 |
| 51107907492 | https://github.com/IronbellyOrg/IronClaude/actions/runs/51107907492 | 8f6e5411d | 2026-12-22 16:20 | 943 |
| 51151346015 | https://github.com/IronbellyOrg/IronClaude/actions/runs/51151346015 | 7959bdb7a | 2026-12-22 19:38 | 1,072 |

`report.txt` (output of `scripts/ci_selection.py report --baseline` over the six files): median 1,116 s, one fifth of it 223.2 s, verdict NOT DEMONSTRATED (no candidate run exists yet).

## Baseline spread

Largest minus smallest job time: 1,305 - 880 = 425 s (38 percent of the median). A 5x claim needs the final runs to clear this noise; Task 13 asks for at least three final runs.

## Runs left out

All 24 other runs in the list of the 30 latest successful integration push runs (ids 51097592013 down to 50916816950, created 2026-12-21 22:40 to 2026-12-22 15:35 UTC): the blob of `.github/workflows/test.yml` at their head commit differs from this checkout's (checked for each: 3 runs hold `e7e775a1b...`, for example run 51097592013 at 334a43a72, and 21 runs hold `844c434f0...`), so they ran a different job graph. Runs of other events or branches, and failed runs, are not in the list (the list filter is push, branch `integration`, success).

## Disclosure

The kept runs are on six different commits, because no single commit has three runs of the unchanged workflow. Only the workflow file is identical across them; test code and other files differ. This weakens the comparison with the final runs and is stated again in Task 13.

Runner facts (workers, versions, pytest 8.2 statement): `runner-facts.md`.
