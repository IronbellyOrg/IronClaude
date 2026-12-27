# Source: issue 1672, part 01 only (the shared base of the proof checks runner)

Taken from `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/design-spec.md` and `merged-requirements.md`
beside it. The coordinator approved work on part 01 only. Six narrowed readings of the issue are not accepted yet
(they are ruled on before the first freeze, part 06), so nothing here may depend on one.
Parts 02 to 12 are out of scope.

## Goal

The common code every check will use, in `.dev/eval-workspaces/exp-proof-checks/`, with its own tests.

## Scope and limits

- Everything lives in `.dev/eval-workspaces/exp-proof-checks/`. No installed command, skill, agent or hook changes.
  No change under `src/`, `tests/` or `plugins/`. Never `git worktree add`.
- Part 01 writes no check: no `weaker_tests/`, `hook_replay/`, `fix_removed/`, `repro_first/`, no `readers.py`,
  no `score.py`, no `prompts/`, no model call and no network use.
- Delivered files: `proof.py`, `common.py`, `testdiff.py`, `rules/shared.json`, `conftest.py`, `.gitignore`, `tests/`.
- Under 500 changed lines. Generated files over 1,000 lines stay out of git.

## Requirements

1. `proof.py` holds a dictionary from check name to module name that lists all four before any freeze:
   `weaker_tests`, `hook_replay`, `fix_removed`, `repro_first`, each as `<name>.check`. A module is imported only
   when its check is used. No plugin loader. Commands: `prepare`, `pilot`, `freeze`, `run`, `read`, `score`,
   `report`, each taking `--check <name>`. In part 01 `freeze` works and `verify` runs inside `run`, `read`,
   `score` and `report`. A command whose code does not exist yet exits non-zero with a message naming the missing
   module; it never prints a clean result.
2. A check module has `pool(repo, rule)`, `screen(case, box)`, `run(case, box)` and `controls(box)`.
   `screen` returns why a case cannot run and never whether the check flags it.
3. A result row has `check`, `case`, `role` (`scored`, `pilot`, `control`), `state` (`ok`, `left_out`, `broken`),
   `reason`, `outcome`, `flags`, `seconds`, `freeze`. A flag has `id`, `kind`, `where`, `evidence`.
   `common.write_row(path, row)` refuses a row with a missing or extra field or a value outside those lists, and a
   second `ok` row for the same case and freeze.
4. `common.draw(check, ids, rule)` orders ids with `runner_env.seeded("1672-<check>", ids)` from
   `superclaude.cli.review.decide.eval.runner_env`; the first `rule["scored"]` are scored, the next `rule["pilot"]`
   pilot, the rest reserve. No person picks a case. An empty id list is an error that writes nothing.
5. `rules/shared.json` holds: `base_commit` a4953a948d, `seed` "1672", `problems_min` 3, `false_alarm_max_percent` 10,
   `unread_max_percent` 10, `left_out_max_percent` 10, and `readers` (first `claude-sonnet-5-6`, second `gpt-6-luna`,
   third `muse-ember-1.1`, stand_in `claude-haiku-5-5`, flags_per_packet 6, controls_per_packet 2, calls_max 40,
   usd_max 10). Loading a rule file with a missing value stops with an error; there are no defaults in code.
6. `common.box()` yields a new temporary folder holding its own empty `HOME` folder, removed on exit.
   `common.git_show(commit, path)` returns the bytes of a file at a commit and fails loudly when it does not exist.
7. `common.freeze(check, round)` writes `frozen/<check>-<round>.json` with the sha256 of every deciding file:
   the check's folder, `rules/<check>.json`, the shared files (`proof.py`, `common.py`, `testdiff.py`,
   `readers.py`, `score.py`, `prompts/reader.md`, `rules/shared.json`) and any extra path the rule file names under
   `frozen_extra` (results of another check, imported sister-experiment or `src/` files, saved pull request text),
   with the versions of `python`, `pytest`, `bash`, `jq`, `awk`, `git`, `uv` and `claude` recorded beside (a tool
   that is absent is recorded as absent). `freeze` refuses when a listed file is missing, so no freeze is possible
   before the shared files of part 05 exist, and refuses an existing freeze file of the same check and round.
8. `common.verify(check, round)` raises when any frozen file is changed, missing or newly added inside the check's
   folder. `run`, `read`, `score` and `report` call it first and stop on any difference.
9. `testdiff.changed_tests(before, after)` compares the Python test functions of two versions of a file as syntax
   trees. It returns each test function added or edited, with its name, the earlier node (or none), the later node,
   and whether a helper the file defines outside the tests changed. Comments and formatting are not changes.
   A file that does not parse raises an error naming the side. It reads Python only.
10. Tests live in `.dev/eval-workspaces/exp-proof-checks/tests/`, run with
    `uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q`, use no model and no network, and finish in under
    60 seconds. They are written first and must fail before the code exists.

## Acceptance checks

- Drawing the same ids twice gives the same lists.
- `verify` catches one changed byte.
- A second freeze is refused; `run` stops on a changed frozen byte; an edited test and a changed helper are detected.
- The part passes its own tests, `make test`, `make lint` and `make verify-sync`.

## Blocking findings of the first review (fix these; where they narrow a requirement above, this section wins)

- R1: the part must also pass `make test`; the plan must say so.
- R2: requirement 9 stands: only added or edited test functions are returned. A changed helper is reported once on the whole result, also when the returned list is empty.
- R3: before anything else, `run`, `read`, `score` and `report` look for the check module's file without importing it and, when it is absent, stop naming the module (for example `weaker_tests.check`). This reads no frozen file, so requirement 8 (verify before acting) still holds.
- R4: `freeze` writes nothing and raises when the check folder is missing or holds no file.

Text the new plan must not repeat: returning every test on a helper change; `git show` to read a file; recording a hung tool as `absent`.

Also repair these non-blocking weaknesses: `--round` is required for `run`, `read`, `score`, `report` and `freeze`; a missing freeze file makes `verify` raise; each of the seven shared files is tested as required; version probes are faked in tests and a timed-out tool is recorded as `timeout`; `git cat-file blob` is used, an empty commit refused and `repo` defaults to the holding repository; the whole check dictionary is compared; the 500-line and 1,000-line limits have a check; every value of `rules/shared.json`, also under `readers`, is tested as required; the new folder is linted although `.dev/` is excluded from `make lint`; class decorators count as a helper change.

## Revision 1

- Replaces package: TASK-WF-proofBase-20261227-043609 (archived under .dev/tasks/archive/TASK-WF-proofBase-20261227-043609/)
- Review report: .dev/reflect/pre-proofBase-r2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-proofBase-20261227-043834 (archived under .dev/tasks/archive/TASK-WF-proofBase-20261227-043834/)
- Review report: .dev/reflect/pre-proofBase-r3/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-proofBase-20261227-044039 (archived under .dev/tasks/archive/TASK-WF-proofBase-20261227-044039/)
- Review report: .dev/reflect/pre-proofBase-limit/limit-review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
