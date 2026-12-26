# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-25T06:19Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- access mode: MCP tool `codegraph_status`; the symbol and caller lookups below were done with Grep and Read (the floor), each site read before it was cited

## Resolved symbols

| Symbol | File | Lines read |
|---|---|---|
| `install_skill_command` | src/superclaude/cli/install_skill.py | 12-60 |
| `_get_skill_source` | src/superclaude/cli/install_skill.py | 63-101 |
| `_is_valid_skill_dir` | src/superclaude/cli/install_skill.py | 104-117 |
| `list_available_skills` | src/superclaude/cli/install_skill.py | 120-155 |
| `_has_corresponding_command` | src/superclaude/cli/install_skills.py | 40-59 |
| `install_all_skills` | src/superclaude/cli/install_skills.py | 62-150 |
| `list_installed_skills` | src/superclaude/cli/install_skills.py | 153-173 |
| `install_skill` (click command) | src/superclaude/cli/main.py | 475-511 |
| temp folder then rename pattern | src/superclaude/cli/install_codegraph.py | 310, 350 |
| removal command wording | src/superclaude/cli/install_retired_files.py | 218-220, 286-290 |
| "nothing installed is a failure" pattern | src/superclaude/cli/install_agents.py | 102-103 |

## Dependents

`install_skill_command` (call sites confirmed by Grep):
- src/superclaude/cli/install_skills.py:106 (batch installer)
- src/superclaude/cli/main.py:503 (the `install-skill` command; exit code 1 on failure at :511)
- tests: tests/unit/test_cli_install.py:1072 and :1108, tests/unit/test_ccsession_tag.py:1328, tests/commands/test_workflow_command.py:86, tests/skills/test_task_workspace_smoke.py:51, tests/skills/test_release_testing_e2e_install.py:846, tests/adversarial/test_scoring_contract_376.py:694, tests/cli/test_help_examples.py:50 (reads the docstring example)

`_get_skill_source`:
- src/superclaude/cli/install_skill.py:27
- tests/unit/test_cli_install.py:911 (called directly with a shipped name), :1071 and :1104 (replaced by a stub)

`list_available_skills`:
- src/superclaude/cli/install_skills.py:78, src/superclaude/cli/main.py:139, src/superclaude/cli/install_retired_files.py:171
- tests/unit/test_cli_install.py:702, :725, :786; tests/skills/test_release_testing_coverage.py:144; tests/cli/test_update_command.py:163 (stub)

`install_all_skills`:
- src/superclaude/cli/main.py:217 (through `_run_step`) and :413 (`update`, `force=True`)
- tests/unit/test_cli_install.py:689, :722, :793, :970; tests/unit/test_cli_doctor.py:78; tests/troubleshoot/test_diagnostic_worker_contract.py:419; stubs in tests/cli/test_update_command.py and tests/cli/test_install_retired_mcp.py:518

Readers of the skills folder that must not count the temporary folder as a skill:
- src/superclaude/cli/install_skills.py:166-171 and src/superclaude/cli/doctor.py:342-348 (both look for a manifest directly inside each entry)

## Pre-check

- Files named by tasks: `src/superclaude/cli/install_skill.py`, `src/superclaude/cli/install_skills.py`, `CHANGELOG.md` exist; `tests/cli/test_install_skill_safety.py` does not exist yet (Task 1 creates it); `tests/cli/` has no `conftest.py`, so the tests set `HOME` themselves.
- Symbols named by tasks resolve at the lines in "Resolved symbols" (read on 2026-12-25 at commit 62c0bbaaf).
- Dependents no task names, all readers of `list_available_skills` whose result does not change: `src/superclaude/cli/main.py:139`, `src/superclaude/cli/install_retired_files.py:171`, `tests/skills/test_release_testing_coverage.py:144`, `tests/unit/test_cli_install.py:702`, `:725`, `:786`.
- Count: 5 tasks, 4 delivery files, 0 missing files, 0 unresolved symbols, 6 unnamed read-only dependents.
