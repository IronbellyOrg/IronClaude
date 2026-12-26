# Codegraph grounding

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-25T19:08:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- Result of the one check: 6,572 files indexed, 0 added, 0 modified, 0 removed since the index.
- Tokens: none.

## Resolved symbols

Files the source names, confirmed by Read or file listing on 2026-12-25:

- `.dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md` (53 lines; the work order; not part of the change).
- `.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md` (sections 2 and 4: the part table and the issue row `number, title, state, body, url`).
- `.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md` (section 2.4 lines 86 to 96, the quote size rule at line 68, FR-7 at line 243, D2 at lines 324 to 331, NFR-1 at line 287).
- `.dev/eval-workspaces/exp-finding-followups/schema.py`: `ISSUE_FIELDS` (line 10), `FIELDS` (line 34), `make_row(kind, /, **values)` (line 43). Read in full.
- `.dev/eval-workspaces/exp-finding-followups/.gitignore`: one line, `local/`.
- New files, not present today: `.dev/eval-workspaces/exp-finding-followups/issues.py`, `.dev/eval-workspaces/exp-finding-followups/test_issues.py`.

## Dependents

- `schema.make_row` is called by `.dev/eval-workspaces/exp-finding-followups/notes.py:75` and by `test_schema.py` and `test_notes.py` in the same folder (Grep on 2026-12-25). This plan does not change `schema.py`, so no dependent needs an update.
- `issues.py` is new; nothing depends on it yet. Parts 3, 6 and 7 will call it.

## Pre-check

- Tasks checked: 4. Files named that exist today: `schema.py`, `.gitignore`, the sub-issue file and the two specification files. Files named that the plan creates: `issues.py`, `test_issues.py`.
- Symbols that resolve: `schema.make_row` (`schema.py:43`), `ISSUE_FIELDS` (`schema.py:10`).
- Dependents of touched symbols that no task names: 0 (no existing symbol is changed).
- Missing files or unresolved symbols: 0.
