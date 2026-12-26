---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan06UpdateList-20261226-003848
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Update, install --list and doctor without crashes or the wrong folder (issue 1766, part 06)

Source: ./source.md
Goal: A failed step in `superclaude update` or `superclaude install-skill` is reported with exit code 1 instead of a traceback and the other `update` steps still run; `superclaude install --list --target <folder>` lists the commands of that folder; `superclaude doctor` names a command file it cannot read instead of crashing; and loading the command line no longer changes Python's import path.

## Constraints

- Delivery files: `src/superclaude/cli/main.py`, `src/superclaude/cli/install_commands.py`, `src/superclaude/cli/doctor.py`, `tests/cli/test_update_command.py`, `tests/unit/test_cli_doctor.py` and `CHANGELOG.md`. `tests/unit/test_cli_install.py` and `tests/cli/test_install_failures.py` are not edited. `src/superclaude/cli/install_skills.py` is not edited: `skill_activation_targets` (`:36-38`) has a second caller.
- Lines `:130-160` of `src/superclaude/cli/install_commands.py` (`_get_commands_source`) belong to issue 1786 and are not touched. The plugin-copy fallback (issue 1786) and the merge of the file-writing helpers (issue 1773) are not part of this work.
- Line numbers in this plan were read at head 365f37e87. The source's own numbers are from commit 62c0bbaaf. The table of places is in `./artifacts/codegraph-grounding.md`.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. `superclaude install`, `update` and `doctor` are never run by hand on this machine; the only by-hand command of this plan is `superclaude --version` in Task 5. Every test uses a home under pytest's `tmp_path`. Each pytest command a task of this plan names, and the Task 5 by-hand command, is started as `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" ...`, so the temporary home and the unset folder overrides hold before the code is loaded; the criteria below leave this prefix out. The executor's full run before the first commit is not changed by this.
- No test uses the network, Docker or the real `claude` program.
- `_run_step` (`src/superclaude/cli/main.py:18-24`) is used as it is: it turns an `OSError` into a failed step and lets every other error through. Its body is not changed.
- Files shared with other open work, read on 2026-12-25: issue 1170 (open) and issue 1786 (open) are named by the source; no open pull request lists any delivery file of this plan. A task that finds another open change on the same lines stops and asks the coordinator first.
- This work goes before deliverable 11 (one copy loop) of issue 1766, which also edits `src/superclaude/cli/install_commands.py`, and never runs alongside it.
- While building, run only the affected test files. The full test run happens once, before the first commit, and belongs to the executor's regression gate, not to a task. This work edits no shared file writer and not the shared function that starts programs, so the safety tests of deliverables 1 to 3 need no extra run beyond that full run.
- Evidence a task owns goes under `./artifacts/` in this package. `.dev/tasks/` is staged with the change, except a generated record of more than 1,000 lines, which is left out of the tracked set and listed with its sha256 in a `raw-records.md` beside it.
- For whoever commits this work: take in `origin/integration` before each commit and never while a task is open. The Task 6 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`; code taken in at that point is not retested by this plan.
- For whoever opens the pull request: paste the failing lines of `./artifacts/t1-failing.log`, the passing run `./artifacts/t5-passing.log` and the by-hand result `./artifacts/t5-version.log`; name the four audit statements the source lists as settled; link issue 1766 with one `Refs` line that says "part 06" and never with a closing keyword; and say what was not checked: `update`, `install --list` and `doctor` were not run by hand on any machine, and the "no permission" case of an unreadable command file is covered by the same code path as the two tested cases but has no test of its own.

## Phase 1: Failing-first tests

## Task 1: Add the new tests and record that they fail on today's code

Add six tests (the five of the source's "Failing-first tests" table and one for `install-skill`, which the source's "What changes" names beside `update`), make the listing stubs accept an argument, run the new tests once against the unchanged code and save the output. Every test uses a home under pytest's `tmp_path` (in `tests/cli/test_update_command.py` the autouse fixture `isolated_home_guard` at `:35-61` already sets it) and uses no network and no real program.

In `tests/cli/test_update_command.py`:

- `_stub_listings` (`:155-168`): the replacement at `:168` accepts any arguments and still returns an empty list, so that a listing function called with a folder works with the stub.
- `test_update_reports_a_failing_step_and_runs_the_rest`: the installers are replaced as `_stub_installers` (`:76-98`) does, and then `superclaude.cli.install_core.install_core_files` is replaced by a function named `install_core_files` that records its call and raises `PermissionError`. `CliRunner().invoke(main, ["update"])` gives exit code 1; the output holds the word "failed" and the text `install_core_files`; `result.exception` is a `SystemExit` and not a `PermissionError`; and the recorded calls hold, in this order after the core step, `install_commands`, `install_agents`, `install_all_skills`, `wire_ccsession`, `install_hooks`, `install_templates`, `install_user_setup`.
- `test_install_skill_reports_a_failing_copy`: `superclaude.cli.install_skill.install_skill_command` is replaced by a function that raises `PermissionError`. `CliRunner().invoke(main, ["install-skill", "confidence-check", "--target", <a folder under tmp_path>])` gives exit code 1; the output holds "failed"; `result.exception` is a `SystemExit`; and the failure line holds the mark `❌` once, not twice. Before the replacement, a first call that installs `no-such-skill` with the same `--target` gives exit code 1 and its output holds `❌` exactly once (this call passes today and is a guard).
- `test_list_reads_commands_from_the_target_folder`: a folder under `tmp_path` holds one file `example.md`; the home holds no command file; the installers are stubbed with `_stub_installers` the listings are not stubbed, and `PATH` is set to an empty folder under `tmp_path` (as `test_install_list_prints_codegraph_block_read_only` does at `:494-496`) so that no real `codegraph` runs. `CliRunner().invoke(main, ["install", "--list", "--target", <that folder>])` gives exit code 0, its output holds a `Commands:` line that ends with `1 installed`, and no installer was called. A second call whose `--target` names a folder that does not exist gives exit code 0 and a `Commands:` line that ends with `0 installed` (this second half already passes today and is a guard).
- `test_importing_the_command_line_leaves_the_import_path_alone`: a new Python process started with `sys.executable` and `-c` copies `sys.path`, imports `superclaude.cli.main`, and prints whether `sys.path` equals the copy; the test asserts exit code 0 and the printed answer `True`.

In `tests/unit/test_cli_doctor.py`:

- `test_skill_check_names_an_unreadable_command_file`, parametrized over two cases: two files `bad.md` and `worse.md` in the commands folder whose bytes are not UTF-8 (`b"\xff\xfe\x00"`), and two files of the same names that are symbolic links to a path that does not exist. Each case calls `_check_skills_installed(skills_dir=..., commands_dir=...)` three times, adding to the same folders: first with only the two unreadable files and no skill; then after installing the skill `sc-other` with `_write_skill` (`:26-32`); then after adding the command `recommend` with `_write_command` (`:18-24`), which needs the skill `sc-recommend`, which is not installed. Every call returns without raising, has `passed` `False`, has in `details` the line `Could not read command file(s): ` followed by both full paths, sorted and joined with `, `, and has `warnings` equal to a list holding only that line; the details of the third call also hold `Missing command-required skill(s): sc-recommend`, which shows that the other files are still checked.
- `test_codegraph_check_survives_a_claude_md_that_is_not_utf8`: with the `cg_home` fixture (`:229-238`), `.claude/CLAUDE.md` under that home holds the bytes `b"\xff\xfe\x00"`; `_check_codegraph(home=cg_home.home)` returns a result with the name `codegraph MCP registration` and does not raise.

Acceptance criteria:
- The two test files hold the six tests named above; no test reads or writes outside `tmp_path` and none uses the network.
- `./artifacts/t1-failing.log` holds the output of one `uv run pytest tests/cli/test_update_command.py tests/unit/test_cli_doctor.py -q` run restricted to the six new tests, on the code before Tasks 2 to 5. It shows these failing: `test_update_reports_a_failing_step_and_runs_the_rest`, `test_install_skill_reports_a_failing_copy`, `test_list_reads_commands_from_the_target_folder`, `test_importing_the_command_line_leaves_the_import_path_alone`, both cases of `test_skill_check_names_an_unreadable_command_file`, and `test_codegraph_check_survives_a_claude_md_that_is_not_utf8`. A test of this list that passes on the unchanged code is reported in the task's notes with the reason, and is not changed to force a failure.
- `uv run pytest tests/cli/test_update_command.py -q -k "list_does_not_wire"` still passes: the changed stub keeps `test_install_list_does_not_wire` (`:171-176`) working.
- No line of the two files outside the six new tests and the one stub line is changed in this task.

## Phase 2: Failed steps are reported

## Task 2: Run every step of update and install-skill through the step wrapper

Depends on: Task 1

In `src/superclaude/cli/main.py`:

- In `update` (`:367-472`), each of the eight direct calls goes through `_run_step`, with the same arguments as today: `install_core_files(force=True)` (`:394`), `install_commands(target_path=target_path, force=True)` (`:401`), `install_agents(force=True)` (`:407`), `install_all_skills(force=True)` (`:413`), `wire_ccsession()` (`:417`), `install_hooks(force=True)` (`:423`), `install_templates(force=True)` (`:428`) and `install_user_setup(force=True)` (`:433`). The order of the steps, the lines printed before each step, the retire step (`:436-448`), the read-only notice (`:450-458`) and the exit rule (`:460-472`) stay as they are.
- In `install_skill` (`:487-511`), the call at `:503-505` goes through `_run_step`, with the same arguments. `_run_step` already puts the mark `❌` in front of its message and the failure line at `:510` adds one too: the failure line prints the mark once: it adds `❌` only when the message does not already start with it, so the failures `install_skill_command` returns itself keep the mark.

Acceptance criteria:
- `uv run pytest tests/cli/test_update_command.py -q -k "not test_list_reads_commands_from_the_target_folder and not test_importing_the_command_line_leaves_the_import_path_alone"` passes, including `test_update_reports_a_failing_step_and_runs_the_rest`, `test_install_skill_reports_a_failing_copy`, `test_update_refreshes_hooks_after_other_components`, `test_update_propagates_hook_install_failure`, `test_update_propagates_user_setup_failure` and both cases of `test_install_and_update_wire_failure_exit_nonzero`.
- `grep -c "_run_step(" src/superclaude/cli/main.py` prints 18 (9 before this task): the definition line (`:18`), the eight calls of `install` (`:189-249`), eight in `update` and one in `install_skill`; `grep -n "= install_core_files(\|= install_commands(\|= install_agents(\|= install_all_skills(\|= wire_ccsession(\|= install_hooks(\|= install_templates(\|= install_user_setup(\|= install_skill_command(" src/superclaude/cli/main.py` prints nothing.
- An error that is not an `OSError` still leaves `update` as an exception: `_run_step` is unchanged, and `uv run pytest tests/cli/test_install_failures.py -q` passes, including `test_run_step_reports_os_errors_but_not_programming_errors` (`:155-167`).
- A successful `install-skill` prints the same two lines as before this task (`git diff` shows no change to `:501` and `:507-508` apart from the wrapper call between them).
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:367

## Phase 3: The listing reads the chosen folder

## Task 3: List installed commands from the folder --target names

Depends on: Task 2

- In `src/superclaude/cli/install_commands.py`, `list_installed_commands` (`:183-200`) takes one optional folder. Without it, the folder is today's (`Path.home() / ".claude" / "commands" / "sc"`, `:190`). A folder that does not exist gives an empty list, as today (`:192-193`). The docstring says which folder is read. Lines `:130-160` are not touched.
- In `src/superclaude/cli/main.py`, the call at `:114` passes the folder of `--target` (`Path(target).expanduser()`, the same value the install step builds at `:194`).

Acceptance criteria:
- `uv run pytest tests/cli/test_update_command.py -q -k "list"` passes, including `test_list_reads_commands_from_the_target_folder` (both halves) and `test_install_list_does_not_wire`.
- The dependents keep working unchanged: `tests/unit/test_cli_install.py:548` calls `list_installed_commands()` with no argument and `uv run pytest tests/unit/test_cli_install.py -q -k "list_installed_commands"` passes without an edit to that file.
- `git diff -- src/superclaude/cli/install_commands.py` shows changes inside `list_installed_commands` only.
- With the default `--target`, `install --list` reads the same folder as before this task (`~/.claude/commands/sc`, `src/superclaude/cli/main.py:41`).
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:55

## Phase 4: Doctor names what it cannot read

## Task 4: Make the skills check name an unreadable command file, and the codegraph check survive a CLAUDE.md that is not UTF-8

Depends on: Task 3

In `src/superclaude/cli/doctor.py`:

- In `_check_skills_installed` (`:331-380`), the loop at `:352-354` reads each command file on its own. A file whose read raises `OSError` (no permission, broken link) or `ValueError` (not UTF-8; `UnicodeDecodeError` is a `ValueError`) is remembered by its path and the loop goes on to the next file. When at least one file could not be read, the check returns `passed` as `False` and its details hold the line `Could not read command file(s): ` followed by the paths, sorted and joined with `, `. The same line is also returned under a `warnings` key, added only when a file could not be read, so `superclaude doctor` prints it without `--verbose` (`src/superclaude/cli/main.py:540-548`) and the other results keep their exact shape. When command-required skills are also missing, the existing line `Missing command-required skill(s): ...` (`:366`) is in the details as well. With every file readable, the three existing results (`:362-380`) are returned as today.
- In `_check_codegraph` (`:146-224`), the `except` at `:210` also catches `ValueError`, as the one at `:195` already does.
- `skill_activation_targets` in `src/superclaude/cli/install_skills.py` is not changed.

Acceptance criteria:
- `uv run pytest tests/unit/test_cli_doctor.py -q` passes in full, including both cases of `test_skill_check_names_an_unreadable_command_file` and `test_codegraph_check_survives_a_claude_md_that_is_not_utf8`, and the four existing skills-check tests at `:35-87` unchanged.
- The dependents keep working: `run_doctor` (`src/superclaude/cli/doctor.py:38`, `:47`) is unchanged, and `uv run pytest tests/cli/test_update_command.py -q -k "doctor or codegraph"` passes (`:524-534` calls `_check_codegraph`).
- `git diff -- src/superclaude/cli/install_skills.py` prints nothing.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:520

## Phase 5: Import path and evidence

## Task 5: Stop changing Python's import path when the command line is loaded, and save the evidence

Depends on: Task 4

In `src/superclaude/cli/main.py`, delete the comment and the `sys.path.insert` line at `:12-13`. `sys` (`:7`) and `Path` (`:8`) are still used further down and stay imported. The package is started through its declared entry point (`pyproject.toml:66`). The other ways the module is loaded need the package to be importable before `main.py` runs and so do not rely on the line: `python -m superclaude.cli.main` in `src/superclaude/cli/review/handoff/engine.py:349` and `src/superclaude/cli/swarm/commands.py:1410`, and the imports in `src/superclaude/cli/coord_standing/branch.py:197` and `src/superclaude/cli/review/decide/eval/decide_arm.py:181`.

Then save this build's evidence:

- the full passing run of the source's acceptance check 2 in `./artifacts/t5-passing.log`: `uv run pytest tests/cli/test_update_command.py tests/unit/test_cli_doctor.py tests/cli/test_install_failures.py -q`;
- the by-hand result of the source's acceptance check 1 in `./artifacts/t5-version.log`: from a folder made with `mktemp -d` outside this checkout, with the command prefix of the Constraints section, `uv run --project <this checkout> superclaude --version`. The log holds the working folder, the command, its exit code and its output. No other `superclaude` command is run by hand.

Acceptance criteria:
- `grep -n "sys.path" src/superclaude/cli/main.py` prints nothing.
- `./artifacts/t5-passing.log` shows the three files passing in full, including `test_importing_the_command_line_leaves_the_import_path_alone`. When that test still fails because another module loaded by `superclaude.cli.main` changes the import path, the task stops and the module is reported to the coordinator; the test is not weakened.
- `./artifacts/t5-version.log` shows exit code 0 and a line that starts with `SuperClaude, version`, run from a folder outside the checkout with a temporary home.
- The dependents keep working: `uv run pytest tests/cli/test_coordinator_standing_branch.py -q` passes; that file covers the start check of `src/superclaude/cli/coord_standing/branch.py:196-200`, which imports `superclaude.cli.main` in a new process.
- `uv run ruff check src/superclaude/cli/main.py` passes: no import is left unused and no `noqa` marker at `:568-631` became wrong.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:29

## Phase 6: Release note

## Task 6: Add the changelog entry

Depends on: Task 5

Add one entry under `## [Unreleased]` in `CHANGELOG.md`, above the entry at `:7` and in its style (a `###` heading that names issue 1766, part 06, then bullets). It states what a user will see:

- A step of `superclaude update` that fails on a file-system error (for example a read-only folder) is now reported as failed; the other steps still run and the command ends with exit code 1 instead of a traceback. `superclaude install-skill` reports such a failure the same way.
- `superclaude install --list --target <folder>` now counts the commands in that folder; a folder that does not exist shows none installed.
- `superclaude doctor` no longer crashes on a command file it cannot read (no permission, not UTF-8, broken link): the skills check fails and names the file. A `~/.claude/CLAUDE.md` that is not UTF-8 no longer crashes the codegraph check.
- Loading the command line no longer adds a folder to Python's import path.

Acceptance criteria:
- `CHANGELOG.md` has one new entry under `## [Unreleased]` that names issue 1766, part 06, and states each point above; no other entry is changed.
- The entry makes no claim beyond what Tasks 2 to 5 changed: it does not say that errors other than file-system errors are caught, that `update` or `doctor` were tried on a real installation, or that the listing of core files, agents, skills or templates follows `--target`.
