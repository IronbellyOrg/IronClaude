# Codegraph grounding

## Run state

- index_state: not checked, `graph:unlisted` (the session lists `codegraph_search` and `codegraph_node` only; `codegraph_status` is not listed)
- checked_at: 2026-11-29T00:25:28Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
- projectPath: not used
- access mode: floor (Glob, Grep, Read)
- token: graph:unlisted

## Resolved symbols

The plan is grounded on the floor, as the plan it replaces was (`TASK-WF-designSpec-20261128-231131`, grounding artifact reused where unchanged):

- `.dev/estimation/` does not exist at generation time; P0 creates it.
- `pyproject.toml`: pytest `testpaths = ["tests"]` (line 108) and `requires-python = ">=3.10"` (line 16); tests under `.dev/estimation/tools/` run only by an explicit path, and a pytest run with that path collects them (reviewer check of the pytest source).
- Existing session-log parsers, read as models only: `.dev/tasks/done/TASK-WF-writeTheP0LivePl-20261103-215902/artifacts/lc1-session-analysis-hb.py` and `session-hbcover.py`.
- Claim markers: `src/superclaude/skills/sc-issue-protocol/templates/claim-comment.md:23` (`<!-- sc:issue:claim -->`) and `templates/accuracy-check-comment.md:20` (`<!-- sc:issue:accuracy-check -->`).
- Transcript layout read from the file system: `~/.claude/projects/<encoded cwd>/<session>.jsonl` and, one level deeper, `~/.claude/projects/<encoded cwd>/<session>/subagents/agent-*.jsonl` (the review of the first plan found 50 subagent entries for one session of this worktree).
- `docs/memory/reflect/` holds 18 tracked files; `/sc:reflect` appends to `deviation-patterns-IronClaude.md` there.

## Dependents

P0 changes no existing symbol, file or test. It creates files only under `.dev/estimation/` and this package's `artifacts/`. No caller or dependent of an existing symbol exists to update.

## Pre-check

Run on the floor (Glob, Grep, Read, `test -e`), `graph:unlisted`. Result: 14 tasks checked; 0 missing files.

- Task 9 names `src/superclaude/cli/issue_watch/audit.py`, `cycle.py` and `src/superclaude/pr_submit/models.py`: all exist.
- Task 7 names the two parser files above: both exist.
- Task 11 names `refs/claim.md` Wave 5 step 3 and `refs/chains.md` of the issue protocol skill: both exist.
- Task 12 and Task 14 name `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (sections 3 and 13 exist): exists.
- Task 3 and Task 4 use REST endpoints `issue-field-values`, `pulls/<n>/files` and `pulls/<n>/commits`, read through `gh api ... --method GET`; the first is confirmed as a GET at the start of Task 3.
- No task changes an existing symbol, so no unlisted dependent exists.
