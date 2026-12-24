# Codegraph grounding (workflow run for issue 1438)

## Run state

- index_state: fresh (MCP `codegraph_status`: 0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-22T18:56:26Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1438
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1438
- access: mcp
- tokens: graph:unresolved (the status answer reports 141991 references from an interrupted index run, so caller and impact edges may be missing; every caller row below was confirmed with Grep and Read, and an empty graph answer was never read as "no callers")

## Resolved symbols

Read before citing (file and line from a Read of the source, not from a graph row alone):

- `src/superclaude/cli/review/panel.py`: `validate_panel` (line 160), `resolve_slot` (line 520), `sha256_json` (line 579), `resolve` (line 585); slot `count` is 1 to 4 and total reviewers 1 to 8 (lines 229 to 248); `_REFLECT_MAX_REVIEWERS = 3` (line 73); the additive keys `skipped_slots` and `excluded` are written only when an exclusion argument is used (lines 720 to 726).
- `src/superclaude/cli/review/panel_cmd.py`: `resolve_cmd` (line 64) with `--hard-exclude-class` (line 54) and `--strict-distinct` (line 59); `validate_cmd` (line 135); registered through the `panel_cmd` entry of `src/superclaude/cli/review/__init__.py` (line 20).
- `src/superclaude/cli/review/data/review-tiers.default.json`: aliases `tier1a`, `tier1b`, `tier2`, `tier2b`, `tier3`, `tier4`, `tier5a`, `tier5b`, `tier5c`; `classes` map (model id to family); environments `gateway` and `anthropic-only`.
- `src/superclaude/cli/review/decide/eval/`: `freeze.py` (`SCORER_ROOTS` line 63, `LAUNCHERS` line 69, `scorer_closure` line 509), `runner.py` (`frozen_differs` line 172), `runner_supervisor.py` (`Unit` line 152, `Supervisor` line 200), `runner_judge.py` (`_judge_unit` line 143), `calls.py` (`ROW_FIELDS` line 38, `ROLES` line 56), `evidence.py`, `stats.py` (`wilson`, `clopper_pearson`, `bootstrap`).
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`: `build_batches` (line 657), `render_batch` (line 721), `parse_grader_reply` (line 789), `evaluate_reply` (line 819); `refs/canaries.json` (8 canaries, 4 blocking, 4 minor) and `refs/rubric.md`; the grader agent is `src/superclaude/agents/finding-grader.md` (`model: sonnet`).

## Dependents

- `panel.py` is imported by: `src/superclaude/cli/review/panel_cmd.py`, `src/superclaude/cli/review/decide/eval/freeze.py`, `scripts/reflect_shadow_exit.py`, `tests/cli/reflect/test_panel_engine.py`, `tests/cli/reflect/test_shadow_skill_contract.py`, `tests/review/decide/eval/test_freeze.py`, `tests/review/review_panel_golden.py`, `tests/review/test_review_default_template.py`, `tests/review/test_review_panel.py`, `tests/review/test_review_panel_exclusion.py`, `tests/review/test_review_panel_live7.py`, `tests/review/test_review_panel_reflect_profile.py`, `tests/review/test_review_reflect_templates.py` (Grep, confirmed).
- `pnl.resolve(` has one production call site, `panel_cmd.py:112`; `validate_panel` has two, `panel_cmd.py:79` and `panel_cmd.py:98`, and a third use in `validate_cmd` at `panel_cmd.py:143`.
- The three consumers reach the engine through the CLI text, not through Python imports: `src/superclaude/rules/prompts/document_review_loop_prompts.md` line 72 (spec-panel and workflow plan review loops), `src/superclaude/skills/sc-reflect-protocol/SKILL.md` lines 340 and 362 (reflect default Tier 2 and shadow), and the Decide skill through `src/superclaude/cli/review/decide/eval/freeze.py` `_resolve_arm` (line 402) and the four `review-panel.decide-eval-*.json` templates. `tests/review/test_review_cross_caller.py` reads the resolve command out of those files and runs it.
- Decide frozen studies: `runner.frozen_differs` (line 172) compares each frozen scorer module with the installed one, so any edit to a module in the closure of `SCORER_ROOTS` (`score`, `judge`, `cases`, `calls`, `stats`, `leak` and what they import) or to a file in `LAUNCHERS` makes a frozen Decide study refuse to run. The pyproject `[tool.ruff.format]` exclude list (lines 180 to 189) exists for the same reason.
- Pinned fixtures that a model-list or default-output change would break: `tests/review/fixtures/panel-golden-packaged-tiers.json`, `tests/review/fixtures/panel-golden-default-live7.json`, `tests/review/test_review_manifest.py` (13 recorded manifests), and `test_no_exclusion_is_byte_identical_to_golden` in `tests/review/test_review_panel_exclusion.py` (line 59).
- `tests/review/decide/eval/test_freeze.py` line 117 globs `review-panel.decide-eval-*.json`; `tests/skills/test_model_alias_policy.py` allows model ids under `src/superclaude/cli/review/data/`.

## Pre-check

Run after Wave 3 passed; read-only, Grep, Glob and Read floor (the index carries graph:unresolved, so no caller row was taken from it).

- Files: all 27 existing paths the 17 tasks name exist (checked with `test -e`); the new files they create (`src/superclaude/cli/review/grader.py`, `grader_select.py`, `grader_eval_cmd.py`, the `grader_eval/` package, `tests/review/grader_eval/*`, `tests/review/test_review_grader.py`, `tests/review/test_grader_evaluation.py`, `review-panel.grader-*.json`) are created by the tasks and do not exist yet, as intended.
- Symbols: `frozen_differs`, `wilson`, `bootstrap`, `read_calls`, `Supervisor`, `Unit`, `Deps`, `sha256_json`, `evaluate_reply`, `build_batches`, `FakeProcess` all resolve in the files the tasks name. The proxy fake is inside the `Fakes` class of `tests/review/decide/eval/fixtures/runner_fakes.py`; the plan names only the file.
- Cited lines read back: `src/superclaude/cli/review/__init__.py:19`, `panel_cmd.py:39`, `:64`, `:135`, `panel.py:73`, `stoprule.py:721`, `:789`, `runner_judge.py:143`, `calls.py:56`, `freeze.py:509`, `tests/review/test_review_cross_caller.py:56` each hold the text the plan says.
- Dependents of the touched symbols: `src/superclaude/cli/review/panel_cmd.py` (adding subcommands to the `panel` group) is imported by `tests/review/test_review_panel_reflect_profile.py`, named in Tasks 15 and 17; `tests/review/test_review_cli.py` line 44 checks that `review --help` lists `panel`, `merge`, `ledger` and `telemetry` by membership, so new commands do not break it. The module list in `src/superclaude/cli/review/__init__.py` has no other dependents.
- Dependents that no task names: none found. `scripts/reflect_shadow_exit.py` and `tests/cli/reflect/test_panel_engine.py` import `panel.py`, which no task edits.
