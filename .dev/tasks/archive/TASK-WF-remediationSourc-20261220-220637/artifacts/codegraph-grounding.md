# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-20T22:06:37Z (`codegraph_status` with `projectPath`: 0 added, 0 modified, 0 removed since the index; a first reading at 22:05:15Z, recorded in `impact/return-contract.yaml`, agreed)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1327
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1327
- access: mcp (the lookup tools are listed); cli version 1.6.2 equals the pin
- graph tokens: none

## Resolved symbols

| Symbol | File:line | How resolved |
|---|---|---|
| parse_codex_priority | src/superclaude/pr_submit/reviewers.py:82-99 | codegraph_search, then Read of the range |
| codex_severity_hint | src/superclaude/pr_submit/reviewers.py:102-104 | codegraph_search, then Read of the range |
| _BADGE (module pattern) | src/superclaude/pr_submit/reviewers.py:45 | Read |
| _codex_selection | src/superclaude/pr_submit/reviewers.py:329 (call sites 354, 360) | codegraph_callers, Read of the call sites |
| list_review_threads | src/superclaude/pr_submit/reviewers.py:392 (call sites 409, 417) | codegraph_callers, Read of the call sites |
| _hint_to_severity | src/superclaude/pr_submit/severity_router.py:122-133 | Read |

## Dependents

Production, direct and call-site confirmed by Read: `_codex_selection` (reviewers.py:354 and :360), `list_review_threads` (reviewers.py:409 and :417). Transitive (leads, not call-site confirmed): `classify_codex` (reviewers.py:369), `codex_finding_comments` (reviewers.py:380), `open_bot_threads` (reviewers.py:274).

Tests that call `parse_codex_priority` directly: `test_badge_priorities_parse`, `test_malformed_badges_give_no_priority`, `test_real_pr336_bodies_are_p2`, `test_priority_routes_like_augment_severity` (all in tests/pr_submit/test_codex_reviews.py). `list_review_threads` has no test in `tests/` (a grep found no mention); the plan adds one. The Security Review fixture bodies in tests/pr_submit/test_open_bot_threads.py:25-26 (`P2_BODY`) must keep parsing.

Docs: src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md:142-150 and src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md:23-25; the second is in `CORE_PURE_FILES` (tests/pr_submit/test_static_grep.py:37-39). `reviewers.py` is not in that list. No test pins the first-line wording of either doc (grep).

## Pre-check

Run after the gate passed (no new readiness check; index_state fresh as recorded above).

- Files named by the tasks exist: src/superclaude/pr_submit/reviewers.py, tests/pr_submit/test_codex_reviews.py, tests/pr_submit/test_open_bot_threads.py, tests/pr_submit/test_static_grep.py, tests/pr_submit/test_detection_contract.py, src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md, src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md (all located by the earlier Read and Grep calls of this run).
- Symbols resolve: `parse_codex_priority`, `codex_severity_hint`, `_BADGE`, `_codex_selection`, `list_review_threads` (Resolved symbols above). `list_review_threads` is exported from `superclaude.pr_submit` (src/superclaude/pr_submit/__init__.py import block, line 112 onward), so Task 3 can import it.
- Dependents of the touched symbol: all five named in the plan (`_codex_selection`, `list_review_threads` by Task 1 and Task 3; `classify_codex`, `codex_finding_comments`, `open_bot_threads` by Task 1 acceptance and the full-folder run of Task 3 and Task 5). No dependent of `parse_codex_priority` is unnamed.
- Count: 5 tasks, 5 resolved file groups, 5 dependents named, 0 unresolved.
