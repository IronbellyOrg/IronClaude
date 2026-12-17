# Codegraph grounding: TASK-WF-implementIssue10-20261202-093316

## Run state

- index_state: stale (the CLI status reports the last index run never finished and 292,673 references await resolution)
- checked_at: 2026-12-02T09:34Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1009
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1009
- access: cli (version 1.6.2 matches the pin); only codegraph_node and codegraph_search are listed, no codegraph_status
- tokens: graph:stale, graph:unlisted
- Consequence: codegraph is not used; Grep, Glob, Read and git against `origin/integration` (HEAD of this checkout equals `ef96fe409`) are the evidence.

## Resolved symbols

- `src/superclaude/cli/review/panel.py`: `resolve` (line 585), `load_panel` (464), `packaged_panel` (430), `default_template_name` (447), `sha256_json` (579).
- `src/superclaude/cli/review/findings.py`: `parse_block` (124), `annotate` (346), `cluster` (382).
- `src/superclaude/cli/review/findings_v2.py`: `check_finding` (84), `parse_block` (215).
- `src/superclaude/cli/review/ledger.py`: `merge_round` (107), `apply_revision` (301), `verdict` (363).
- `src/superclaude/cli/review/merge_cmd.py`: `command` (71).
- `docs/reference/review-panel-callers.md`: exists, 84 lines, no rollback section.
- `tests/review/test_review_cross_caller.py`: absent. `tests/cli/reflect/test_panel_contract_lint.py` and `tests/skills/test_spec_panel_review_loop.py` exist.
- Planned by open PRs, not on integration: RP-5 (#1068, branch ironbelly/issue-1002): `GRADING_STATEMENT`, `check_citation_file`, `check_finding_citations` in `findings.py`. RP-10 (#1073, branch ironbelly/issue-1007): `--t2-engine panel`, new `tests/cli/reflect/test_panel_engine.py`. RP-6 (#1070, branch ironbelly/issue-1003) and RP-9 (#1072, branch ironbelly/issue-1006): prose and telemetry plans.

## Dependents

- `resolve` is reached by `panel_cmd.py` (`review panel resolve`), which spec-panel's loop prompt and reflect's shadow steps call as shell commands (instruction callers, not Python imports).
- `merge_round` is reached by `merge_cmd.command`; `parse_block` of both finding modules is reached by `ledger.merge_round` through the reviewer reports.
- The caller document is read by no code; tests/skills pins on its text: Not known yet (the executor greps `review-panel-callers` under `tests/` before editing).

## Pre-check

Read-only check by Grep, Glob and Read (graph:stale floor), 2026-12-02:

- Exist on `ef96fe409`: `tests/review/test_review_cli.py`, `tests/review/fixtures/`, `tests/skills/test_spec_panel_review_loop.py`, `tests/cli/reflect/test_panel_contract_lint.py`, `tests/commands/test_workflow_command.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/review-panel-callers.md`, `src/superclaude/rules/prompts/document_review_loop_prompts.md` (resolve command at line 70), `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (shadow step 1 at line 340, `--t2-engine` flag at line 87), `src/superclaude/cli/review/{findings,findings_v2,merge_cmd,ledger,panel}.py`.
- Planned names that do not yet exist on integration (the plan treats them as conditional on Task 1): `GRADING_STATEMENT`, `check_citation_file`, `check_finding_citations`, `--t2-engine panel`, `tests/cli/reflect/test_panel_engine.py`.
- Finding for Task 1: spec-panel's default template is `wonsol` (`review-default.json`), reflect shadow names `@reflect-pre`, so "the same template" does not hold today.
- Dependents of the caller document: no file outside `.dev/` mentions `review-panel-callers` (Grep), so no test pins its text.
- Count: 5 tasks, 4 phases, 0 unnamed dependents found.
