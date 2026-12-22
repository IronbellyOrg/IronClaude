---
topic: "Make the Python 3.10 CI test job at least five times faster: measure where its 16 to 20 minutes go, compare splitting the suite across parallel jobs, faster collection and dropping low-value tests @.dev/issues/1420/issue-summary.md"
domain: code
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-22T06:05:00Z
---

# Seed Brief: ci-py310-speedup

Dialogue mode: non-interactive (no `--interactive`), so the three deep batches (clarify, validate, probe) were answered from the issue files, the CI logs and the repo, not from a person. Every answer below is evidence-backed or marked as an assumption.

## Problem Statement

The "Test on Python 3.10" job in `.github/workflows/test.yml` takes 16 to 20 minutes on every push and pull request to master, integration and staging. The latest run (50974996309, 2026-12-22) took 20m19s: about 39 s of checkout, uv setup, install and `make sync-dev`, then 19m38s in one `pytest -n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py` step on a 4-CPU runner (45,032 test items, 44,876 passed, pytest reported 1174 s, about 90 s of that before the first result). The owner wants at least 5x less elapsed time (issue 1420, "Target Should be reduction of 5x or more") and allows dropping tests or checks when their return on investment is too low (owner, 2026-12-16: "tests or checks should be able to be dropped if the ROI is not sufficient").

## Known Context

- Target arithmetic: one fifth of 20m19s is about 244 s. Fixed cost is about 130 s (39 s setup + about 90 s collection and worker start), so about 115 s is left for running tests, against about 1,085 s today, if the job stays one job.
- Approximate per-file cost (from log timestamps of run 50974996309, not timers): ten files hold about 2,000 of 3,130 matched worker-seconds. `tests/hooks/test_launch_level_guard.py` about 544 s (4,420 items, four `test_speed_large_commands` cases about 402 s), then `tests/skills/test_closeout_protocol.py` 264 s, `tests/unit/test_ccsession_tag.py` 238 s, `tests/hooks/test_launch_level_pre_push.py` 228 s, `tests/unit/test_ccsession_tiers.py` 176 s, `tests/skills/test_release_testing_record.py` 157 s, `test_release_protocol.py` 107 s, `test_release_testing_file_tests.py` 105 s, `tests/cli/reflect/test_shadow_exit_script.py` 91 s, `tests/skills/test_issue_orca_worktree.py` 90 s. 47 tests take 5 s or more.
- Even without those ten files, about 280 s of ideal 4-worker run time plus the fixed 130 s stay above 244 s, so dropping alone does not reach 5x for a single job.
- `pytest-xdist` is installed in the workflow only (not in the `dev` extra) so `uv.lock` and `scripts/dependency_baseline.txt` stay unchanged. `make test` is `uv run pytest` with no xdist.
- `tests/conftest.py` has a session-scoped autouse pollution guard (`_pollution_snapshot`) and a `pytest_collection_modifyitems` hook that skips `paid_real` tests; 89 test files read the `.claude/` mirrors that `make sync-dev` builds.
- `tests/cli/test_verify_sync_hooks.py` rewrites hook files in place, is excluded from the xdist run and runs serially at the end of the `lint` job; it must stay serial.
- Other jobs in the same workflow: `swarm-marker-matrix` (imm, inv), `lint`, `doctor-check`.

## Constraints

- Every dropped, merged or moved test or check is listed with time saved and the reason its return on investment is too low; everything kept still passes; collected tests and outcomes are compared before and after, including the serial hook tests (REQ-1420003).
- The measurement is before and after on comparable GitHub runners with run links recorded (REQ-1420002); numbers from a developer machine are not proof.
- 10 strategies are tried on different test batches, with results and risks recorded (REQ-1420004).
- No new dependency in the `dev` extra without updating `uv.lock` and `scripts/dependency_baseline.txt`.
- Timing-based tests (for example `test_speed_large_commands`) may turn flaky under more parallel workers.
- Only the coordinator pushes outward; this worker plans first (stage: plan), and implementation comes later.

## Success Criteria

- Job elapsed time of the Python 3.10 job, measured on GitHub runners, is at most one fifth of the comparable baseline (about 244 s against 20m19s), under the reading the owner confirms (see Open Questions).
- A table lists every dropped, merged or moved test with time saved and the reason; collected-test counts and outcomes match before and after except for those listed.
- Ten strategies have recorded results and risks.
- Regression gate (Makefile and CLAUDE.md commands: `make test`, `make lint`, `make verify-sync`) passes.

## Open Questions

1. OWNER DECISION, unanswered and not settled by this run: does splitting the one job into several jobs that run side by side count toward the 5x target? The acceptance criteria wording ("job elapsed time", "comparable GitHub runners") was written by the filing agent, not the owner. Carry both readings: (A) split counts, each shard job short and the longest one measured; (B) split does not count, one job must reach about 244 s.
2. Is a faster `--durations` profile of the current job available? None exists; the per-file times are from log timestamps and must be re-measured.
3. How much of the collection cost (about 90 s for 45,032 items) is import time versus parametrize generation (`tests/hooks/test_launch_level_guard.py` builds thousands of parameters at import)?
4. Which of the ten slowest files test real behaviour worth keeping at current volume versus grids that repeat the same decision many times?
5. Do hosted-runner results match what a developer machine shows (4 CPUs, shared load)?

## Enrichment Context

Full artifacts: `enrichment/codebase-context.md` (quality_tier primary: Augment search plus direct reads and the CI step timings) and `enrichment/research-deep.md` (quality_tier primary: Tavily and Context7).

- Measured steps of run 50974996309: checkout 23 s, uv setup 9 s, install 2 s, `make sync-dev` 4 s, Run tests 19m38s, job 20m19s. Setup and install have almost nothing left to save; the job is its one pytest step.
- Each xdist worker collects the whole suite itself (pytest-xdist docs), so more workers or another `--dist` mode do not cut the about 90 s collection. Only collecting less, or cheaper imports and parametrize grids, does.
- `--dist worksteal` balances single tests better than the default; `loadfile`, `loadscope` and `loadgroup` would make the 544 s `test_launch_level_guard.py` file a hard floor, so they are out.
- Matrix sharding by recorded durations (`pytest-split --splitting-algorithm least_duration`, or a script over file lists) is the usual route to 5x. Rough arithmetic only: 3,130 matched worker-seconds over K shards of 4 workers gives about 196 s (K=4), 130 s (K=6), 98 s (K=8), before about 39 s setup and per-shard collection. The four 100 s `test_speed_large_commands` items and the 544 s file must be rewritten or split first, or no shard count helps.
- Public repo: standard Linux runner has 4 vCPU and 16 GB and costs nothing, so a matrix adds free CPUs; larger runners need a paid plan and are not in the worker's authority.
- Test impact analysis (testmon) and "fast tier on pull request, full tier on merge or nightly" are real tiering routes but move tests out of the job and must be listed per REQ-1420003; testmon misses non-Python inputs.
- Swarm tests (`tests/swarm/`, 15 files marked imm or inv) run both in the big job and in the `swarm-marker-matrix` job, so they are paid twice (the big job collects all of `tests`; the matrix job runs `tests/swarm/ -m imm|inv`).
- Gaps: no per-test timer data exists, collection split (import versus parametrize) is unmeasured, and no GitHub page for runner specs was read directly.
