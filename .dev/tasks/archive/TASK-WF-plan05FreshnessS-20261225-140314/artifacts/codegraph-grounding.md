# Codegraph grounding

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-25T13:09:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- note: the index holds no shell language (python, yaml, javascript, typescript, liquid, xml only), so the six hook scripts were resolved with Read and Grep (the floor). No codegraph lookup was made for them.

## Resolved symbols

All paths repo-relative; every range was Read on 2026-12-25.

- `src/superclaude/hooks/scripts/freshness-user-prompt.sh` (266 lines): session id read at line 21; turn counter 30-45; last prompt time 48-59; background agents 62-64; count pattern at line 71 (`'^.M| M|^M '`); reminder block 134-192; server test at line 156 (`has("auggie")`); warning text at line 182; length limit `AUGGIE_WARN_MAX_LEN=300` at line 12, short form at line 184.
- `src/superclaude/hooks/scripts/freshness-session-start.sh` (154 lines): session id at line 12; counter seeding 19-22; trim of `reads.jsonl` 31-54 (temporary file made at line 38, before the lock at lines 40-43; `flock -w 5 7 || true` goes on without the lock); memory index 60-68 (`head -n 1` at line 66); last prompt time read at line 77; resume reminder block 132-142; server test at line 135.
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` (141 lines): session id at line 18; tool-call counter 39-55; read lookup 64-71 (compares `.session_id == $s` with the raw id); verdict 77-107.
- `src/superclaude/hooks/scripts/freshness-post-read.sh` (56 lines): session id at line 12; counter and append inside one per-session lock 31-54; append at line 53; no use of `reads.jsonl.lock`.
- `src/superclaude/hooks/scripts/freshness-subagent-stop.sh` (30 lines): session id at line 10; counter file at line 11.
- `src/superclaude/hooks/scripts/auggie-flag-clear.sh` (33 lines): session id at line 15; guards 19-20; delete at line 24-26.
- `src/superclaude/hooks/scripts/freshness-subagent-start.sh:16-18`: the existing unsafe-id check (`""|*[!A-Za-z0-9._-]*` gives `unknown`). Not changed by this plan.
- `docs/testing/release/plugin-drift.md`: prose count at line 7 ("143 twins of which 48 differ"); the list at lines 16-63 (48 paths, sorted).
- `src/superclaude/hooks/hooks.json`: registrations at lines 18, 49, 90, 172, 183, 214. Not changed.

## Dependents

- `tests/skills/test_release_testing_baselines.py:111` (`test_plugin_copy_matches_the_baseline`) fails when a plugin twin differs and is not listed in `docs/testing/release/plugin-drift.md`. The plugin copies of `freshness-subagent-stop.sh` and `auggie-flag-clear.sh` are byte-equal to source today (checked with `cmp`), so both need a list line once the source changes. The other four scripts are already listed (lines 49-51, 53).
- `tests/skills/test_mcp_proxy_names.py:41-52`: a line naming `mcp__auggie__codebase-retrieval` must also name `mcp__litellm__augment_code-augment_code_search`, except in files whose name starts with `freshness-`. Line 68-77: the text `mcp__auggie-mcp__` is allowed only in `hooks.json` and `auggie-flag-clear.sh`.
- `tests/hooks/test_auggie_first.py`, `tests/hooks/test_auggie_flag_clear_mcp_prefix.py` (pins the case body of `auggie-flag-clear.sh` against the `hooks.json` matcher), `tests/hooks/test_freshness_pre_edit_create_case.py`, `tests/hooks/test_freshness_subagent_start_policy.py`: existing tests of these scripts.
- `tests/cli/test_verify_sync_hooks.py` compares source hook scripts with the generated copies and rewrites real repository files while it runs; run alone.
- `tests/unit/test_cli_install.py:119-123, 384-388` lists the script names; no name changes.

## Pre-check (first plan, kept for the record)

- Every file the plan names exists, except the new `tests/hooks/test_freshness_state.py`, which Task 1 creates (confirmed absent: `tests/hooks` holds no file of that name).
- Every line number the plan names was read from the file on 2026-12-25 at base commit 62c0bbaafe507704664a9378c9dea32a19ac94ea.
- Dependents of the touched scripts that no task names: none found beyond the list above. Count: 6 scripts, 1 document, 8 dependent test files, 0 unnamed.

## Regeneration note

This package replaces `TASK-WF-plan05FreshnessS-20261225-130901` after its first review. The readiness check above is the one check of this run; it was not repeated. Further ranges Read on 2026-12-25 for the replacement plan, same base commit:

- `src/superclaude/hooks/scripts/freshness-user-prompt.sh` 8-66 and 132-193: limit 300 at line 12; folders made at lines 13-15; turn counter write at line 43; long warning at line 182, switch at 183, short text at 184; the reminder block already skips a missing and an empty id (lines 134-135).
- `src/superclaude/hooks/scripts/freshness-post-read.sh` 1-56 (whole file).
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` 1-141 (whole file): `logs` folder made at line 10; log row written at lines 112-120; refusal exit at line 138.
- `src/superclaude/hooks/scripts/freshness-subagent-stop.sh` 1-30 and `src/superclaude/hooks/scripts/auggie-flag-clear.sh` 1-33 (whole files).
- `src/superclaude/hooks/scripts/freshness-session-start.sh` 1-68 and 128-154: resume block 132-142, pending file written at line 140.
- `src/superclaude/hooks/hooks.json` 165-180: the recorder's registration with `"timeout": 1` and `"async": true` at lines 173-174.

## Pre-check

- Every file the replacement plan names exists, except the new `tests/hooks/test_freshness_state.py`, which Task 1 creates.
- Every line number the plan names was read from the file on 2026-12-25.
- Dependents of the touched scripts that no task names: `docs/testing/release/G15-freshness-hooks.md` (lines 195 and 285 describe the old warning and server test); it is outside the file list and is recorded in the plan's pull request handoff as a follow-up. Count: 6 scripts, 1 document, 8 dependent test files, 1 unnamed document.
