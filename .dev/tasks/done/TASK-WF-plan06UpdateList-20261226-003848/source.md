# Stop update, install --list and doctor from crashing or reading the wrong folder

Parent: issue 1766 (audit follow-up: installer, doctor, gateway install, default user settings). Deliverable 6 of 11. Size: about 2 hours (a share of an estimate, not measured). State: ready.

## In plain words

Background: `superclaude update` ends in a traceback (a raw Python error dump) when a folder is read-only, and `superclaude doctor` (the health check) crashes on a command file it cannot read. `superclaude install --list --target <folder>` also ignores the chosen folder when it lists installed commands.

What each answer does: No answer needed.

Risks: another open issue (1170) plans a change to `main.py` and issue 1786 owns some lines of `install_commands.py`, so the changes can collide. Users will see changes on purpose: a failed step in `update` is reported and the other steps still run, with exit code 1; `install --list --target` shows the commands in that folder; and the `doctor` skills check fails and names a command file it cannot read.

## What it delivers

A failed step in `update` is reported and the rest still runs, `install --list --target <folder>` reads that folder for commands, and `doctor` names an unreadable file instead of crashing.

It settles these audit statements (an audit id is the number of one statement from a review of the code, recorded in `.dev/issues/1766/accuracy-check.md`):

- C-0549: `update` runs the install steps without the wrapper that catches errors.
- C-0527: the listing of installed commands ignores a custom target folder.
- C-0499: `doctor` crashes on an unreadable command file.
- C-0548: a module changes Python's import path (the list of places Python looks for code) as soon as it is imported.

## The rules

**Rule for honest success reports:** a step returns success only when the thing it names is in place, and a failure makes the exit code 1.

| Place | Today | Required |
|---|---|---|
| `update` (`main.py:394-433`) | A read-only folder ends in a traceback | Every step goes through `_run_step` (`main.py:18`), as `install` already does |

**Required behaviour in a particular case:**

| Case | Required behaviour |
|---|---|
| `--target` names a folder that does not exist | `--list` shows no commands installed |

**What changes:**

- `main.py:394-433`: all eight steps of `update` go through `_run_step`. `install_skill` (`:503`) does too, because a read-only target there has the same crash.
- `install_commands.py:183-190`: `list_installed_commands` takes an optional folder, defaulting to today's. `main.py:114` passes `--target`. Lines `:130-160` of `install_commands.py` belong to issue 1786 and are not touched.
- `doctor.py:353-354`: a command file that cannot be read (no permission, not UTF-8, broken link) makes the skills check fail with `Could not read command file(s): <paths>`. The other files are still checked. `doctor.py:210` also catches `ValueError`, because a `CLAUDE.md` that is not UTF-8 crashes it the same way.
- `main.py:12-13`: delete the change to Python's import path. The package is started through its declared entry point (`pyproject.toml:66`), so the line is not needed.

## Files

Short file names are in `src/superclaude/cli/` unless a longer path is given. A line number that starts with a colon refers to the file named just before it. Line numbers are from commit 62c0bbaaf.

- `main.py`
- `install_commands.py`
- `doctor.py`
- `tests/cli/test_update_command.py`
- `tests/unit/test_cli_doctor.py`

## Acceptance checks

1. `uv run superclaude --version` works from a folder outside the repository when given this project (`uv run --project <repo> superclaude --version`).
2. `uv run pytest tests/cli/test_update_command.py tests/unit/test_cli_doctor.py tests/cli/test_install_failures.py -q` passes.

## Failing-first tests

A failing-first test fails on today's code and passes after the fix; a guard test already passes today.

| File | Test | Asserts |
|---|---|---|
| `tests/cli/test_update_command.py` | `test_update_reports_a_failing_step_and_runs_the_rest` | The core step raises `PermissionError`: exit 1, "failed" in the output, no escaped exception, every later step called |
| `tests/cli/test_update_command.py` | `test_list_reads_commands_from_the_target_folder` | One command file in a custom folder and none in the home: `--list --target` shows 1 installed |
| `tests/cli/test_update_command.py` | `test_importing_the_command_line_leaves_the_import_path_alone` | A fresh Python process finds `sys.path` unchanged by `import superclaude.cli.main` |
| `tests/unit/test_cli_doctor.py` | `test_skill_check_names_an_unreadable_command_file` (not UTF-8, broken link) | The check fails and names the file |
| `tests/unit/test_cli_doctor.py` | `test_codegraph_check_survives_a_claude_md_that_is_not_utf8` | The check returns a result |

The listing stubs in `test_update_command.py:155-168` take no argument and need to accept one.

## Safety rules for this work

- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. Every run and every test uses a temporary HOME under the test's temporary folder, and sets every other path override the code reads (`CLAUDE_CONFIG_DIR` and the like) before the code under test is imported. No test uses the network, Docker or the real `claude` program. Never run `superclaude install` on the shared development machine at all.
- `superclaude install`, `update` and `doctor` are never run by hand on the shared development machine.
- Run the new tests before the fix (failing first) and paste the failing lines into the pull request. Guard tests pass today and only stop a later mistake.
- New tests go in new files where possible. Nobody edits `tests/unit/test_cli_install.py`, which several other open issues name.
- When a later deliverable edits a shared file writer or the shared function that starts programs, the safety tests of the earlier deliverables are run again and named in the pull request.
- Merge `origin/integration` (the development branch) before each commit, because issue 1793 shares `tests/unit/test_cli_install.py` and issue 1170 plans a change to `main.py`.
- Write this work's own entry in `CHANGELOG.md` as its last commit, after taking in the newest development branch.
- Closing evidence: this issue closes with three things: the failing lines from before the fix, the passing run after it, and the result of the by-hand check.

## Needs first

Nothing has to be finished before this work starts. Before starting, check issue 1170, which plans a change to `main.py`, and issue 1786, which changes `install_commands.py`.

## May run in parallel with

This may run at the same time as every other deliverable except deliverable 11 (one copy loop): deliverable 1 (safe skill reinstall), 2 (safe settings rewrite and hook-script copy), 3 (pinned default plugin and browser install), 4 (pinned gateway files), 5 (honest and safer MCP setup; MCP servers are helper programs that Claude Code can start and talk to), 7 (small guards and missing warnings), 8 (dangerous-mode prompt default), 9 (hand-added `codebase-memory-mcp` entry) and 10 (remove unused code). In those titles, "pinned" means fixed to one exact version, and the gateway is one MCP server, run in Docker (a program that runs packaged software in isolation), that starts several other servers behind one address.

Shared files that force an order:

- `install_commands.py`: this deliverable goes first, and deliverable 11 (one copy loop) comes after it.
- `CHANGELOG.md`: every deliverable edits it, each as its last commit after taking in the newest development branch.

## Not part of this

- Lines `:130-160` of `install_commands.py`, which belong to issue 1786.
- The removal of the plugin-copy fallback, which belongs to issue 1786. The two audit statements handed to that issue, C-1240 and C-1383 (two statements about one and the same set of lines), stay open on issue 1766 until the text of issue 1786 names them.
- The merge of the file-writing helpers, which belongs to issue 1773.
- Not checked: no test, lint or installer was run, and none of the commands above were run.

## Revision 1

- Replaces package: TASK-WF-plan06UpdateList-20261225-233416 (archived under .dev/tasks/archive/TASK-WF-plan06UpdateList-20261225-233416/)
- Review report: .dev/tasks/archive/TASK-WF-plan06UpdateList-20261225-233416/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan06UpdateList-20261226-003205 (archived under .dev/tasks/archive/TASK-WF-plan06UpdateList-20261226-003205/)
- Review report: .dev/tasks/archive/TASK-WF-plan06UpdateList-20261226-003205/artifacts/reflect-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
