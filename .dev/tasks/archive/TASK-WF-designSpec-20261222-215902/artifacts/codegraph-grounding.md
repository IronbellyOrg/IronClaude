# Codegraph grounding for TASK-WF-designSpec-20261222-215902

This package is the regeneration (Wave 4R route `regenerate`) of the package `TASK-WF-designSpec-20261222-210028`, made in the same run: the readiness check and the lookups below were done once for that first package and are reused, not repeated, and the files they name were not changed in between (the worktree holds no change to `src/` or `tests/`).

## Run state

- index_state: fresh
- checked_at: 2026-12-22T21:02:10Z (the status answer: "Changes since index: 0 added, 0 modified, 0 removed"; 5817 files, 74420 nodes)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1456
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1456
- access: mcp (lookup tools listed)
- tokens: none for the Python files; `graph:empty` for the shell file `settle.sh`, the Markdown skill files and the tests, which the graph does not index (Python, JavaScript, TypeScript, YAML, XML and Liquid only), so those were read with Read and Grep

## Resolved symbols

| Name the source uses | Resolved to | How |
|---|---|---|
| `issue_criteria.py` (`cmd_append`, `find_blocks`, `check_block`, `_atomic_write`, `_OPEN_PREFIX`, `build_parser`, `main`) | `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` lines 554, 345, 385, 464, 67, 605, 655 | `codegraph_node` file outline and bodies |
| `_place_block` | `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1313` | `codegraph_node` body |
| `origin_repo.py` (`parse_origin_url`, `read_origin`) | `src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py:86`, `:156` | `codegraph_node` outline |
| `fetch_candidates.py` (`run_gh`, `read_issues`, `GH_TIMEOUT`) | `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:65`, `:87`, `:45` | `codegraph_node` outline |
| `find_related_comment.py` (`MARKER`, `matching_id`, `read_comments`) | `src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py:32`, `:55`, `:69` | `codegraph_node` outline |
| `comment_scan.py` (`kinds_found`) | `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:36` | `codegraph_node` outline |
| `settle.sh` functions `cmd_audit`, `issue_out`, `scan_marker`, `reopen_guard`, `load_pr`, `verdict_load`, `text_refused`, `cmd_evidence`, dispatcher | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` lines 901, 263, 383, 418, 807, 597, 179, 974, 1538 to 1543 | Grep and Read (shell is not indexed) |
| `precedent_lookup.py`, `precedent` subcommand, `templates/precedent-note.md`, `templates/precedent.md` | do not exist yet (new files), checked by `ls` of both skills | Glob |

## Dependents

- `reopen_guard` (`settle.sh:418`): called once, from `cmd_issue` at line 875. `scan_marker` (`:383`) is called at 727 (`post_note`), 788 (`write_not_done`) and 870 (`cmd_issue`). `text_refused` (`:179`) is called at 606 (`verdict_load`) and 772 (`write_done`). `verdict_load` (`:597`) is called at 881 (`cmd_issue`) and 939 (`cmd_audit`). `load_pr` (`:807`) is called at 854 (`cmd_issue`) and 928 (`cmd_audit`). Any change to these must leave every one of those call sites byte-identical in output; the closeout tests that cover them are in `tests/skills/test_closeout_protocol.py`.
- The closeout Will Do and Will Not Do bullets are compared by `tests/commands/test_closeout_command.py:139-148`; `closeout.md` length by `:112-116`; the plugin copy by `:159` (`test_closeout_plugin_mirror_is_a_byte_copy_of_src`).
- The sc-issue-protocol scripts are standalone (no sibling imports, checked by Grep for `import issue_criteria|origin_repo|...`). Tests load a script by path with `importlib.util.spec_from_file_location` (`tests/skills/test_issue_criteria.py:47`). The Files table of `src/superclaude/skills/sc-issue-protocol/SKILL.md` (rows at lines 35 to 47) is pinned by `tests/skills/test_issue_protocol.py` rows such as lines 256 and 760 (`| \`scripts/<name>.py\` |`), and 13 test files name `estimate_lookup.py` or `issue_criteria.py`.
- The create flag columns (`refs/create.md` 49 to 54) and the every-depth rule (`refs/create.md` Waves 1a and 1b) are pinned at `tests/skills/test_issue_protocol.py:2163-2201`.

## Pre-check

Run after the plan passed the gate (read-only; Glob, Grep, Read and `ls`, no new readiness check).

- Existing files named by the 14 tasks: 20 of 20 exist (closeout skill, refs, templates, `PROVENANCE.md`, `closeout.md`, issue skill `SKILL.md`, `create.md`, `claim.md`, three scripts, five test files, plugin `closeout.md`).
- New files named by the tasks and free today: `src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md`, `src/superclaude/skills/sc-issue-protocol/templates/precedent.md`, `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py`, `tests/skills/test_issue_precedent.py`.
- Symbols and lines the tasks cite: `reopen_guard` (418), `cmd_issue` call (875), `load_pr` (807, callers 854 and 928), `verdict_load` (597, callers 881 and 939), `text_refused` (179, callers 606 and 772), `scan_marker` (383, callers 727, 788, 870), `cmd_audit` argument loop (901 to 920), dispatcher (1538 to 1543), `FAKE_GH` (`tests/skills/test_closeout_protocol.py:65`), `make build-plugin` target (present in the Makefile), plugin closeout skill folder present.
- Dependents of the touched symbols that no task names: none found beyond those listed under Dependents; `tests/skills/test_issue_template_consistency.py` (3 references to the issue scripts) is the one test file that may need the new template or script row, and Task 12 and Task 13 name the Files-table pin tests that it shares.
- Test pins the regenerated tasks name, re-read in the review of the first plan: `tests/skills/test_closeout_protocol.py:3904` (12 files, raised to 13 by Task 2), `:3919` and `:3928-3929` (the `why=` token tests Task 4 edits), `:4146-4167` (24 PROVENANCE rows, which Task 4 leaves alone by using section 4), `:5850-5856` (the `terminal` rows with their own first-column word).
- Checked read-only for the regeneration: a real `gh pr view <N> --json files` read carries `changeType` per file (Task 2 uses `DELETED`), and `src/superclaude/skills/sc-issue-protocol/refs/create.md` lines 49 to 54 give exactly one chooser spawn in the "a flag missing" column at each of the three depths (Task 12).
- Not confirmed by this pre-check and left to the executing tasks: that `evidence.md` modification time can be compared with `mergedAt` in the fake `gh` harness (Task 2), and the scan time of the real repository (Task 7).
