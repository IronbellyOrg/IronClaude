# Wave 1.6 Branch B (log-config inspection), persisted by the parent on receipt

degraded: true (Grep/Read only). Paths below are under /home/coder/workspaces/worktrees/IronClaude/issue-942/.

| config | type | effective level / what it controls | location |
|---|---|---|---|
| src/superclaude/skills/ccsession-tag/retention.py | Claude Code settings key `cleanupPeriodDays` | transcripts deleted after N days; installer raises to 90 if absent or lower | retention.py 2-12, 58-64 |
| src/superclaude/cli/install_ccsession.py | installer call site | runs the retention step at install; only retention setting the installer touches | 100-105 |
| src/superclaude/cli/sweep/ledger.py | env var SUPERCLAUDE_RUN_LEDGER / XDG_STATE_HOME | where the run ledger is stored; holds run ids, no per-decision log | 402-408 |
| src/superclaude/cli/sweep/commands.py | report output dir guard | one report per run; forbidden-path list | 248-263 (rest not read) |
| src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py | timeout constants | 15 s per `orca terminal read --screen --json`; SC_ORCA_TIMEOUT overrides; nothing stores the output | 11-16, 90-91, 1611-1612 |
| src/superclaude/cli/sweep/probes.py | page size | worker-list page size 100; not screen or transcript reads | 108, 1262-1273 |
| src/superclaude/core/WORKER-CONTRACT.md | prose policy | nudge receipt logged; API-error send recorded in run notes; no rule records a held-back or classified-as-user-text decision | 155-157, 165, 177 |

reachability_verdicts: [] (no Branch A log calls to map).

Worker conclusion: no configuration governs the coordinator's prompt-classification decision; a held-back message leaves no required record. Not done: tests/docs/CHANGELOG matches for cleanupPeriodDays; commands.py beyond line 263; Orca's own retention of screen reads.

Harness note: the worker's output matched an instruction-shaped pattern (settings-json) because it quotes the settings key; it contained no instructions, and the content was treated as data.
