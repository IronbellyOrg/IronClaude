# Codegraph grounding: TASK-WF-part0102Source-20261226-203139

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-26T20:32Z (status tool; latest file indexed 2026-12-26T20:26:10Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- access: mcp
- tokens: none for the readiness check. The index holds no shell language and no text or Markdown files (languages listed: python, yaml, javascript, typescript, liquid, xml), so the two Bash scripts, the brief template and the two documents were resolved with Read and Grep (the floor); the test files are Python and were read directly.

## Resolved symbols

Stop guard (read again for this run where marked; the other rows were read for the earlier plan of part 02 at the same commit a419ac2aaa, and no file under `src/` or `tests/` has changed since).

| Named by the source | Resolved to | How |
|---|---|---|
| `worker-stop-guard.sh` line 10 | `src/superclaude/hooks/scripts/worker-stop-guard.sh:10`, `# worker-stop-guard-version: 3` | Read (earlier plan) |
| line 131 | `:131`, a stop with the stop hook already active exits 0 before any check | Read (this run) |
| line 177 (the call) | `:177`, `timeout -k 0.5 ... orca "${args[@]}"`, inside `wsg_worker_list` (`:165-198`) | Read (earlier plan) |
| line 203 (program-present check) | `:203`, inside `wsg_resolve_identity` (`:200-238`) | Read (earlier plan) |
| lines 246 to 281 (two blocks per dispatch) | `:246-250` comment, `wsg_reserve` `:255-278` (slots 1 and 2 at `:262-268`, `cap_reached` at `:275-277`, `reserve_failed` at `:258-260` and `:270-272`), call at `:279-281` | Read (this run) |
| lines 303-304 (on path field) | `:303-304` | Read (earlier plan) |
| `tests/hooks/test_worker_stop_guard.py` line 104 | `:104`, pins version 3; script text test `:108-123` | Read (earlier plan) |
| `tests/hooks/test_worker_stop_guard_identity.py` | `ARGS_FIRST` `:33`, `ALL_TOOLS` `:34`, `FAKE` `:36-55`, `_worker` `:58-65`, `_page` `:68-72`, `_run_raw` `:75-133` (fake written at `:96-99` under the name `orca`), `_run` `:136` | Read (this run) |
| `src/superclaude/cli/evidence/cli.py` | `:245` resolves `--out` against the current folder; `:299-301` requires `--kind`, `--out`, `--owner` | Read (earlier plan) |

Part 01 remainder (all read in this run).

| Named by the source | Resolved to | How |
|---|---|---|
| `worker-brief.txt` line 53 | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:53`, the `Report:` line; it holds "none of the words orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline spelled out as names of tools or commands" | Read |
| worktree hook header | `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:4-5`, `:29-33` (line 30: "`orca` (or a path ending in /orca)"), `:35-37` | Read |
| worktree hook program word | `:145`, the scanner already takes `orca` and `orca-ide`; `:349`, `[ "$WORD" = "orca" ] || exit 0` | Read |
| worktree hook refusal text | `:351-357`, five lines; line 352 names only `orca worktree create` | Read |
| worktree hook version line | none (Grep for `version` in the script: no hit) | Grep |
| plugin copy | `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` exists (line 352 equal) | Grep |
| `docs/user-guide/freshness-hooks.md` lines 54-55 | `:54-56`, "blocks `orca worktree create` without `--agent` (exit 2)" | Read |
| design section 5.1, rule Escape | `docs/designs/sc-issue-launch-level-hook.md:178`, starts "**Escape (FR-L-47, FR-L-48).** `orca`: NONE if"; the guard's own case is `orca | orca-ide)` at `src/superclaude/hooks/scripts/launch-level-guard.sh:610` | Read, Grep |

## Dependents

Stop guard: as recorded for the earlier plan.

- Version line: pinned only at `tests/hooks/test_worker_stop_guard.py:104`.
- Plugin copy of the stop guard: none (Glob `plugins/**/worker-stop-guard.sh`: no file, run again at 20:29Z).
- Tests that start the script with a fake `orca` and must keep passing unchanged: `tests/hooks/test_worker_stop_guard_block.py`, `tests/hooks/test_worker_stop_guard_cap.py`, `tests/hooks/test_worker_stop_guard.py` (`orca_on_path` test at `:342-353`, script text test at `:108-123`).
- Documents that name the stop guard and pin nothing this plan changes: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:217`, `docs/designs/worktree-write-boundary.md:61,222`, `docs/developer-guide/technical-architecture.md:87,344`, `docs/testing/release/G16-guard-hooks.md:3,122,127,130`.

Part 01 remainder.

- Refusal text of the worktree hook: pinned word for word by `BLOCK_MESSAGE` at `tests/hooks/test_require_orca_worktree_agent.py:32-39`, compared with `==` in `test_blocked` (`:129-134`), `test_blocked_second_name` (`:250-255`) and `test_first_name_create_before_a_second_name_call_stays_blocked` (`:266-273`). The constant must change with the script.
- Prefix only: `tests/hooks/test_require_orca_worktree_agent_governed.py:55` (`startswith("ORCA WORKTREE BLOCK:")`); `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1049`.
- Plugin copy equal to the source, byte for byte: `tests/cli/test_install_hooks.py:911-919`.
- Old release test records that quote line 352 as it was: `docs/testing/master-51f0c9a1/sysop/E07-orca-worker-hooks.md:97,112` and `docs/testing/v6.4.0/sysop/E07-orca-worker-hooks.md:97,112`. They record past runs, no test reads them, and the source names neither; not changed.
- Brief template: read by `src/superclaude/cli/issue_pipeline/brief.py:41`; tested by `tests/issue_pipeline/test_brief.py` (`TEMPLATE` at `:15`; the `Report:` line tests at `:562-580` check the completion call, not the word list). Grep for the word list ("install_hooks, git, gh") over `src`, `tests`, `plugins`, `scripts` and `docs`: only the template line holds it. `src/superclaude/core/WORKER-CONTRACT.md` section 5 is compared with the brief only for six other line prefixes (`tests/issue_pipeline/test_brief.py:390-415`).
- Documents: no test reads `docs/user-guide/freshness-hooks.md` (Grep over `tests`). `docs/designs/sc-issue-launch-level-hook.md` is read by `tests/hooks/test_launch_level_guard.py:76-77` (section 9 only), `tests/hooks/test_launch_level_guard_l2_tokens.py:197-200` (the `| LL-TAMPER |` row only) and `tests/hooks/test_launch_level_guard_registration.py:38-41` (section 13 only); none reads section 5.1.

## Pre-check

Advisory, read with Read, Grep and Glob (no new readiness check), 2026-12-26.

- Task 1: all seven files exist. `worker-brief.txt:53` holds the word list; the hook lines 4-5, 30, 35-37, 145, 342, 349, 352 hold what the task says (header ends at line 61, scanner heredoc 74 to 340); `BLOCK_MESSAGE` at `tests/hooks/test_require_orca_worktree_agent.py:32-39`; `NONCE`, `GOVERNED_LEVELS` and `brief.GOVERNED_STAGES` are used at `tests/issue_pipeline/test_brief.py:567-570`; `freshness-hooks.md:54-56` and the design line 178 hold the sentences named.
- Task 2: `tests/hooks/test_worker_stop_guard_identity.py` exists; `FAKE` (36-55), `_run_raw` (75-133), `_run`, `ARGS_FIRST`, `ALL_TOOLS`, `OPEN` resolve.
- Task 3: `worker-stop-guard.sh` lines 10, 167-173, 177, 203, 207-237, 246-281, 303-304 hold what the task says (246-281 read again in this run); `tests/hooks/test_worker_stop_guard.py:104` pins version 3.
- Task 4: fake behaviours `sleep`, `sleep_ignore_term`, `exit`, `garbage`, `pages` exist in `FAKE`.
- Task 5: names only package artifacts and the repository's own make targets.
- Dependents no task changes: the two old release test records that quote the former refusal line (listed under Dependents, named in Task 5 as follow-up candidates); the four documents that describe the stop guard. None is read by a test.
- Result: 5 tasks checked, 0 missing files, 0 unresolved symbols, 2 unnamed dependents that quote a changed line (old records, listed as follow-up candidates).
