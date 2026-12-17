# Codegraph grounding

## Run state

- index_state: fresh (MCP `codegraph_status`: 5806 files, "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-15T05:36:37Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-post-release
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-post-release
- access: mcp
- tokens: none

## Resolved symbols

The review touches mostly Markdown, one YAML suite and Python tests, so most lookups ran on the Grep and Read floor (guide tokens: none needed; codegraph indexes Python and YAML, not Markdown).

- `NEVER_AS_WORKER` (variable, tests/skills/test_worker_contract.py:1037), `_check_never_as_worker` (:1371), `RULE_PHRASES["never-as-worker"]` (:86), `WRITE_VERB_CLASSIFICATION` audit rows (:3748, :3756 for the two post-release rows).
- `TestPostReleaseCommandContract` (tests/unit/test_cli_install.py:729): install tests of the command and the skill, read-only dependents of the skill folder layout.
- `_SKILL`, `_COMMAND`, `_ADDITIVE`, `_MANIFEST`, `_paragraph`, `_line_starting`, `_sweep_files` (tests/skills/test_post_release_base_branch.py).

## Dependents

- `_check_never_as_worker`: callers `test_never_as_worker_list_names_every_listed_command` (tests/skills/test_worker_contract.py:1547) and `test_never_as_worker_check_fails_when_command_removed` (:2276, parametrized over `NEVER_AS_WORKER`, so one new tuple entry adds one test that fails until the contract list names the command).
- Files that name the post-release command or skill outside the unit (git grep): CHANGELOG.md, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, docs/developer-guide/documentation-index.md, docs/developer-guide/release-procedure.md, docs/getting-started/upgrading.md, docs/user-guide/commands.md, plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/core/HOW-WE-WORK.md, release.md and release-prep.md (Related Commands), the release, release-prep and release-testing skills, tests/commands/test_release_command.py, tests/commands/test_release_prep_command.py, tests/core/test_how_we_work_routing_table.py, tests/docs/test_release_procedure.py, tests/skills/test_release_protocol.py, tests/skills/test_worker_contract.py, tests/unit/test_cli_install.py, src/superclaude/cli/eval/suites/post_release_command_contract.yaml.

## Pre-check

Checked 2026-12-15 (Grep, Glob, Read; no new readiness check):

- Every file the plan edits exists (19 files); the 6 files it creates do not exist yet (`scripts/resolve.py`, `tests/skills/post_release_fixtures.py`, `tests/skills/test_post_release_resolve.py`, `tests/skills/test_post_release_manifest.py`, `tests/skills/test_post_release_contract.py`, `tests/commands/test_post_release_command.py`).
- Symbols resolve: `NEVER_AS_WORKER` (test_worker_contract.py:1037), `RULE_PHRASES["never-as-worker"]` (:86), `_check_never_as_worker` (:1371), the two `deferred:P4` post-release audit rows (:3748 and :3756).
- Dependents of the touched names that no task edits and that Task 13 or the executor must re-check: `docs/getting-started/upgrading.md` and `docs/developer-guide/documentation-index.md` (they mention post-release, probably by name only), the `/sc:post-release` row of `src/superclaude/core/HOW-WE-WORK.md` and its plugin copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (routing text; an edit must be copied byte for byte), `docs/user-guide/commands.md` lines 88 and 585 to 606.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 11 is a command count, not the never-as-worker list; Task 1 edits that file only if its Grep finds the list there.
- Make targets used by Task 14 exist: `sync-dev` (Makefile:110), `verify-sync` (:176), `lint` (:48).
