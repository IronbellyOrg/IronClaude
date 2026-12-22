---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-180812
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Make the sweep read the worktree path of current worker-list rows and show Runs it cannot read

Source: ./source.md
Goal: A sweep over a ledger Run whose worker-list rows are of the current concise shape lists that Run in scope, and a ledger Run whose rows all lack a readable path shows up in the report as a counted unreadable source instead of vanishing.

## Constraints

- The change is limited to the five files named under Files in `./source.md`: `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_cli_contract.py`, `tests/sweep/fixtures/captured-worker-list-concise.json` and `tests/sweep/fixtures/SOURCES.md`, with fewer than 200 changed lines in all.
- Line budget (M-2): the cap counts every added and deleted line of the five files, the new fixture and any helper lines copied into a test file included. Budget: `probes.py` 12, `SOURCES.md` 6, the fixture 56, `test_cli_contract.py` 55, `test_probes_allowlist.py` 60, 189 in all (R1:F1). The fixture is indent-2 JSON with exactly three rows and is never minified; each test file uses parametrized tests with one shared helper and copies only the helper lines it calls. Measure with the check in the last acceptance bullet of Task 4 as each file is finished, on ruff-formatted files (for example after `make format`) (R1:F1). Stop rule: when the measured total reaches 199 before the work is done, stop and raise a DECISION NEEDED; do not drop a required test or minify a file to fit.
- Do not change the sweep's classes, the classifier, `coord_watch`, the existing path parser `path_of_ident` in `src/superclaude/cli/sweep/scope.py`, or the allowed Orca command templates (no `--full` form).
- Another project's Run id, worker id or path must never reach the report, the JSON or any source name; the new count row names no Run.
- Three other modules read the same worker-list field by its old names (`src/superclaude/cli/sweep/ledger.py`, `src/superclaude/cli/coord_standing/owned.py`, `src/superclaude/cli/observe/parse.py`). They are out of scope here and stay unchanged.
- Hardening carry (`./source.md`, Pipeline Hardening): the verdict is `blocked` (NOT PROVEN: HC1, HC3, HC5) and no task may turn it into a pass; Task 2 (failing before the change) and Task 4 (passing after it) hold the replay proof through the real sweep command.

## Phase 1: Prove the defect with current-shape data

## Task 1: Add the current-shape worker-list fixture and record its source

Create `tests/sweep/fixtures/captured-worker-list-concise.json`, a worker-list reply of the same envelope as `tests/sweep/fixtures/captured-worker-list.json` (`id`, `ok`, `result` with `workers`, `counts`, `page` and `scope`) whose worker rows have the concise shape of Orca 1.4.295-aidev02 described in `./source.md` and in issue 1614 (fact F2): the keys `agent`, `attention`, `dispatchId`, `host`, `liveness`, `state`, `taskId`, `terminal`, `terminalState` and `workspace`, with no `resource` and no `projection`, and `workspace` a string `<uuid>::<absolute worktree path>`. Hold exactly three rows (M-2): two whose `workspace` path lies in a worktree folder of the project and one whose `workspace` is missing. Follow the sanitize rules of `tests/sweep/fixtures/SOURCES.md` (home prefix `/home/user`, fake UUIDs of the form `00000000-0000-4000-8000-<12 digits>` numbered from 62 because 61 is the highest used, free text replaced by `<text removed>`).

Edit `tests/sweep/fixtures/SOURCES.md`: add the new file to its Files table with the command as issued (`orca orchestration worker-list --run <run> --json`), and state plainly that the live capture was not possible from the worker session (the launch-level guard blocked Orca calls), so the file is shaped from issue 1614 fact F2 and is to be replaced by a real sanitized capture when one is taken. Update the sentence in Notes that counts the files of the folder (it says 20) to the new count and keep its other statements true.

Acceptance criteria:
- `tests/sweep/fixtures/captured-worker-list-concise.json` parses as JSON, has the envelope keys above, and every worker row has a top-level `workspace` string or lacks the key, and has neither a `resource` nor a `projection` key.
- The fixture holds no real home path, no real account name and no real UUID (only `/home/user` paths and `00000000-0000-4000-8000-` ids).
- `tests/sweep/fixtures/SOURCES.md` lists the new file, labels it as shaped from issue 1614 fact F2 and not captured live, and its file count statement equals the number of `captured-*.json` files in the folder.
- No test in `tests/` that lists the fixtures folder breaks: `uv run pytest tests/sweep -q` still passes with only the fixture added.

## Task 2: Add regression tests that fail on the current reader

Depends on: Task 1

Add tests to `tests/sweep/test_probes_allowlist.py`, next to the helpers `_worker_id`, `_rows` and `_collect` of that file (lines near 299 to 337), and tests to `tests/sweep/test_cli_contract.py`, using its helpers `_canned`, `_worker_list`, `_bind`, `_run`, `_payload` and `_source`. Cover these cases, each with a name that says what it proves:

In `tests/sweep/test_probes_allowlist.py`, for `probes._list_row_path`: a concise row (top-level `workspace` string `<id>::<absolute path>`, taken from the Task 1 fixture) returns its absolute path; a row of the older `resource.worktreeId` shape and a row of the older `projection.workspace.id` shape still return theirs; when a row holds more than one source the first existing source wins (resource, then projection, then workspace); a row whose `workspace` is not a string, has no `::`, or holds a relative path returns None. For `probes.collect` with a ledger-sourced context (the `_ctx` helper's context with `run_source` set and `bound_runs` empty): a ledger Run whose worker rows are concise and inside the project's worktree folder ends up in the trusted Runs of the result; a ledger Run whose listed rows all lack a readable path is not trusted and adds its row count to the `orca worker rows` source row (`N without a worktree path`) without naming the Run; a ledger Run whose rows carry valid paths outside the project scope adds nothing and leaves no source row.

In `tests/sweep/test_cli_contract.py`, one test that runs the whole command, `CliRunner` through `sweep_group` with `run`, the pattern of `tests/sweep/test_project_scope.py` (`test_ledger_fallback_keeps_own_runs_and_drops_foreign`): a ledger file (set `SUPERCLAUDE_RUN_LEDGER` to a JSON file written in the test with a ledger entry for the Run and no Run bound) and a canned concise worker-list reply for that Run. It asserts that the JSON payload's `scope.runs` holds the Run and that line 2 of the Markdown report is not `Scope: Runs none`. A second command-level test uses a Run whose rows all lack a path and asserts that the `orca worker rows` source row exists with the count, and that the Run id appears nowhere in the payload or the Markdown. If the ledger-writing lines are needed in `tests/sweep/test_cli_contract.py`, copy the few lines of `_put_ledger` and `_entry` from `tests/sweep/test_project_scope.py` into it; do not import from `tests/sweep/test_project_scope.py` (that file imports this one).

Keep each file within its line budget in Constraints (M-2). Run the new tests before any change to `src/`. Save the failing output to `./artifacts/t2-red.log`.

Acceptance criteria:
- The new tests exist in `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_cli_contract.py` and import cleanly (collection succeeds), and no existing test file other than those two and the fixtures is changed.
- On the unchanged `src/superclaude/cli/sweep/probes.py`, the concise-row path test, the concise ledger-Run test through `probes.collect`, the command-level concise test and the all-pathless count test each FAIL, and the tests for the older shapes, for the out-of-scope Run and for the invalid `workspace` values PASS; `./artifacts/t2-red.log` holds that output, so the failure of the command-level test on the old code is observed and recorded before Task 3 starts.
- `uv run pytest tests/sweep/test_project_scope.py -q` still passes.

## Phase 2: Fix the reader and the dropped-Run branch

## Task 3: Read the top-level workspace string in the list-row path reader

Depends on: Task 2

Edit `_list_row_path` in `src/superclaude/cli/sweep/probes.py` (line 653): after the two existing sources (`resource.worktreeId`, then `projection.workspace.id`) add a third, `path_of_ident(_text(_get(row, "workspace")))`, using the existing helper `path_of_ident` from `src/superclaude/cli/sweep/scope.py`, unchanged. Keep the order so older shapes behave as before, and update the function's docstring to name all three sources. Its only caller is `_orca_reads` (call sites at lines 1693, 1695, 1723 and 1734), whose admission test `scope.contains(p)` still decides whether the path is in the project.

Acceptance criteria:
- `_list_row_path` returns the absolute path of a concise row, still returns the paths of the resource and projection shapes, and still returns None for a row without a readable path; the path-reader tests of Task 2 pass.
- `src/superclaude/cli/sweep/scope.py` is unchanged (`git diff --name-only` does not list it), and the Orca allowlist `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` is unchanged.
- The concise-ledger-Run test of `tests/sweep/test_probes_allowlist.py` and the first command-level test of `tests/sweep/test_cli_contract.py` pass: the Run is trusted and line 2 of the report is not `Scope: Runs none`.
- `uv run pytest tests/sweep/test_project_scope.py -q` passes (foreign Runs stay out, a pathless worker stays foreign and counted).

## Task 4: Count the rows of a ledger Run whose rows all lack a readable path

Depends on: Task 3

Edit `_orca_reads` in `src/superclaude/cli/sweep/probes.py`: inside `if ledger_run and not tied:` (line 1698), before the `continue` at line 1701, add `pathless_total += len(pathless)` for the case where the list was read (`listed`), the Run has workers, and every worker lacks a path (`len(pathless) == len(workers)`). The Run stays untrusted, nothing else is committed, no source row names the Run, and a ledger Run that has at least one row with a valid path outside the project scope (`pathless` shorter than `workers`) still adds nothing. The existing `orca worker rows` row at lines 1771 to 1779 then reports the count with its text `not read: unknown ownership is foreign`. The callers of `_orca_reads` (`collect` at line 2060 and, through it, `collect_step` in `src/superclaude/cli/sweep/module.py`) need no change.

Acceptance criteria:
- A ledger Run whose listed rows all lack a readable path adds `N without a worktree path` to the `orca worker rows` source row, the Run stays out of `scope.runs`, and neither the payload nor the Markdown report holds the Run id: the all-pathless tests of Task 2 pass.
- A ledger Run with valid out-of-scope paths still leaves no trace; `tests/sweep/test_project_scope.py::test_ledger_fallback_keeps_own_runs_and_drops_foreign` and its neighbours pass unchanged.
- All new tests pass and `uv run pytest tests/sweep -q` passes; the run before Task 3 recorded them failing in `./artifacts/t2-red.log`, and the output after Task 4 is saved to `./artifacts/t4-green.log`.
- `make test`, `make lint` and `make verify-sync` pass. From the repository root (M-1), `git status --porcelain --untracked-files=all -- . ':(exclude).dev'` prints exactly the five files named under Files in `./source.md` (all of `.dev` is excluded), and the changed-line total is at most 199: the added plus deleted columns of `git diff HEAD --numstat -- . ':(exclude).dev'`, plus `wc -l` of the untracked `tests/sweep/fixtures/captured-worker-list-concise.json`, summed and compared with 199 by a command, not by eye. Stage nothing and do not use `git add -N`. If the total reaches 199 before the work is done, follow the stop rule in Constraints.
- `src/superclaude/cli/sweep/ledger.py`, `src/superclaude/cli/coord_standing/owned.py` and `src/superclaude/cli/observe/parse.py` are unchanged.

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

NOT PROVEN — failed hardening wave: HC1, HC3, HC5. This is a diagnosis-time result. The plan's regression tests carry the HC1 proof (a replay through the sweep command with a current-shape fixture, failing before the code change and passing after it). Three more modules read the same worker-list field by the old names (`src/superclaude/cli/sweep/ledger.py:76-80`, `src/superclaude/cli/coord_standing/owned.py:176-184`, `src/superclaude/cli/observe/parse.py:68-78`); issue 1614 forbids changing them, so they stay a recorded follow-up candidate for the coordinator.
