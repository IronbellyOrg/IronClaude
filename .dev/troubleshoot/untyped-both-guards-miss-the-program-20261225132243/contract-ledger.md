# Contract ledger (hardening check HC2)

Contract under change: "which base name of a command word counts as the Orca program", and the version number that tells an installed launch guard from the current one.

Status: PASS. Every live consumer found is classified; the sibling evaluators were swept.

| # | contract_token | role | component_path | discovery_method | classification |
|---|---|---|---|---|---|
| 1 | program name in the word classifier | evaluator | `src/superclaude/hooks/scripts/launch-level-guard.sh:600` (label `orca)`) | exact grep and read (producers.md, P1) | classified: changes (label gains the second name) |
| 2 | send or ask flag | producer | `src/superclaude/hooks/scripts/launch-level-guard.sh:628` | read | classified: changes (also records which name was seen) |
| 3 | program name in the raw send or ask pattern | evaluator | `src/superclaude/hooks/scripts/launch-level-guard.sh:645` | exact grep and read (producers.md, P2) | classified: changes (name comes from a variable) |
| 4 | refusal class list | consumer | `src/superclaude/hooks/scripts/launch-level-guard.sh:678` (append) and `:514` (the one assignment) | read | classified: unchanged; classes are only appended |
| 5 | program name in the worktree scanner | evaluator | `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145` | exact grep and read (producers.md, P3) | classified: changes (second name starts a collection when none is pending) |
| 6 | printed word | producer | `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:102` | read | classified: unchanged (still prints the first name) |
| 7 | printed word | consumer | `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:349` | read | classified: unchanged |
| 8 | both scripts, plugin copies | duplicate evaluator | `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` | file search (Glob) and `cmp` (exit 0 for each today) | classified: must change in the same commit; equality is tested (`tests/hooks/test_launch_level_guard.py:4929`, `tests/cli/test_install_hooks.py:1204`) |
| 9 | both scripts, development mirror | duplicate evaluator | `.claude/hooks/launch-level-guard.sh`, `.claude/hooks/require-orca-worktree-agent.sh` | file search | classified: output of `make sync-dev`, ignored by git, never staged; refreshed by `make sync-dev`, checked by `make verify-sync` |
| 10 | both scripts, installed copies | runtime evaluator | `~/.claude/hooks/launch-level-guard.sh`, `~/.claude/hooks/require-orca-worktree-agent.sh` (named by `src/superclaude/hooks/hooks.json:67`, `:110`, `:150`; installed by `src/superclaude/cli/install_hooks.py:80`, `:88`) | exact grep | classified: the copies that sessions actually run; they change only when `superclaude install --force` runs on each machine. The installed launch guard here reads version 6 |
| 11 | both scripts, packaged copies in the virtual environment | dead/legacy for this contract | `.venv/lib/python3.11/site-packages/superclaude/_src/...` and `_plugins/...` | file search | dead/legacy_with_proof: `hooks.json` names only `~/.claude/hooks/...`; nothing runs a guard from the virtual environment; it is a build copy of the same source |
| 12 | launch guard version number | producer | `src/superclaude/hooks/scripts/launch-level-guard.sh:10` | read | classified: 6 becomes 7 |
| 13 | launch guard version number | consumer | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` (constant), read at `:1169-1171` | exact grep and read (Wave 3) | classified: must change with row 12, or a claim refuses the new guard or accepts the old one |
| 14 | version number in tests | consumer | `tests/hooks/test_launch_level_guard.py:267`, `:4930`, `:4931`; `tests/skills/test_issue_orca_worktree.py:1491`, `:2314-2338`, `:2496` | exact grep (quality lens) | classified: pins move with row 12 |
| 15 | version number in documents | consumer (human) | `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230`, `docs/developer-guide/branch-protection.md:133`, `docs/developer-guide/release-pipeline.md:56`, `docs/user-guide/freshness-hooks.md:62` | exact grep (root-cause lens) | classified: text follows row 12 |
| 16 | program names in the run-ledger hook | sibling evaluator | `src/superclaude/hooks/scripts/run-ledger-record.sh:37` (`orca_names='orca|orca-ide'`, plus the name in `ORCA_CLI_COMMAND` at `:40`) | exact grep over `src/superclaude/hooks` | classified: no change. It already knows both names, it only records and never refuses (`:12`) |
| 17 | program name in the stop hook | sibling caller, not an evaluator | `src/superclaude/hooks/scripts/worker-stop-guard.sh:177`, `:203`, `:304` | exact grep | classified: no change. It runs the program under the first name; it does not judge other commands |
| 18 | program name in the pre-push hook | not a consumer | `src/superclaude/hooks/scripts/launch-level-pre-push.sh:631` | exact grep | classified: a comment only |
| 19 | worktree refusal text | consumer (human) | `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:351-357`, pinned by `tests/hooks/test_require_orca_worktree_agent.py:133` | read | classified: unchanged by decision of the coordinator; whether it should name the second name is a follow-up question |

Count check: the exact search for the program name under `src/superclaude/hooks` returns six files (hooks.json, the two guards, launch-level-pre-push.sh, run-ledger-record.sh, worker-stop-guard.sh); each has a row above. No row is unclassified.

Sibling sweep result: one sibling hook (row 16) has a wider name list than the two guards, including a name taken from an environment variable. The guards do not read that variable. This divergence is recorded in unmask-sweep.md.
