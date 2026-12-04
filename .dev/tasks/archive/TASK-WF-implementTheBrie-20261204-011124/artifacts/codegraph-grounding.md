# Codegraph grounding: TASK-WF-implementTheBrie-20261204-011124

This package is the regenerated plan that replaced TASK-WF-implementTheBrie-20261204-002743 (archived under .dev/tasks/archive/). The readiness check of that run is reused: one check per run.

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-04T00:27:49Z (same run, same worktree)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/pragmatic-open-asks
- Consequence: every lookup used Grep and Read. The files this change touches are Markdown and tests, so the floor is the right tool in any case.

## Resolved symbols

- src/superclaude/output-styles/pragmatic.md: primary bullet "EVERY response includes a DONE / NEXT table." (line 22) with four sub-bullets (lines 23-26); response-length bullet (line 29); "#### Status and wrap-ups" (line 60); "#### Response templates" (line 65); four example blockquotes.
- src/superclaude/skills/sc-sweep-protocol/SKILL.md: step 4 clause "the counts and the path alone only for the one exempt reply described below" (line 26); "Exempt reply" paragraph with "and only the summary counts and the report path are printed, when all of these hold:" (line 35); sentence ending "not a gloss of a label and not advice." (line 43); "Recommend anything" boundary line (pinned).
- docs/user-guide/commands.md: bullet at line 618 and the outage bullet at line 626.
- tests/commands/test_sweep_command.py: `_COMMON_PINS` entries "conditions-are-conjunctive" (lines 204-210) and "exempt-reply-is-counts-and-path" (lines 250-255) carry the two skill phrases Task 4 rewords; counts pinned at lines 552-556, 622-624, 627-632.

## Dependents

- tests/commands/test_pragmatic_plain_english.py (heading order, question bullets), tests/skills (review-severity pins find the style bullets by text), tests/cli/test_install_user_setup.py and tests/cli/test_install_keep.py (installer keeps an existing style file unless forced, which the CHANGELOG sentence must say).
- docs/developer-guide/review-severity-rule.md cites style line numbers that the edits will shift; no test pins them (note only, not edited).

## Pre-check

Checked by Grep and Read after the Wave 3 gate passed: every file the plan edits exists; every anchor string the plan quotes occurs exactly once (SKILL.md step 4 clause, the "Exempt reply" clause, the "not advice." sentence, the "Recommend anything" line, the commands.md bullets at lines 618 and 626, the two pin tuples). The new test file does not exist yet (expected).
