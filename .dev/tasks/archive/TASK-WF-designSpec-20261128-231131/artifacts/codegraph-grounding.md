# Codegraph grounding

## Run state

- index_state: not checked, `graph:unlisted` (the session lists `codegraph_search` and `codegraph_node` only; `codegraph_status` is not listed, and the codegraph server reported a disconnect earlier in the session)
- checked_at: 2026-11-28T23:12:37Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
- projectPath: not used
- access mode: floor (Glob, Grep, Read)
- token: graph:unlisted

## Resolved symbols

The plan is grounded on the floor. Resolved by Glob, Grep and Read at commit 44e877319 (`integration`):

- `.dev/estimation/` does not exist (Glob, `test -e`); `git check-ignore` reports it is not ignored. P0 creates it.
- `pyproject.toml:107-108`: pytest `testpaths = ["tests"]`, so tests placed under `.dev/estimation/tools/` are not collected by `make test` and run only by an explicit path.
- `pyproject.toml:16`: `requires-python = ">=3.10"`.
- Existing session-log parsers, read as models only (not modified): `.dev/tasks/done/TASK-WF-writeTheP0LivePl-20261103-215902/artifacts/lc1-session-analysis-hb.py`, `session-analysis.py`, `session-hbcover.py`.
- Claim markers written by the skill templates: `templates/claim-comment.md:23` (`<!-- sc:issue:claim -->`) and `templates/accuracy-check-comment.md:20` (`<!-- sc:issue:accuracy-check -->`).
- `.dev/issues/*/issue-summary.md`: 25 local files hold 107 lines of the form `- Issue|Type|Complexity|Effort estimate|spec-route:` (Grep count).
- Transcripts: `~/.claude/projects/` holds 155 project folders; a transcript line carries `cwd` and `gitBranch` on some line types (key names read only, no content stored).
- The organisation `IronbellyOrg` lists 50 repositories with `gh repo list` (49 not archived); `IronClaude` is listed as PUBLIC by `gh`, while `CLAUDE.md` calls it a private fork (conflict, see the plan's Constraints).

## Dependents

P0 changes no existing symbol, file or test. It creates files only under `.dev/estimation/`, `.dev/tasks/` (this package) and one evidence folder. No caller or dependent of an existing symbol exists to update. Files that the design later changes (`refs/claim.md`, `templates/issue-summary.md`, `tests/skills/test_issue_protocol.py:895-927`) are P1 and P2 and are outside this plan.

## Pre-check

Run on the floor (Glob, Grep, Read, `test -e`), `graph:unlisted`. Result: 14 tasks checked; 0 missing files.

- Task 9 names `src/superclaude/cli/issue_watch/audit.py`, `src/superclaude/cli/issue_watch/cycle.py` and `src/superclaude/pr_submit/models.py`: all exist (`audit.py` defines `AuditLog` at line 125).
- Task 7 and Task 9 name `.dev/tasks/done/TASK-WF-writeTheP0LivePl-20261103-215902/artifacts/lc1-session-analysis-hb.py` and `session-hbcover.py`: both exist.
- Task 11 names `refs/claim.md` Wave 5 step 3 and `refs/chains.md` of the issue protocol skill: both exist.
- Task 12 reads `.dev/issues/*/scout.md` (45 files) and `.dev/issues/*/issue-summary.md` (25 files) of this checkout: they exist and are local to the checkout.
- Task 14 names `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`: exists.
- Task 3 uses the `orca`-free read paths `gh search issues` and `gh api .../issue-field-values`; the Complexity-field endpoint is present in `refs/labels.md` (written with POST there) and its GET is the first thing Task 3 confirms. Task 9 uses `orca`, which is present on this host.
- No task changes an existing symbol, so no unlisted dependent exists.
