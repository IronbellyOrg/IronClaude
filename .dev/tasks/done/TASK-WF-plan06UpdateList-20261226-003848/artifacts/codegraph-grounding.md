# Codegraph grounding: TASK-WF-plan06UpdateList-20261225-233416

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-25T23:32:43Z)
- access: mcp
- checked_at: 2026-12-25T23:34:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- head: 365f37e87 (integration after pull request 1908)
- graph tokens: none

## Resolved symbols

Line numbers read at head 365f37e87 with Read. The source's numbers are from commit 62c0bbaaf.

| Source says | Found at head 365f37e87 |
|---|---|
| `main.py:12-13` import path change | `src/superclaude/cli/main.py:12-13` (comment and `sys.path.insert`) |
| `_run_step` (`main.py:18`) | `src/superclaude/cli/main.py:18-24`; catches `OSError` only |
| `main.py:114` listing call | `src/superclaude/cli/main.py:114` (`installed = list_installed_commands()`), inside `install` (`:55`), option `--target` at `:39-43` |
| `update` (`main.py:394-433`) | `src/superclaude/cli/main.py:367-472`; the eight direct calls at `:394`, `:401`, `:407`, `:413`, `:417`, `:423`, `:428`, `:433`; exit rule at `:460-472` |
| `install_skill` (`:503`) | `src/superclaude/cli/main.py:487-511`; the call at `:503-505`, the failure line at `:510` |
| `install_commands.py:183-190` | `src/superclaude/cli/install_commands.py:183-200` (`list_installed_commands`, folder built at `:190`) |
| `install_commands.py:130-160` (issue 1786) | `src/superclaude/cli/install_commands.py:130-160` (`_get_commands_source`), not touched |
| `doctor.py:353-354` | `src/superclaude/cli/doctor.py:352-354` inside `_check_skills_installed` (`:331-380`) |
| `doctor.py:210` | `src/superclaude/cli/doctor.py:202-211` inside `_check_codegraph` (`:146-224`); `except OSError` at `:210` |
| `pyproject.toml:66` | `pyproject.toml:66` (`superclaude = "superclaude.cli.main:main"`) |
| `test_update_command.py:155-168` | `tests/cli/test_update_command.py:155-168` (`_stub_listings`, `lambda: []` at `:168`) |

## Dependents

| Symbol | Dependents (confirmed by Read or Grep) |
|---|---|
| `_run_step` | `install` (`src/superclaude/cli/main.py:189-249`, eight call sites); `tests/cli/test_install_failures.py:25`, `:155-167` |
| `list_installed_commands` | `src/superclaude/cli/main.py:80` (import), `:114` (call); `tests/unit/test_cli_install.py:33`, `:548` (call with no argument; file not edited); stub at `tests/cli/test_update_command.py:160` |
| `skill_activation_targets` (`src/superclaude/cli/install_skills.py:36-38`) | `_check_skills_installed` (`src/superclaude/cli/doctor.py:354`); `_has_corresponding_command` (`src/superclaude/cli/install_skills.py:58`). The function itself is not changed. |
| `_check_skills_installed` | `run_doctor` (`src/superclaude/cli/doctor.py:38`); `tests/unit/test_cli_doctor.py:40`, `:54`, `:61`, `:79` |
| `_check_codegraph` | `run_doctor` (`src/superclaude/cli/doctor.py:47`); `tests/unit/test_cli_doctor.py:261-323`; `tests/cli/test_update_command.py:524-534` |
| `superclaude.cli.main` as a module | console script (`pyproject.toml:66`); `python -m superclaude.cli.main` in `src/superclaude/cli/review/handoff/engine.py:349` and `src/superclaude/cli/swarm/commands.py:1410`; `import superclaude.cli.main` in `src/superclaude/cli/coord_standing/branch.py:197`; `from superclaude.cli.main import main` in `src/superclaude/cli/review/decide/eval/decide_arm.py:181`. Each of these needs the package to be importable before `main.py` runs, so none relies on the path line. |

Other files under `src/superclaude/cli/` that change the import path when imported: none found (Grep for `sys.path` in `src/`: the other hits are skill scripts, a generated script text in `review/decide/eval/freeze.py` and a string in `engine/worker.py`).

Neighbouring work, read on 2026-12-25: issue 1170 is open, titled "[BUG] Standing order O1 trusts a review result file the worker can write (issue 1154 follow-up)"; issue 1786 is open (plugin copy); issue 1773 is open (shared helpers). No open pull request lists `src/superclaude/cli/main.py`, `src/superclaude/cli/install_commands.py`, `src/superclaude/cli/doctor.py`, `tests/cli/test_update_command.py` or `tests/unit/test_cli_doctor.py` among its files.

## Pre-check

Checked on 2026-12-25 at head 365f37e87, with Read and Grep on top of the fresh index.

- Files named by tasks: all six delivery files exist; `tests/cli/test_install_failures.py` and `tests/cli/test_coordinator_standing_branch.py` (run, not edited) exist.
- Symbols named by tasks resolve: `_run_step`, `update`, `install_skill`, `install` (`src/superclaude/cli/main.py`), `list_installed_commands`, `_check_skills_installed`, `_check_codegraph`, `skill_activation_targets`, `_stub_listings`, `_stub_installers`, `_write_command`, `cg_home`.
- Counted facts: `grep -c "_run_step(" src/superclaude/cli/main.py` prints 9 today (the definition and eight calls in `install`), so 18 after Task 2. `_EXCLUDE_FILES` is `{"README.md"}`, so `example.md` counts as a command.
- Dependents no task names: none found. `docs/generated/contributor-knowledge-base/cli-api-inventory.md:62-64` lists the function names only and stays true.
- Tasks: 6; files missing: 0; symbols unresolved: 0; unnamed dependents: 0.
