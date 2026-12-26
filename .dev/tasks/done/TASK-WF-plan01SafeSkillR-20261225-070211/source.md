# Safe skill reinstall

Parent: issue 1766 (audit follow-up: installer, doctor, gateway install, default user settings). Deliverable 1 of 11. Size: about 3 hours (a share of an estimate, not measured). State: ready.

## In plain words
Background: A skill is a folder of instructions that the IronClaude installer copies into the user's `~/.claude`. Today the installer does not check the skill name it is given, so a forced reinstall (`--force`) can delete folders that are not that skill, up to emptying `~/.claude`. It also deletes the old copy before making the new one, and it can say "success" when every skill failed.
What each answer does: No answer needed.
Risks: A mistake in the new steps could still lose an installed skill, so the failure paths are tested. Users will see these changes on purpose: an installed skill that is a link or a plain file is now refused with a message in the cases listed below; a failed reinstall leaves the old skill in place; an older copy of a skill whose job a command has taken over is no longer deleted, only named; and a run in which every skill failed, or the package holds no skills, is now reported as a failure. One limit is accepted: if the process is killed between the two renames of a skill, the old copy stays in an `.install-*` folder inside the skills folder, nothing restores or reports it, and the next run installs the shipped copy.

## What it delivers

No skill name can make the installer delete anything except that skill's own folder, a failed reinstall leaves the old skill in place, and a run in which every skill failed, or in which the package holds no skills, says so.

Audit statements this settles:

- C-0440 (`--force` deletes a folder chosen by an unchecked name).
- C-0439 (a forced skill reinstall removes the folder first, so a failed reinstall leaves no skill).
- C-0533 (the removal of stale skills deletes a folder with no proof that IronClaude wrote it).
- C-0441 ("nothing to install" is reported when every skill failed).

## The rules

Two design rules apply:

- **Follow a rule the code already has.** Most of the main faults already have a correct example elsewhere in the repository. The design copies that example.
- **Prefer removing a dangerous step to guarding it**, where the step has no user today.

### Skill reinstall

**Today.** The target is `target_path / skill_name` with no check of the name (`install_skill.py:36`), and `--force` deletes it (`:47-48`) before the copy (`:53`). The only gate accepts any folder that holds a `SKILL.md` or a `.ts`, `.js`, `.py` or `.json` file (`:104-117`).

**Name rule: an allow-list, and nothing else.** An allow-list is a fixed list of accepted values: anything that is not on it is refused. `_get_skill_source` returns "nothing found" unless `skill_name` is in `list_available_skills()` (`install_skill.py:120`). That list is built from the entries of the shipped skill folders (`:142`), so every name in it is one plain folder name. `..`, `.`, an empty name, a full path and any name with a slash can never be in it.

- A pattern check is not needed: the allow-list is stricter.
- A "resolved path is inside the folder" check is not used. It would be a second rule to maintain, and one that has to handle skill folders that are links.
- The check belongs in `_get_skill_source`, not in `install_skill_command`, because an existing test replaces that function to install a made-up skill (`tests/unit/test_cli_install.py:1096-1111`).

**Link rule: test for a link before testing for existence.** A symbolic link (or just "link") is a file-system entry that points to another file or folder. A dangling link points to something that does not exist, and a live link points to something that does. An existence test alone is false for a dangling link (`install_skill.py:40`, `:47`, and `install_skills.py:102` in the step that installs all skills), so it would miss one. Both places therefore call `is_symlink()` before `exists()`, with or without `--force`.

| Input | With `--force` | Without `--force` |
|---|---|---|
| `..`, `.`, empty, `../hooks`, a full path, `sc-recommend/`, `sc-recommend/../..`, `../x` | Refused with today's text `Skill '<name>' not found`, exit code 1, nothing created, changed or deleted | The same |
| A shipped name | Installed as today | Installed as today |
| A shipped name whose installed copy is a live link | Refused with the message below | Skipped as already installed, as today |
| A shipped name whose installed copy is a dangling link | Refused with the message below; the link is left untouched | The same refusal |
| A shipped name whose installed copy is a file instead of a folder | Refused with the message below | Already installed, as today |

The refusal message is: `Skill '<name>' at <path> is a link or a file, not a folder; left untouched. Remove it yourself to install the shipped copy.`

**Replace rule: copy first, then swap.** "Swap" means the new copy is made completely first, and only then takes the old copy's place by renaming. The pattern is already in `install_codegraph.py:310` (a temporary folder beside the target) and `:350` (rename into place). Steps:

1. Create one temporary folder inside `target_path` with `tempfile.mkdtemp(prefix=".install-", dir=target_path)`. Being inside `target_path` keeps the renames on one disk. The skill files sit two levels down, so neither `list_installed_skills` (`install_skills.py:166-171`) nor the doctor check (`doctor.py:343-348`) counts it as a skill.
2. Copy the shipped skill to `<temp>/new`, with today's ignore patterns (`install_skill.py:56`).
3. If an installed copy exists, rename it to `<temp>/old`. Then rename `<temp>/new` to the target.
4. If the second rename fails for any reason, including Ctrl-C, rename `<temp>/old` back.
5. Delete the temporary folder. **Exception:** if step 4 could not put the old copy back, do not delete it; report `The previous copy is at <temp>/old`.

**No kept backup.** Two documents already tell users that a forced reinstall keeps no copy of a skill folder (`docs/user-guide/flags.md:358`, `docs/getting-started/upgrading.md:68`). A permanent copy inside the skills folder would itself hold a `SKILL.md` and could be picked up as a second skill. What changes is that a failed reinstall no longer leaves the user with no skill.

**Stale-skill removal (C-0533, the deletion with no proof of ownership).** `install_skills.py:92-97` deletes an installed skill whose job a command has taken over, with no proof that IronClaude wrote it. No shipped skill reaches this code today. Remove the deletion. Report instead: `An older copy of <name> is still installed at <path>. Remove it yourself with: rm -r <quoted path>`. This is how `install_retired_files.py` already words a folder it will not delete (`:218-220`, `:286-290`).

### Honest success reports for skills

**Rule:** a step returns success only when the thing it names is in place, and a failure makes the exit code 1.

| Place | Today | Required |
|---|---|---|
| Skills, every one failed (`install_skills.py:144-145`) | "No skills to install" and success when every skill failed | Add `and not failed`, as the other installers already have (`install_agents.py:102`) |
| Skills, empty shipped list (`install_skills.py:80-81`) | Success with nothing installed | Failure: "no skills found in the package" |

### What changes

- **Name, link and swap rules:** as in "Skill reinstall" above.
- **Link test:** `is_symlink()` comes before `exists()`, with or without `--force`, in the single-skill installer and at `install_skills.py:102`.
- **False success:** the two skill rows of the table above. An empty list of shipped skills is a failure ("no skills found in the package").

## Files

Short file names are in `src/superclaude/cli/` unless a longer path is given. Line numbers are from the code at commit 62c0bbaaf.

- `install_skill.py`
- `install_skills.py`
- new `tests/cli/test_install_skill_safety.py`

## Acceptance checks

By-hand checks use this throwaway home first:

```bash
T=$(mktemp -d); mkdir -p "$T/.claude/skills" "$T/.claude/hooks"
echo '{"keep": 1}' > "$T/.claude/settings.json"; echo mine > "$T/.claude/hooks/mine.sh"
```

1. `HOME="$T" uv run superclaude install-skill .. --force; echo "exit $?"` prints `Skill '..' not found` and `exit 1`. `find "$T/.claude"` still lists `settings.json` and `hooks/mine.sh`. Repeat with `.`, `""`, `../hooks` and the full path of a scratch folder that holds a `SKILL.md`. Run this only on the fixed code and only with the throwaway home.
2. `HOME="$T" uv run superclaude install-skill confidence-check` succeeds, and the same command with `--force` succeeds again. No folder named `.install-*` is left in `$T/.claude/skills`.
3. `uv run pytest tests/cli/test_install_skill_safety.py tests/unit/test_cli_install.py tests/unit/test_ccsession_tag.py -q` passes.

## Failing-first tests

A failing-first test fails on today's code and passes after the fix; a guard test already passes today. All of these tests go in `tests/cli/test_install_skill_safety.py`.

| Test | Asserts |
|---|---|
| `test_force_with_an_unsafe_name_changes_nothing` (one case each for `..`, `.`, empty, `../hooks`, a full path to a folder with a `SKILL.md`, `sc-recommend/`; `../x` as a guard) | The result is `(False, "Skill '<name>' not found")` and every file under the temporary home has the same bytes as before |
| `test_install_skill_command_line_refuses_dot_dot` | `install-skill .. --force` through click's test runner exits 1 and the home is unchanged |
| `test_failed_copy_keeps_the_installed_skill` | The copy function writes one file and then raises: the old skill has its old bytes, no `.install-*` folder is left, and the result is a failure |
| `test_failed_swap_puts_the_old_skill_back` | The second rename raises: the old skill is back in place |
| `test_failed_put_back_keeps_and_names_the_old_copy` | The put-back rename raises too: the old copy still exists and the message holds its path |
| `test_linked_skill_is_refused_and_its_target_untouched` | The installed skill is a link to a folder: with `--force` the result is a failure that says "link", and both link and folder are unchanged |
| `test_dangling_skill_link_is_refused` (with and without `--force`, one skill and the step that installs all) | The result is a failure that says "link", the link is unchanged, and nothing is created at its target |
| `test_plain_file_at_the_skill_place_is_refused` | With `--force` the result is a failure and the file has its old bytes |
| `test_forced_run_continues_past_a_linked_skill` | `install_all_skills(force=True)` reports the linked skill as failed and still installs the others (today one link stops the whole step) |
| `test_every_skill_failing_is_a_failure` (several skills, and a list of exactly one) | With every install failing, `install_all_skills` returns `False` and the message names each skill |
| `test_empty_shipped_list_is_a_failure` | With no shipped skill found, `install_all_skills` returns `False` and the message says "no skills found in the package" |
| `test_skill_served_by_a_command_is_kept_and_named` | A skill made to look command-served stays on disk, and the message gives the `rm -r` command |

## Safety rules for this work
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. Every run and every test uses a temporary HOME under the test's temporary folder, and sets every other path override the code reads (`CLAUDE_CONFIG_DIR` and the like) before the code under test is imported. Never run `superclaude install` on the shared development machine at all.
- No test uses the network, Docker or the real `claude` program. `superclaude install`, `update` and `doctor` are never run by hand on this machine.
- Failing first: run the new tests before the fix, and paste the failing lines into the pull request. Tests marked "guard" pass today and only stop a later mistake.
- New tests go in new files where possible. Nobody edits `tests/unit/test_cli_install.py`, which several other open issues name (`.dev/issues/1766/gate-facts.md`, "Same work elsewhere").
- When a later deliverable of issue 1766 edits a shared file writer or the shared function that starts programs, the safety tests of the earlier deliverables are run again and named in the pull request.
- Merge `origin/integration` (the development branch) before each commit, because issue 1793 shares `tests/unit/test_cli_install.py` and issue 1170 plans a change to `main.py`.
- Write your own entry in `CHANGELOG.md` as the last commit, after taking in the newest development branch.
- Close this issue with three things: the failing lines from before the fix, the passing run after it, and the result of the by-hand check.

## Needs first

Nothing has to happen before this work starts. Because issue 1787 also concerns `install_skill.py`, check it before starting.

## May run in parallel with

This work may run in parallel with every other deliverable, because no other one edits these files:

- Deliverable 2 (Safe settings rewrite and hook-script copy)
- Deliverable 3 (Pinned default plugin and browser install)
- Deliverable 4 (Pinned gateway files)
- Deliverable 5 (Honest and safer MCP setup)
- Deliverable 6 (`update`, `--list` and `doctor` without crashes)
- Deliverable 7 (Small guards and missing warnings)
- Deliverable 8 (Dangerous-mode prompt default)
- Deliverable 9 (Hand-added `codebase-memory-mcp` entry)
- Deliverable 10 (Remove unused code)
- Deliverable 11 (One copy loop)

The only file shared with them is `CHANGELOG.md`: each deliverable adds its entry as its last commit, after taking in the newest development branch.

## Not part of this

- A lasting backup of skill folders and a command to restore one are left out on purpose.
- Files that a user added to a shipped skill folder are still lost on `--force`, as documented today.
- Issue 1787 owns the fallback to a `skills/` folder at the repository root (`install_skill.py:91-95`). This work edits the same function but leaves those lines alone. The allow-list reads the same two folders (`:128-134`), so this work is correct before or after issue 1787 removes one.
- Not checked: no test, lint or installer was run while this work was specified, and none of the commands above were run.

## Revision 1

- Replaces package: TASK-WF-plan01SafeSkillR-20261225-061906 (archived under .dev/tasks/archive/TASK-WF-plan01SafeSkillR-20261225-061906/)
- Review report: .dev/tasks/archive/TASK-WF-plan01SafeSkillR-20261225-061906/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan01SafeSkillR-20261225-065637 (archived under .dev/tasks/archive/TASK-WF-plan01SafeSkillR-20261225-065637/)
- Review report: .dev/tasks/archive/TASK-WF-plan01SafeSkillR-20261225-065637/artifacts/reflect-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
