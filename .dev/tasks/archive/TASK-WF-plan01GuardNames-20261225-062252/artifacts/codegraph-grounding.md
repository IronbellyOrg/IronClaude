# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-25T06:22:52Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- access: mcp
- Note: the index holds Python, YAML and a few other languages; shell scripts and Markdown are not indexed, so every script and document fact below comes from Grep and Read (the floor). Token for those lookups: graph:empty.

## Resolved symbols

- `GUARD_VERSION_LINE`: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`, value `# launch-level-guard-version: 6` (codegraph_search, then Grep); used at lines 1169 and 1170 of the same file.
- `src/superclaude/hooks/scripts/launch-level-guard.sh`: line 10 version line; line 600 case label `orca)`; line 645 `LL_RE_CALL` with the literal `orca`; line 650 reads `BASH_REMATCH[3]` (Read 592-657).
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: line 145 `b == "orca" || b ~ /^\$/`; header lines 4, 30, 35, 37, 45 and 92 state the rule; refusal text at lines 352-353 (Read 136-153, Grep).
- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:53`: the sentence "none of the words orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline spelled out as names of tools or commands" (Read).
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:52`: holds a different sentence, about the words close, fix and resolve with an issue number. It has no sentence of forbidden tool words (Grep for `tmux` under the templates and core folders finds only `worker-brief.txt`). The source's claim about this file is wrong.
- Plugin copies that exist: `plugins/superclaude/hooks/scripts/launch-level-guard.sh` and `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh`. No plugin copy of `worker-brief.txt`, `launch-prompt.md` or `orca_worktree.py` exists (Glob).

## Dependents

- Tests that pin the guard version line: `tests/hooks/test_launch_level_guard.py:267` and `:4927-4935` (the second also requires the plugin copy to equal the source); `tests/skills/test_issue_orca_worktree.py:1491`, `:2312-2338` and `:2496`.
- Tests of the worker message form: `tests/hooks/test_launch_level_guard_worker.py` (constants `HEARTBEAT` and `ASK` at lines 33-39; allowed list at lines 61-78; refused list from line 109).
- Tests of the worktree hook: `tests/hooks/test_require_orca_worktree_agent.py` (`BLOCKED` at line 57, `ALLOWED` at line 101, `test_blocked` compares stderr with `BLOCK_MESSAGE` exactly).
- Tests that name the worker brief: `tests/issue_pipeline/test_brief.py`. A search of `tests` for the phrases "none of the words orca" and "spelled out as names" finds nothing, so no test pins the sentence itself.
- Documents: `docs/user-guide/freshness-hooks.md:54-55`; `docs/designs/sc-issue-launch-level-hook.md` (the Escape rule at line 178); `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (version rows at lines 208 and 230).
- Historical records that name version 6 and stay as they are: `docs/testing/v6.4.0/sysop/E06-launch-level-guard.md`, `docs/testing/v6.4.0/sysop/E18-staging-parity.md`, `docs/testing/master-51f0c9a1/sysop/E06-launch-level-guard.md`, `docs/designs/peer-coordinator-hook-feasibility-check.md`.

## Pre-check

- Files named by the six tasks: 14 delivery files, all found by Grep, Glob or Read in this run (the two guard scripts, their two plugin copies, `orca_worktree.py`, `worker-brief.txt`, five test files, three documents). `tests/hooks/test_launch_level_guard_l2_tokens.py` and `tests/skills/test_release_testing_baselines.py` are named from the requirements file and were not opened in this run.
- Symbols: `GUARD_VERSION_LINE` resolves (one definition). Shell lines 10, 600, 645 and 650 of the guard and line 145 of the worktree hook were Read today.
- Dependents no task names: none found. The four historical documents that name version 6 are listed under Constraints as left unchanged.
- Not confirmed: whether a test compares the worktree hook with its plugin copy outside `tests/cli/test_install_hooks.py`; Task 2 and Task 4 allow for either case.
- Count: 6 tasks checked, 0 missing files, 2 files named but not opened.
