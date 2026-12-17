- Added a short "Updated 2026-12-03" block at the top | review of 753 (relevance: relevant_but_needs_edit)
- Added exact current locations to the "Today" paragraph (collaborators call at line 123, `approvers_file_exists` at line 214) | src/superclaude/cli/issue_watch/generate.py:123, :214 on origin/integration; lines 243-245 re-confirmed
- Stated that 753 is about who counts as an approver and not about the list's location; coordinate with issue 900 on which lands first | issue 900 (open, owner decision 2026-11-26)
- Removed "falls back to the last good list"; the cycle now only skips and records why | 2026-11-24 backlog review comment on 753; the issue's own pick-up note
- Launch account line now requires "not in approval_excluded_ids" and cites R33, R19 and the S17 answer | docs/designs/issue-watcher-setup.md:772; .dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md:348, :396; src/superclaude/cli/issue_watch/cli.py:237-247
- Added scope: Implement re-arm mover check and the issue_pipeline plan-approval reader must share the same membership and exclusion | src/superclaude/cli/issue_watch/cycle.py:1086 (passes self.approvers only); src/superclaude/cli/issue_pipeline/cli.py:516-523, :750; PRs 946 and 938 per review
- Added warning updates to scope (check-config and first_run) | src/superclaude/cli/issue_watch/cli.py:247; src/superclaude/cli/issue_watch/first_run.py:245
- Replaced the bare live-versus-scheduled question with the complete-evidence constraint (admin and maintain, paginated, bounded; current helper is maintain-only, ids only, first 100) | generate.py:123; 2026-11-24 review comment item 3
- Added tests for malformed or multi-page data, existing-config migration, and excluded id still winning | 2026-11-24 review comment item 4
- Added related issues line (900, 722, 775, 698) naming what to coordinate; nothing merged or closed | issue states read 2026-12-03: 900 open, 722 open, 775 open, 698 closed
- Added "Open decisions for the owner" with three questions and answer options | review recommended_action: ask_owner
not applied: the review mentions a 2026-12-01 drop of the second-approver gate (PR 1027) and PR 946 details; I did not verify those PRs' contents directly, so they are not cited as facts beyond the code locations I read (cycle.py:1086 shows the mover check takes approvers only).
not applied: the review's claim that the "Today" paragraph is wrong about the local file; it still describes the code on origin/integration correctly, so it was kept and 900 was added as context only.
open decisions: (1) add the launch account by rule or keep opt-in; (2) does 900 land before 753; (3) live read per cycle or scheduled refresh.
title: keep
