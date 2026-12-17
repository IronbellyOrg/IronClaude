---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-runuseSource-20261202-002517
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Issue 755 item 4: the run-use switch test (manual procedure, result record, deterministic checks)

Source: ./source.md
Goal: A tracked manual procedure that tests `orca orchestration run-use` in a separate Orca runtime that cannot reach live Runs, a tracked result file that starts as `NOT RUN`, and text-only checks in the test suite that keep both honest. The live test itself is not run by this plan.

## Constraints

- The suite never starts Orca, never calls `orca`, and needs no network. Every new check reads text files only.
- No change to the Run rule text in `src/superclaude/core/WORKER-CONTRACT.md` and no change to `tests/skills/test_worker_contract.py`.
- The procedure and the result file are maintainer documents under `docs/developer-guide/`. They are not installed primitives, so the rule against `src/superclaude/` paths in installed primitives does not apply to them.
- The live Run ids that must appear only as "must not appear" entries are `run_194a4f5c4a71` (the live coordinator Run), `run_c6c0e8864967`, `run_3c5063203944` and `run_71871571be85`. The live runtime id read on 2026-12-01 is `d5218d1b-e81d-43a0-ac24-d8d966aedc74`.
- Out of scope: running the live test, the other two second-Run conditions (closeout and observer with several Runs, one coordinator waiting on each Run), the stray-Run detector, the unread-question age check, the owner's decision on the three old Runs, any hook or sweep change, any `.claude/` change.

## Phase 1: Manual procedure with the isolation design

## Task 1: Write the manual procedure docs/developer-guide/orca-run-use-test.md

Create `docs/developer-guide/orca-run-use-test.md` (new file; the directory already holds `release-procedure.md` and `review-severity-rule.md` as style examples). Take every fact from source sections "Facts read from the machine on 2026-12-01", "Isolation design", "Test steps the procedure must contain", "Observations to record" and "Hard rules for whoever runs the procedure". The document has these headings, each with exact commands:

- `## Purpose`: the question (does `run-use` lose queued messages), why it matters (the Run rule in `src/superclaude/core/WORKER-CONTRACT.md`, section "Run rule", says a second Run needs the owner to have recorded this test), and that a project is not an isolation boundary because a Run is a namespace in the runtime (`orca orchestration run-create --help`).
- `## Hard rules`: never create, switch, close or reset a Run, worker or terminal in the live runtime or in Run `run_194a4f5c4a71`; never touch an existing Run; never use `orca orchestration reset`; the guard must pass before every mutating step; the live run waits for the coordinator's go.
- `## Isolation design`: the six design points of the source (temporary directory from `mktemp -d /tmp/runuse-test.XXXXXXXX`; a second runtime started as `env -i PATH=... HOME=<tmp>/home ORCA_USER_DATA_PATH=<tmp>/data orca serve --no-pairing --port <free port other than 6768>`; plain shell terminals as workers sending `RUNUSE-A-001`-style messages; the guard; the fallback of a paired second machine through `--pairing-code` or `--environment`; cleanup of only the second runtime by its own pid). State that whether `ORCA_USER_DATA_PATH` alone selects a second runtime is UNVERIFIED and that Step 0 proves it.
- `## Guard`: the read-only commands `orca status --json` (runtime id must differ from `d5218d1b-e81d-43a0-ac24-d8d966aedc74`, data path under the temporary directory) and `orca orchestration run-list --json` (empty or only Runs of this test, and none of the four live Run ids); on failure stop and record `INCONCLUSIVE`.
- `## Steps`: Step 0 prove isolation; then the eight steps of the source (create Run A and Run B; bind A and send known messages including one multi-message batch; `run-use` to B without acknowledging and record `run-current` and `check --peek`; `run-use` back to A and record `run-current`, plain `check`, `check --peek`; acknowledge with `--ack` until `deliveryId` is null; fenced caller from a worker terminal running `check` and `run-use`, plus two terminals asking for one Run; the restart repeat). Each step names the exact `orca orchestration` command and what to copy into the result file.
- `## Observations`: the five observations of the source, each as a label that starts with `Observation` and a number written as a word-free token, for example `Observation O1`, `O2`, `O3`, `O4`, `O5`, and the four verdict values `PASS`, `FAIL`, `INCONCLUSIVE`, `NOT RUN` with the rule for each.
- `## Cleanup`: stop the second runtime by its own pid, remove the temporary directory, and re-read the live `run-list` to confirm it is unchanged.

Acceptance criteria:
- `docs/developer-guide/orca-run-use-test.md` exists and contains the literal strings `env -i`, `ORCA_USER_DATA_PATH`, `orca serve --no-pairing`, `d5218d1b-e81d-43a0-ac24-d8d966aedc74`, `INCONCLUSIVE`, `--ack`, `consumer_fenced`, and each of the four live Run ids `run_194a4f5c4a71`, `run_c6c0e8864967`, `run_3c5063203944`, `run_71871571be85` each on its own line that also contains the words `must not appear` (M-B1).
- The headings `## Purpose`, `## Hard rules`, `## Isolation design`, `## Guard`, `## Steps`, `## Observations` and `## Cleanup` all exist, and `## Observations` names `O1` to `O5`.
- No command in the document runs `orca` without the `env -i` prefix except the read-only live `run-list` and `status` reads the document labels as "from the live session, read-only", and none uses `orca orchestration reset`.
- The document states that the live run needs the coordinator's go and does not instruct anyone to run it as part of `/sc:implement`.

## Phase 2: Result record

## Task 2: Create the result file docs/developer-guide/orca-run-use-test-result.md with verdict NOT RUN

Create `docs/developer-guide/orca-run-use-test-result.md` (new file). It starts with a header block of `Key: value` lines: `Verdict: NOT RUN`, `Date:`, `Orca version:`, `Disposable runtime id:`, `Live runtime id:`, `Procedure:` (a relative link to `orca-run-use-test.md`), then `## Observations` with a table whose rows are `O1` to `O5` (the five observations of the source: switch and back, messages lost, what `check` says after a switch, what a fenced caller sees, live runtime unchanged) and the columns `Observation`, `Command`, `Output excerpt`, `Reading`, all empty. A short `## How to fill this in` section says: set the verdict only to one of the four values, fill every header field before using `PASS` or `FAIL`, paste raw output, and never paste a live Run id.

Acceptance criteria:
- `docs/developer-guide/orca-run-use-test-result.md` exists, its first `Verdict:` line reads `NOT RUN`, and the six header keys are present.
- The observation table has rows `O1`, `O2`, `O3`, `O4`, `O5` and four columns.
- The file contains none of the four live Run ids and no `d5218d1b` text in the `Disposable runtime id:` line.

## Phase 3: Deterministic checks

## Task 3: Add tests/skills/test_run_use_procedure.py with the procedure checks

Create `tests/skills/test_run_use_procedure.py` in the style of `tests/skills/test_worker_contract.py`: a module docstring, `_REPO = Path(__file__).resolve().parents[2]`, module-level `PROCEDURE_PATH = _REPO / "docs" / "developer-guide" / "orca-run-use-test.md"` and `RESULT_PATH` for the result file so a test can point them at a `tmp_path` copy with `monkeypatch`, constants `LIVE_RUN_IDS` (the four ids) and `LIVE_RUNTIME_ID`, and a `_check_procedure(text)` function that raises `AssertionError` with a message naming the missing item. `_check_procedure` requires the seven headings of Task 1, the literal strings listed in the acceptance criteria of Task 1, `O1` to `O5`, that every line containing `orca ` and a mutating verb (`run-create`, `run-use`, `worker-start`, `send`, `reply`, `serve`) also contains `env -i`, and that the text `orchestration reset` appears only inside a sentence containing `never`. It also requires (M-B1) both `orca status --json` and `orca orchestration run-list --json` inside the `## Guard` section; each of the four live Run ids on a line that also contains `must not appear`, one line per id; and both guard commands in document order before the first line of the `## Steps` section that contains `run-create` or `run-use` (F1: prose mentions in `## Purpose`, `## Hard rules` and `## Isolation design` are not checked by this condition). One test, `test_procedure_has_isolation_guard_steps_and_observations`, calls it on the real file.

Acceptance criteria:
- `tests/skills/test_run_use_procedure.py` exists, imports only the standard library and `pytest`, and never imports `subprocess`, `socket` or `requests`.
- `uv run pytest tests/skills/test_run_use_procedure.py -v` passes with the real procedure from Task 1.
- The module names the procedure path in `PROCEDURE_PATH` and the checker in `_check_procedure`, and the test fails with a message naming the missing item when a required string is absent.

Depends on: Task 1

## Task 4: Add the result-file and contract-link checks to tests/skills/test_run_use_procedure.py

In the same file add `_check_result(text)` and `_check_contract_link(text)`. `_check_result` requires: exactly one `Verdict:` line whose value is one of `PASS`, `FAIL`, `INCONCLUSIVE`, `NOT RUN`; the six header keys; the rows `O1` to `O5`; none of the four live Run ids anywhere; and, when the verdict is `PASS` or `FAIL`, a non-empty `Disposable runtime id:` and `Live runtime id:` that differ from each other, all five observation rows with a non-empty `Output excerpt` cell, and a `Date:` in `YYYY-MM-DD` form. `_check_contract_link` reads `CONTRACT_PATH = _REPO / "src" / "superclaude" / "core" / "WORKER-CONTRACT.md"` and requires the sentence `A second Run is made only on the owner's decision given in chat` to be followed on the same line by `a disposable test showed \`run-use\` loses no queued messages`, so the contract keeps pointing at the test this plan documents. Two tests call the checkers on the real files.

Acceptance criteria:
- `uv run pytest tests/skills/test_run_use_procedure.py -v` passes with the result file of Task 2 (verdict `NOT RUN`) and the unchanged contract.
- `_check_result` rejects a copy whose verdict is `PASS` while `Disposable runtime id:` is empty or equals `Live runtime id:`, and a copy that contains `run_194a4f5c4a71`.
- `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py` are unchanged by this task.

Depends on: Task 2, Task 3

## Task 5: Add the negative-case tests that prove each checker fails when its content is removed

In `tests/skills/test_run_use_procedure.py` add parametrized tests that write mutated copies into `tmp_path`, point `PROCEDURE_PATH`, `RESULT_PATH` and `CONTRACT_PATH` at them with `monkeypatch.setattr`, and assert the matching checker raises `AssertionError`: remove each required heading of the procedure one at a time; remove `env -i` from a mutating command line; add a line `orca orchestration reset --all` without `never`; remove one of the four live Run ids from the procedure; set the result verdict to `PASS` with an empty disposable runtime id; set it to `PASS` with equal runtime ids; set an unknown verdict `MAYBE`; add a live Run id to the result file; delete the `a disposable test showed` clause from a copy of the contract. Also (M-B1): remove one guard command from the `## Guard` section; put a live Run id on a line without `must not appear`; move the first `run-create` command line of `## Steps` above the `## Guard` section (F1). This follows the pattern of `test_rule_check_fails_when_rule_removed` in `tests/skills/test_worker_contract.py`.

Acceptance criteria:
- Each mutation above has its own parametrized case id, and `uv run pytest tests/skills/test_run_use_procedure.py -v` passes with every case raising `AssertionError` from the checker.
- No test writes under `docs/`, `src/` or `.dev/`; mutated copies live only under `tmp_path`.
- Running the file does not start any process other than pytest itself (no `orca`, no `git`).

Depends on: Task 3, Task 4

## Phase 4: Discoverability

## Task 6: Link the procedure and result file in docs/developer-guide/README.md and documentation-index.md

In `docs/developer-guide/README.md` add one bullet next to the `Review Severity Rule` and `Release Procedure` bullets: `- [Orca run-use Test](orca-run-use-test.md): isolated manual test of switching a bound terminal between Runs, with the [result record](orca-run-use-test-result.md)`. In `docs/developer-guide/documentation-index.md` add the same two links as one bullet beside the `Release Procedure` entry in the list that holds `review-severity-rule.md` and `release-procedure.md`. `tests/org_rulesets/test_page.py` reads `docs/developer-guide/documentation-index.md` (its `INDEX` constant, line 154) and must keep passing; check whether it or `tests/docs/test_release_procedure.py` pins the exact content or link count of either index file before editing.

Acceptance criteria:
- Both index files link `orca-run-use-test.md` and `orca-run-use-test-result.md`, and both link targets exist.
- `uv run pytest tests/docs tests/org_rulesets tests/skills/test_run_use_procedure.py tests/skills/test_worker_contract.py -q` passes.
- No other line of the two index files changes.

Depends on: Task 1, Task 2
