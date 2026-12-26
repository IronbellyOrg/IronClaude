# Codegraph grounding

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-26T01:04:33Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1459
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1459
- access: mcp
- tokens: none

## Resolved symbols

All read in full with Read in this run.

- `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`: `clean` (line 129), `index_line` (line 142), `write_parts` (line 151), constants `PART_SIZE`, `SUMMARY_CHARS`, `MAX_NAMES` (lines 42-44).
- `src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py`: `_PICK` (line 38), `part_numbers` (line 42), `reply_problems` (line 52), `build` (line 110), `main` (line 148).
- `src/superclaude/agents/issue-judge-t2.md`: tools line 5, model pin line 6, screen job line 25.
- `src/superclaude/skills/sc-issue-protocol/refs/create.md`: Wave 1a, lines 26-30.
- `tests/skills/test_issue_fetch_candidates.py`: `_load` helper (lines 24-28), the pattern the new format test reuses.
- Installed and project agent copies exist: `~/.claude/agents/issue-judge-t2.md`, `.claude/agents/issue-judge-t2.md`.

## Dependents

The plan changes none of the symbols above; it only calls them. Recorded for completeness.

- `index_line` callers (codegraph, 3 shown / 3 total, resolution: def-line): `write_parts` in `fetch_candidates.py:151`; `entry_text` in `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:165`; `jev_trial.py` via import. None is edited.

## Pre-check

- Tasks 1 to 5: every existing file a task names exists (Read or `ls` in this run): `fetch_candidates.py`, `build_shortlist.py`, `refs/create.md`, `tests/skills/test_issue_fetch_candidates.py`, `jev_trial.py`, and the three copies of `issue-judge-t2.md`. Symbols `clean`, `index_line`, `write_parts`, `_PICK`, `_load` resolve at the cited lines; `entry_text` calls `index_line` at `jev_trial.py:167` (call-site-verified).
- New paths (`.dev/eval-workspaces/screen-injection-1459/`, `tests/skills/test_screen_injection_fixture.py`) do not exist yet and collide with nothing; `git check-ignore` matches none of them.
- Dependents of touched symbols that no task names: none, because no existing symbol is edited.
- Count: 5 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.

## Regeneration (second plan, 2026-12-26)

- This package replaces `TASK-WF-issueSummary-20261226-010334` (regenerate route). The run state above is the one readiness check of this run, copied; no second check was made.
- Added symbols read with Read or Grep for the second plan: `reply_problems` in `build_shortlist.py` (lines 52-67: empty reply, the single `None`, a refused line, an out-of-part number); `refs/create.md` line 3 (draft folder name), line 22 (the rule that no model holding a shell reads raw issue text), line 30 (Wave 1a).
- Pre-check of the second plan: 5 tasks checked, 0 missing existing files, 0 unresolved symbols, 0 unnamed dependents (no existing symbol is edited). New paths (`.dev/eval-workspaces/screen-injection-1459/`, `tests/skills/test_screen_injection_fixture.py`) do not exist yet.
