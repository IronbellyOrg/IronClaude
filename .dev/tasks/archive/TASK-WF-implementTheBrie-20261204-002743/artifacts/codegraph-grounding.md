# Codegraph grounding: TASK-WF-implementTheBrie-20261204-002743

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-04T00:27:49Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/pragmatic-open-asks
- projectPath: /home/coder/workspaces/worktrees/IronClaude/pragmatic-open-asks
- access: mcp (codegraph_status answered: Changes since index: 738 added, 137 modified, 0 removed; 5118 references pending from an interrupted index run)
- Consequence: every lookup below used the floor (Grep, Glob, Read). The files this change touches are Markdown, which codegraph does not index, so the floor is the right tool in any case.

## Resolved symbols

- src/superclaude/output-styles/pragmatic.md (252 lines, read in full): one primary bullet "EVERY response includes a DONE / NEXT table." at line 22 with exactly four sub-bullets (lines 23-26); the response-length bullet at line 29; "#### Status and wrap-ups" at line 60; "#### Response templates" at line 65; four example blockquotes (Simple answer, Normal answer, Wrap-up, Multi-point reply); "## Work discipline" at line 119.
- src/superclaude/skills/sc-sweep-protocol/SKILL.md: "## Final reply" section holding the "**Exempt reply.**", "**What establishes the assignment.**", "**What stays ordinary.**" and "**Scope.**" paragraphs.
- src/superclaude/hooks/scripts/pragmatic-subagent.js: reads ~/.claude/output-styles/pragmatic.md, strips only the frontmatter, injects the whole body into every subagent (no slicing), so the new section reaches subagents unchanged.
- No copy of pragmatic.md or of the sweep SKILL.md exists under .claude/ or plugins/ in this checkout (find over the worktree), so make sync-dev has nothing to mirror for these two files.

## Dependents

- tests/commands/test_pragmatic_plain_english.py: pins the plain-English bullets, the question-context rule, the decision bullets and the five wrap-up headings in order; splits the style at "#### Decision requests" / "#### Status and wrap-ups" and at "**Wrap-up** (completed work;" / "**Multi-point reply**".
- tests/commands/test_sweep_command.py: pins the style rule as one bullet plus four sub-bullets (lines split at "- EVERY response includes a DONE / NEXT table." and "\n- When no decision genuinely belongs to the user"), the common clauses in both the style and the skill (_COMMON_PINS), the six qualified sites, the counts "non-exempt example" x4, "| Status | Result |" x4, "| NEXT | None. |" x2, and the ban on the words stop, retry, release, merge and removal in the skill.
- tests/skills/test_review_severity_mapping.py, test_review_severity_rule.py, test_review_prompt_overrides.py: read the style's Work discipline bullets by line position and phrase; the new section sits above "## Work discipline" and does not touch those bullets.
- docs/user-guide/commands.md line 618: describes the sweep chat reply.
- CHANGELOG.md: [Unreleased] section is the place for the entry.
- src/superclaude/commands/sweep.md (lines 59 and 65) says the skill adds no recommendation: that is about the skill's own output and stays true; no edit.

## Pre-check

Checked by Grep and Read (floor, graph:stale), 2026-12-04, after the gate passed:

- Every file the plan edits exists: pragmatic.md, sc-sweep-protocol/SKILL.md, docs/user-guide/commands.md, CHANGELOG.md, tests/commands/test_sweep_command.py. The new test file does not exist yet (expected). pragmatic-subagent.js exists and contains no split or slice call.
- Every anchor the plan quotes is present exactly once: "#### Status and wrap-ups" and "#### Response templates" (two headings), "Report state as verified facts from disk", "The required DONE / NEXT table does not count toward this limit.", the Wrap-up sentence "My recommendation ends with one line per possible answer saying what that answer would do.", the skill sentence ending "not a gloss of a label and not advice.", the user-guide bullet at the sweep reply, the `_COMMON_PINS` entry "exempt-reply-precedence-for-that-one-reply", and "## [Unreleased]" in CHANGELOG.md.
- `git rev-parse --git-path info/exclude` prints /home/coder/workspaces/IronClaude/.git/info/exclude (the main checkout's file), which confirms the plan's claim that the file is shared by every worktree.
- Dependents no task names: src/superclaude/commands/sweep.md (says the skill adds no recommendation, still true), docs/designs/orchestrator-mode.md (a design addendum about the exception, left as history), docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md (describes the tests, not the style text). None needs an edit.
