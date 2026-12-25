# Batch 18 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 18

All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable`. "Live tree" means `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `.github/` and the root files. `.dev/` was not searched except to confirm that test targets exist.

## Profiles

### `tests/pr_submit/fixtures/review-clean.json`

| Field | Value |
|-------|-------|
| **What it does** | Sample GitHub review data: one Augment bot review with no findings and no comments. |
| **Nature** | data (test fixture) |
| **References** | Grep `review-clean` in the live tree: 3 hits, all in `tests/pr_submit/test_detection_contract.py` (:10 docstring, :51 and :59 comments "Phase 10: swap for load_fixture(...)"). No `load_fixture("review-clean.json")` call exists. The loader `tests/pr_submit/conftest.py:29-33` opens files by name only. |
| **CI/CD usage** | None. Grep of the four fixture names in `.github/**`, `Makefile`, `pyproject.toml`: 0 hits. |
| **Superseded by / duplicates** | Duplicated by the inline payloads at `tests/pr_submit/test_detection_contract.py:52` and `:60-65`. The docstring (:8-13) says the fixtures should replace the inline data and "rather than keeping both"; the swap was never made. |
| **Risk notes** | Removing it breaks no test today. It leaves three comments and one docstring pointing at a missing file. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — the planned swap from inline data to this file never happened, so the file is unused data. A developer should either switch the tests at :49-66 to `load_fixture("review-clean.json")`, or delete the four `review-*.json` files and the "Phase 10" comments and docstring lines 8-13. |
| **Verification notes** | Read the file (12 lines). Read `test_detection_contract.py:1-80`. Grepped `FIXTURES_DIR|\.glob\(|iterdir|rglob` in `tests/pr_submit`: no folder-wide loader over `fixtures/`. Grepped the name outside `tests/` and `.dev/`: 0 hits. |

### `tests/pr_submit/fixtures/review-interleaved.json`

| Field | Value |
|-------|-------|
| **What it does** | Sample review data with one human approval and one Augment bot review that has findings. |
| **Nature** | data (test fixture) |
| **References** | Grep `review-interleaved` in the live tree: `tests/pr_submit/test_detection_contract.py:12` (docstring) and `:321` (comment "Phase 10: swap for load_fixture"). No loader call. |
| **CI/CD usage** | None (same grep as above, 0 hits). |
| **Superseded by / duplicates** | Duplicated by the inline payload after `test_detection_contract.py:321`. |
| **Risk notes** | Removing it breaks no test; it leaves one stale comment and a docstring line. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — unused data from the unfinished swap; wire it into the test at :321 or delete it with the other three and the comments. |
| **Verification notes** | Read the file (19 lines). Confirmed `conftest.py:29-33` loads by name only. Confirmed no directory glob over `fixtures/` in `tests/pr_submit`. |

### `tests/pr_submit/fixtures/review-non-augment.json`

| Field | Value |
|-------|-------|
| **What it does** | Sample review data from a different bot (`github-actions[bot]`), used to show that a non-Augment review is not detected. |
| **Nature** | data (test fixture) |
| **References** | Grep `review-non-augment` in the live tree: `tests/pr_submit/test_detection_contract.py:11` (docstring) and `:292` (comment). No loader call. |
| **CI/CD usage** | None (0 hits in `.github/**`, `Makefile`, `pyproject.toml`). |
| **Superseded by / duplicates** | Duplicated by the inline payload after `test_detection_contract.py:292`. |
| **Risk notes** | Removing it breaks no test; it leaves one stale comment and a docstring line. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — unused data from the unfinished swap; wire it into the test at :292 or delete it with the other three. |
| **Verification notes** | Read the file (12 lines). Checked the loader and the absence of a folder glob as above. |

### `tests/pr_submit/fixtures/review-with-findings.json`

| Field | Value |
|-------|-------|
| **What it does** | Sample review data: one Augment bot review with findings and one inline comment on `src/app/db.py:88`. |
| **Nature** | data (test fixture) |
| **References** | Grep `review-with-findings` in the live tree: `tests/pr_submit/test_detection_contract.py:11` (docstring) and `:71` (comment). No loader call. |
| **CI/CD usage** | None (0 hits in `.github/**`, `Makefile`, `pyproject.toml`). |
| **Superseded by / duplicates** | Duplicated in part by the inline payload at `test_detection_contract.py:72-77`. The inline version has an empty `comments` list; this file has one comment, so the two are not identical. |
| **Risk notes** | Removing it breaks no test. If it is wired in instead, the test at :69-78 would run on slightly richer data than today. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — unused data from the unfinished swap; wire it into the test at :71 or delete it with the other three. |
| **Verification notes** | Read the file (20 lines) and compared it with the inline payload at :72-77. Checked the loader and the absence of a folder glob. |

### `tests/review/decide/eval/fixtures/runner_fakes.py`

| Field | Value |
|-------|-------|
| **What it does** | Test stand-ins for the Decide evaluation runner: a fake process, a fake proxy, a fake clock and a builder for an invented study. No model, process or network is used. |
| **Nature** | source code (test helper, not collected by pytest) |
| **References** | `import runner_fakes as fk` at `tests/review/decide/eval/test_runner.py:26`, `test_case_audit.py:28`, `test_case_view.py:26`, `test_runner_judge.py:27`, `tests/review/decide/test_decide_arm.py:24`, `tests/review/test_grader_evaluation.py:19`. The tests add the folder to `sys.path` (`test_runner.py:24`). |
| **CI/CD usage** | Indirect: loaded by six test files that pytest discovers under `tests/`. No workflow names it directly. |
| **Superseded by / duplicates** | No superseding file found. The other files in the folder (`synthetic_study.py`, `transcript.jsonl`, `v0-prompt-synthetic.md`) are different things. |
| **Risk notes** | Removing or moving it breaks collection of six test files. |
| **Recommendation** | KEEP — VERIFIED OK — both optional hooks are set and called by tests, and its imports resolve. |
| **Verification notes** | Read all 459 lines. Grepped `runner_fakes`, `on_start` and `entry_hook` under `tests/`. Confirmed `Deps` exists at `src/superclaude/cli/review/decide/eval/runner_env.py:128` with `process_cls` (:132) and `entry_runner` (:140). Confirmed `synthetic_study.py` exists beside it. |
| **Wiring path** | Hook 1. Declaration: `Fakes.on_start: Callable[[Call], None] \| None = None` at `runner_fakes.py:217`. Registration: `tests/review/decide/eval/test_case_audit.py:749`, `:767`, `:810`; `test_runner.py:871`, `:1011`. Invocation: `runner_fakes.py:150-151`. Hook 2. Declaration: `Fakes.entry_hook` at `runner_fakes.py:224`. Registration: `test_case_view.py:267`, `:314`, `:352`; `test_runner.py:1209`; `test_runner_judge.py:654`, `:707`. Invocation: `runner_fakes.py:281-282`. No link is MISSING. |

### `tests/review/grader_eval/freeze.json`

| Field | Value |
|-------|-------|
| **What it does** | The stored hash record ("freeze") of the first grader study, `grader-eval-1438-1`, which was stopped on 2026-12-23. |
| **Nature** | data (historical record of a stopped study) |
| **References** | `tests/review/grader_eval/analysis-plan.md:20` (says it is kept as a record), `record-grader-eval-1438-1/departures.md:9` and `:16`. Code path: `src/superclaude/cli/review/grader_eval/freeze.py:103` maps study 1 to this folder, pinned by `tests/review/test_grader_evaluation.py:314-319`. |
| **CI/CD usage** | None. Grep `grader-eval|grader_eval` in `.github/**`, `Makefile`, `pyproject.toml`, `.pre-commit-config.yaml`, `scripts/**`: 0 hits. |
| **Superseded by / duplicates** | Superseded as the live freeze by `tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json`. Not a duplicate: different study id and root hash. |
| **Risk notes** | No test reads it. Moving it would require editing `analysis-plan.md`, which is one of the hashed inputs of study 2 (`freeze.py:47`, `:55`, `:66`); that edit would make `grader-eval verify` and `verify --ci` report a mismatch for study 2. |
| **Recommendation** | KEEP — VERIFIED OK — a deliberate record whose location is fixed by code (`freeze.py:103`) and by a frozen plan file. |
| **Verification notes** | Read lines 1-30 (study id `grader-eval-1438-1`, root `d24cf790…`, which matches `departures.md:9`). Read `freeze.py` in full. Confirmed `arms.json:3` now names study 2, so `study_id_of` never resolves to this file in normal use. |

### `tests/review/grader_eval/record-grader-eval-1438-1/analysis-plan.md`

| Field | Value |
|-------|-------|
| **What it does** | A copy of the analysis plan exactly as it was frozen for the stopped first study. |
| **Nature** | doc (historical record) |
| **References** | `tests/review/grader_eval/record-grader-eval-1438-1/departures.md:21`; the folder is named at `tests/review/grader_eval/analysis-plan.md:20`. Grep `record-grader-eval` outside `tests/` and `.dev/`: 0 hits. No code loads it. |
| **CI/CD usage** | None (0 hits, same grep as for `freeze.json`). |
| **Superseded by / duplicates** | Superseded by the live `tests/review/grader_eval/analysis-plan.md`. It is an intentional older version, not a duplicate. |
| **Risk notes** | Removing it loses the evidence of what study 1 was judged against. No test or code effect. |
| **Recommendation** | KEEP — VERIFIED OK — an intentional record; its claims match study 1's files. |
| **Verification notes** | Claims checked: line 13 says study 1 rows and freeze sit at `tests/review/grader_eval/results.jsonl` and `freeze.json` (true: both carry `grader-eval-1438-1`); line 15 names `.dev/evals/grader-eval-1438/` (matches `PRIVATE_BASE` at `src/superclaude/cli/review/grader_eval/runner.py:43`). Not checked: the sha256 of this copy against the hash stored in the study 1 freeze (no hashing tool available). |

### `tests/review/grader_eval/record-grader-eval-1438-1/arms.json`

| Field | Value |
|-------|-------|
| **What it does** | A copy of the list of model setups as frozen for the stopped first study (13 models, including glm-5.4). |
| **Nature** | data (historical record) |
| **References** | `record-grader-eval-1438-1/departures.md:20`. No code loads it: grep `record-grader` in `src/` and `tests/*.py`: 0 hits. |
| **CI/CD usage** | None. |
| **Superseded by / duplicates** | Superseded by the live `tests/review/grader_eval/arms.json` (study 2). |
| **Risk notes** | Removing it loses the record of study 1's setups. No test or code effect. |
| **Recommendation** | KEEP — VERIFIED OK — an intentional record. |
| **Verification notes** | Confirmed line 3 reads `"study_id": "grader-eval-1438-1"`. Confirmed the live `arms.json:3` reads study 2. Confirmed no loader by grep. |

### `tests/review/grader_eval/record-grader-eval-1438-1/arms.py.txt`

| Field | Value |
|-------|-------|
| **What it does** | A text copy of `src/superclaude/cli/review/grader_eval/arms.py` as it stood when study 1 was frozen. The `.txt` ending keeps it from being imported or linted. |
| **Nature** | one-time artifact (historical record) |
| **References** | `record-grader-eval-1438-1/departures.md:22`. Not importable; no loader. |
| **CI/CD usage** | None. |
| **Superseded by / duplicates** | Superseded by the live `src/superclaude/cli/review/grader_eval/arms.py` (line 23 there: study 2). |
| **Risk notes** | Removing it loses the frozen source that study 1's hash covered. No test or code effect. |
| **Recommendation** | KEEP — VERIFIED OK — an intentional record. |
| **Verification notes** | Confirmed line 23 reads `STUDY_ID = "grader-eval-1438-1"`, and that the live file reads `grader-eval-1438-2`. Not checked: its sha256 against `freeze.json:22`. |

### `tests/review/grader_eval/record-grader-eval-1438-1/departures.md`

| Field | Value |
|-------|-------|
| **What it does** | A short note on why study 1 stopped (the owner's order to remove glm-5.4 from testing), its state at the stop, and a table of the copied files. |
| **Nature** | doc (historical record) |
| **References** | `tests/review/grader_eval/comparison.md:21`. |
| **CI/CD usage** | None. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks the link from `comparison.md:21` and loses the reason the study stopped. |
| **Recommendation** | KEEP — VERIFIED OK — every claim checked is true. |
| **Verification notes** | Claims checked: root `d24cf790…` matches `../freeze.json:5`; "120 rows (30 gold, 90 h1)" matches (120 rows carry study 1, 30 carry stage gold); the four copies in the table all exist; `arms.py.txt:23` carries study 1. Not checked: the uncommitted call files under `.dev/evals/`. |

### `tests/review/grader_eval/record-grader-eval-1438-1/freeze.py.txt`

| Field | Value |
|-------|-------|
| **What it does** | A text copy of `src/superclaude/cli/review/grader_eval/freeze.py` as it stood when study 1 was frozen. |
| **Nature** | one-time artifact (historical record) |
| **References** | `record-grader-eval-1438-1/departures.md:23`. Not importable; no loader. |
| **CI/CD usage** | None. |
| **Superseded by / duplicates** | Superseded by the live `freeze.py`. The copy has `FIRST_STUDY = arms_mod.STUDY_ID` at line 35; the live file has a fixed text at `freeze.py:36`. |
| **Risk notes** | Removing it loses the frozen source. No test or code effect. |
| **Recommendation** | KEEP — VERIFIED OK — an intentional record. |
| **Verification notes** | Grepped `FIRST_STUDY|storage_dir|studies` in the copy and compared with the live file. Not checked: its sha256 against `freeze.json:24`. |

### `tests/review/grader_eval/results.jsonl`

| Field | Value |
|-------|-------|
| **What it does** | The 120 result rows of the stopped first study (30 gold-standard calls and 90 larger-model calls). |
| **Nature** | data (historical record) |
| **References** | `tests/review/grader_eval/analysis-plan.md:20`, `record-grader-eval-1438-1/departures.md:10` and `:16`. Code: `freeze.py:110-125` reads it only when asked about study 1. |
| **CI/CD usage** | None. |
| **Superseded by / duplicates** | Superseded as the live results by `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl`. |
| **Risk notes** | It still does one thing in code: its scored rows make a new `freeze` of study 1 refuse (`freeze.py:121-125`, `:214-218`). Moving it needs an edit to the frozen `analysis-plan.md`, which would break study 2's hash check. |
| **Recommendation** | KEEP — VERIFIED OK — an intentional record at a location fixed by `freeze.py:103`. |
| **Verification notes** | Read the first 2 rows. Counted rows with study 1: 120. Counted rows with stage gold: 30. Confirmed the tests that read rows from the real repo (`test_grader_evaluation.py:1273-1280`) use the current study id, so they read the study 2 file. |

### `tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md`

| Field | Value |
|-------|-------|
| **What it does** | Lists one generated file kept out of git (`scores.json`, 4532 lines) with its sha256 and says where it sits and how to rebuild it. |
| **Nature** | doc |
| **References** | `tests/review/grader_eval/comparison.md:19`. |
| **CI/CD usage** | None. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Line 7 says the file is "in the `issue-1438` worktree". No folder matching `*1438*` exists under `/home/coder/workspaces/worktrees/IronClaude/`. Line 11 says the raw call files are in that same worktree and should be archived before it is removed. If the worktree is gone, the location is false and the raw call files may be lost. |
| **Recommendation** | FLAG — STALE — the stated location could not be found. A developer should check whether the worktree was archived, then rewrite line 7 and line 11 to give the archive location, or to say the file must be rebuilt. An archive listing that contains `scores.json` with the stated sha256 would settle it. |
| **Verification notes** | Claims checked: the rebuild command `superclaude review grader-eval score` exists (`src/superclaude/cli/review/grader_eval_cmd.py:219`); `scores.json` is not in this folder (Glob shows `freeze.json`, `raw-records.md`, `results.jsonl`, `shipping.json`), as the doc says; no `*1438*` worktree found (Glob `*1438*/pyproject.toml`: 0). Not checked: the two sha256 values, and worktree locations outside that parent folder. |

### `tests/run_ledger/fixtures/run_create_stdout.json`

| Field | Value |
|-------|-------|
| **What it does** | Raw output of one `orca orchestration run-create` call, captured on 2026-11-26. |
| **Nature** | one-time artifact (raw capture) |
| **References** | None found. Grep `run_create_stdout` in `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `.github/` and the root files: 0 hits. |
| **CI/CD usage** | None (0 hits in the same grep). |
| **Superseded by / duplicates** | Yes: `tests/run_ledger/fixtures/posttooluse_run_create.json:13` holds the same payload as the `stdout` text (same ids `e449c536…`, `run_e97be8837462`, `461adb9f…`, `9ec0b385…`). That file is the one the tests load (`tests/run_ledger/test_hook.py:75`, `:138`). |
| **Risk notes** | None for tests or code. The only loss is the stand-alone readable copy of the capture. |
| **Recommendation** | DELETE — STALE — an unreferenced raw capture whose content lives on inside the fixture the tests use. Evidence: pattern `run_create_stdout`, searched in the live tree, count 0. Dynamic loading ruled out: (1) not under `src/superclaude/`, so no install or sync-dev copy; (2) not under `plugins/`; (3) JSON, so no import, entry point or `importlib` load; (4) no folder-wide loader, since `tests/run_ledger/*.py` use `FIXTURES` by name only and every `iterdir` there is on a temporary folder; (5) not an eval suite file and not a doc. Successor: `posttooluse_run_create.json`. |
| **Verification notes** | Read both JSON files and compared the payloads by eye. Grepped `FIXTURES|fixtures|glob\(|iterdir` in `tests/run_ledger/*.py`. Not checked: `.dev/` history (Pass 1 reports it is named there; that does not count as a live reference). |

### `tests/skills/api_error_coordinator_sim.py`

| Field | Value |
|-------|-------|
| **What it does** | A test-side stand-in for the coordinator: it applies the worker contract's API-error retry rule on a simulated clock and sends the contract's retry message through a function the test supplies. |
| **Nature** | source code (test helper, not collected by pytest) |
| **References** | `from tests.skills import api_error_coordinator_sim as sim` at `tests/skills/test_api_error_recovery_run.py:29` and `tests/skills/test_api_error_detection_run.py:22`. |
| **CI/CD usage** | Indirect, through those two discovered test files. |
| **Superseded by / duplicates** | No superseding file found. Its docstring (lines 3-4) says nothing under `src/` imports it; grep outside `tests/` confirms 0 hits. |
| **Risk notes** | Removing it breaks collection of two test files. It reads `src/superclaude/core/WORKER-CONTRACT.md` at call time (line 26), so a contract change that drops a value fails these tests loudly, by design. |
| **Recommendation** | KEEP — VERIFIED OK — in use, and the optional callback is supplied and called. |
| **Verification notes** | Read lines 1-60 and 690-723. Grepped `on_sweep` and the module name in the live tree. Grepped `Callable.*None = None`: one hit only (line 712). Standard library imports only (lines 14-22). |
| **Wiring path** | Declaration: `Coordinator.run(self, minutes, on_sweep: Callable[["Coordinator", float], None] \| None = None)` at `api_error_coordinator_sim.py:709-713`. Registration: `tests/skills/test_api_error_recovery_run.py:192` (defined), `:217` (carried), `:229`, `:269`, `:281`, `:296`, `:307`, `:321`, `:337`, `:358`, `:523` (passed to `run`). The detection tests call `run` without it (for example `test_api_error_detection_run.py:90`), which uses the default. Invocation: `api_error_coordinator_sim.py:719-720`. No link is MISSING. |

### `tests/skills/test_implement_severity_replay.py`

| Field | Value |
|-------|-------|
| **What it does** | Twelve tests of a small rule model for how `/sc:implement` grades review findings and decides the next step. The model is written in the test file itself. |
| **Nature** | test |
| **References** | `tests/ci_support/timings.json:3024`, `docs/testing/release/G02-plan-implement.md:7` (lists it among the tests of that area), `tests/skills/fixtures/review_severity_cap_edits.yaml:441`. |
| **CI/CD usage** | Yes: it is under `tests/`, matches `test_*.py`, and has a timing entry, so it runs in the normal test job. |
| **Superseded by / duplicates** | No superseding file found. Its docstring (lines 8-9) says the protocol text is covered by `tests/skills/test_implement_severity_static.py`, which exists. |
| **Risk notes** | The file has no import and reads no repository file. No change to `src/` can make it fail, so it guards nothing shipped. It only shows that the model in the file agrees with the cases in the file. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — a test that tests only itself. A developer should decide whether it stays as a worked example of the spec (then say so in the docstring and in `G02-plan-implement.md`), or is tied to the shipped protocol, or is removed. What would settle it: whether a protocol rule change is expected to be mirrored here by hand. |
| **Verification notes** | Read all 345 lines. Confirmed 0 `import`/`from` lines and no `read_text` or `Path(`. Confirmed pytest discovery (`pyproject.toml:103`, name pattern). Confirmed the sibling static test exists. |

### `tests/skills/test_issue_jev_forms.py`

| Field | Value |
|-------|-------|
| **What it does** | Offline tests of the request-building code of issue 1731's research (`jevforms.py`): it checks the shape of requests sent to the Jev scoring service, using small invented data. |
| **Nature** | test |
| **References** | None by name in the live tree outside itself. It loads `.dev/issues/1731/research/jevforms.py` (line 26) and reads `.dev/issues/1104/research/manifest.json` (line 59) and `run.py` (line 71). |
| **CI/CD usage** | Yes: discovered by pytest under `tests/`. No workflow excludes it (`.github/workflows/test.yml:122` ignores only `tests/cli/test_verify_sync_hooks.py`). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | The code under test is in the `.dev/` archive, not in the shipped package. Grep `issues/1104|issues/1731` in `src/`, `docs/`, `scripts/`, `plugins/`: 0 hits, so no shipped code path reaches it. The load is at module level, so removing or archiving `.dev/issues/1731/research/` turns this file into a collection error. |
| **Recommendation** | FLAG — MISPLACED — a test in the shipped suite that covers one-time research code in `.dev/`. A developer should decide: if the research of issues 1104 and 1731 is finished, move this test beside the research code (outside `tests/`) or remove it; if the code is going to ship, move the code into `src/` first. The open or closed state of issues 1104 and 1731 would settle it. |
| **Verification notes** | Read lines 1-80. Confirmed the three targets exist on disk. Confirmed `.gitignore` has no rule hiding `.dev/issues/`. Not checked: issue state on GitHub; whether the targets are tracked in git (no git tool here). |

### `tests/skills/test_issue_jev_forms_equal_terms.py`

| Field | Value |
|-------|-------|
| **What it does** | Offline test of `equal_terms.py`, part of issue 1731's research code. |
| **Nature** | test |
| **References** | None by name in the live tree. It loads `.dev/issues/1731/research/equal_terms.py` (line 107) and loads the sibling test file `test_issue_jev_forms_score.py` as a module by path (line 110). |
| **CI/CD usage** | Yes: discovered by pytest under `tests/`. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same as above: the target is archive code that no shipped code reaches. It also depends on `test_issue_jev_forms_score.py`, so the four issue 1731 test files must be moved or removed together. |
| **Recommendation** | FLAG — MISPLACED — same decision as `test_issue_jev_forms.py`; treat the four issue 1731 test files as one unit. |
| **Verification notes** | Grepped imports and load lines (lines 3-15, 107-110). Confirmed `equal_terms.py` exists. Confirmed 0 references from `src/`. |

### `tests/skills/test_issue_jev_forms_run.py`

| Field | Value |
|-------|-------|
| **What it does** | Offline tests of `jevrun.py`, the runner of issue 1731's research, with a fake service and no network. |
| **Nature** | test |
| **References** | None by name in the live tree. It loads `.dev/issues/1731/research/jevrun.py` (line 28) and loads `test_issue_jev_forms_score.py` by path (lines 29-31). |
| **CI/CD usage** | Yes: discovered by pytest under `tests/`. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Module-level load of archive code: removing the research folder makes this a collection error. No shipped code reaches the target. |
| **Recommendation** | FLAG — MISPLACED — same decision as `test_issue_jev_forms.py`. |
| **Verification notes** | Grepped imports and load lines. Confirmed `jevrun.py` exists. Confirmed 0 references from `src/`. |

### `tests/skills/test_issue_jev_forms_score.py`

| Field | Value |
|-------|-------|
| **What it does** | Offline tests of `jevscore.py`, the scoring code of issue 1731's research. It also serves as a shared helper for two sibling test files. |
| **Nature** | test |
| **References** | `tests/skills/test_issue_jev_forms_equal_terms.py:110` and `tests/skills/test_issue_jev_forms_run.py:31` load it by path. It loads `.dev/issues/1731/research/jevscore.py` (line 27). |
| **CI/CD usage** | Yes: discovered by pytest under `tests/`. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing only this file breaks the two sibling tests that load it. No shipped code reaches the target. |
| **Recommendation** | FLAG — MISPLACED — same decision as `test_issue_jev_forms.py`; it must move or go together with the two files that load it. |
| **Verification notes** | Grepped imports and load lines. Confirmed `jevscore.py` exists. Confirmed the two sibling references by grep. |

### `tests/skills/test_issue_research_jev.py`

| Field | Value |
|-------|-------|
| **What it does** | Tests of the Jev part of issue 1104's research runner, with a fake service and no network. |
| **Nature** | test |
| **References** | None by name in the live tree. It imports fixtures and helpers from `tests/skills/test_issue_research_runner.py` (lines 19-35) and reads `.dev/issues/1104/research/manifest.json` (line 37). |
| **CI/CD usage** | Yes: discovered by pytest under `tests/`. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | It depends on `test_issue_research_runner.py`, so the two must be handled together. The target is archive code that no shipped code reaches. |
| **Recommendation** | FLAG — MISPLACED — same decision as the issue 1731 files, for issue 1104; treat it and `test_issue_research_runner.py` as one unit. |
| **Verification notes** | Read lines 1-40. Confirmed `manifest.json` exists under `.dev/issues/1104/research/`. Confirmed 0 references to `issues/1104` from `src/`, `docs/`, `scripts/`, `plugins/`. |

### `tests/skills/test_issue_research_runner.py`

| Field | Value |
|-------|-------|
| **What it does** | Offline tests of issue 1104's research scripts (`run.py`, `score.py`, `finish.py`), with a fake Claude and a fake service. It also supplies fixtures to `test_issue_research_jev.py`. |
| **Nature** | test |
| **References** | `tests/skills/test_issue_research_jev.py:19`, `tests/ci_support/timings.json:3140` and eleven per-test timing entries from `:6152`. It loads `.dev/issues/1104/research/run.py` at module level (line 32). |
| **CI/CD usage** | Yes: discovered by pytest and present in the timing file, so it runs in the normal test job. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Module-level load of archive code: removing or archiving `.dev/issues/1104/research/` makes this file and `test_issue_research_jev.py` collection errors. If it moves, the timing entries in `tests/ci_support/timings.json` become stale. |
| **Recommendation** | FLAG — MISPLACED — a test in the shipped suite that covers one-time research code in `.dev/`; same decision as above. If it moves out of `tests/`, also remove its entries from `tests/ci_support/timings.json`. |
| **Verification notes** | Read lines 1-50. Confirmed `run.py`, `score.py`, `finish.py`, `manifest.json` exist under `.dev/issues/1104/research/`. Grepped its name in the live tree. |

### `tests/swarm/fixtures/bare_review_v1/golden/all-success/return-contract.yaml`

| Field | Value |
|-------|-------|
| **What it does** | The result summary the old bare-review script produced for the case where all three reviewers succeed, in the old flat format. |
| **Nature** | data (frozen reference) |
| **References** | Documented at `tests/swarm/fixtures/bare_review_v1/golden/README.md:20` and `:56-61` as a reference for meaning only. Written, not read, by `tests/swarm/test_bare_review_golden_regen.py:303`. No test reads it: `tests/swarm/test_bare_review_parity.py:297` reads only `bare-review-*.md` from this folder. |
| **CI/CD usage** | None. The only test that touches it is skipped unless `SWARM_REGEN_GOLDEN=1` is set (`test_bare_review_golden_regen.py:122-128`). |
| **Superseded by / duplicates** | The live tool writes a different nested format. The values a test checks (status, per-reviewer status, counts) are written by hand at `test_bare_review_parity.py:213-217`. This file's values agree with that line (success, 3 of 3). |
| **Risk notes** | Removing it breaks no active test. The file can no longer be rebuilt: its only writer needs `src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py`, which no longer exists. |
| **Recommendation** | FLAG — STALE — a reference file that nothing reads and nothing can regenerate. A developer should either make the parity test read status and counts from it (so it earns its place), or remove the three contract files together with README lines 20 and 56-61. Treat all three as one decision. |
| **Verification notes** | Read the file (28 lines), the README (80 lines), `test_bare_review_golden_regen.py:40-159` and `test_bare_review_parity.py:150-390`. Glob `src/**/t2_normalize.py`: 0 files. Glob of `src/superclaude/skills/sc-bare-review*/**`: only `SKILL.md` and one template. |

### `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/return-contract.yaml`

| Field | Value |
|-------|-------|
| **What it does** | The old-format result summary for the case where the third reviewer times out (2 of 3 succeed, status partial). |
| **Nature** | data (frozen reference) |
| **References** | Covered by `golden/README.md:20-21` and `:56-61`. Written by `tests/swarm/test_bare_review_golden_regen.py:303`. Read by no test. |
| **CI/CD usage** | None (the writer is skipped by default). |
| **Superseded by / duplicates** | Its values agree with the hand-written line `test_bare_review_parity.py:215` (partial, success/success/timeout, 2). |
| **Risk notes** | Removing it breaks no active test. It cannot be regenerated, because the old script is gone. |
| **Recommendation** | FLAG — STALE — same decision as the `all-success` contract file. |
| **Verification notes** | Read the file (28 lines) and compared it with `test_bare_review_parity.py:215`. Confirmed the glob at `:297` matches only `bare-review-*.md`. |

### `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/return-contract.yaml`

| Field | Value |
|-------|-------|
| **What it does** | The old-format result summary for the case where a badly formed third reply was still counted as a success (3 of 3, status success). |
| **Nature** | data (frozen reference) |
| **References** | Named in a comment at `tests/swarm/test_bare_review_parity.py:200-201` and covered by `golden/README.md:20-22`, `:56-61`. Written by `test_bare_review_golden_regen.py:303`. Read by no test. |
| **CI/CD usage** | None (the writer is skipped by default). |
| **Superseded by / duplicates** | Its values agree with the hand-written line `test_bare_review_parity.py:216` and with the comment at `:199-201`. |
| **Risk notes** | Removing it breaks no active test, but the comment at `test_bare_review_parity.py:200` would then cite a missing file. It cannot be regenerated. |
| **Recommendation** | FLAG — STALE — same decision as the `all-success` contract file; if removed, also fix the comment at `test_bare_review_parity.py:199-201`. |
| **Verification notes** | Read the file (28 lines) and compared it with `test_bare_review_parity.py:199-216`. Confirmed no reader by grep of `return-contract` in `tests/swarm/*.py` (other hits read contracts from temporary run folders, not from `golden/`). |

## Broken References Found
- [ ] `tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md:7` -> `scores.json` "in the `issue-1438` worktree" — no folder matching `*1438*` exists under `/home/coder/workspaces/worktrees/IronClaude/`; line 11 places the raw call files in the same worktree.
- [ ] `tests/swarm/test_bare_review_golden_regen.py:57-65` -> `src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py` — the file is gone, so the only writer of the three `return-contract.yaml` files cannot run (the referrer is outside this batch).

## Remaining / Not Audited
- (none)

## Summary
- KEEP: 9 | MOVE: 0 | DELETE: 1 | FLAG: 15 | Broken references: 2

Not checked: any sha256 value (no hashing tool), git tracking state, GitHub issue state for 1104 and 1731, and `.dev/` history. Main risk: the ten tests and fixtures flagged as tied to `.dev/` research code or to a deleted script need an owner decision before anything is removed.
