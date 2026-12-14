# Analyze: sweep and coordinator wake path (issue 757)

Command: `/sc:analyze` followed per `~/.claude/commands/sc/analyze.md`, `--depth deep`, focus architecture and quality.
Scope: `src/superclaude/cli/sweep/`, `src/superclaude/cli/asks/`, `src/superclaude/cli/issue_watch/dispatch.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `docs/designs/orchestrator-mode.md`, `tests/sweep/`, `tests/asks/`, `tests/skills/test_worker_contract.py`.
Source read: `origin/integration` at 55fb2a574, through `git show` and `git grep`. The Coordinator checkout is 623 commits behind it, and its codegraph index belongs to that older tree, so codegraph was not used; Grep, Read and git were. Degraded: codegraph (stale checkout).
Date: 2026-12-04.

## 1. What exists today

| Piece | State on origin/integration | Evidence |
|---|---|---|
| Model-free outside checker (`coord-watch`) | Does not exist | no path matching `coord_watch` or `coord-watch` in the tree |
| Sweep (read model) | Exists, bigger than the issue says: 12 allowed Orca templates, project scoping (`scope.py`), contract validation rows, JSON pair and `latest.json` | `sweep/probes.py:57`, `sweep/scope.py`, `tests/sweep/test_probes_allowlist.py:423` |
| Sweep writers | Three, not one: `_publish` (`commands.py:171`), `_publish_latest` (247), `_trim_history` (278) | `commands.py` docstring lines 5-12 |
| Recurring outside scheduler with a model-free precheck | Exists for asks only: Orca automation `ironclaude-ask-net`, `*/5 * * * *`, precheck `superclaude asks relay --check`, paid `--model sonnet` run only when the precheck exits 0 | `asks/net.py` |
| Wake channel | Exists and is used: `orca orchestration send --to run:<id> --type status`, first body line `[ASK-RELAY]`, handled by the coordinator at `WORKER-CONTRACT.md:131` | `asks/relay.py` header |
| State store for change detection | Exists as a pattern: `asks.json` under `$XDG_STATE_HOME/superclaude/` with a sidecar lock, delivery and resolution states, conflict quarantine | `asks/store.py` header |
| Cron pattern | Exists in the issue watcher: absolute paths, `flock` loop lock, `LOOP_CAP_S = 270.0` | `issue_watch/dispatch.py:1-12, 54, 156-173` |
| Contract text | WC-16 at `WORKER-CONTRACT.md:358-360` still says "Phase 1 adds this duty, not a scheduler" but now names one exception (the ask net); "Liveness supervision" at 118-133 | `WORKER-CONTRACT.md` |
| Duplicate of the old sentence | `docs/designs/orchestrator-mode.md:686`, without the exception | file read |

## 2. Findings

| ID | Severity | Domain | Finding | Evidence |
|---|---|---|---|---|
| F1 | High | Architecture | The brainstorm's central design (new cron-run `coord-watch tick`, own state file, `orchestration send` wake) was made before the ask net existed. The ask net already delivers a precheck-gated recurring job and a `status` wake. A second scheduler built beside it, with its own install path and its own lock, would double the moving parts. The plan must say whether `coord-watch` becomes a second check inside the existing precheck or a separate job. | `asks/net.py`, `asks/relay.py` |
| F2 | High | Architecture | The ask net still starts a paid model agent (`--model sonnet`) whenever the precheck exits 0, and the precheck fails open (exit 0 on unknown or error). So "no model tokens on an unchanged tick" (acceptance criterion 1) holds only when the precheck can say "nothing changed" with a complete scan. The new checker needs the same fail-open rule stated, and a measured token figure. | `asks/relay.py` header, `WORKER-CONTRACT.md:151` |
| F3 | Medium | Quality | "One writer" boundary in the brainstorm is false today: three functions write in the sweep package. A boundary test written to the issue's wording (AST scan for exactly one writer, 10 allowed commands) would fail on day one. | `commands.py:171,247,278`; `tests/sweep/test_probes_allowlist.py:423` pins 12 |
| F4 | Medium | Architecture | `latest.json` with one hour of history is an existing machine-readable snapshot of every row. It may be the state to compare against, which would remove the separate `state.json` and its recovery rules. Untested idea; it also would make the checker a reader of a file that `sweep run` rewrites by rename. | `commands.py:247`, `observe/sweepfile.py` |
| F5 | Medium | Quality | The wake-handling rule in the contract (`[ASK-RELAY]` first line, shown to the person at L5) is the model for a `[coord-watch]` wake, but S9 treats a `status` that names a report path or says "complete" as a finished-worker signal. The brainstorm already noted this; it still holds and must be a pinned test. | `WORKER-CONTRACT.md:131, 165` |
| F6 | Medium | Maintainability | The contract and its test file changed heavily since creation (about 214 contract lines, about 2,190 test lines). The brainstorm's line numbers (96-108, 109, 111, 171-173, 290) and the issue's are all stale. Any plan must cite headings and phrases, not line numbers. | row 11 of the accuracy check |
| F7 | Medium | Scope | #755 is closed, so "one Run per watcher" and the `set-run` re-baseline step need rechecking against the Run rule it set. Without that, the Run-binding part of the design may be built for a problem that no longer exists, or may contradict the rule. | `gh issue view 755` (CLOSED) |
| F8 | Low | Scope | The 2026-12-03 owner addition (merged-PR check, claim-without-worktree check, timeout around every `orca terminal` read, drop the implement-finished watcher) widens the issue from one checker to a set of session-only watchers moving outside the session. It also touches the issue-pipeline duties (`result.md` handling at `WORKER-CONTRACT.md:445-453`). The issue body does not list it under Acceptance Criteria. | issue comment 2026-12-03 |
| F9 | Low | Quality | Two incompatible cadences are recorded: 5-minute cron and 15-minute health limit (issue body brainstorm) against a 25-minute watcher, 3-minute busy wait, 45-minute idle wait and 55-minute health limit (comment of 2026-11-24, owner answers unverified). Detection delays of 58 and 100 minutes were simulated. Not settled in the repo. | comment 2026-11-24, `risk-tests/DECISIONS-2.md` (Coordinator worktree) |
| F10 | Low | Security | The wake uses an Orca write from a headless cron or automation context. The brainstorm's open questions (sender identity from cron, `ORCA_CLI_COMMAND` shim, `orca-ide` reachability) were not answered by the ask net's code: it runs inside an Orca automation, not from system cron, so it does not prove the system-cron path. | `asks/net.py` (Orca owns the schedule) |

No test, build or live Orca call was run for this analysis (read-only).

## 3. Recommendations for the next step

1. Brainstorm again, shortly, on one question: extend the existing Orca automation and precheck (F1, F4) or add a system-cron `coord-watch`. The earlier brainstorm's rejection of Orca-side scheduling should be rechecked, since the ask net shows it works.
2. Re-derive every line reference from headings and phrases, not numbers (F6).
3. Decide the cadence once, in chat, and record it in the issue (F9).
4. Settle the issue's scope: the checker alone, or the owner's addition of 2026-12-03 as well (F8). Split the addition into its own issue if the answer is "both".
5. Keep the tests the issue asks for, but pin 12 Orca templates and three writers in the sweep package, plus the S9 and `[coord-watch]` rules (F3, F5).

## 4. Metrics

- Files read in full or in part: 14 (listed in Scope).
- Merged commits on `origin/integration` since the issue was created: 791; those touching the paths above: more than 25 (see the accuracy check for the list).
- Symbols or features of the issue's design present today: 0 of 6 (`coord-watch`, `set-run`, `state.json` under `.dev/sweeps/watch/`, `[coord-watch]` wake, health rule, `state.lock`).

Codegraph: index_state=stale (checkout 623 commits behind origin/integration), checked_at=2026-12-04; degraded: graph:stale-index, answered with git show and Grep.
