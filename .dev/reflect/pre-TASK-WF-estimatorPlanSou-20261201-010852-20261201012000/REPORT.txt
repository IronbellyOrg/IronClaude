# Reflect report (pre-execution): regenerated estimator plan for issue 721

(Written as REPORT.txt because the Write tool refused the name REPORT.md for a subagent; the text is identical to the final message.)

- Plan: `.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-010852/TASK-WF-estimatorPlanSou-20261201-010852.md` (247 lines, 18 tasks)
- Spec: `.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-010852/source.md`
- Earlier review it answers: `.dev/reflect/pre-TASK-WF-estimatorPlanSou-20261201-003358-20261201010000/REPORT.md`
- Mode: pre. Tier reached: 1, by an explicit `--tier 1` pin. Departure from the default (`auto`): the heterogeneous Tier 2 ensemble was out of budget, so this review is weaker against self-confirmation than a default run. A default run would have escalated (the spec has few labelled ids so the parse-density guard fires, three domains are touched, and the calibrated confidence is 0.80, below the 0.85 floor). The blind calibration and the evidence validator ran as inline fallbacks in this run (no separate agent), so the status is `partial` by the protocol's own rule.
- Verdict on the plan: FAIL, 4 blocking findings.
- finding_counts: blocking 4, label_high 2, medium 6, note 5.
- Artifacts in this folder: `t1-card.txt`, `artifacts/coverage-matrix.txt`, `artifacts/citation-checks.txt`, `artifacts/calibration.txt`, `artifacts/tier_decision.yaml`, `artifacts/input-snapshot.yaml`, `return-contract.yaml`, `audit.log`.

## What was checked

- The import graph of `.dev/estimation/tools/` was re-derived from the real modules (grep of every `from tools import` line, including the ones inside functions) and every module and test file of the plan was placed against it.
- `test_classify_paths.py` (469 lines) was read in full and split by hand the way Tasks 3 and 4 describe.
- Real files named by the plan were opened: `claim.md` Waves 1, 4, 5; `SKILL.md` files table and item 5; `tiers.md`; `templates/issue-summary.md`; `scout-report.md`; `main.py` 570-600; `issue_pipeline/cli.py`; `install_hooks.py`; the `Makefile` verify-sync block; `block-bare-python.sh`; `freshness-post-read.sh`; the tests the plan cites in `tests/skills`, `tests/hooks`, `tests/cli`, `tests/issue_pipeline`.
- Four live probes (read-only): `pytest --collect-only` on `.dev/estimation/tools` (383 tests, matches the plan); the three `check` modes (0 problems each, the baseline for the plan's later criteria); `scope_check.py` (cannot run today); and a throw-away test that tries `import tests` under `uv run pytest` (fails; see B1). The probe files were deleted.
- The snapshot `.dev/estimation/dataset/4ee616f7a807/` was read to test claims about `table.json`, `manifest.json` and the structural word of the 55 records.
- The grounding notes (`artifacts/grounding-digest.md`, `codegraph-grounding.md`) were not used; every claim here comes from the real files.

## Are the four earlier blocking findings and M1 to M9 fixed?

- B1 promotion order: fixed for modules and for test files. Module order T1 (`visibility`, `adapters`, `survey`, `acquire`), T2 (`records`, `active_time`), T3 (`build_dataset`, `classify_paths`, `table`, `transcripts`), T4 (`rebuild`) matches the real imports (`acquire.py:31-36` imports `visibility` and `survey`; `transcripts.py:30` imports `adapters, build_dataset, visibility`; `rebuild.py:20`). `test_gh_calls` imports `conftest`, `test_survey`, `test_acquire`, all moved in T1. But the stay-behind tests then import `tests.estimate.*`, which cannot be imported when they are run alone (new blocking finding B1).
- B2 `backtest_baseline` and `per_claim`: fixed. Both stay; no `backtest` subcommand; the `per_claim` cases stay in a file of their own. The claim that a "rebuild-only" test group exists is wrong (note N1).
- B3 `git show HEAD:`: fixed; Task 16 pins literals and says so.
- B4 no figure under null owner values: fixed in structure. `clock_end` joins the constants block; Task 10 gives `null` and names the missing owner values; Task 18 states the Bug 0.669 fact. Side effect: tests that pin every owner value to `null` (H1).
- M1 anchors and empty scan: fixed (explicit root anchors; `test_gh_calls` fails on an empty scan, Task 1).
- M2 untracked `.dev/estimation/`: fixed (stated in Constraints; skips for absent data; hashes and `git status --porcelain`).
- M3 spec-listed tests: partly. FR-22, FR-27, FR-37, FR-39, FR-42 have criteria. FR-19 (agent input list holds no table path), FR-38 and FR-43 (never published) have none (M5).
- M4 header fields: fixed (Task 7 lists them all; Task 10 validates exactly those).
- M5 definitions hash: fixed inside the task, broken by ordering. The hash excludes the constants block, but Tasks 17 and 18 edit `refs/estimate.md` after Task 7 hashed it (B4).
- M6 guard pointer: fixed (`.dev/estimate-active-run.json`, written by the filter, read by the hook through `cwd`).
- M7 isolation flag: partly. `apply --isolation` exists; nothing tells the claim whether the guard ran (M2).
- M8 R2-1 wording: fixed (Constraints and Task 18 say the evidence does not show growth for every type).
- M9 constants block: fixed (full JSON, ten keys, no `...`, no `src/superclaude` path).
- N1 to N3: fixed, N2 only partly (FR-46 and FR-16 fixtures are still narrower than the requirements, N2 below).

## Blocking findings

### B1. Tasks 2, 3 and 4: the stay-behind tests import `tests.estimate`, which fails when `.dev/estimation/tools` is run on its own (Blocking, unpassable check)

Task 2 (plan line 46) rewrites `test_build_dataset.py:10` and `test_classify_paths.py:15` to `from tests.estimate.test_records import ...`; Task 3 (line 57) rewrites five more imports to `from tests.estimate.test_classify_paths import first_snapshot`; Task 4 (line 69) makes `test_per_claim_cases.py` import its helpers "from `tests.estimate`". Yet the acceptance lines require `uv run pytest .dev/estimation/tools -q` to pass on its own (plan lines 49, 60, 72). It cannot: `pyproject.toml:107-114` sets no `pythonpath`, there is no root `conftest.py`, and `tests/conftest.py` is only loaded when a path under `tests/` is collected. A probe test in a package directory that does `from tests.hooks import test_block_bare_python` under `uv run pytest <dir>` fails with `ModuleNotFoundError: No module named 'tests'`; `importlib.util.find_spec("tests")` is `None` in a pytest session started that way. Running the two folders in one command works, but Task 4 says "run separately". The plan's sentence at line 57 about finding the repository root with `parents[3]` fixes file paths, not `sys.path`.
Correction: say where the repository root enters `sys.path` for the stay-behind tests (a new `.dev/estimation/tools/conftest.py`, or copy the three helpers into the stay-behind file, or run the folder with the root named), and put it in Task 2.

### B2. Task 4: `scope_check.py` cannot pass (Blocking, unpassable check)

Line 74: "`uv run python -I .dev/estimation/tools/scope_check.py` ... still passes". Run today it prints `scope check could not run: baseline file missing: .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/base-commit.txt` (`scope_check.py:35-36` hard-codes the to-do folder; that package now lives in `.dev/tasks/done/`). Even with `--baseline` pointing at the done folder, `scope_check.py:37` allows only `.dev/estimation/`, `.dev/reflect/` and `docs/memory/reflect/` plus the P0 package folder, and the check fails any tracked or untracked path outside them: `src/superclaude/cli/estimate/`, `tests/estimate/`, `.gitignore`, this plan's own folder. It is the P0 scope guard and it is wrong for a plan that writes under `src/` and `tests/` by design.
Correction: drop the criterion from Task 4 (the other three `check` modes pass today: 0 problems each).

### B3. Task 9: the 55-record cross-check cannot give zero differences (Blocking, unpassable check)

Line 135: "zero differences over all 55 public records", identical entries and word. In `dataset.jsonl` 5 of the 55 records have `subsystems.basis = "no-linked-pr"` and `structural = null` (the other 50 have `paths`), while Task 9 and FR-31 make the script return `not-complex` for zero predicted paths. The two cannot be identical on those 5.
Correction: restrict the comparison to the 50 records with linked pull requests and assert the 5 separately (script gives `not-complex` with `no predicted paths`, package gives no word).

### B4. Tasks 7, 17, 18: the shipped table goes stale, and no task tests that it validates (Blocking, missing requirement FR-67)

Task 7 (line 106) writes `definitions_sha256` as the hash of `refs/estimate.md` minus its constants block, that is of the whole file, including its sections "Phases" and "Shadow records". Task 6 leaves "Shadow records" to Task 17 (line 94), Task 17 fills it in (line 229) and Task 18 edits "Phases" (line 242), both after Task 7. The table in the tree at the end therefore carries a hash that the file no longer has, and every claim records `no table: definitions changed since the table <date>` (Task 10, line 142) until someone rebuilds it. FR-67 (`merged-requirements.md:616`) and the design (section 3.4) ask for a test that fails when the shipped table's `registry_sha256` or `definitions_sha256` differ from the shipped files; Task 10 only tests the cause strings with fixtures. No task has the shipped-state test, so nothing fails at the end.
Correction: freeze the text of `refs/estimate.md` before Task 7 (fill "Phases" and "Shadow records" in Task 6) or add a rebuild as the last step of Task 18; add the shipped-state test to Task 7 or Task 10.

## Labelled HIGH

### H1. Tasks 6, 10, 18: tests pin every owner value to `null` (label HIGH, Medium)

Task 6 (line 98) asserts "every other value `null`"; Task 18 (line 245) "fails when an owner value in it ... is non-null"; Task 10 (line 146) shows thin classes "under the shipped constants". The first two read the real file. The moment Clay sets `floor` or `allowance`, the suite goes red, which contradicts R2-2 (spec line 19: Clay changes the value "without a code change"). Pin the null state in a copy (a fixture block) and let the real block only be validated for shape and types.

### H2. Tasks 12, 15: the issue JSON the filter needs is never saved (label HIGH, Medium)

Task 12 takes "the issue JSON the orchestrator already fetches (`refs/claim.md:27`)". Line 27 is a step of the lookup worker `issue-worker-t3`; `scout.md` keeps no body and no comments (`templates/scout-report.md`). Task 15's Step 4b has no fetch (`gh issue view <N> --repo <R> --json title,body,comments` into a file under `<D>`), so the filter has no input in a real claim; the end-to-end fixture would hide this. Add the read to Step 4b and check it in the wiring test.

## Medium

- M1, Tasks 10, 15 (FR-25): the failure fixtures of FR-25 (invalid breakdown, failed filter, failed scope discovery, unavailable agent give an unchanged claim and a failed observation with its cause) have no acceptance line; only the success run is fixtured (line 211). The basis form `estimate job: <failure cause>` has no writer: `apply` takes the two results of the success path, and DD-6 says `apply` is the only writer of the new lines. Add `apply --failure <cause>` (or equivalent) and the fixtures.
- M2, Tasks 11, 15 (FR-42, DD-3): `--isolation` defaults to `guarded` and the claim passes `instruction-only` "when the guard did not run", but nothing in the plan can tell the claim that. Plugin installs never run the hook. Without a signal (for example the hook appends a line to a file in the run folder, and the claim reads it) every record says `guarded`, which defeats DD-3.
- M3, Tasks 7, 10: "when a class reaches the floor" does not say which n: `table.json` has `n_records` (16 for Feature complex) and a smaller n per figure (active hours exist for 7 of 55 records). Using the record count passes the floor with one active-hours record. The "coarser level" fallback has no data: Task 7 writes only the two (type, word) families, no type-only or all-types rows. State the n and either add the rows or drop the fallback in phase 1.
- M4, Tasks 9, 10: `apply` has no `--repo` and no `--root`, but it must check `repositories_covered` and hash the registry at `registry_path`; `classify` has no labels input, so the "security-flagged input" test (line 134) has no way in.
- M5, Tasks 13, 15, 9, 10: spec-listed checks without an acceptance line: FR-19 (estimate agent's input list holds no table path; Task 13 describes it, line 181, but its criteria, lines 184-186, do not test it), FR-38 (spawn prompt carries only the five items), FR-43 (output without the current run identifier is never published), FR-31 (a failed discovery never gives `not-complex`), FR-68 (repository compared case-insensitively).
- M6, Tasks 3, 5: "a scratch copy of the snapshot folder" (lines 61, 85) cannot run `table.run`: `table.py:377` takes the estimation root two levels up and needs `policy.json`, `policy-hash.txt` and `subsystems.json` there (`build_dataset.check_policy`, `table.py:382`). Say that the scratch copy keeps the `dataset/<id>` layout with those three files.

## Notes

- N1, Task 4: the file `tests/estimate/test_rebuild.py` described at line 69 has no cases. In `test_classify_paths.py` every test that calls `rebuild` (lines 389, 402, 446, 456, 463) also calls `per_claim`; the cases that call neither are the git-ignore and live-file tests (lines 421, 430). Drop the file from the task.
- N2, Tasks 10, 15: FR-15 (the regex `^- Effort estimate: [0-9]+(\.[0-9]+)? hours$` in every phase) and FR-16 (two `Complexity:` lines fail; a legacy summary still parses) have no fixture, and the FR-46 fixture checks only two lines, not spec-route, tier line, chain row and Level. This repeats the earlier N2.
- N3, Constraints: FR-66 asks for written approval naming the snapshot and the proposal version; the message quoted (line 19) names neither. The spec itself states FR-66 as met; record `4ee616f7a807` and proposal version 1 in the status file.
- N4, Task 18 line 247 and Task 7: "no other path under `.dev/estimation/` is ignored" is true only for the rules of `.dev/estimation/.gitignore` (the root `.gitignore:2` ignores `__pycache__/`); say so as Task 1 does. Task 7 gives the default `refs/estimate.md` as "the installed skill path", which does not exist in a checkout; name the in-package folder. The table header carries `primary_idle_s` and `clock_end` as `null` next to the constants block that decides them; say which wins.
- N5, Tasks 13, 15, 11: the estimator's tier row must say that a failed spawn is `estimate job: <cause>` and not `E-TIER-UNAVAILABLE` (`tiers.md:44-46` names only the workers); `--modes` (FR-44) has no named source.

## Requirement coverage

FR-17, FR-18, FR-20, FR-21, FR-23, FR-26, FR-28, FR-29, FR-30, FR-33, FR-37, FR-39, FR-40, FR-41, FR-42, FR-44, FR-45, FR-65 have a task and an acceptance line. Partly: FR-15, FR-16, FR-19, FR-22 (needs `range_quantiles`, null in the shipped block, so only fixtures), FR-25, FR-27 (the grep matches only identical sentences; `claim.md` still restates the rubric until the switch, which the design allows), FR-31, FR-38, FR-43, FR-46, FR-68. Not covered: FR-67 (B4). Union coverage 0.9474 (36 of 38 rows have a task, partial included; 21 of 38 = 0.5526 are fully covered with an acceptance line that can pass; `artifacts/coverage-matrix.txt`).

## Recommendations

- Task 2: add the mechanism that puts the repository root on `sys.path` for `.dev/estimation/tools` tests, or copy the three helpers; re-test with `uv run pytest .dev/estimation/tools` alone.
- Task 4: delete the `scope_check.py` criterion and the `test_rebuild.py` file.
- Task 9: change "all 55" to "the 50 records with linked pull requests" and add the 5-record check.
- Tasks 6, 7, 17, 18: freeze `refs/estimate.md` before Task 7, or end Task 18 with a rebuild of the table; add a test that the shipped `registry_sha256` and `definitions_sha256` equal the shipped files.
- Tasks 6, 18: test the shape of the real constants block and the null rule on a fixture copy.
- Task 15: add the issue JSON read, the failure-path fixtures and the guard-ran signal.
