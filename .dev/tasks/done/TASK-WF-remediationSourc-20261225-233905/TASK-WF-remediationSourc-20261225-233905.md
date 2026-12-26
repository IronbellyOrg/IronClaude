---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261225-233905
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Stop the research runner tests from leaking a temporary models module (issue 1903)

Source: ./source.md
Goal: Apply the fix described in the report the source names: the nine session tool tests in tests/unit/test_ccsession_tag.py and tests/unit/test_ccsession_tiers.py pass when they run in the same pytest process after tests/skills/test_issue_research_runner.py, because that file's always-on fixture restores the `models` entry of `sys.modules` after every test, and one guard test fails if the leak returns.

## Constraints

- Exactly one tracked file changes: tests/skills/test_issue_research_runner.py. Two edits (Task 2 and Task 3).
- Do not edit .dev/issues/1104/research/run.py or any other file under .dev/issues/1104/research/ (frozen by hash; RUNBOOK.md line 91).
- Do not edit src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py, src/superclaude/skills/ccsession-tag/models.py, tests/unit/test_ccsession_tag.py or tests/unit/test_ccsession_tiers.py.
- No test is deleted, skipped or marked expected-to-fail. No time limit is raised.
- Use uv for every Python command (`uv run pytest ...`, `uv run ruff ...`).
- Do not run the full test suite inside the plan (`make test` or a bare `uv run pytest`): it takes about 75 minutes and the worker runs it once, after the plan, as the regression gate, after telling the coordinator.
- Do not commit or push inside the plan; the worker's submit steps do that.
- The short selection used by several tasks is this one command: `uv run pytest -p no:cacheprovider -q --tb=line "tests/skills/test_issue_research_runner.py::test_the_panel_judges_the_union_and_combines_the_kinds" tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases "tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids"`
- The three-file selection is this one command: `uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py`

## Phase 1: Record the failing baseline

## Task 1: Save the output of the short selection before any change

Run the short selection named in Constraints on the unchanged checkout and save its full output, followed by a line with its exit code, to ./artifacts/t1-baseline-before.log. Change no tracked file. This is the short failing command that the repair must turn green (source section "Acceptance": before the change it gives 2 failed, 1 passed).

Acceptance criteria:
- ./artifacts/t1-baseline-before.log exists and its pytest result line reads 2 failed, 1 passed; the two failed tests are tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases and tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids.
- The log ends with a line giving exit code 1.
- `git status --short` shows no tracked file changed.

## Phase 2: Restore the module table entry in the always-on fixture

## Task 2: Make default_config_dir save and restore sys.modules["models"] around each test

Depends on: Task 1

First edit of the source section "Change". In tests/skills/test_issue_research_runner.py, the always-on fixture `default_config_dir` at lines 35-38 (decorated `@pytest.fixture(autouse=True)`) becomes the first code block of that section: the first four lines are unchanged (decorator, name, docstring and the `monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)` line) and the rest is added: read `before = sys.modules.get("models")`, `yield`, and after the yield put the entry back (pop the key with a default when `before` is None, else assign `before`), with the one-line comment `# The frozen runner registers models.py by bare name and never removes it.` above the restore. `sys` is already imported at line 13. The fixture keeps its name because tests/skills/test_issue_research_jev.py line 24 imports it by name; that file needs no change.

Acceptance criteria:
- The fixture in tests/skills/test_issue_research_runner.py matches the first code block of the source section "Change" exactly.
- The short selection gives 3 passed and exit code 0; its output is saved to ./artifacts/t2-short-selection-after.log.
- tests/skills/test_issue_research_jev.py is unchanged and still imports `default_config_dir` at line 24.
- `uv run ruff check tests/skills/test_issue_research_runner.py` reports no error.
- `git status --short` shows tests/skills/test_issue_research_runner.py as the only changed tracked file.

## Phase 3: Add the guard test

## Task 3: Append test_no_runner_test_leaves_a_copy_of_models_behind as the last test of the file

Depends on: Task 2

Second edit of the source section "Change": one new test appended at the very end of the same file, after `test_finishing_counts_what_the_arms_wrote` (which starts at line 1717 before Task 2's edit), as the second code block of that section, laid out as `ruff format` writes it (F1: the block's `and Path(path).resolve() == ...` line is 91 characters, the limit is 88): it reads `sys.modules.get("models")`, reads the module's `__file__` with `getattr(..., None)`, and asserts that either no module is registered or its resolved path equals `ROOT / "src/superclaude/skills/ccsession-tag/models.py"`. `Path` (line 15) and `ROOT` (line 20) already exist in the file. Two blank lines separate it from the test above; the file ends with one newline.

Acceptance criteria:
- The new test is the last test in tests/skills/test_issue_research_runner.py and its code matches the second code block of the source section "Change", apart from the layout `ruff format` applies (F1).
- `scripts/ruff.sh format --check tests/skills/test_issue_research_runner.py` exits 0 (F1).
- The three-file selection named in Constraints exits 0 with 0 failed (about 10 minutes); its output is saved to ./artifacts/t3-three-files-after.log, and that log shows no failure for the new guard test or for any of the nine session tool tests, which here run in the same process as the runner tests.
- The second file that imports the fixture still passes: `uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_jev.py` exits 0 with 0 failed; its output is saved to ./artifacts/t3-jev-file-after.log.
- `uv run ruff check tests/skills/test_issue_research_runner.py` reports no error, so no new lint error is introduced.
- No test in the file was deleted, skipped or marked expected-to-fail, and no time limit was raised (`git diff` of the file shows only the fixture lines and the appended test).
- The change is limited to the one file listed under Files in the source: `git status --short` shows tests/skills/test_issue_research_runner.py as the only changed tracked file.

## Phase 4: Show that the guard detects the leak

## Task 4: Save a run in which the guard fails without the restore, then put the restore back

Depends on: Task 3

Record the sha256 of tests/skills/test_issue_research_runner.py in ./artifacts/t4-sha256-before-after.txt. Then temporarily remove from the fixture `default_config_dir` the restore lines Task 2 added (from `before = sys.modules.get("models")` to the end of the fixture), run `uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py`, and save the full output followed by a line with the exit code to .dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/guard-fails-without-restore.log (the path the source section "Acceptance" names). Then put the restore lines back before any later step, so the file is byte-identical to its state after Task 3, and add its sha256 after the put-back as a second line of ./artifacts/t4-sha256-before-after.txt.

Acceptance criteria:
- .dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/guard-fails-without-restore.log exists, shows that the run fails on `test_no_runner_test_leaves_a_copy_of_models_behind`, and ends with a nonzero exit code line.
- ./artifacts/t4-sha256-before-after.txt holds two sha256 values, before the temporary removal and after the put-back, and they are equal.
- The fixture in tests/skills/test_issue_research_runner.py again matches the first code block of the source section "Change" exactly.
- With the restore back, `uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py` exits 0 with 0 failed; its output is saved to ./artifacts/t4-runner-file-after.log.
- `git status --short` shows tests/skills/test_issue_research_runner.py as the only changed tracked file.

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure.)
