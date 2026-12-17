# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

- Assumption: the description's "To Review" means the same Project Status as "In Review".
- Assumption: the existing tasklist must be available to the worktree agent; missing or ambiguous tasklists should stop rather than be selected arbitrarily.
- Assumption: the existing governed-level gate remains in force until separately authorized (`src/superclaude/cli/issue_watch/launch.py:48`).
- Assumption: automated tests use mocked Project updates and agent calls instead of modifying a live issue.
- The current watcher accepts only four statuses and its closed launch pattern excludes implement (`src/superclaude/cli/issue_watch/predicates.py:300`, `src/superclaude/cli/issue_watch/launch.py:33`).
- Claim's stage-specific commands do not run implementation; it posts comments and launches but does not specify a status move for every stage (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:80`, `:86`, `:94`).
- Coordinator plan approval mirrors label and Status; completion uses the worker contract or result file and moves successful outcomes to In review, leaving unsuccessful outcomes unchanged (`src/superclaude/core/WORKER-CONTRACT.md:300`, `:302`; `src/superclaude/cli/issue_pipeline/complete.py:51`).
- Current completion maps all four supported starting statuses directly to In review (`src/superclaude/cli/issue_pipeline/complete.py:53`); Project writes are coordinator-owned (`docs/designs/issue-watcher-status-pipelines.md:71`).
- Claim stage and pipeline flags and worktree plan boundary are affected (`src/superclaude/commands/issue.md:43`, `src/superclaude/skills/sc-issue-protocol/refs/claim.md:82`).
- Preserve the existing approval, assignment, label, coordinator-write and user-move safeguards (`src/superclaude/cli/issue_watch/predicates.py:171`, `:220`; `src/superclaude/cli/issue_pipeline/complete.py:406`; `src/superclaude/core/WORKER-CONTRACT.md:303`).
- Related possible duplicates #772, #770, #771, #773, #761, #717, #777, #733, #789 and #788 are from `scout.md:37`.
- Priority Medium follows the planned-feature rule (`~/.claude/skills/sc-issue-protocol/refs/create.md:79`).
- The proposed ordered workflow, affected tests and full regression gate are based on the codebase pass and `~/.claude/skills/sc-issue-protocol/refs/create.md:68`.
- Quick pass used Glob, Grep and Read; codegraph status was fresh at 2026-11-26T17:08:18Z, but its lookup MCP tools and Auggie were unavailable; no runtime verification was performed.

## Contradictions

- None
