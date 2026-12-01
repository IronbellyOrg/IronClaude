# Codegraph grounding: estimator plan, regenerated package (issue 721)

## Run state

- index_state: fresh (codegraph_status at the start of the regenerate run: 4467 files, 0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-01T01:09:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721
- tokens: none. The grounding read of the skill, agent, hook, CLI and test files is the digest `./grounding-digest.md` (carried over unchanged from the package this one replaces: those files were not edited since). The import graph of `.dev/estimation/tools/` and the test cross-imports were re-read from the modules with Grep in this run (codegraph does not index `.dev/`).

## Resolved symbols

Same files and symbols as `./grounding-digest.md` (sections 1 to 9), plus these re-read in this run:

- `.dev/estimation/tools/*.py` sibling imports (Grep of `from tools import`): `visibility`, `adapters`, `classify_paths`, `scope_check` import no sibling; `survey` imports `visibility`; `acquire` imports `visibility` and `survey`; `records` imports `acquire`; `active_time` imports `adapters` and `records`; `build_dataset` imports `active_time`, `records`, `visibility`; `transcripts` imports `adapters`, `build_dataset`, `visibility`; `table` imports `active_time`, `build_dataset`, `classify_paths`, `records`; `rebuild` imports `acquire`, `build_dataset`, `classify_paths`, `table`, `visibility`; `backtest_baseline` imports `active_time`, `build_dataset`, `findings_figures`, `table`; `findings_figures` imports `acquire`, `active_time`, `build_dataset`, `records`, `table`; `per_claim` imports `build_dataset`, `classify_paths`, `rebuild`, `table`, `visibility`; `proposal_figures` imports `findings_figures` and `table`.
- Test cross-imports: `test_gh_calls` imports `conftest`, `test_survey`, `test_acquire`, `visibility`; `test_build_dataset` imports `test_records` and (inside five cases) `rebuild`, `table`, `test_classify_paths.first_snapshot`; `test_classify_paths` imports `build_dataset`, `classify_paths`, `per_claim`, `rebuild`, `records`, `visibility`, `table`, `test_records`.
- `.dev/estimation/dataset/4ee616f7a807/table.json` families: `issue_type x recorded_complexity_word` and `issue_type x complex_or_not_complex`; `manifest.json` has no `source_commit` field (Task 7 takes it as an option).

## Dependents

Unchanged from the replaced package (digest sections 1 to 9): `tests/skills/test_issue_protocol.py:224-231`, `:248`, `:292` (five refs become six), `tests/skills/test_model_alias_policy.py:29-33`, `tests/skills/test_worker_contract.py:1886-1948`, `src/superclaude/cli/install_hooks.py:42-99` and `Makefile:307-326`, `tests/issue_pipeline/test_brief.py:104-111`. New in this run: `issue-worker-t1.md:21` and `issue-worker-t2.md:21` still hold "sizes the issue" and "complex claim", so the FR-37 grep test covers only the new agent and its input files until the switch commit.

## Pre-check

Run after Wave 3 against the plan `../TASK-WF-estimatorPlanSou-20261201-010852.md`:

- Files the tasks name and that must exist today were found by Glob: the `.dev/estimation/tools` modules and tests listed above, `refs/claim.md`, `templates/issue-summary.md`, `templates/scout-report.md`, `refs/tiers.md`, `agents/issue-worker-t2.md`, `install_hooks.py`, `main.py`, the test files named. Files the plan creates (`cli/estimate/`, `tests/estimate/`, `refs/estimate.md`, `data/estimate-table.json`, `scripts/estimate_lookup.py`, `scripts/estimate_filter.py`, `agents/issue-estimator.md`, `hooks/scripts/estimate-agent-guard.sh`) do not exist yet, as intended.
- Not verified by reading: the PreToolUse input field names for Grep and Glob, whether a frontmatter hook runs under `bypassPermissions` or for plugin subagents (Task 14 settles them first).
