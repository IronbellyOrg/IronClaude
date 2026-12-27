# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-27T03:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1950
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1950
- access mode: MCP (`codegraph_status`)
- note: the change targets are Markdown rule text and string pins in tests; codegraph indexes no Markdown prose, so the lookups below used Grep and Read (the permanent floor).

## Resolved symbols

| Source names | Resolved to | How |
|---|---|---|
| retry rules, "Model ladder" | `src/superclaude/skills/sc-implement-protocol/refs/retry.md` lines 180-209 (526 lines in all) | Read |
| packaged copy | `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md` (`cmp` with the source: equal) | Bash cmp |
| launch pins | `tests/skills/test_implement_launch_alias.py`: `RULE_PHRASE` (34), `T3_SENTENCE` (36-39), `_alias_count_ok` (115-120), `PINS` (123-153), `MUTATIONS` (166-197), `plan` and `make` (265-338), `violations` (373-396), `_t2model01_one_rung_up` (455-465) | Read |
| table-row pins | `tests/skills/test_task_workspace_lifecycle.py` lines 605-611 | Read |
| variable-name check | `tests/skills/test_model_alias_policy.py` lines 410-429 (`RETRY_REFS`, `test_retry_ladder_uses_the_variable_names_the_workspace_exports`) | Bash sed |
| reference page | `docs/reference/model-aliases.md` line 317 | Read |

## Dependents

Files that read `refs/retry.md` and must keep passing (Grep `refs/retry.md` under `tests/`):

- `tests/skills/test_implement_saved_prompt_rule.py` and `tests/skills/test_implement_evidence.py`: source and packaged copy byte-equal.
- `tests/skills/test_implement_adviser_family.py`: the line `GPT spawn path: none verified; family-fallback applies`, the strings `` `family-fallback: <reason>` `` and `never STOPs and never prompts the user`.
- `tests/skills/test_implement_severity_static.py`, `tests/skills/test_implement_unattended_report.py`, `tests/skills/test_worker_contract.py`: sentences and line-count pins outside lines 180-209.
- `tests/skills/test_model_alias_policy.py`: the four rung variable names stay in the text.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: cites `refs/retry.md:41` and `refs/retry.md:498`; these stay right only while no line is added or removed before line 498.

Other files that name `opus` together with the retry advisers (Grep for the launch sentences under `src`, `plugins`, `tests`, `docs`, `scripts`): only the two `retry.md` copies, the two tests above and `docs/reference/model-aliases.md:317`.

## Pre-check

- Tasks 1 to 5: every named file exists (`tests/skills/test_implement_launch_alias.py`, `tests/skills/test_task_workspace_lifecycle.py`, both `retry.md` copies, `docs/reference/model-aliases.md`, and the test files of the Task 3 and Task 4 runs); the cited lines were Read in this run (retry.md 1-209, launch test whole, lifecycle 590-619, model-aliases 310-317).
- Dependents no task edits, all named under `## Dependents` and kept by a Constraint or an acceptance check: 7. Dependents of the touched text that no task or check names: 0.
- Result: 5 tasks checked, 0 missing files, 0 unnamed dependents.
