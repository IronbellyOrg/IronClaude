---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-proofBase-20261227-044039
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Proof checks runner, part 01: the shared base

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-proof-checks/` holds the common code of the four checks (rules, draw, result rows, temporary folder, freeze and verify, test comparison, command file), proved by its own offline tests.

## Constraints

- Change only files under `.dev/eval-workspaces/exp-proof-checks/`. Nothing under `src/`, `tests/`, `plugins/` or `.claude/`; no installed command, skill, agent or hook.
- No check code, no `readers.py`, `score.py` or `prompts/`: those are later parts. Nothing here may depend on a narrowed reading of the issue (they are not accepted yet).
- No model call, no network. Never `git worktree add`. Every test runs in a temporary folder and leaves the repository unchanged.
- Under 500 changed lines in total, tests included. A generated file over 1,000 lines stays out of git.
- Tests come first in each task: run them, see them fail, then write the code.
- Test command for every task: `uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q` (`make test` covers `tests/` only, so it does not run these).

## Phase 1: Rules and draw

## Task 1: Add the folder, the shared rule file, rule loading and the fixed draw

Create `.dev/eval-workspaces/exp-proof-checks/` with `conftest.py` (puts the folder on the import path, as `.dev/eval-workspaces/exp-subtract-first/conftest.py` does), `.gitignore` (ignores `private/`, `results/`, `__pycache__/`), `rules/shared.json` with exactly the values of `source.md` requirement 5, and `common.py` with `load_rule(path, required=SHARED_KEYS)` and `draw(check, ids, rule)`; `SHARED_KEYS` in `common.py` names every value of `rules/shared.json`, also under `readers` (R6). `draw` uses `seeded(seed, items)` from `superclaude.cli.review.decide.eval.runner_env` (line 181 of that file) with the seed `1672-<check>`, and returns the keys `scored`, `pilot`, `reserve`. Tests go in `tests/test_common_draw.py`.

Acceptance criteria:
- The same ids, given in two different input orders, give the same three lists; the lengths follow `rule["scored"]` and `rule["pilot"]`, the rest is reserve, and no id appears twice; `scored + pilot + reserve` equals `seeded("1672-<check>", ids)` (R2).
- An empty id list, or a rule without `scored` or `pilot`, raises an error and writes nothing.
- A test removes each value of `rules/shared.json` in turn, also each one under `readers`, and each `load_rule(path)` call, with no `required` argument, raises an error naming it (R6); the code holds no default value.
- A test reads `rules/shared.json` and compares every value of source requirement 5.

## Phase 2: Result rows

## Task 2: Add result rows that refuse bad input and duplicates

Depends on: Task 1

Add `write_row(path, row)` to `common.py`: one JSON object per line, fields and allowed values as in `source.md` requirement 3. Tests go in `tests/test_common_rows.py`.

Acceptance criteria:
- A row with a missing field, an extra field, an unknown `role` or `state`, or a flag without `id`, `kind`, `where`, `evidence` is refused and the file is unchanged.
- A second `ok` row for the same case and freeze value is refused; a `broken` row followed by an `ok` row is accepted.

## Phase 3: Temporary folder and past file versions

## Task 3: Add the temporary box and reading a file at a commit

Depends on: Task 1

Add `box()` and `git_show(commit, path, repo)` to `common.py` (source requirement 6). `repo` defaults to the repository that holds the experiment folder. `git_show` runs `git cat-file blob <commit>:<path>` with a list of arguments, never a shell string. Tests go in `tests/test_common_box.py` and build their own small repository in a temporary folder.

Acceptance criteria:
- Inside `box()` the folder exists with an empty `HOME` folder inside it; after leaving, also after an exception, it is gone.
- `git_show` returns the exact bytes of an earlier version of a file.
- It raises an error naming commit and path when the file does not exist there or the path is a folder; an empty commit, and a commit or path that begins with `-`, are refused.

## Phase 4: Freeze and verify

## Task 4: Add freeze and verify

Depends on: Task 3

Add `freeze(check, round_, root, repo)` and `verify(check, round_, root, repo)` to `common.py` (source requirements 7 and 8). `root` defaults to the experiment folder and `repo` to the repository that holds it, so tests use made-up folders. Hashes use `sha256_file` and the file is written with `write_json_atomic`, both from `superclaude.cli.review.decide.eval.runner_env`. Paths under `frozen_extra` in `rules/<check>.json` are relative to `repo`. `__pycache__` is not hashed. Version lookup goes through one function with an adjustable time limit (default 10 seconds). A comment in `common.py` says that a check importing a file from `src/`, `runner_env.py` included, lists it under its `frozen_extra` (R8). Tests go in `tests/test_common_freeze.py` and fake tools only with stand-in programs on `PATH`, so they start no real `claude` program; they test a tool found, not found, and timed out (a slow stand-in, F1) under a short limit (R4).

Acceptance criteria:
- After `freeze`, `verify` passes; changing one byte of each shared file, the rule file, a `frozen_extra` file and a nested check file (one case each, R5), deleting a listed file, or adding a new file in the check folder makes `verify` raise and name the file.
- `verify` raises when the freeze file for that check and round does not exist.
- A second `freeze` of the same check and round raises and leaves the first file unchanged; another round is accepted.
- `freeze` raises and writes nothing when the check folder is missing or holds no file.
- `freeze` raises and writes nothing when any one of `proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `prompts/reader.md`, `rules/shared.json` is missing (one test case each), or the rule file or a `frozen_extra` path is missing.
- The freeze file records a version text, `absent` for a tool that is not found, or `timeout` for one that does not answer in time, for `python`, `pytest`, `bash`, `jq`, `awk`, `git`, `uv` and `claude`; each is asked only for its version.

## Phase 5: Comparing test functions

## Task 5: Add the comparison of test functions

Depends on: Task 1

Create `testdiff.py` with `changed_tests(before, after)` (source requirement 9), using the standard `ast` module. It returns one result with `tests` (each added or edited test, with its name, the earlier node or none, and the later node) and `helper_changed`. A test function is a function or method whose name starts with `test`, including methods of classes whose name starts with `Test`; two functions match by the same class path and name. A helper is any other module-level or class-level definition, fixture or assignment, and the decorators of a test class. Tests go in `tests/test_testdiff.py`.

Acceptance criteria:
- An edited test, an added test and a test whose only change is a decorator are each returned with the earlier node (or none) and the later node; `helper_changed` is false when only tests change, also for a method inside a `Test` class (R3).
- A change of comments, blank lines or formatting only returns no test and `helper_changed` false.
- Changing only a helper, fixture, module constant or test class decorator sets `helper_changed` and returns no unedited test.
- A version that does not parse raises an error that says whether the earlier or the later side failed.

## Phase 6: Command file

## Task 6: Add the command file that verifies before it acts

Depends on: Task 2, Task 4

Create `proof.py` (source requirements 1 and 2): the `CHECKS` dictionary and a command line with `prepare`, `pilot`, `freeze`, `run`, `read`, `score`, `report`, each with `--check <name>`; `freeze`, `run`, `read`, `score` and `report` also require `--round <n>`. `run`, `read`, `score` and `report` first test that the file `<root>/<check name>/check.py` exists, with a plain file test and no module lookup (R7), then call `common.verify`, and only then import the module. A check module is imported only inside the command that uses it. Tests go in `tests/test_proof.py` and call `main(argv, root)` with a made-up folder.

Acceptance criteria:
- A test compares the whole dictionary: `weaker_tests`, `hook_replay`, `fix_removed`, `repro_first`, each mapped to `<name>.check`; importing `proof` imports none of them.
- `run`, `read`, `score` and `report`, each with `--check weaker_tests --round 1` and no module file, exit non-zero and name `weaker_tests.check` (one case each, R1).
- `run`, `read`, `score` and `report`, on a frozen made-up check with one changed byte, exit non-zero, name the file and never import the check module or its package (R7); with no freeze file for the round, each exits non-zero (one case each, R1).
- `freeze`, `run`, `read`, `score` and `report` without `--round` are refused.
- `freeze --check <name> --round 1` writes the freeze file through `common.freeze`.
- `prepare`, `pilot`, `run`, `read`, `score` and `report`, while their step code does not exist, each exit non-zero and name what is missing; none prints a pass or result line (one case each, R1).
- An unknown check name is refused.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-proof-checks/proof.py:1
- `uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q` passes in under 60 seconds with no network.
- `uv run ruff check .dev/eval-workspaces/exp-proof-checks --no-force-exclude` reports nothing, and `make test`, `make lint` and `make verify-sync` pass (ask the coordinator before starting `make test`).
- `git diff --name-only a4953a948d` and `git ls-files --others --exclude-standard` list nothing outside the experiment folder and `.dev/` (R9); the code and tests add fewer than 500 lines, and no committed generated file is over 1,000 lines.
