# Task

Run every step of update and install-skill through the step wrapper

In `src/superclaude/cli/main.py`:

- In `update` (`:367-472`), each of the eight direct calls goes through `_run_step`, with the same arguments as today: `install_core_files(force=True)` (`:394`), `install_commands(target_path=target_path, force=True)` (`:401`), `install_agents(force=True)` (`:407`), `install_all_skills(force=True)` (`:413`), `wire_ccsession()` (`:417`), `install_hooks(force=True)` (`:423`), `install_templates(force=True)` (`:428`) and `install_user_setup(force=True)` (`:433`). The order of the steps, the lines printed before each step, the retire step (`:436-448`), the read-only notice (`:450-458`) and the exit rule (`:460-472`) stay as they are.
- In `install_skill` (`:487-511`), the call at `:503-505` goes through `_run_step`, with the same arguments. `_run_step` already puts the mark `❌` in front of its message and the failure line at `:510` adds one too: the failure line prints the mark once: it adds `❌` only when the message does not already start with it, so the failures `install_skill_command` returns itself keep the mark.

Constraints:
- Delivery files: `src/superclaude/cli/main.py`, `src/superclaude/cli/install_commands.py`, `src/superclaude/cli/doctor.py`, `tests/cli/test_update_command.py`, `tests/unit/test_cli_doctor.py` and `CHANGELOG.md`. `tests/unit/test_cli_install.py` and `tests/cli/test_install_failures.py` are not edited. `src/superclaude/cli/install_skills.py` is not edited: `skill_activation_targets` (`:36-38`) has a second caller.
- Lines `:130-160` of `src/superclaude/cli/install_commands.py` (`_get_commands_source`) belong to issue 1786 and are not touched. The plugin-copy fallback (issue 1786) and the merge of the file-writing helpers (issue 1773) are not part of this work.
- `_run_step` (`src/superclaude/cli/main.py:18-24`) is used as it is: it turns an `OSError` into a failed step and lets every other error through. Its body is not changed.

Acceptance criteria:
- A successful `install-skill` prints the same two lines as before this task (`git diff` shows no change to `:501` and `:507-508` apart from the wrapper call between them).
