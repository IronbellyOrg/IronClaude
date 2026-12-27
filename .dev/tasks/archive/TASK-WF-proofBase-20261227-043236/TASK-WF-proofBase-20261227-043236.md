---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-proofBase-20261227-043236
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Proof checks runner, part 01: the shared base

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-proof-checks/` holds the common code of the four checks (draw, result rows, temporary folder, freeze and verify, test comparison, command file), proved by its own offline tests.

## Constraints

- Change only files under `.dev/eval-workspaces/exp-proof-checks/`. Nothing under `src/`, `tests/`, `plugins/` or `.claude/`; no installed command, skill, agent or hook.
- No check code, no `readers.py`, `score.py` or `prompts/`: those are later parts. Nothing here may depend on a narrowed reading of the issue (they are not accepted yet).
- No model call, no network. Never `git worktree add`. Every test runs in a temporary folder and leaves the repository unchanged.
- Under 500 changed lines in total, tests included.
- Tests come first in each task: run them, see them fail, then write the code.
- Test command for every task: `uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q` (not part of `make test`, which covers `tests/` only).

## Phase 1: Rules and draw

## Task 1: Add the folder, the shared rule file, rule loading and the fixed draw

Create `.dev/eval-workspaces/exp-proof-checks/` with `conftest.py` (puts the folder on the import path, as `.dev/eval-workspaces/exp-subtract-first/conftest.py` does), `.gitignore` (ignores `private/`, `results/`, `__pycache__/`), `rules/shared.json` with exactly the values of `source.md` requirement 5, and `common.py` with `load_rule(path, required)` and `draw(check, ids, rule)`. `draw` uses `seeded(seed, items)` from `superclaude.cli.review.decide.eval.runner_env` (line 181 of that file) with the seed `1672-<check>`, and returns the keys `scored`, `pilot`, `reserve`. Tests go in `tests/test_common_draw.py`.

Acceptance criteria:
- The same ids, given in two different input orders, give the same three lists; the lengths follow `rule["scored"]` and `rule["pilot"]`, the rest is reserve, and no id appears twice.
- An empty id list, or a rule without `scored` or `pilot`, raises an error and writes nothing.
- Loading a rule file with any required value missing raises an error naming the value; the code holds no default value.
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

Add `box()` and `git_show(commit, path, repo)` to `common.py` (source requirement 6). `git_show` runs `git show <commit>:<path>` with a list of arguments, never a shell string. Tests go in `tests/test_common_box.py` and build their own small repository in a temporary folder.

Acceptance criteria:
- Inside `box()` the folder exists with an empty `HOME` folder inside it; after leaving, also after an exception, it is gone.
- `git_show` returns the exact bytes of an earlier version of a file, and raises an error naming commit and path when the file does not exist there; a commit or path that begins with `-` is refused.

## Phase 4: Freeze and verify

## Task 4: Add freeze and verify

Depends on: Task 3

Add `freeze(check, round_, root, repo)` and `verify(check, round_, root, repo)` to `common.py` (source requirements 7 and 8). `root` defaults to the experiment folder and `repo` to the repository that holds it, so tests use made-up folders. Hashes use `sha256_file` and the file is written with `write_json_atomic`, both from `superclaude.cli.review.decide.eval.runner_env`. Paths under `frozen_extra` in `rules/<check>.json` are relative to the repository root. `__pycache__` is not hashed. Tests go in `tests/test_common_freeze.py`.

Acceptance criteria:
- After `freeze`, `verify` passes; changing one byte of any listed file, deleting one, or adding a new file in the check folder makes `verify` raise and name the file.
- A second `freeze` of the same check and round raises and leaves the first file unchanged; another round is accepted.
- `freeze` raises and writes nothing when a shared file, the rule file or a `frozen_extra` path is missing.
- The freeze file records a version text, or the word `absent`, for `python`, `pytest`, `bash`, `jq`, `awk`, `git`, `uv` and `claude`; asking `claude` for its version makes no model call, and a tool that hangs is recorded as absent after 10 seconds.

## Phase 5: Comparing test functions

## Task 5: Add the comparison of test functions

Depends on: Task 1

Create `testdiff.py` with `changed_tests(before, after)` (source requirement 9), using the standard `ast` module. A test function is a function or method whose name starts with `test`, including methods of classes whose name starts with `Test`; two functions match by the same class path and name. A helper is any other module-level or class-level definition, fixture or assignment. Tests go in `tests/test_testdiff.py`.

Acceptance criteria:
- An edited test, an added test and a test whose only change is a decorator are each returned with the earlier node (or none) and the later node.
- A change of comments, blank lines or formatting only returns nothing.
- Changing a helper, fixture or module constant sets `helper_changed` and returns every test of the later version; an unchanged helper leaves it unset.
- A version that does not parse raises an error that says whether the earlier or the later side failed.

## Phase 6: Command file

## Task 6: Add the command file that verifies before it acts

Depends on: Task 2, Task 4

Create `proof.py` (source requirements 1 and 2): the `CHECKS` dictionary, a command line with `prepare`, `pilot`, `freeze`, `run`, `read`, `score`, `report`, each with `--check <name>` and, where a freeze is involved, `--round <n>`. `run`, `read`, `score` and `report` call `common.verify` before importing the check module. A check module is imported only inside the command that uses it. Tests go in `tests/test_proof.py` and call `main(argv, root)` with a made-up folder.

Acceptance criteria:
- `CHECKS` lists exactly `weaker_tests`, `hook_replay`, `fix_removed`, `repro_first`; importing `proof` imports none of them.
- `run` on a frozen made-up check with one changed byte exits non-zero, names the file and never imports the check module.
- `freeze --check <name> --round 1` writes the freeze file through `common.freeze`.
- A command whose check module or step code does not exist yet exits non-zero and names what is missing; it prints no pass or result line.
- An unknown check name is refused.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-proof-checks/proof.py:1
- `uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q` passes in under 60 seconds with no network, `make lint` and `make verify-sync` pass, and `git status --short` shows no change outside the experiment folder and `.dev/`.
