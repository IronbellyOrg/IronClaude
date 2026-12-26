# Codegraph grounding

## Run state

- index_state: stale (the status call of 2026-12-26T08:47Z listed files pending sync and could not measure the changes since the index)
- access: mcp
- checked_at: 2026-12-26T08:47:40Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- token: graph:stale (no codegraph lookup this run; Grep, Glob and Read were used)
- This package is the regenerated plan of the same run as package TASK-WF-issue1674Parts03-20261226-084736; the one readiness check of the run is the one above and was not repeated.

## Resolved symbols

Read directly (Read tool) on 2026-12-26:

- `.dev/eval-workspaces/exp-finding-followups/schema.py`: `FINDING_FIELDS`, `ANSWER_FIELDS`, `DRAFT_FIELDS`, `make_row(kind, /, **values)` (lines 6 to 55).
- `.dev/eval-workspaces/exp-finding-followups/notes.py`: `POOL_COMMIT` (16), `_cite(text)` (37; it returns the first word of the form path:number, so calling it on one word says whether that word is a citation word), `_git(repo, *args)` (86), `_tree(repo, commit)` (96), `read_notes(repo, commit, path)` (112), `landing_commit` (117), `resolve_path(repo, commit, package, path_raw, landing)` (139), `load_findings(repo, commit)` (165).
- `.dev/eval-workspaces/exp-finding-followups/issues.py`: `words(text)` (76), `shortlist(finding, issues)` (91), `quote_ok(quote, issue)` (107).
- `.dev/eval-workspaces/exp-finding-followups/test_notes.py`: made-up repository helpers `git(repo, *args, when=T0)` (167), `save(repo, files, when=T0)` (182), fixture `repo` (202).
- `src/superclaude/cli/evidence/secrets.py`: `redact(text: str) -> str` (238).
- `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py`: `--file` (177); exit 2 unreadable (183), exit 0 clean (187), exit 1 secret-like text (189); prints the kinds and never the text (docstring lines 4 to 8).

Not present yet (created by this plan): `answer.py`, `test_answer.py`, `prompts/answer.md`, `drafts.py`, `test_drafts.py`, `pass-rule.json`.

## Dependents

- No existing symbol is changed. `schema.py`, `notes.py` and `issues.py` are only called.
- Grep for `import answer`, `import drafts` and `pass-rule.json` under `.dev/eval-workspaces/exp-finding-followups/`: no hit, so no existing file depends on the new ones.

## Pre-check

Checked with Glob, Grep and Read on 2026-12-26 (no new readiness check):

- Files the tasks name that must exist: the two part files under `.dev/issues/1674/sub-issues/`, `schema.py`, `notes.py`, `issues.py`, `test_notes.py` in the experiment folder, `src/superclaude/cli/evidence/secrets.py`, `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py`: all present.
- Symbols the tasks call: `notes._git`, `notes._cite`, `notes.resolve_path`, `issues.shortlist`, `issues.quote_ok`, `issues.words`, `schema.make_row`, `redact`, the helpers `git` and `save` of `test_notes.py`: all resolve at the lines listed above.
- Files the tasks create: none exists yet (6 files).
- Dependents of touched symbols that no task names: none, because no existing symbol is changed.
- Count: 7 tasks, 8 existing files named, 10 symbols resolved, 0 missing.
