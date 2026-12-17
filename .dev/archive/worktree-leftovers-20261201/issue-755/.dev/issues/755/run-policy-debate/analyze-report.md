# Analysis: one Orca Run per project versus many (issue 755)

Scope: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/`, `src/superclaude/cli/observe/`, `src/superclaude/hooks/scripts/run-ledger-record.sh`, plus the files below that turned up as Run-dependent. Focus: architecture, quality. Depth: deep (Grep and Read; checked against the worktree at branch `ironbelly/issue-755`).

Codegraph: index_state=fresh (from this session's earlier `codegraph_status`, 0 changes since index), checked_at=2026-12-01T05:53:54Z; lookups not used, Grep and Read floor; degraded: none.

## What in the repo depends on how many Runs there are

| # | Component | What it assumes today | One Run per project | Many Runs | Evidence |
|---|---|---|---|---|---|
| 1 | Coordinator wait loop (WC-16, "The wait") | One `check --wait` covers one Run inbox; "the coordinator runs one wait per Run inbox" | Fits as written | Needs one wait per Run, and a terminal binds to only one Run at a time, so all but one inbox go unread (the 2026-11-23 failure) | `src/superclaude/core/WORKER-CONTRACT.md:106`, `:219` |
| 2 | Coordinator liveness sweep | One `worker-list` per sweep | One call covers every worker | One call per Run per sweep, and the bound-Run limit applies again to reads of other Runs' messages | `WORKER-CONTRACT.md` "The sweep" |
| 3 | `/sc:sweep` default | Binds the one Run from `run-current`; with no binding it falls back to the Run ledger and reads every ledgered Run | One Run: one `worker-list`, two `task-list`, shared show budget | Per-Run `worker-list` and `task-list` calls and the show budget split across Runs (`share_shows`); no message reads either way | `src/superclaude/cli/sweep/commands.py:266-281`, `src/superclaude/cli/sweep/probes.py:55-73`, `:185-207`, `:1337-1373` |
| 4 | Run ledger | Lists every non-legacy Run, 24 hour "new" rule, up to 50 worker pages per Run | Ledger stays near one entry per project | Ledger and its Orca call count grow with Run count (the issue reports 59 earlier Runs) | `src/superclaude/cli/sweep/ledger.py:28`, `:178`, `:310-359` |
| 5 | Observer questions | Reads one named Run only; never runs `run-use` | Complete view of all questions | Only one Run's questions visible per invocation | `src/superclaude/cli/observe/commands.py:75`, `:491`; `src/superclaude/cli/observe/adapter.py:43-44` |
| 6 | Run ledger hook | Records a Run id on `run-create` or `worker-start`; never blocks or binds | Rarely fires after the first Run | Fires per new Run; it sees the Run but cannot stop a stray `run-create` | `src/superclaude/hooks/scripts/run-ledger-record.sh:4-43` |
| 7 | Closeout settle (`/sc:closeout`) | Calls `run-current`, then `worker-list`/`task-list` with no `--run`, so only the bound Run is searched; a Task not found ends `none_found` or `escalated` | A merged PR's Task is always in the bound Run | A Task in another Run is not found, so the Task is not settled without a person noticing | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1126-1178` |
| 8 | Launch-level guard (launched issue agents) | Allows only read verbs `check`, `inbox`, `run-current`, `task-list`, `worker-show` from an agent; everything else under `orchestration` is `ESCAPE` | Agents already cannot `run-create` or `run-use` | Same; the guard already enforces "workers never create Runs" for launched agents, but not for a coordinator or a person's own session | `src/superclaude/hooks/scripts/launch-level-guard.sh:499-501` |
| 9 | Issue pipeline duties | One coordinator per project owns every watcher-claimed issue; adoption rows keyed by Dispatch id | One Run keeps every adopted worker's inbox in one place | Adopted workers could land in different Runs, with no rule saying which | `WORKER-CONTRACT.md` "Issue pipeline duties" |

## Findings

1. **High: the only existing enforcement against stray Runs is in the launch guard, and it covers launched agents only.** The coordinator and a person's own session can still run `run-create` or `run-use`; the contract is silent. (`launch-level-guard.sh:499-501`, `WORKER-CONTRACT.md`.)
2. **High: `/sc:closeout` is Run-blind.** It never passes `--run`, so under many Runs it can fail to find a merged PR's Task and end `none_found` or `escalated`. Fixing it is a code change outside this issue. (`settle.sh:1135-1178`.)
3. **Medium: cost of observation grows with Run count.** The ledger and the sweep read every Run's workers and tasks; neither reads messages, so more Runs add reads without removing the unread-inbox risk. (`ledger.py:339-359`, `probes.py:1337-1373`.)
4. **Medium: the one-Run model fits all existing reads, but only if the coordinator is bound to that Run.** A restart needs one `run-use` (UNVERIFIED that it loses no queued messages; untested).
5. **Medium: one Run mixes unrelated work and hides per-task history.** That is a cost of one Run, not of the code; the repo has no per-task grouping inside a Run other than Task names.
6. **Low: rollover.** No rule says when a big Run should be closed or archived; the repo has no close or archive path for Runs (Orca cannot delete a Run, per `docs/user-guide/run-ledger.md`).

## Implications by scenario

**One Run per project.** The existing contract, sweep, ledger, observer and closeout all work unchanged. The risks are one shared inbox, shared message batches (a slow handler delays all, mitigated by the batch rule "handle every message before ack"), and a Run that grows without a rollover rule. Switching costs one `run-use` on restart.

**Many Runs.** Every read path above multiplies by the Run count, `/sc:closeout` can miss Tasks, the observer and the coordinator see only one inbox, and the bound-Run limit leaves the other Runs' questions unread, which is the failure that started issue 755. It needs new code (a cross-Run read in sweep and observer, a Run-aware closeout) and a rule for naming, ownership and when a second Run is allowed.

## Recommendations

1. Write the Run rule in `WORKER-CONTRACT.md` (planned in the issue 755 plan) before any code change.
2. Make `/sc:closeout` pass `--run` or check the ledger if many Runs are ever allowed.
3. Keep the sweep, ledger and observer as they are for one Run per project; treat cross-Run message reads as an Orca change.
4. Test `run-use` with disposable workers before relying on it for restart.

Next step: `/sc:cleanup` does not apply (no dead code was the subject); the debate below uses this report as its shared fact base.
