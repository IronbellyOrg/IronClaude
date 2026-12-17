# T1: what the installer and the repository gates do to a skill folder with no SKILL.md

Read on 2026-12-12 from the files on disk, in this checkout (line numbers are of these files today). The folder in question is `src/superclaude/skills/sc-iteration-clickup-protocol/`, which in increment C-0 holds only `scripts/` and `data/` (nothing at its top level).

## The installer

| Piece | File and lines | Effect on a folder with no `SKILL.md` and no top-level content file |
|---|---|---|
| `_is_valid_skill_dir` | `src/superclaude/cli/install_skill.py:99-112` | Accepts a folder with `SKILL.md`, `skill.md` or `implementation.md` (lines 104-106); otherwise only when a top-level file ends `.ts`, `.js`, `.py` or `.json` (lines 109-111, `iterdir()` is not recursive). A folder with only `scripts/` and `data/` returns False. |
| `list_available_skills` | `src/superclaude/cli/install_skill.py:115-150` | Skips every folder for which `_is_valid_skill_dir` is False (lines 140-141), so the folder is not listed. |
| `install_skill_command` | `src/superclaude/cli/install_skill.py:12-55`, via `_get_skill_source` lines 58-96 | `_get_skill_source` returns None for an invalid folder (lines 92-96), so the call answers `Skill '<name>' not found` (lines 29-30). Nothing is copied. |
| `install_all_skills` | `src/superclaude/cli/install_skills.py:62-150` | Takes its names from `list_available_skills()` (line 78), so the folder is never copied by `superclaude install`. |
| `list_installed_skills` | `src/superclaude/cli/install_skills.py:153-173` | Counts only folders with `SKILL.md` or `skill.md` (lines 169-171). |

Finding: with every C-0 file under `scripts/` or `data/` and nothing at the folder's top level, the installer does not install the folder. If a top-level `.py`, `.json`, `.js` or `.ts` file (or a `SKILL.md`) were added, `list_available_skills` would list it and `superclaude install` would copy it. This increment adds none.

## The repository gates

| Piece | File and lines | Effect on this folder |
|---|---|---|
| `make sync-dev` | `Makefile:110-120` (the `SKILL.md` test is line 116) | Copies a skill folder into the gitignored `.claude/skills/` only when it holds `SKILL.md` or `skill.md`; this folder is skipped. |
| `make verify-sync` | `Makefile:176-203` (MISSING line 185) | Loops over every `src/superclaude/skills/*/`; a folder with no `.claude/skills/<name>` prints `MISSING in .claude/skills/: <name>` and sets drift. Because `sync-dev` skipped it, `verify-sync` fails on this folder. |
| `make lint-architecture` Check 2 | `Makefile:422-432` (error line 427) | For every `src/superclaude/skills/sc-*-protocol/` the command file `src/superclaude/commands/<name>.md` must exist; `sc-iteration-clickup-protocol` has none until C-1, so Check 2 fails. |
| Checks 8 and 9 | `Makefile:466-476` and `Makefile:478-485` | Loop over the glob `sc-*-protocol/SKILL.md`, so a folder with no `SKILL.md` is never visited; they do not complain. |
| CI step order | `.github/workflows/test.yml:100-106` (ruff check and format), `:125-127` (sync-dev), `:129-131` (verify-sync), `:133-135` (lint-architecture), `:137-142` (last step, the only one with `if:`) | Ruff runs as its own step before `sync-dev`. `verify-sync` fails first; the next step `lint-architecture` has no `if:`, so it is skipped after that failure. |
| `make lint` | `Makefile:48-50` | Runs `lint-architecture` before ruff, so ruff never runs when Check 2 fails; Task 9 runs ruff on its own. |
| `.gitignore` | `.gitignore:13` (`lib/`) | Makes git ignore any folder named `lib`, including `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/`, so `clickup_api.py` would silently stay out of any commit. |

## Decision taken

- Keep every C-0 file below `scripts/` or `data/`, with nothing at the folder's top level: the installer then does not install the folder (section 18 "Shipping C-0": the rule of merging C-0 with C-1 applies only when the folder would be installed, so the folder-not-installed branch holds).
- Add one negation line under `lib/` in `.gitignore`: `!src/superclaude/skills/*/scripts/lib/` (now `.gitignore:14`). Checked: `git check-ignore -v src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py` prints nothing, and `git check-ignore -v tests/skills/iteration_clickup/lib/x.py` still prints `.gitignore:13:lib/`.
- Edit nothing else: no `Makefile`, no `SKILL.md`, no command file, no workflow file.
- `verify-sync` (MISSING in `.claude/skills/`) and `lint-architecture` Check 2 (no command file) are expected to fail on this folder until C-1 adds `SKILL.md` and the command. In CI `verify-sync` fails first and `lint-architecture` is then skipped. This increment does not change those gates. So the pull request is not to be merged alone: C-0 merges together with C-1, or a maintainer relaxes those two checks. Task 9 runs the gates and records what they print.
