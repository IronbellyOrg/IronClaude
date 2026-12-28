# Grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-27T23:55:35Z
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1774
- access: mcp
- The changed files are shell scripts and Markdown, which the graph does not index, so Grep and Read serve every lookup.

## Resolved symbols

- Fallback line `gh repo view --json nameWithOwner`: poll-augment-review.sh:22, poll-ci-checks.sh:48, reply-resolve-thread.sh:57, retrigger-review.sh:50, set-draft-state.sh:78.
- Base fetch: probe-merge.sh:140 (branch name checks at lines 123 to 125).
- Reply post and resolve: reply-resolve-thread.sh:124 to 149; thread query at lines 72 to 96.
- Line citations: refs/troubleshoot-dispatch.md lines 18, 22, 47 and 55.

## Dependents

- reply-resolve-thread.sh: tests/pr_submit/test_cosmos_poll.py, test_codex_reviews.py, test_static_grep.py; refs/thread-reply.md.
- probe-merge.sh: tests/pr_submit/test_conflict_scripts.py, test_conflict_sync_protocol.py, test_worktree_protocol.py.
- Fallback text: tests/pr_submit/test_static_grep.py (lines 34 to 180 and 509 to 640), tests/skills/test_worker_contract.py (near line 3500), SKILL.md Wave 0 bullet. Harmless stubs that still answer `repo view`: test_conflict_e2e.py, test_set_draft_state.py.
- Note: refs/severity-routing.md also cites `SKILL.md:131` and `escalation-rubric.md:60-61`. C-0943 names only troubleshoot-dispatch.md, so this is a known note, not part of the plan.

## Pre-check

- Files and test files named by the three tasks exist.
- Added by review 1: tests/pr_submit/test_conflict_e2e.py (check_evidence near line 342, allowed prefix at line 182) and test_static_grep.py (guard at line 37).
