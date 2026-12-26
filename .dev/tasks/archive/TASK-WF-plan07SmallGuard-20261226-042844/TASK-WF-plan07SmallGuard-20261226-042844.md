---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan07SmallGuard-20261226-042844
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Small guards and missing warnings in the installer (issue 1766, part 07)

Source: ./source.md
Goal: `superclaude init-lite --scaffold` refuses, with exit code 1 and before it writes any file, when a scaffold file would land in the project's `.claude/` folder through a link; the codegraph install step reuses a version folder it already recorded when the program in it prints the pinned version, and downloads again when it does not; and a plain install of agents or templates names every kept file that differs from the shipped one.

## Constraints

- Delivery files: `src/superclaude/cli/init_lite.py`, `src/superclaude/cli/install_codegraph.py`, `src/superclaude/cli/install_agents.py`, `src/superclaude/cli/install_templates.py`, `tests/cli/test_init_lite.py`, `tests/cli/test_install_codegraph.py`, `tests/cli/test_install_keep.py` and `CHANGELOG.md`. `tests/unit/test_cli_install.py` is not edited. `src/superclaude/cli/install_core.py`, `src/superclaude/cli/install_commands.py`, `src/superclaude/cli/install_keep.py` and `src/superclaude/cli/install_mcp.py` are read and not edited.
- Merging the repeated copy loops of the installers into one is deliverable 11 of issue 1766 and is not part of this work: each of the two installers only gains its note. This work goes before deliverable 11, which edits the same two installers and `tests/cli/test_install_keep.py`, and never runs alongside it.
- Line numbers in this plan were read at head 753b36196. The source's own numbers are from commit 62c0bbaaf. The table of places is in `./artifacts/codegraph-grounding.md`.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. `superclaude install`, `update` and `doctor` are never run by hand on this machine. The only by-hand product command of this plan is `superclaude init-lite` in Task 2, against a scratch project made with `mktemp -d`. Every test uses a home under pytest's `tmp_path`. Each pytest command a task of this plan names, and the Task 2 by-hand command, is started as `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" ...`, so the temporary home and the unset folder overrides hold before the code is loaded; the criteria below leave this prefix out.
- No test uses the network, Docker or the real `claude` program. In `tests/cli/test_install_codegraph.py` the autouse fixture `box` (`:64-79`) already fails a test on any download that `serve` (`:82-93`) did not fake.
- Files shared with other open work, read on 2026-12-26: issue 1785 (open, templates and examples) is named by the source and has no open pull request; no open pull request lists any delivery file of this plan. A task that finds another open change on the same lines stops and asks the coordinator first.
- While building, run only the affected test files. The full test run happens once, before the first commit, on a tree that holds commit 704c96b49 (the repair of the nine session-settings tests), and belongs to the executor's regression gate, not to a task. This work edits no shared file writer and not the shared function that starts programs, so the safety tests of deliverables 1 to 3 need no extra run beyond that full run.
- Evidence a task owns is a Markdown summary under `./artifacts/` in this package, written by `superclaude evidence capture --kind <pytest|command> --out <name>.md --owner TASK-WF-plan07SmallGuard-20261226-042844 -- <command>`. `.dev/tasks/` is staged with the change, except a generated record of more than 1,000 lines, which is left out of the tracked set and listed with its sha256 in a `raw-records.md` beside it.
- For whoever commits this work: take in `origin/integration` before each commit and never while a task is open. The Task 5 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`; when that step changes `CHANGELOG.md`, the entry is removed from the working tree first and written again afterwards.
- For whoever opens the pull request: paste the failing lines of `./artifacts/t1-failing.md`, the passing run `./artifacts/t4-passing.md` and the by-hand result `./artifacts/t2-byhand.md`; name the three audit statements the source lists as settled (C-0525, C-0526, C-1239); link issue 1766 with one `Refs` line that says "part 07" and never with a closing keyword; and say what was not checked: `superclaude install` and `update` were not run by hand on any machine, and no real codegraph download was made.

## Phase 1: Failing-first tests

## Task 1: Add the new tests, switch on the two note rows, and record that they fail on today's code

Add four tests and change two table rows, run them once against the unchanged code and save the result. Every test uses folders under pytest's `tmp_path` and uses no network and no real program.

In `tests/cli/test_init_lite.py`, after `test_existing_claude_dir_is_not_written` (`:335-352`):

- `test_scaffold_refuses_a_link_into_the_claude_folder`, parametrized over two cases. Both start from `_make_project(tmp_path)` (`:38`). Case "project-guidance": `.dev/superclaude/` is created and `.dev/superclaude/project-guidance` is a symbolic link to the project's `.claude/skills`. Case "refs": `.dev/superclaude/project-guidance/` is a real folder and `refs` inside it is a symbolic link to the project's `.claude/skills`. Each case records the bytes of every file under `.claude/` (following no link out of it), then calls `runner.invoke(main, ["init-lite", "--context-optimized", "--project-root", str(tmp_path), "--scaffold"])`. It asserts: the exit code is 1; the output holds `Refusing to write` and `are read-only`; the files under `.claude/` and their bytes are the same as before (no `SKILL.md` or `README.md` was added under `.claude/skills`); no line of the output starts with `Scaffold: `; and neither `SKILL.md` nor `refs/README.md` exists under `.dev/superclaude/project-guidance` (in case "refs", `SKILL.md` must not have been written before the refusal).

In `tests/cli/test_install_codegraph.py`, after `test_u22_non_owned_link_is_left_alone` (`:348-360`), with the helpers `stub` (`:38`), `tarball` (`:45`), `serve` (`:82`), `vdir` (`:96`) and `run` (`:32`):

- `test_verified_copy_is_reused_when_discovery_cannot_see_it`: `~/.local/bin/codegraph` under the test home is a link to a stub outside the installer's folders that prints `1.5.0` (as `test_u22_non_owned_link_is_left_alone` builds it), so discovery finds no copy with the pinned version. `urls = serve(monkeypatch, tarball())`; a first `cg.acquire(run)` succeeds with one download. A second `cg.acquire(run)` succeeds; `len(urls)` is still 1; the returned launcher is the program in the version folder (`(vdir(box.home) / "bin/codegraph").resolve()`); the user's link still points at the other stub; `cg.read_receipt()["complete"]` is true; and `~/.codegraph/current` still points at the version folder.
- `test_broken_listed_copy_is_downloaded_again` (a guard, passes today): the same start and first install; then the program in the version folder is replaced by a stub that prints `1.5.0`. The second `cg.acquire(run)` succeeds, `len(urls)` is 2, and the program in the version folder prints the pinned version again.

In `tests/cli/test_install_keep.py`:

- `kept_note` becomes `True` in the row for agents (`:315`) and in the row for templates (`:328`): `test_plain_install_keeps_the_edit_and_makes_no_backup` (`:425-434`) then expects the words `differ from this version` for all three rows.
- `test_plain_install_of_unedited_files_prints_no_note` (a guard, passes today), placed after that test and using the same `row` fixture (`:334-336`): after `_installed_target(row, tmp_path)` (`:384-388`) and with no file edited, `row.install(target, False)` succeeds and its message does not hold `differ`.
- Nothing else in the file changes.

Acceptance criteria:
- The three test files hold the changes named above and no other change; no test reads or writes outside `tmp_path` and none uses the network.
- `./artifacts/t1-failing.md` is the summary of one `uv run pytest tests/cli/test_init_lite.py tests/cli/test_install_codegraph.py tests/cli/test_install_keep.py -q` run restricted to `test_scaffold_refuses_a_link_into_the_claude_folder`, `test_verified_copy_is_reused_when_discovery_cannot_see_it`, `test_broken_listed_copy_is_downloaded_again`, `test_plain_install_keeps_the_edit_and_makes_no_backup` and `test_plain_install_of_unedited_files_prints_no_note`, on the code before Tasks 2 to 4. It shows these failing: both cases of `test_scaffold_refuses_a_link_into_the_claude_folder`, `test_verified_copy_is_reused_when_discovery_cannot_see_it`, and the cases `agents` and `templates` of `test_plain_install_keeps_the_edit_and_makes_no_backup`; and these passing: `test_broken_listed_copy_is_downloaded_again`, the case `core` of `test_plain_install_keeps_the_edit_and_makes_no_backup` and the three cases of `test_plain_install_of_unedited_files_prints_no_note`. A test of the failing list that passes on the unchanged code is reported in the task's notes with the reason, and is not changed to force a failure.
- Every other test of the three files still passes on the unchanged code: the same run without the restriction shows no failure besides the five failing cases named above.

## Phase 2: The scaffold guard

## Task 2: Make init-lite --scaffold refuse a target that leads into the .claude folder

Depends on: Task 1

In `src/superclaude/cli/init_lite.py`:

- Before any file is written in a run with `--scaffold` (before the report is written at `:354`, and not in a `--dry-run` run, which returns at `:348-352` without writing), both scaffold targets of `_write_scaffold` (`:267-282`: `SKILL.md` and `refs/README.md` under `SCAFFOLD_DIR_RELPATH`, `:29`) are checked with `_is_protected_context_path` (`:200-218`), which resolves links. When one is protected, the command stops with a `click.ClickException` whose text is the refusal of `_write_report` (`:247-251`) with that target's path: `Refusing to write <path>: target-project context inputs (CLAUDE.md, .mcp.json, .claude/**) are read-only.` Click turns that into exit code 1.
- The list of the two targets is written once and used by both the check and `_write_scaffold`, so a later third scaffold file cannot be written without being checked.
- A run whose targets are not protected behaves as today: the report is written, then the scaffold files, each with its `Scaffold: ` line.
- `_is_protected_context_path` and `_write_report` are not changed.

Then save the by-hand result of the source's acceptance check 2 in `./artifacts/t2-byhand.md`: a scratch project made with `mktemp -d` holds `.claude/skills/` with one file and `.dev/superclaude/project-guidance` as a link to its `.claude/skills`; with the command prefix of the Constraints section, `uv run superclaude init-lite --context-optimized --scaffold --project-root <that project>` is run through `superclaude evidence capture --kind command`. A listing of the files under the scratch project's `.claude/` before and after the run is added to the summary.

Acceptance criteria:
- `uv run pytest tests/cli/test_init_lite.py -q` passes in full, including both cases of `test_scaffold_refuses_a_link_into_the_claude_folder` and, unchanged, `test_scaffold_creates_only_two_files`, `test_scaffold_partial_failure_prints_written_file` (a `refs` that is a plain file is not a protected path and still ends in the same `FileExistsError` after `SKILL.md` was written), `test_scaffold_rerun_does_not_fail`, `test_no_claude_dir_created_when_absent`, `test_existing_claude_dir_is_not_written` and `test_dry_run_writes_nothing`.
- In a refused run nothing is written: no report file, no scaffold file and nothing under `.claude/`.
- `./artifacts/t2-byhand.md` shows exit code 1, the refusal text, and the same file list under the scratch project's `.claude/` before and after.
- `git diff -- src/superclaude/cli/init_lite.py` shows no change inside `_is_protected_context_path` or `_write_report`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/init_lite.py:324

## Phase 3: Codegraph reuse

## Task 3: Reuse a recorded codegraph folder whose program prints the pinned version

Depends on: Task 2

In `src/superclaude/cli/install_codegraph.py`, in `acquire` (`:271-365`), after `listed` is known (`:295`) and before the download starts (`:308`):

- When the receipt lists the version folder (`listed`), the folder exists and `reports_pinned_version(run, launcher)` (`:89-94`) is true, no download is made. The links are set again with `_flip_links(receipt, vdir)` (`:248-264`, which leaves a link it does not own alone and returns a note for it), the receipt is marked `complete` and written with `_write_receipt`, the pointer is written with `write_pointer` for the real path of the launcher, and the function returns success with that path. The message says that the existing copy is used, names the version and the path, and carries the notes of `_flip_links` and the `_path_warning` line when there is one, as the message after a download does (`:359-364`). The receipt's `fresh` value is left as it is.
- When the receipt lists the folder and its program does not print the pinned version (or the folder is missing), the code goes on to the download as today, including the delete of the listed folder at `:348-349`.
- The branch for a folder that exists and is not listed (`:296-306`) is not changed. An `OSError` while the links or the receipt are written is reported as the download path reports it (`:354-355`), not raised.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_codegraph.py -q` passes in full, including `test_verified_copy_is_reused_when_discovery_cannot_see_it`, `test_broken_listed_copy_is_downloaded_again`, and unchanged `test_u5_download_extracts_and_links`, `test_u19_second_run_downloads_and_mutates_nothing`, `test_u20_receipt_only_after_verified_download`, `test_u20_corrupt_receipt_deletes_nothing_and_is_rewritten`, both `test_u21_...` tests and `test_u22_non_owned_link_is_left_alone`.
- The one caller keeps working unchanged: `install_codegraph_mcp` (`src/superclaude/cli/install_mcp.py:949`) reads the same three-part result, and `git diff -- src/superclaude/cli/install_mcp.py` prints nothing.
- `git diff -- src/superclaude/cli/install_codegraph.py` shows changes inside `acquire` only; `_flip_links`, `reports_pinned_version` and `prune_old_versions` are unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/install_mcp.py:922

## Phase 4: Notes for kept files that differ

## Task 4: Name kept agents and templates that differ from the shipped file, and save the passing run

Depends on: Task 3

- In `src/superclaude/cli/install_agents.py`, `install_agents` (`:17-108`): after the "Skipped" block (`:83-88`) and inside its `if skipped:`, the kept agents whose installed file differs from the shipped one are collected with `same_content` (imported from `.install_keep`, next to `backup_if_differs` at `:11`), comparing `<agent source>/<name>.md` with `<target>/<name>.md`. When there is at least one, the note of the core installer (`src/superclaude/cli/install_core.py:117-121`) is added with the noun of this installer: a line that starts `⚠️  <n> kept agent(s) differ from this version and were NOT updated (run with --force or` and ends with the same hint about `superclaude update` and `<name>.bak.<time>`, followed by one `   - <name>` line per agent.
- In `src/superclaude/cli/install_templates.py`, `install_templates` (`:32-123`): the same after its "Skipped" block (`:101-106`), with `kept template(s)`, comparing `<template source>/<relative path>` with `<target>/<relative path>`, one `   - <relative path>` line per template.
- A forced run skips no file and so prints no such note. A kept file that equals the shipped one is not named. The return value (success flag and message) and every other line of the two messages stay as they are.

Then save the full passing run of the source's acceptance check 1 in `./artifacts/t4-passing.md`: `uv run pytest tests/cli/test_init_lite.py tests/cli/test_install_codegraph.py tests/cli/test_install_keep.py -q`.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_keep.py -q` passes in full, including the three cases of `test_plain_install_keeps_the_edit_and_makes_no_backup` and, unchanged, the three cases each of `test_forced_install_saves_a_differing_file_then_replaces_it`, `test_forced_install_of_a_matching_or_missing_file_makes_no_backup` and `test_a_second_forced_run_makes_no_further_backup`.
- A kept file that equals the shipped one is not named: the three cases of `test_plain_install_of_unedited_files_prints_no_note` pass.
- `./artifacts/t4-passing.md` shows the three files passing in full.
- The dependents keep working: `uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_failures.py tests/cli/test_update_command.py -q` passes without an edit to those files (`src/superclaude/cli/main.py:209`, `:240`, `:409`, `:430` only print the message).
- `uv run ruff check` and `uv run ruff format --check` pass on the four changed files under `src/superclaude/cli/` and the three changed test files.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:55

## Phase 5: Release note

## Task 5: Add the changelog entry

Depends on: Task 4

Add one entry under `## [Unreleased]` in `CHANGELOG.md`, above the entry at `:7` and in its style (a `###` heading that names issue 1766, part 07, then bullets). It states what a user will see:

- `superclaude init-lite --scaffold` now refuses, with exit code 1 and before it writes anything, when a scaffold file would land in the project's `.claude/` folder through a link.
- The codegraph step of the installer reuses the version folder it installed earlier when the program in it prints the pinned version, instead of downloading it again; a copy that prints another version is still downloaded again.
- A plain `superclaude install` now names the kept agents and templates that differ from the shipped files, as it already did for core files and commands.

Acceptance criteria:
- `CHANGELOG.md` has one new entry under `## [Unreleased]` that names issue 1766, part 07, and states each point above; no other entry is changed.
- The entry makes no claim beyond what Tasks 2 to 4 changed: it does not say that the installer was tried on a real installation, that a real download was made, or that links are checked anywhere besides the two scaffold files.
