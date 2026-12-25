# Codegraph grounding

## Run state

- index_state: stale
- access: mcp (lookup tools listed, not used)
- checked_at: 2026-12-25T13:00:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- token: graph:stale (the status answer lists pending files after the branch moved to the merge commit 5df8d8cba, and says the change count could not be measured)
- Every lookup below was done with Grep and Read (the floor).

## Resolved symbols

All in `src/superclaude/skills/ccsession-tag/session_keep.py` unless another file is named. Line numbers read at commit 5df8d8cba.

| Symbol | Line | What it is |
|---|---|---|
| `class Transcripts(dict)` | 397 | copies by session id, with `complete` |
| `transcripts(projects_dir)` | 404 | the inventory; skips hidden, linked and non-folder entries at lines 414-419 |
| `copies_of(projects_dir, session)` | 441 | the copies of one session now; skips hidden and linked entries at line 451 |
| `has_conversation(projects_dir, session)` | 466 | skips hidden and linked entries at line 471 |
| `class Pruned` | 524 | the result; `scan_incomplete` at 534, `deleted` at 539, property `total_size` at 543 |
| `plan(...)` | 598 | sets `scan_incomplete` at line 631 from `copies.complete` and `all_names.complete` |
| `prune_one(...)` | 757 | second look with `copies_of` at lines 766-769 |
| `apply_plan(...)` | 829 | `result.deleted += 1` at line 853 |
| `print_prune(...)` | 962 | size at line 997, incomplete message at lines 1002-1006 |
| `confirm_delete(...)` | question text with the planned total at line 1077 |
| `print_done(...)` | 1208 | size at line 1215 |
| `main(...)` | passes `os.environ.get("CLAUDE_SESSION_ID", "")` to `plan` at line 1188 |
| `src/superclaude/skills/ccsession-tag/hooks/session-start.sh` | 30 | `echo "CLAUDE_SESSION_ID=$SESSION_ID" >> "$CLAUDE_ENV_FILE"` |
| `src/superclaude/skills/ccsession-tag/README.md` | 320-326 | the `--prune` bullet; line 326 names `CLAUDE_SESSION_ID` |
| `tests/unit/test_session_keep.py` | 1327 lines | helpers `sid` 39, `snapshot` 43, `save` 60, `mark` 69, `make` 387, `orca_dir` 422, `run` 434; fixture `projects` 81; autouse fixture `_isolated_settings` 367 |

## Dependents

Found with Grep over `src/` and `tests/` (word-boundary patterns), each call site read.

- `transcripts(`: one caller, `plan` at line 625.
- `copies_of(`: one caller, `prune_one` at line 766.
- `has_conversation(`: three call sites, all in `apply_plan` (lines 860, 884, 903).
- `total_size`: three readers: `print_prune` line 997, `confirm_delete` line 1077 (stays the planned total), `print_done` line 1215.
- `result.deleted`: `print_prune` line 990, `print_done` lines 1213-1214.
- Text checked by tests: "could not be read" in `tests/unit/test_session_keep.py` lines 1019 and 1066; "Deleted 2 agent sessions" lines 1205 and 1254; "Deleted 0 agent sessions" line 1275; "Deleted 1 agent session " in `tests/unit/test_ccsession_tag.py` lines 7237 and 7481, "Deleted 0 agent sessions" line 7245. None of them checks the size in brackets.
- The line `CLAUDE_SESSION_ID=` written by the hook: no test and no source file reads that literal line (Grep over `src/` and `tests/`). The variable is read by `session_keep.py` line 1188 and named in `README.md`.
- `session-start.sh` has no second tracked copy (`git ls-files` lists it once).

## Pre-check

Done with Grep and Read at 2026-12-25 (no new readiness check; `graph:stale`).

- Files named by the tasks: 4 of 4 exist (`session_keep.py`, `hooks/session-start.sh`, `README.md` under `src/superclaude/skills/ccsession-tag/`, and `tests/unit/test_session_keep.py`).
- Symbols named by the tasks: all resolve at the cited lines (re-read with Grep after the plan was written: `Transcripts` 397, `transcripts` 404, `copies_of` 441, `has_conversation` 466, `Pruned` 524, `plan` 598 with line 631, `prune_one` 757, `apply_plan` 829 with line 853, `print_prune` 962 with lines 997 and 1004, `confirm_delete` 1050 with line 1077, `main` 1128 with line 1188, `print_done` 1208 with line 1215; hook line 30; test helpers at lines 39, 43, 60, 69, 81, 387, 422, 434).
- Dependents named by the tasks: all real (see `## Dependents`).
- Dependents of the touched symbols that no task names: 0. `tests/unit/test_ccsession_tag.py` is named by Task 3 only as a test to run, not to change.
- Gate (schema-min): passed. No checkbox or numbered line, no template comment, 4 tasks each with acceptance criteria, 3 tasks with a `Start state:` bullet (Task 1 adds tests only), `source.md` holds no criteria block and no launch contexts block, and the source's folder holds no `merged-requirements.md`.
