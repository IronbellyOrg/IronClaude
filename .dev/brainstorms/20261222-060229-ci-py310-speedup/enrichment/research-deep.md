# Research (deep): speeding up a large pytest suite on GitHub Actions at least 5x

Run by `/sc:research --depth deep --strategy planning` inside `/sc:brainstorm` for issue 1420. Written here (the brainstorm's `enrichment/` folder) instead of `claudedocs/` so it stays with the brainstorm artifacts. Date 2026-12-22. Tools: Tavily search (6 queries), Context7 for pytest-xdist docs (`/pytest-dev/pytest-xdist`). Per-source quality: Context7 = official docs (high); blog and vendor pages = medium; vendor blogs selling runners or tools = treat as marketing for their own claims.

## Executive summary

1. Collection is not shared across xdist workers. Each worker collects the whole suite itself, then the controller checks the lists match (pytest-xdist "How it works"). Adding workers or switching `--dist` mode does not shorten the roughly 90 s collection seen in run 50974996309. Only collecting less (fewer files per process, cheaper imports and parametrize grids) shortens it. Confidence: high.
2. `--dist worksteal` hands out single tests, starts with an even split and lets idle workers steal. The docs say it handles very different test durations better than the default `load`. With one test file at about 544 s (and four single tests near 100 s each) the tail of the run is set by the largest single items, so scheduling alone cannot reach 5x. Confidence: high on the mechanism, UNVERIFIED on the gain for this suite.
3. `loadfile`, `loadscope` and `loadgroup` keep a whole file or group on one worker, which would make the 544 s file a hard floor of 544 s. Do not use them for this suite. Confidence: high.
4. Splitting by recorded durations across a job matrix is the common route to 5x for suites like this one. `pytest-split` (`--splits N --group i --splitting-algorithm least_duration`, durations from `--store-durations`) and a 30-line custom script both work; `least_duration` is documented as the better-balanced algorithm and `duration_based_chunks` has a documented empty-group failure (pytest-split issue 26). One public case study reports a 9,000-test, 30-minute job cut to about 5 minutes with 4 shards plus xdist inside each shard. Confidence: medium (single vendor-neutral blog, not independently replicated).
5. A shard that runs `pytest --splits` still collects the whole suite and then deselects, so each shard pays the full collection. Giving each shard an explicit list of file paths (a script like the one on runners.io) shrinks per-shard collection. Confidence: medium (inferred from the xdist and pytest collection model, not measured for this repo).
6. Public repositories get 4 vCPU and 16 GB on `ubuntu-latest` (2 vCPU on private ones); standard runners are free on public repositories. Larger runners (4 to 96 cores) need a Team or Enterprise Cloud plan, and more cores do nothing for a step bound to one thread. This repo is public (see accuracy check), so a matrix of free standard runners is the cheapest way to add CPUs. Confidence: high for specs, medium for the pricing text (vendor pages).
7. Test impact analysis (`pytest-testmon`) can halve typical pull request runs (Instawork: 35,000 tests, over 20 minutes, median halved) but needs a cached database, a full run on main or nightly, and misses config, data and dependency changes. It is a tiering tool, not a fixed 5x. Confidence: medium.
8. Collection tuning: `testpaths` (already set), `norecursedirs`, `--noconftest` to test whether conftest is the cost, `python -X importtime -m pytest --collect-only`, and moving heavy module-scope imports into functions. Public benchmark: about 1 s per 1,000 tests on a modern laptop; this repo's 45,032 items in about 90 s is about 2 s per 1,000 items on a 4-CPU runner, so it is in the normal range, not an outlier. Confidence: medium.
9. The `astral-sh/setup-uv` action can cache the uv cache (`enable-cache`), worth "several minutes" on cold dependency sets. In the measured run, install took 2 s and setup 9 s, so caching has almost nothing left to save for the test job. Confidence: high (from the measured step table).

## Findings by research question

| Question | Evidence | Reading for issue 1420 | Confidence |
|---|---|---|---|
| Which xdist `--dist` mode? | xdist docs (Context7): `worksteal` splits evenly then steals; `load` sends pending tests to any worker; `loadfile`/`loadscope`/`loadgroup` keep units whole | Try `worksteal` (and `--maxschedchunk 1` with `load`) as a low-cost strategy; avoid whole-file modes | High |
| Does xdist share collection? | pytest-xdist "How it works": every worker performs a full collection; controller checks all lists match. Issue 353: collection under xdist about 4x slower than plain pytest for 16k tests | About 90 s of the job is likely paid in every worker in parallel; extra workers do not help it | High (docs), medium (issue 353, old) |
| How to shard across jobs? | pytest-split README and blog: `--splits N --group i`, `least_duration`, `--store-durations`; unknown tests get the mean duration | A durations file must be generated and kept fresh; a new test is averaged, so drift degrades gently | Medium |
| Does sharding fit this suite? | Computed from the issue's numbers, not measured: about 3,130 matched worker-seconds. With K shards of 4 workers, ideal run is about 3,130/(4K) s: K=4 about 196 s, K=6 about 130 s, K=8 about 98 s, plus 39 s setup plus per-shard collection (full 90 s, or about 90/K s with explicit file lists) | Under reading A (split counts) about 5 to 6 shards with file-list collection plausibly reach 244 s; with full collection per shard about 8 shards. The 544 s file and four 100 s tests must be broken up or rewritten first or no shard count works | Low (arithmetic on log-timestamp data) |
| Is one job at 244 s reachable? | About 130 s fixed leaves about 115 s for tests against about 1,085 s now; removing the ten slowest files still leaves about 280 s of ideal 4-worker time (accuracy check row 10) | Needs dropping or rewriting most of the heavy grids and cutting collection; high risk to coverage | Medium |
| Can tests be tiered? | testmon and "fast on PR, full on main and nightly" are standard; testmon misses non-Python inputs; keep a full run on merge or nightly | Moving the heaviest hook grids to nightly or merge-only counts as "moved out of the Python 3.10 job" and must be listed (REQ-1420003) | Medium |
| Runner capacity | Public repo: 4 vCPU, 16 GB, free; larger runners paid | A matrix multiplies free runners; larger runner needs plan and cost approval, which is outside the worker's authority | High |
| Setup caching | `setup-uv` cache saves minutes on cold installs | Measured install is 2 s; not a lever for this job (still relevant to the lint job and doctor-check) | High |

## Risks found in the sources

- Sharding exposes stale durations files and empty-group failures; use `least_duration` and a minimum of tests per group (pytest-split issue 26).
- `worksteal` and heavier parallelism expose cross-test races and timing tests (Mergify blog); this repo has timing assertions (`tests/pipeline/test_gate_performance.py`, `tests/audit/test_wiring_gate.py`) and a hook test file that must stay serial.
- A session-scoped fixture runs once per worker, and once per shard under sharding; `_pollution_snapshot` in `tests/conftest.py` is cheap, but any other session fixture would repeat.
- `job-total` counts every combination in a matrix; a second matrix axis would silently multiply the `--splits` value (oharu121 blog).
- Vendor pages (runner resellers) quote runner prices; none of those prices were verified against GitHub's own documentation in this run.

## Gaps

- No source tells how much of this repo's 90 s collection is import time versus parametrize generation; it needs `python -X importtime -m pytest --collect-only` and `--noconftest` on the repo.
- No GitHub documentation page was fetched directly for runner specs; the numbers come from third-party pages that quote it (dev.to and latchkey, read on 2026-09-20 and 2026-10-23).
- Gains quoted from blogs (5x, 2x) come from other code bases and are not predictions for this one.

## Sources

- https://pytest-xdist.readthedocs.io/en/stable/how-it-works.html (collection per worker)
- Context7 `/pytest-dev/pytest-xdist` docs/distribution.rst (`--dist` modes, `worksteal`, `--maxschedchunk`)
- https://flakytest.dev/guides/pytest-xdist-worksteal
- https://github.com/jerry-git/pytest-split and https://github.com/jerry-git/pytest-split/issues/26
- https://oharu121.com/blog/pytest-split-xdist-github-actions-shard-by-test-durations
- https://www.runners.io/blog/split-tests-github-actions
- https://latchkey.dev/learn/speed/parallelize-tests-by-timing-in-ci
- https://github.com/zupo/awesome-pytest-speedup
- https://blog.trailofbits.com/2025/05/01/making-pypis-test-suite-81-faster
- https://github.com/pytest-dev/pytest-xdist/issues/353
- https://engineering.instawork.com/test-impact-analysis-the-secret-to-faster-pytest-runs-e44021306603
- https://python-testing-debugging.com/advanced-pytest-architecture-configuration/optimizing-test-discovery/selecting-affected-tests-with-pytest-testmon
- https://mergify.com/blog/pytest-xdist-ordering-races
- https://latchkey.dev/learn/runner-reference/github-actions-runner-specs and https://sengi.run/blog/github-actions-runner-specs
- https://github.com/astral-sh/setup-uv (cache inputs)
