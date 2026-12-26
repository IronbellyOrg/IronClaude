# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-25T16:22:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- access: mcp (status tool answered); cli_version 1.6.2
- Lookups in this run were made with Grep and Read: the changed code is a shell script with an inline Python step and one small Python function, and the Read of each range is required before a task names it anyway. No `graph:*` token.

## Resolved symbols

| Source names | Found at (read) |
|---|---|
| the hook step of the hand-run installer | `src/superclaude/skills/ccsession-tag/install.sh:96` (start of the inline Python step, arguments `$SETTINGS` `$HOOKS_DIR`), `:155-157` (nothing added: no write), `:159-168` (fixed `.bak` copy, in-place write, printed lines) |
| `set -e` of the installer | `src/superclaude/skills/ccsession-tag/install.sh:24` |
| the retention step | `src/superclaude/skills/ccsession-tag/install.sh:176-180` (output piped through `sed`, status ignored) |
| "Install complete" | `src/superclaude/skills/ccsession-tag/install.sh:181` |
| `write_settings` | `src/superclaude/skills/ccsession-tag/retention.py:160-177`; backup lines `:164-166` |
| the lines to copy | `src/superclaude/cli/install_keep.py:32-39` (`_backup_target`) |
| the retention tests | `tests/unit/test_ccsession_tag.py:5336-5367` (`RETENTION`, `_retention`, `_user_settings`), `:5381-5395`, `:5514-5536`, `:5539-5560` |

## Dependents

- `write_settings` has one caller: `ensure` at `src/superclaude/skills/ccsession-tag/retention.py:233`. It ignores the return value.
- `retention.py` is run as a script by `src/superclaude/skills/ccsession-tag/install.sh:178` and by the packaged installer (`src/superclaude/cli/install_ccsession.py:105` names the file). Both get the new backup name; neither reads the name.
- `src/superclaude/skills/ccsession-tag/session_keep.py:351` loads `retention.py` beside it; it does not call `write_settings`.
- Tests that count backups: `tests/unit/test_ccsession_tag.py:5391-5395` (one backup per `ensure`, equal to the original) and `:5419` (none).
- Tests that run `install.sh`: `tests/unit/test_ccsession_tag.py:351`, `:1270`, `:1295`, `:5525`, `:5552`. `tests/unit/test_install_ccsession.py` is out of bounds (issue 1766).
- Documents that name the backup: `src/superclaude/skills/ccsession-tag/README.md:250` and `retention.py:28` (docstring), both already in the `settings.json.bak.<time>` form; `install.sh:162` prints the old fixed name.

## Pre-check

- Every file a task names exists (checked by Read or Grep in this run): `src/superclaude/skills/ccsession-tag/install.sh`, `src/superclaude/skills/ccsession-tag/retention.py`, `src/superclaude/cli/install_keep.py` (read only, not changed), `tests/unit/test_ccsession_tag.py`.
- Symbols resolve: `write_settings`, `ensure`, `_backup_target`, `_retention`, `_user_settings`, `_allowed_env`, `SKILL_DIR`, `RETENTION`.
- Dependents no task names: none. The packaged installer is named in the Constraints as unchanged.
- No guard test for "a linked settings file stays a link", "file mode 0640 is kept" or "a failing replace leaves the original" was found in `tests/unit/test_ccsession_tag.py` (Grep for `0o640` and `os.replace`: no hit), so Task 1 adds them.
