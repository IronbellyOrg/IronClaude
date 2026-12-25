# Codegraph grounding

## Run state

- index_state: fresh (the one readiness check of this run, made for the first package of the run)
- checked_at: 2026-12-25T02:30:40Z
- worktree_root: the checkout of branch `ironbelly/issue-775`
- projectPath: same as worktree_root
- access mode: MCP tool `codegraph_status`; the lookups below were made with Grep and Read on the named lines (each range was read before it was cited)
- tokens: none
- This package replaces `TASK-WF-issueSummary-20261225-023038` after its first review (regenerate route).

## Resolved symbols

| Symbol or file | Location (read) |
|---|---|
| `unchanged_since` | `src/superclaude/cli/issue_watch/predicates.py:426-448` |
| `ApprovalResult.approval_event_id` | `src/superclaude/cli/issue_watch/predicates.py:198-207` |
| `MarkerEvidence` (`login`, `marker`) | `src/superclaude/cli/issue_watch/predicates.py:168-175` |
| candidate skip site | `src/superclaude/cli/issue_watch/cycle.py:1745-1752` |
| retry re-check site | `src/superclaude/cli/issue_watch/cycle.py:1914-1923`; entry closed at `:2168-2170` |
| `CycleResult` | `src/superclaude/cli/issue_watch/cycle.py:916-927` |
| `_rate_stop` | `src/superclaude/cli/issue_watch/cycle.py:1189-1194` |
| off-switch check before a launch | `src/superclaude/cli/issue_watch/cycle.py:1926-1929` |
| `once_command` | `src/superclaude/cli/issue_watch/cli.py:126-150`; cycle call at `:137` |
| `argv_comments`, `_marker_jq` | `src/superclaude/cli/issue_watch/github.py:336-341`, `:68-72` |
| `advance_marker_comments` | `src/superclaude/cli/issue_watch/github.py:1485-1508` |
| `CallBudget` | `src/superclaude/cli/issue_watch/github.py:698-723` |
| `set_next_permitted`, `Store` protocol | `src/superclaude/cli/issue_watch/record.py:1269`, `:470-485` |
| warning line keys, `REASON_TABLE` | `src/superclaude/cli/issue_watch/audit.py:396-400`, `:28` |
| existing comment write (pattern) | `src/superclaude/cli/issue_pipeline/complete.py:446-457` |
| writer allow-list test | `tests/issue_watch/test_security_invariants.py:1179-1196` |
| runtime command checks | `tests/issue_watch/test_security_invariants.py:292-308`, `:757-771`; `tests/issue_watch/test_no_text.py:157-181` |
| import rules | `tests/issue_watch/test_module_boundaries.py:57-71` (`cycle`), `:105-118` (`cli`) |
| guide wording | `docs/designs/issue-watcher-setup.md:360`, `:575`, `:894`, `:1006`, `:1030-1036` |
| design text | `docs/designs/issue-watcher.md:76`, `:246-257` |
| issue forms | `.github/ISSUE_TEMPLATE/feature_request.yml`, `other.yml`, `bug_report.yml` |

## Dependents

- `unchanged_since` is called at `src/superclaude/cli/issue_watch/cycle.py:1745`, `:1915` and `src/superclaude/cli/issue_pipeline/claim_status.py:173`; the plan leaves all three unchanged.
- `cycle.run_cycle` is called by `src/superclaude/cli/issue_watch/cli.py:137` and `src/superclaude/cli/issue_watch/first_run.py:306`, `:316`, `:330` (dry runs only). Only `once_command` gets the notice step; a new `CycleResult` field with a default keeps the other callers working.
- `once` is run as a child by the dispatcher (`src/superclaude/cli/issue_watch/dispatch.py:333`), which reads the `cycle:`, `exit:` and `launched:` lines; the plan keeps those lines unchanged.
- The reason `edited_after_approval` is named in 11 files under `src/`, `tests/` and `docs/` (32 places); the plan adds reasons and changes none.

## Pre-check

- Every file the tasks name exists, except `src/superclaude/cli/issue_watch/notice.py` and `tests/issue_watch/test_notice.py`, which Task 3 creates.
- Not checked: whether the watcher's GitHub token may post comments; whether `github.py` exposes its rate-limit classification of a REST reply (Task 3 says what to do when it does not).
