---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan01SafeSkillR-20261225-070211
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Safe skill reinstall (sub-issue 1799 of issue 1766)

Source: ./source.md
Goal: No skill name can make the installer delete anything except that skill's own folder, a failed reinstall leaves the old skill in place, an older copy of a command-served skill is named instead of deleted, and a run in which every skill failed or the package holds no skills returns failure.

## Constraints

- Scope is three delivery files plus the changelog: `src/superclaude/cli/install_skill.py`, `src/superclaude/cli/install_skills.py`, new `tests/cli/test_install_skill_safety.py`, and `CHANGELOG.md`. `tests/unit/test_cli_install.py` is not edited (other open issues name it). `src/superclaude/cli/main.py` is not edited.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. Never run `superclaude install` on this machine at all. Every test and every by-hand run passes a target under a temporary folder and sets `HOME` (and `CLAUDE_CONFIG_DIR`) to a temporary folder first.
- No test uses the network, Docker or the real `claude` program.
- The by-hand command with the name `..` and `--force` is run only on the fixed code (after Task 2) and only with the throwaway home of the source's "Acceptance checks" section.
- Lines 91-95 of `src/superclaude/cli/install_skill.py` (the fallback to a `skills/` folder at the repository root) belong to issue 1787 and stay as they are.
- No lasting backup of a skill folder is kept, and files a user added inside a shipped skill folder are still lost on `--force`, as documented today (`docs/user-guide/flags.md:358`, `docs/getting-started/upgrading.md:68`).
- While building, run only the affected test files. The full test run happens once, before the commit, and belongs to the executor's regression gate, not to a task.
- Evidence a task owns goes under `./artifacts/` in this package. `.dev/tasks/` is staged with the change.
- For whoever commits this work (B2): fetch and merge `origin/integration` before each commit, between tasks and never while a task is open. If git refuses the merge because of uncommitted changes, commit first and merge at once; never use `git stash`. The regression gate's full test run is made on the merged tree. The Task 5 changelog entry is committed last, and after the merge it is checked to be still one entry under `## [Unreleased]` with no conflict marker.
- For whoever opens the pull request (M3): paste the failing lines of `./artifacts/t1-failing.log` into it, and close sub-issue 1799 with those lines, the passing run (`./artifacts/t4-passing.log`) and the by-hand results (`./artifacts/t2-by-hand.log`, `./artifacts/t3-by-hand.log`).

## Phase 1: Failing-first tests

## Task 1: Write the safety tests and record that they fail on today's code

Create `tests/cli/test_install_skill_safety.py` with the twelve tests of the source's "Failing-first tests" table and one interrupt test (B3). Run it once against the unchanged code and save the output.

Every test builds its own folders under pytest's `tmp_path`, sets `HOME` and `CLAUDE_CONFIG_DIR` to a folder under `tmp_path` with `monkeypatch.setenv` before it imports or calls the code under test, and always passes `target_path` (or `--target`) inside that temporary home. A helper takes a snapshot of every file under the temporary home (relative path, link target or bytes) so "unchanged" is one comparison; files are put in the home before the first snapshot, and the copy, swap and put-back tests call with `force=True` on an installed old skill (M1).

The tests, by name:

- `test_force_with_an_unsafe_name_changes_nothing`: parametrized over `..`, `.`, the empty name, `../hooks`, the full path of a scratch folder under `tmp_path` that holds a `SKILL.md`, and `sc-recommend/`; `../x` is a guard case. It calls `install_skill_command(name, target, force=True)` and asserts the result equals `(False, f"Skill '{name}' not found")` and the snapshot is unchanged.
- `test_install_skill_command_line_refuses_dot_dot`: runs `install-skill .. --force --target <tmp skills folder>` through `click.testing.CliRunner` on `superclaude.cli.main.main`; asserts exit code 1 and an unchanged snapshot.
- `test_failed_copy_keeps_the_installed_skill`: replaces `shutil.copytree` as seen by `superclaude.cli.install_skill` with a function that writes one file into the destination and then raises `OSError`; asserts a failure result, the old skill's bytes unchanged, and no entry named `.install-*` left in the target folder.
- `test_failed_swap_puts_the_old_skill_back`: makes the rename of the new copy into place raise; asserts the old skill is back at its place with its old bytes and the result is a failure.
- `test_failed_put_back_keeps_and_names_the_old_copy`: makes the put-back rename raise too; asserts the old copy still exists on disk and the message contains its path.
- `test_interrupted_swap_keeps_the_old_skill` (B3): parametrized over the first rename (its stand-in does the real rename, then raises `KeyboardInterrupt`) and the second rename (raises `KeyboardInterrupt`); calls with `force=True` inside `pytest.raises(KeyboardInterrupt)` and asserts the old skill is at its place with its old bytes. A third case (the second rename raises `KeyboardInterrupt` and the put-back rename raises `OSError`) asserts instead that the old copy is still at `<temp>/old` and that standard error holds that path (R1:F1).
- `test_linked_skill_is_refused_and_its_target_untouched`: the installed skill is a link to a folder; with `force=True` the result is a failure whose message contains `is a link or a file, not a folder` (B1), and link and folder are unchanged.
- `test_dangling_skill_link_is_refused`: parametrized over `force` true and false, and over `install_skill_command` and `install_all_skills`; asserts a failure that contains `is a link or a file, not a folder` (B1), the link unchanged, and nothing created at the link's target.
- `test_plain_file_at_the_skill_place_is_refused`: with `force=True` the result is a failure and the file keeps its bytes.
- `test_forced_run_continues_past_a_linked_skill`: `install_all_skills(target_path=..., force=True)` with one shipped skill pre-installed as a link; asserts the result is `False`, the message names that skill as failed, and another shipped skill is installed.
- `test_every_skill_failing_is_a_failure`: with `install_skill_command` (as imported into `superclaude.cli.install_skills`) replaced by a function that always fails and `list_available_skills` replaced to return several names, then exactly one name; asserts `False` and that the message names each skill.
- `test_empty_shipped_list_is_a_failure`: with `list_available_skills` replaced to return an empty list; asserts `False` and "no skills found in the package" in the message.
- `test_skill_served_by_a_command_is_kept_and_named`: with `_has_corresponding_command` replaced to return true for one name and a folder of that name present in the target; asserts the folder is still on disk and the message contains `rm -r` and the folder's path.

Acceptance criteria:
- `tests/cli/test_install_skill_safety.py` exists and holds the thirteen test functions named above (B3); no test reads or writes outside `tmp_path`, and none uses the network.
- `./artifacts/t1-failing.log` holds the output of `uv run pytest tests/cli/test_install_skill_safety.py -q` on the code before Tasks 2 to 4, and shows failures for the failing-first cases; the `../x` guard case may pass.
- `tests/unit/test_cli_install.py` is unchanged (`git diff --stat` does not list it).

## Phase 2: The single-skill installer

## Task 2: Accept only shipped skill names in `_get_skill_source`

Depends on: Task 1

In `src/superclaude/cli/install_skill.py`, make `_get_skill_source` return `None` at once unless `skill_name` is in `list_available_skills()` (defined in the same file). The rest of the function, including lines 91-95, stays as it is. `install_skill_command` already turns `None` into `(False, f"Skill '{skill_name}' not found")` before it creates or deletes anything, so no other change is needed for the name rule. The check goes in `_get_skill_source` and not in `install_skill_command`, because `tests/unit/test_cli_install.py:1104` replaces `_get_skill_source` to install a made-up skill and must keep working.

Dependents that must keep working: `tests/unit/test_cli_install.py:911` (calls `_get_skill_source("sc-recommend")` directly), and every caller that installs a shipped name: `tests/unit/test_ccsession_tag.py:1328`, `tests/commands/test_workflow_command.py:86`, `tests/skills/test_task_workspace_smoke.py:51`, `tests/skills/test_release_testing_e2e_install.py:846`, `tests/adversarial/test_scoring_contract_376.py:694`.

Acceptance criteria:
- `test_force_with_an_unsafe_name_changes_nothing` and `test_install_skill_command_line_refuses_dot_dot` in `tests/cli/test_install_skill_safety.py` pass.
- `uv run pytest tests/unit/test_cli_install.py tests/unit/test_ccsession_tag.py tests/commands/test_workflow_command.py tests/skills/test_task_workspace_smoke.py -q` passes (for `tests/unit/test_ccsession_tag.py`, a failure that depends on this session's settings is rerun with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset before it counts).
- By-hand check on the fixed code with the throwaway home of the source: `HOME="$T" uv run superclaude install-skill .. --force` prints `Skill '..' not found` and exits 1, and `settings.json` and `hooks/mine.sh` under `$T/.claude` are still there; the same for `.`, the empty name, `../hooks` and the full path of a scratch folder holding a `SKILL.md`. The commands and their output are saved in `./artifacts/t2-by-hand.log`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:487

## Task 3: Refuse links and files, and replace a skill by copy then swap

Depends on: Task 2

In `install_skill_command` of `src/superclaude/cli/install_skill.py`, replace the existence checks and the delete-then-copy (lines 39-60) with these rules.

Link and file rule, tested before anything is created or deleted, with `is_symlink()` called before `exists()`:

- The target is a dangling link (with or without `force`), or it is a live link or a plain file and `force` is set: return failure with `Skill '<name>' at <path> is a link or a file, not a folder; left untouched. Remove it yourself to install the shipped copy.`
- The target is a live link or a plain file and `force` is not set: return today's "already installed (use --force to reinstall)" failure.
- The target is a folder and `force` is not set: today's "already installed" failure, unchanged.

Replace rule (the pattern of `src/superclaude/cli/install_codegraph.py:310` and `:350`):

- Create the temporary folder with `tempfile.mkdtemp(prefix=".install-", dir=target_path)` after `target_path` exists.
- Copy the shipped skill to `<temp>/new` with today's ignore patterns (`__pycache__`, `*.pyc`). On any error, delete the temporary folder and return today's `Failed to install skill: <error>`; the installed copy has not been touched.
- If an installed folder exists, rename it to `<temp>/old`; then rename `<temp>/new` to the target.
- After the temporary folder exists, any exception at either rename or between them (an ordinary error or `KeyboardInterrupt`) is handled by what is on disk: if `<temp>/old` exists and the target does not, rename `<temp>/old` back to the target. An interrupt is raised again, any other error becomes a failure result. (B3)
- Delete the temporary folder when both renames succeeded with no exception, or when `<temp>/old` does not exist. Otherwise keep it and give `The previous copy is at <temp>/old`: at the end of the failure result for an ordinary error, on standard error before an interrupt is raised again. (B3) Every delete of the temporary folder uses `ignore_errors=True`, so a failed delete never raises or changes the result (M2).
- A failure to create the temporary folder (for example a read-only target) is a failure result, not an exception.

The success message and the docstring example (`tests/cli/test_help_examples.py:50` reads it) stay as they are.

Acceptance criteria:
- These tests in `tests/cli/test_install_skill_safety.py` pass: `test_failed_copy_keeps_the_installed_skill`, `test_failed_swap_puts_the_old_skill_back`, `test_failed_put_back_keeps_and_names_the_old_copy`, `test_interrupted_swap_keeps_the_old_skill` (B3), `test_linked_skill_is_refused_and_its_target_untouched`, `test_plain_file_at_the_skill_place_is_refused`, and the `install_skill_command` cases of `test_dangling_skill_link_is_refused`.
- `test_skill_install_does_not_copy_bytecode_caches` in `tests/unit/test_cli_install.py` still passes (two forced installs of a stubbed source, no `.pyc` copied), and `uv run pytest tests/unit/test_cli_install.py tests/cli/test_help_examples.py -q` passes.
- By-hand check with the throwaway home of the source: `HOME="$T" uv run superclaude install-skill confidence-check` succeeds, the same command with `--force` succeeds, and no entry named `.install-*` is left in `$T/.claude/skills`. The commands and their output are saved in `./artifacts/t3-by-hand.log`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:487

## Phase 3: The step that installs all skills

## Task 4: Keep command-served copies, report links, and return failure when nothing was installed

Depends on: Task 3

In `install_all_skills` of `src/superclaude/cli/install_skills.py`:

- Stale copies (lines 92-97): remove the `shutil.rmtree` and its import. When a folder, file or link is present at `target_path / skill_name` for a command-served skill, add this line to the message instead: `An older copy of <name> is still installed at <path>. Remove it yourself with: rm -r <path quoted with shlex.quote>`. The skill is still listed as served by its command, and this alone does not make the result a failure.
- Link test (line 102): call `is_symlink()` before `exists()`. A dangling link is not skipped: it goes to `install_skill_command`, whose refusal puts the skill in the failed list. A live link without `force` is skipped as today. With `force`, a linked skill is refused by `install_skill_command` and the loop goes on to the other skills.
- Empty shipped list (lines 80-81): return `(False, ...)` with a message that contains `no skills found in the package`.
- Every skill failed (lines 144-145): add `and not failed` to the condition, as `src/superclaude/cli/install_agents.py:102` has, so the failed list is printed and the result is `False`.

Callers that must keep working: `src/superclaude/cli/main.py:217` (`install`, through `_run_step`) and `:413` (`update`), `tests/unit/test_cli_install.py:689`, `:722`, `:793` and `:970` (forced installs into an empty folder, which expect success and expect no folder for a command-served skill), `tests/unit/test_cli_doctor.py:78`, `tests/troubleshoot/test_diagnostic_worker_contract.py:419`.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_skill_safety.py -q` passes in full, including `test_forced_run_continues_past_a_linked_skill`, `test_every_skill_failing_is_a_failure`, `test_empty_shipped_list_is_a_failure`, `test_skill_served_by_a_command_is_kept_and_named` and the `install_all_skills` cases of `test_dangling_skill_link_is_refused`. The output is saved in `./artifacts/t4-passing.log`.
- `uv run pytest tests/unit/test_cli_install.py tests/unit/test_cli_doctor.py tests/cli/test_update_command.py tests/troubleshoot/test_diagnostic_worker_contract.py -q` passes.
- `grep -n "rmtree" src/superclaude/cli/install_skills.py` prints nothing.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:217

## Phase 4: Release note

## Task 5: Add the changelog entry

Depends on: Task 4

Add one entry under `## [Unreleased]` in `CHANGELOG.md`, in the style of the entries already there (a `###` heading that names the issue, then bullets). It states the changes a user will see: `install-skill` accepts only the names of shipped skills; an installed skill that is a link or a plain file is refused with a message when `--force` is given, and a dangling link is always refused; a failed reinstall leaves the old skill in place; an older copy of a skill whose job a command has taken over is no longer deleted, and the removal command is printed; a run in which every skill failed, or the package holds no skills, now ends as a failure. It also states the accepted limit: a process killed between the two renames leaves the old copy in an `.install-*` folder inside the skills folder. The heading names sub-issue 1799 and issue 1766.

Acceptance criteria:
- `CHANGELOG.md` has one new entry under `## [Unreleased]` that names issue 1799 and states each of the five visible changes and the accepted limit; no other entry is changed.
- The entry makes no claim that goes beyond what Tasks 2 to 4 changed (it does not say a backup is kept, and does not mention settings, hooks or the gateway).
