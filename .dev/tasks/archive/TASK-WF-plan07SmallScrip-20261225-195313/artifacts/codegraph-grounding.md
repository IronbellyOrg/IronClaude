# Codegraph grounding: TASK-WF-plan07SmallScrip-20261225-195313

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-25T19:57Z
- worktree_root: the checkout of branch ironbelly/issue-1775
- projectPath: the same checkout root, passed on every call
- access: mcp (`codegraph_status`, `codegraph_search`)
- Note: the three changed files are shell scripts. The index holds python, yaml, javascript, typescript, liquid and xml only, so the scripts were resolved with Grep and Read (the permanent floor). One `codegraph_search` for the Python checker returned no useful row; Grep found it.

## Resolved symbols

| Named in the source | Real location | How |
|---|---|---|
| `sc-recommend-phase0.sh` | `src/superclaude/hooks/scripts/sc-recommend-phase0.sh` (104 lines); header comment lines 10-13; plain-text reminder printed by `cat <<'EOF'` at lines 38-102 | Read |
| `src/superclaude/scripts/ic` | 131 lines; `set -euo pipefail` line 23; `claude_args=()` line 84; the two start lines 128 and 130 use `"${claude_args[@]}"` | Read |
| `ask-format-check.sh` | `src/superclaude/hooks/scripts/ask-format-check.sh` (411 lines); raw filter lines 130-135 (the `*ask*` test is line 132); parsed-text condition lines 269-277 (the inner test is lines 271-274); checker start `ask_run_check` lines 331-363 | Read |
| `tests/skills/test_sc_recommend_routing_contract.py` | exists; reminder tests at lines 365-391 (text) and 394-425 (run) | Read |
| `tests/hooks/test_ask_format_check.py` | exists; harness `run` lines 117-155 with a stand-in `superclaude` (lines 104-113) whose `calls` file shows whether the checker started; `tool_payload` lines 167-173 | Read |
| the Python check behind the hook | `src/superclaude/cli/sweep/ask_format.py`: `read_question_arg` lines 423-445, `check` lines 488-519 (the `bash` branch is lines 495-503) | Grep, Read |

## Dependents

- `src/superclaude/hooks/hooks.json:130` starts `ask-format-check.sh pre-tool` (limit 5 seconds); line 140 starts `sc-recommend-phase0.sh` on the `Skill` matcher (limit 3 seconds); lines 224 and 245 start the ask check for the two stop events. None changes.
- `src/superclaude/cli/ic.py:13-15` starts the `ic` script with `bash`. Not changed.
- `src/superclaude/cli/install_hooks.py:70` and `:102` list the two hook scripts by name only. Not changed.
- `src/superclaude/commands/recommend.md:64` describes the reminder as advisory and fail-open. Stays true.
- Tests that run or read the changed files and are not edited: `tests/cli/test_ic_launcher.py` (runs `ic` with a stand-in `claude`), `tests/hooks/test_ask_format_check_registration.py`, `tests/cli/test_install_hooks.py`, `tests/unit/test_cli_install.py` (names and registration only, no content pin).
- Plugin copies: none (`plugins/**/sc-recommend-phase0.sh`, `plugins/**/ask-format-check.sh`, `plugins/**/ic`: no file).

## Pre-check

Advisory, run with Grep, Glob and Read on 2026-12-25 after the plan was written; no new readiness check.

- Task 1: `tests/skills/test_sc_recommend_routing_contract.py` and `tests/hooks/test_ask_format_check.py` exist; `tests/hooks/test_ic_launcher_args.py` does not exist yet (new file, as planned); the helpers named (`run`, `tool_payload`, `GOOD`, `BAD`, `run_ic`) exist at the cited lines.
- Task 2: `src/superclaude/hooks/scripts/sc-recommend-phase0.sh` exists; lines 10-13, 26-36 and 38-102 hold what the task says; `src/superclaude/hooks/hooks.json:140` is its launch line.
- Task 3: `src/superclaude/scripts/ic` exists; lines 23, 128 and 130 hold what the task says; `src/superclaude/cli/ic.py:13` is its launch line.
- Task 4: `src/superclaude/hooks/scripts/ask-format-check.sh` exists; lines 130-135, 268 and 269-277 hold what the task says; `src/superclaude/hooks/hooks.json:130` is its launch line; `src/superclaude/cli/sweep/ask_format.py:423-445` and `:495-500` hold the cited behaviour.
- Dependents no task edits and that the plan names as must-still-pass: `tests/cli/test_ic_launcher.py`, `tests/hooks/test_ask_format_check_registration.py`, `tests/cli/test_install_hooks.py`, `tests/unit/test_cli_install.py`.
- Dependents no task names: none found. Documents that mention the scripts (`docs/testing/release/G16-guard-hooks.md`, release test records under `docs/testing/`) describe registration and old runs, not the changed behaviour, and are outside the named files.
- Count: 4 tasks checked, 0 missing files (1 planned new file), 0 unresolved symbols, 0 unnamed dependents.
