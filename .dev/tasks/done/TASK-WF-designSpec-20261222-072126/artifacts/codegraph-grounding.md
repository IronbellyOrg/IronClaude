# Codegraph grounding for TASK-WF-designSpec-20261222-072126

This file was written for the first plan of this run (TASK-WF-designSpec-20261222-063104, now archived) and is carried into the placed package unchanged in substance; the repairs of Wave 4R changed gating, acceptance wording and the OD-3 path, not the files or symbols the tasks name.

## Run state

- index_state: fresh (status answer: "Changes since index: 0 added, 0 modified, 0 removed"; 5665 files, 72730 nodes)
- checked_at: 2026-12-22T06:31:04Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1392
- projectPath: the worktree root above (default project of the session)
- access: mcp (lookup tools listed: codegraph_search, codegraph_node, codegraph_callers, codegraph_callees, codegraph_impact, codegraph_files)
- degraded tokens: none. `/sc:design` ran its own readiness check earlier in the same worker session (checked_at 2026-12-22T06:29:36Z); this run's single check is the one above.

## Resolved symbols

| Symbol or file | Location (read) | Used by task |
|---|---|---|
| `resolve_config` | `src/superclaude/cli/reflect/config.py:244` (default argument `base_branch` at `:259`, call of `_resolve_base` at `:312`) | Task 4 |
| `_resolve_base` | `src/superclaude/cli/reflect/config.py:81-109` (override at `:98-99`, start_commit at `:100-102`, merge-base at `:103-109`) | Task 4 |
| `_DEFAULT_BASE_BRANCH` | `src/superclaude/cli/reflect/config.py:44` | Task 4 |
| `_git` | `src/superclaude/cli/reflect/config.py:64-78`; second use of `rev-parse --show-toplevel` at `:127` | Task 4 |
| `roles` | `src/superclaude/cli/branch_roles.py:32-58` | Task 4 |
| `ROLES_FILE`, `BRANCH_NAME` | `src/superclaude/cli/branch_roles.py:10,12` | Task 4 |
| `run` (reflect command) | `src/superclaude/cli/reflect/commands.py:336`; `ValueError` from `resolve_config` handled at `:389-391` | Task 4 |
| `temp_tasklist`, `patch_git` | `tests/cli/reflect/conftest.py:47-80` | Tasks 5, 6, 7 |
| `test_base_unresolved_message_is_actionable` | `tests/cli/reflect/test_cli_smoke.py:248-294` | Task 7 |
| `_FLOORS`, `_VALUES` | `tests/identity/test_github_files_and_floors.py:20-28` | Task 10 |
| launch-prompt whole-file digest entry | `tests/skills/test_issue_protocol.py:2609-2624` | Task 9 |
| `WRITE_VERB_CLASSIFICATION` key for launch-prompt line 55 | `tests/skills/test_worker_contract.py:4606` | Task 9 |
| `PUSH_STEP` | `tests/skills/test_launch_prompt_handoff.py:69-72` | Task 8 |

## Dependents

- `resolve_config` has 35 callers by codegraph (20 shown): the one source caller is `src/superclaude/cli/reflect/commands.py:336` (`run`); the others are tests in `tests/cli/reflect/`, which reach `_resolve_base` through `temp_tasklist` (it carries `start_commit`, so the default path is not reached). Only `tests/cli/reflect/test_base_precedence.py:67` and `tests/cli/reflect/test_cli_smoke.py:255` blank `start_commit` (grep of `tests/`); these two are the tests the change touches. (graph:truncated for the caller list: 20 of 35 shown; the blank-`start_commit` claim comes from the grep, not from the graph.)
- `_resolve_base` impact (depth 2, codegraph): 37 symbols, all inside `src/superclaude/cli/reflect/` and `tests/cli/reflect/`.
- `roles` has 22 callers by codegraph (20 shown), none in `src/superclaude/cli/reflect/`; the identity tests, `scripts/apply_org_rulesets.py`, `scripts/staging_parity.py`, `scripts/complexity_facts.py` and release-prep tests use it. The change adds one caller and does not alter `roles`.
- Call sites were not confirmed one by one (guide section 5); the plan names callers as dependents, not as confirmed calls, except `commands.py:336` which was read.

## Pre-check

Run after the first plan was written (read-only; plan unchanged by this step):

- Files named by the 11 tasks exist: 19 of 19 checked by `test -f` (the five command and skill files, the nine test files, the closeout, release, validate-tests and evaluation-fixture files, the branch-protection guide and the PR template). The new `tests/identity/test_no_typed_names.py` is created by Task 10.
- Lines named by the tasks hold the text the tasks replace: `launch-prompt.md:20,55`, `CLAUDE.md:128,132,135`, `auggie-review.md:37,113`, `impact.md:23`, `test_issue_protocol.py:434`, `test_issue_orca_worktree.py:1211`, `test_worker_contract.py:4606`. `CLAUDE.md` is 18846 bytes.
- Symbols resolve (section "Resolved symbols"): `_resolve_base`, `resolve_config`, `_git`, `roles`, `PUSH_STEP`, `_FLOORS`.
- Dependents of the touched symbols that no task names: none found among the callers listed above; the 33 other test callers of `resolve_config` use `temp_tasklist` with `start_commit` (grep), and Task 4 states that `uv run pytest tests/cli/reflect -v` must show no failure beyond the two adapted tests. The remaining uncertainty is graph:truncated (20 of 35 callers shown), covered by that suite run.
- No `plugins/superclaude/` copy of `merge-gate.md`, `auggie-review.md`, `impact.md` or `launch-prompt.md` exists (find by name).
