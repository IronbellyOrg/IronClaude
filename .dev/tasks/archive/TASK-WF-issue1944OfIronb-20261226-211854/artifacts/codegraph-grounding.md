# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-26T21:19:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- access: mcp (codegraph_status listed); CLI version 1.6.2
- tokens: none. The lookups below were done with Grep and Read, which is the permanent floor.

## Resolved symbols

All in `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` (read on fcc99201d1):

- `parse_grader_reply(text, cids)` line 789; the length rule is line 810, its message line 811.
- `evaluate_reply(batch, reply)` line 819: calls `parse_grader_reply`, then the canary check.
- `cmd_apply_grades(args)` line 833: stores `grade-raw`, then `grade-reject` or one `grade` record per claim (the `why` is stored at line 893).
- `cmd_check(args)` line 1611: replays every `grade-raw` text through `evaluate_reply` (line 1634) and compares rejects and grades with the ledger (lines 1630 to 1650).
- `verdict_record(records, report_text, grader_model)` line 1347; the sentinel line prints `grader_model=` at line 1551.
- `cmd_finalize(args)` line 1558: builds the model text from `args.grader_model` plus `,same-class` (lines 1569 to 1573).
- The option `--grader-model` with default `sonnet`: line 2013.
- The grader prompt line that states the format: line 763 (unchanged by this plan).

Other files:

- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`: step table rows S5 (line 25) and S9 (line 29), failure row "grader reply invalid twice" (line 52), unattended status table (line 72).
- `src/superclaude/agents/finding-grader.md`: `model: sonnet` (line 5), "`why` is at most 25 words." (line 35). Not changed by this plan.
- `tests/skills/test_stoprule_script.py`: `test_over_25_word_why_is_rejected` (line 842), `test_bad_grader_reply_and_wrong_canary_are_rejected` (line 827), `test_two_bad_replies_leave_claims_unconfirmed` (line 852), helpers `run` (30), `records_of` (91), `sealed` (685), `reply_for` (695), `apply` (709), `finalize` (1160).

## Dependents

- `parse_grader_reply`: called only by `evaluate_reply` (line 821).
- `evaluate_reply`: called by `cmd_apply_grades` (line 857) and `cmd_check` (line 1634). The second caller matters: a ledger written before this change can hold a `grade-reject` for a reply that the new rule accepts.
- The stored `why` of a `grade` record: written at line 893 and read nowhere else in the script (Grep for `"why"`); the other `why` uses belong to the audit path (lines 1037 to 1134, 1710) and to hunks.
- `grader_model`: read by `src/superclaude/cli/review/ledger.py` line 613 (copied into the review ledger as `model`) and compared by `cmd_check` (line 1722, it re-uses the recorded value). Tests that hold the text `grader_model=sonnet` or `"grader_model": "sonnet"` as fixture data: `tests/review/test_review_stoprule_roundtrip.py:220`, `tests/review/test_review_ledger.py:486`, `tests/skills/test_stoprule_script.py:188` and `:2098`, `tests/skills/test_implement_unattended_report.py:454` and `:699` (value `m`).
- Mirrors that must stay byte-identical (`tests/skills/test_spec_panel_stoprule_unattended.py::test_mirror_parity`): `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` and `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`.

## Pre-check

Done with Grep, Glob and Read at 2026-12-26T21:24Z (no new readiness check).

- Files named by the three tasks: 12 of 12 exist.
- Symbols named: `parse_grader_reply`, `evaluate_reply`, `cmd_apply_grades`, `cmd_check`, `cmd_finalize`, `verdict_record` and the tests `test_over_25_word_why_is_rejected`, `test_two_bad_replies_leave_claims_unconfirmed`, `test_mirror_parity` all resolve at the lines given above.
- Dependents of the touched symbols that no task names: none found. `src/superclaude/cli/review/ledger.py:613` (reader of `grader_model`) is named by Task 2 as a reader that must not change.
- Not checked here: whether the string pins in `tests/skills/test_spec_panel_stoprule.py` cover rows S5 or S9 of `SKILL.md`; Task 3 reads them before editing.
