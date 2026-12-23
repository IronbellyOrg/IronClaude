# Codegraph grounding (workflow run for issue 1301)

## Run state

- index_state: fresh
- checked_at: 2026-12-22T08:25:57Z for the design run; this run's `codegraph_status` call (after the package was created) again answered "Changes since index: 0 added, 0 modified, 0 removed".
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1301
- access: mcp (lookup tools listed)
- tokens: none

## Resolved symbols

| Symbol | Location | Confirmed by |
|---|---|---|
| `_classify(line) -> tuple[str, int, str] or None` | `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:173` | Read :173-181 |
| `_starts_section(norm: str) -> bool` | `issue_criteria.py:165` | `codegraph_node` and Read :165-166 |
| `_normalise_heading(text: str) -> str` | `issue_criteria.py:158` | Read :158-162 |
| `extract_items(body)` | `issue_criteria.py:288` | `codegraph_impact` row for `_starts_section` (impact set `_sections`, `extract_items`) |
| `plan_section_problems(text) -> list[str]` | `tests/skills/test_issue_protocol.py:880` | `codegraph_search` and Read :878-913 |

## Dependents

- `_starts_section`: called by `_sections` (:184); impact set `_sections`, `extract_items`. No other caller in the graph (a lead only; "no other caller" is not concluded from it).
- `_normalise_heading`: one caller, `_classify` (:173).
- The templates are consumed by name in `src/superclaude/cli/install_core.py:23-26` (names unchanged by this plan), by `tests/cli/test_issue_body_templates.py` (Task 10 updates its pins), by `tests/cli/test_ask_format.py:481` (finds the "Only Owner answer" sentence by content; Task 7 keeps it) and by `tests/commands/test_issue_command.py:18-19` (routing sentence; unchanged). Grep over `src` and `tests` for `Done when` finds ten files; the ones outside this plan (`tests/skills/test_closeout_protocol.py`, the closeout and implement texts, the post-release playbook) accept both names or describe other bodies and stay unchanged.

## Pre-check

Run 2026-12-22 after the gate passed. All 18 files named by Tasks 1 to 13 exist (the create templates, the four core templates, `ISSUE-TIERS.md`, `ask_format.py`, G01, the five test files and the reader), and `tests/skills/test_issue_template_consistency.py` is absent as expected (Task 1 creates it). The three reader symbols the new test uses (`_classify`, `_starts_section`, `extract_items`) resolve. Dependents of the touched files that no task names: none found by Grep; `tests/skills/test_closeout_protocol.py` reads the closeout text, not these templates. No plan edit made by this step.
