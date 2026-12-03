# Codegraph grounding for TASK-WF-designSpec-20261202-201552

## Run state

- index_state: not re-checked in this run. This package is the third version of the plan (a surgical repair of two blocking findings of the second version, package `TASK-WF-designSpec-20261202-195237`, archived; the second version regenerated the first, `TASK-WF-designSpec-20261202-183008`, archived). The readiness check of the first plan read `fresh` at 2026-12-02T18:31:36Z. The codegraph server was disconnected during the reviews that followed, so every later run used Read, Grep and Glob only (the permanent floor).
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1083
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1083
- access: floor only
- tokens: `graph:absent` for every lookup after the first plan.

## Resolved symbols

| Symbol or file | Location (read in the file) | Used by the plan in |
|---|---|---|
| `issue_pipeline_group` (click group) | `src/superclaude/cli/issue_pipeline/cli.py:62`; registered as `issue-pipeline` at `src/superclaude/cli/main.py:581-583` | Task 6 |
| `_run_record`, `_EXIT_REFUSED`, `_EXIT_CONFIG` | `cli.py:34-50` | Tasks 6, 7 |
| `handoff_create_command` and its inner `action` | `cli.py:166-260` | Task 7 |
| `_input_entry` | `cli.py:150-163` | Task 7 |
| `HandoffError`, `bad-level`, `ERROR_CODES` | `src/superclaude/cli/issue_pipeline/handoff.py:109`, `:161`, `:51-62` | Task 7 |
| `cmd_launch`, `stale_prompt`, `check_enforcement`, `run`, `Result`, `launch_result` | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1952` (starting line), `:1842-1869`, `:1872`, `:100-170`, `:1822-1839` | Task 9 |
| Wave 5 steps 1 to 6 and the Tasklist locator | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:102-107`, `:109` | Tasks 1, 11 |
| `Plan boundary` line and the stage line | `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md:5-6` | Tasks 1, 11, 12 |
| Closeout criteria source list and pinned phrase | `sc-closeout-protocol/refs/done-check.md:9,15,42`; `templates/done-verdict.md:1,11`; `scripts/settle.sh:476`; pinned by `tests/skills/test_closeout_protocol.py:3858` | Task 17 |
| Closeout plugin mirror and its test | `plugins/superclaude/skills/sc-closeout-protocol/`; `tests/commands/test_closeout_command.py:135` | Task 17 |

## Dependents

- `handoff_create_command`: tests that invoke the verb by name are `tests/issue_pipeline/test_handoff_cli.py` (fixture `inputs` at `:26-33`) and `tests/issue_pipeline/test_handoff_concurrency.py:122-157`; Task 7 updates both fixtures in the same task as the hook.
- `cmd_launch`: the launch tests of `tests/skills/test_issue_orca_worktree.py` (`launch_scene` `:1368`, `FakeOrca` `:73-130`, `no_launch_happened` `:2661`); `tests/skills/test_issue_l2_install.py:584-632` reuses `FakeOrca`. The `superclaude` stub is added in Task 9.
- Closeout source list: `tests/skills/test_closeout_protocol.py` (harness `DEFAULT_CRITERIA` `:1085`, `MALFORMED` `:1735`, `make_world` `:1103-1142`); `docs/designs/sc-closeout.md:23,346,351`.
- Stage text (not to be changed): `refs/claim.md` Wave 5 steps 1, 2, 4, 5 and the Tasklist locator; `refs/chains.md` "Criteria carry rule." and "Stage chains by level"; the stage line of `templates/next-steps.md`; all of `templates/launch-prompt.md`.
- `PLAN_SECTIONS_RULE` (`tests/skills/test_issue_worker_agents.py:34-40`) is the sentence at `refs/create.md:82`.

## Pre-check

Read-only, after the gate passed (Grep and Read). 18 tasks checked. The anchors above were read in the first plan's pre-check and confirmed by three independent reviewers in each of the two reviews (`.dev/reflect/pre-designSpec-20261202184122/REPORT.md` and `.dev/reflect/pre-designSpec-20261202200207/adversarial/adversarial/merged-findings.md`). Dependents no task names: three user docs (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`), covered by Task 19, which was added after the owner approved the plan (the plan was not reviewed again after that edit). graph tokens for this step: `graph:absent`.
