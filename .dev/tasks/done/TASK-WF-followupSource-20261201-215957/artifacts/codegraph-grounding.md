# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-01T21:59:57Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921
- tokens: none. The index holds python, yaml, javascript and typescript files; every file this plan edits except the three test files is Markdown, so symbol lookups add nothing there and Grep/Read are the evidence.

## Resolved symbols

- src/superclaude/core/ISSUE-TIERS.md: Breadth row line 12, "Size anchors:" line 19, "How to use the template" paragraph line 36 (Read).
- src/superclaude/core/CLAUDE.md: rule 10 on line 43 (Read).
- src/superclaude/core/ISSUE-FULL.md: guardrails paragraph line 118; layered definition of done lines 229 to 234 (Read).
- src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md line 93 and issue-bug-simple.md line 63: the Commands line (Grep).
- tests/cli/test_issue_body_templates.py: test_tiers_file_keeps_the_breadth_coupling_and_full_posting_rules (line 239), test_claude_md_has_exactly_one_issue_rule_line (line 256), pins at lines 253 and 263.
- tests/skills/test_issue_protocol.py: test_bug_fix_approach_starts_with_troubleshoot_and_uses_real_flags (line 889), plan_block helpers (lines 857 to 868).

## Dependents

- The two bug templates must stay byte-identical inside the plan block (test_plan_block_is_identical_in_each_pair_and_across_all_four, line 871); the shared-lines check skips lines that start with "Commands, in order:".
- No other file under src/, docs/, plugins/ or tests/ contains the old Commands line (Grep).
- The only `gh issue create` or `gh issue comment` text in src/superclaude/core is rule 10 and the ISSUE-TIERS.md paragraph (Grep).
- The only `make sync-dev`, `make verify-sync` and `make lint` text in the ISSUE-*.md core files is in ISSUE-FULL.md lines 118, 231 and 233 (Grep).

## Pre-check

5 tasks checked by Read and Grep (floor; the files are Markdown): every named file exists; the lines named (ISSUE-TIERS.md 12, 19, 36; CLAUDE.md 43; ISSUE-FULL.md 118, 229 to 234; bug templates 93 and 63) hold the text the tasks replace; the named tests exist at the named lines. No dependent of the touched text is unnamed by a task: the only other tests that read these files are in tests/commands/test_issue_command.py (rule-10 sentence, unaffected) and tests/docs (run in Task 5).
