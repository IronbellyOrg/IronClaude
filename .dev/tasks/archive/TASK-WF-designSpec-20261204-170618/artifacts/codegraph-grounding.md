# Codegraph grounding for TASK-WF-designSpec-20261204-170618

## Run state

- index_state: fresh
- checked_at: 2026-12-04T17:07:57Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1168
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1168
- access: mcp (lookup tools listed)
- switch: SUPERCLAUDE_CODEGRAPH_PRIMITIVES unset (not off)
- build running at check time: none (`pgrep -f 'codegraph\.js (init|index)'` printed nothing)
- status answer: 5181 files indexed, "Changes since index: 0 added, 0 modified, 0 removed"
- tokens: none (no `graph:*` degradation)

## Resolved symbols

Resolved by `codegraph_node {file:"scripts/worktree_cleanup.py", symbolsOnly:true}` (definition lines), then confirmed by Grep. Every line below was also read in this session and is unchanged from commit 94f406cbd (`git diff --stat 94f406cbd HEAD` shows no change to `scripts/worktree_cleanup.py` or `tests/worktree_cleanup/`).

| Symbol | Definition line in `scripts/worktree_cleanup.py` |
|---|---|
| `_LOCAL_PATHS_TAIL` | 303 |
| `_WORKTREE_READ_TAILS` | 307 |
| `_CAT_FILE_TAIL` | 324 |
| `_NESTED_PATHS_TAIL` | 338 |
| `_NESTED_READ_TAILS` | 341 |
| `Runner._check_git_save` | 517 (nested-tail branch 541-546) |
| `SECRET_NAME_RE` | 2316 |
| `file_has_secret` | 2403 |
| `first_secret` | 2425 |
| `_URL_CREDENTIAL_PATTERN` and the two compiled forms | 2434-2438 |
| `_scan_stream` | 2446 |
| `_git_object_hit` | 2556 |
| `_unread_git_data` | 2600 |
| `scan_nested_repos` | 2625 |
| `_scan_git_folder` | 2699 |
| `_read` and `_Refuse` | 2889 and 2885 |
| `_read_tracked` | 2904 |
| `_added_text` | 2934 |
| `_object_hit` | 2952 |
| `_new_blob_ids` | 2973 |
| `_staged_binary_hit` | 3000 |
| `_scan_tracked` | 3019 |
| `_local_objects` | 3059 |
| `_read_unshared` | 3155 |

Not found by `codegraph_search` (the twelve new names are free): `_batch_objects`, `_secret_name_part`, `_old_binary_hit`; `_hunk_lines` matches only an unrelated test in `.dev/experiments/`. A Grep over `scripts/`, `tests/` and `src/` for all twelve new names found none.

Test-side symbols resolved by Grep in `tests/` (definition lines): `make_nested` 1102, `scan` 1112, `PATCH_FLAGS` 1622, `TRACKED` 1626, `STAGED` 1627, `raw_git` 1638, `prep` 1645, `local_commit` 1673, `read_work` 1679, `refused` 1683 (all in `tests/worktree_cleanup/test_archive.py`); `git_in` 146 in `tests/worktree_cleanup/conftest.py`; `WORKTREE_READS` 566, `WORKTREE_WITH_INPUT` 591, `NESTED_READS` 600 in `tests/worktree_cleanup/test_runner.py`; `RULES_UNDER_AS` 34 and `COMMAND`, `GUIDE`, `SCRIPT` constants in `tests/commands/test_worktrees_command.py`.

Moved since the design spec: `docs/user-guide/commands.md` gained 9 lines after commit 94f406cbd, so the `--as <label>` row is now line 661 and the eight-rules paragraph is line 664 (the design spec says 654 and 657). Tasks name those two places by their text.

## Dependents

Callers are call sites confirmed by Grep (the graph gives the caller's definition line only). An empty answer is never read as "no callers".

| Changed symbol | Dependents (call sites) |
|---|---|
| `_git_object_hit` | `scan_nested_repos` 2678; `_object_hit` 2965. Impact (depth 2): `_object_hit`, `_staged_binary_hit`, `_bundle_local_commits`, `scan_nested_repos`, `archive_worktree` |
| `_object_hit` | `_staged_binary_hit` 3015; `_bundle_local_commits` 3130 |
| `file_has_secret` | `first_secret` 2428 only; tests `test_archive.py` 488, 491, 505, 546, 763, 769, 1016, 1018, 1020 (all one-argument calls) |
| `first_secret` | `_scan_tracked` 3038; `archive_worktree` 3603 |
| `_scan_stream` | `_scan_git_folder` 2725 only; tests `test_archive.py` 1521, 1524, 1527, 1529 (one-argument calls) |
| `_scan_git_folder` | `scan_nested_repos` 2693 only |
| `_unread_git_data` | `_scan_git_folder` 2727 only |
| `_added_text` | `_scan_tracked` 3029 only; test `test_archive.py` 1863-1865 |
| `_new_blob_ids` | `_staged_binary_hit` 3004 only |
| `_scan_tracked` | `_read_unshared` 3159 only (impact depth 1: `_scan_tracked`, `_read_unshared`) |
| `scan_nested_repos` | `archive_worktree` 3600 only |
| `_LOCAL_PATHS_TAIL` | `_WORKTREE_READ_TAILS` entry 318; `log` read in `_bundle_local_commits` 3125 |
| `_NESTED_READ_TAILS` | `Runner._check_git_save` 541 |

Files that reference any changed name: `scripts/worktree_cleanup.py` and `tests/worktree_cleanup/test_archive.py`, plus `tests/worktree_cleanup/test_runner.py` (shape lists) and `tests/worktree_cleanup/test_verbs.py` (prune spy) for the allowlist and item 9 tasks, and `tests/commands/test_worktrees_command.py` with `docs/user-guide/commands.md` for item 12.

## Pre-check

Advisory; run after the gate passed, with no second readiness check. Read-only: it changes neither `<id>.md` nor `status`.

- Files named by tasks exist: `scripts/worktree_cleanup.py`, `tests/worktree_cleanup/test_archive.py`, `test_runner.py`, `test_verbs.py`, `conftest.py`, `tests/commands/test_worktrees_command.py`, `docs/user-guide/commands.md`, and the source-pointed `.dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/merged-requirements.md`. `src/superclaude/commands/worktrees.md` (the command file named by the test constant `COMMAND`) exists and is deliberately not edited.
- Symbols resolve: every production symbol in the Resolved symbols table; test helpers `prep`, `raw_git`, `refused`, `read_work`, `local_commit`, `make_nested`, `scan`, `git_in`, `Case`, `case.runner.replies`; lists `WORKTREE_READS`, `NESTED_READS`; tests `test_an_object_list_that_cannot_be_read_refuses_the_save` (1479), `test_a_clean_repository_after_gc_commit_graph_and_multi_pack_index_passes` (1289), `test_a_token_only_in_an_unreachable_blob_refuses_the_save` (1211), `test_a_token_in_a_changed_binary_file_is_refused_by_name` (1924), `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` (1841), `test_an_added_line_that_starts_with_plus_plus_is_refused_and_headers_are_not_added_lines` (1852), `test_deleted_and_staged_deleted_binary_files_are_checked_by_name_only` (1910, the `assert read == []` line is 1920), `test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces` (164), `test_the_shared_block_matches_the_script` (171). The twelve new names do not exist yet, as intended.
- Changed since the design: the guide rows moved from lines 654 and 657 to 661 and 664, so Task 13 names them by text; the design's other line numbers still hold.
- Task 13's sentence matches the code it cites: `archive` stops when `d.rule < 6` (4826); under `--as` it stops on a failed process scan (4833-4839) and on a process inside (4840-4848). The existing guide row already names the failed process scan; the new sentence adds the part that was missing from MR.
- Review 1206 Low finding one reproduced before it was planned: the spec's exemption regex refuses `a.b.c.d.e.f.g.h.i.j.test` (ten labels) and a 126-label name; with the repeat widened to `{0,125}` both are exempt, a real host and a second `@` are still refused, and two crafted 200 KB inputs ran in under a millisecond each (not a full worst-case analysis). Finding two follows from the code lines above. The High finding does not reproduce (`re.search` of the cut-tail pattern matches a `DATABASE_URL=postgres://app:` tail).
- Dependents of touched symbols that no task names: none found. Each dependent in the table is covered by a task or is unchanged by design (`_object_hit` and `_staged_binary_hit` are touched by no task; `_bundle_local_commits` only through the changed `_LOCAL_PATHS_TAIL`, Task 10).
- Count: 13 tasks checked, 0 unresolved names, 0 unnamed dependents.
