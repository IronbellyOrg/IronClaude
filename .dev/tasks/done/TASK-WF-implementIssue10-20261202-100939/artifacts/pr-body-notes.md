# PR body notes for issue 1009 (RP-12)

## What changed
- New test `tests/review/test_review_cross_caller.py`: checks that spec-panel and reflect reach the same shared review code (template resolution, finding parsing, merge and cluster routes).
- `docs/reference/review-panel-callers.md`: new checked-against commit, reflect row says `panel` is rejected, workflow row records owner answer D2-b, new sections "Cross-caller test" and "Rollback", line 5 reworded.
- The plan package under `.dev/tasks/` and the review runs under `.dev/reflect/` (always staged). Nothing under `src/` changed.

## Gate
- Ran on `origin/integration` commit `213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56` (the branch contains it). Output: `./artifacts/g-a.log`.
- `make sync-dev` exit 0; `make verify-sync` exit 0; `make lint` clean (exit 0).
- `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q -rs`: 1333 passed, 7 skipped, 0 failed, 0 errors (fresh run, not the old 1325 baseline).
- `tests/cli/reflect/test_panel_contract_lint.py` is inside that run; run alone: 42 passed.
- `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`: 38.
- 7 skips: 1 is `test_reflect_cluster_pairs.py:505` (sheet not generated in this checkout, not ours); 6 are this issue's waiting legs (below).

## Test legs
| Leg | State |
|---|---|
| A spec-panel resolves `wonsol` | runs |
| B reflect `panel` engine resolves `wonsol` | waits for issue 1007 |
| C spec-panel half (findings-v1 through `review merge`) | runs |
| C reflect half (findings-v2 through `parse_block` and `review cluster`) | runs |
| C-joint (both reports into one ledger) | waits for issue 1002 |
| D four grading rules | waits for issue 1002 (4 cases) |
| E STATIC: workflow uses reflect defaults, default engine `legacy` | runs (instruction text only) |

- waits for issue 1007 (leg B, 1 skip)
- waits for issue 1002 (leg C-joint 1 skip and leg D 4 skips)

Task 3 note: an adviser found the leg D criterion ("each case reads its outcome from RP-5's shipped interface") cannot be met before issue 1002 ships. The owner approved skipping it ("1009 - approved to skip.", recorded as a Ruling in `progress.md`). The final leg D assertions are written when the step is rerun after issue 1002 merges.

## Decisions
- Owner decision d5 "wonsol": both callers must resolve `wonsol`.
- D2-b record: https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557
- issue 520 item 4: not covered until reflect's default changes

## Target
This fork's `integration` branch, opened through `/sc:pr-submit --monitor 3` (PR 1074 already open).

The coordinator posts the D2-b link, the pull request and the gate output on issue 1009.
