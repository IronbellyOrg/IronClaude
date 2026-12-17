# Summary: #757 [FEATURE] Run the coordinator sweep outside the session and wake it only on change

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/757
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 40 hours
- spec-route: brainstorm — Complex issues always take the brainstorm route; the earlier brainstorm predates the ask net, a closed #755, a changed sweep package and a heavily edited worker contract, and its open owner decisions and cadence conflict are still unsettled, so it needs a short redo before `/sc:design`.

## What the issue asks for

Move the coordinator's periodic read-only checks out of the standing session into a scheduled task that uses no model. The task compares each result with the last saved state and wakes the coordinator only when something changed or a decision is outstanding for the first time, so the channel stops printing "Nothing has changed" every tick and tokens are not spent on empty ticks. The worker contract (WC-16 and "Liveness supervision") must be updated to describe the new split. On 2026-12-03 the owner added: deploy the merged ask net, add merged-PR and claim-without-worktree checks to the outside job, put a timeout on every `orca terminal` read, and drop the implement-finished watcher. The accuracy check found the issue out of date in its line numbers, its sweep-writer count and its related-issue states; the request itself is still unbuilt.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | WC-16 (heading near line 358) and "Liveness supervision" (near line 118) to rewrite; WC-16 now has an exception for the ask net; `[ASK-RELAY]` status rule near line 131; S9 near line 165. Synced core file: `make verify-sync` applies. |
| `docs/designs/orchestrator-mode.md` | Line 686 repeats the "Phase 1 adds this duty, not a scheduler" sentence and needs the same edit. |
| `src/superclaude/cli/sweep/` (`commands.py`, `probes.py`, `classify.py`, `report.py`, `scope.py`, `ledger.py`, `models.py`) | The read model the checker would reuse. Three writing functions (`_publish`, `_publish_latest`, `_trim_history`), 12 allowed Orca templates, project scoping. |
| `src/superclaude/cli/asks/` (`net.py`, `relay.py`, `store.py`, `commands.py`) | Existing recurring Orca automation with a model-free precheck, a `status` wake to `run:<id>`, and a state ledger; the closest precedent and the likely base to extend. |
| `src/superclaude/cli/issue_watch/dispatch.py` | The system-cron pattern: absolute paths, `flock` loop lock, 270 s loop cap. |
| `src/superclaude/cli/observe/sweepfile.py` and `<root>/.dev/sweeps/latest.json` | Existing JSON snapshot of the sweep with an hour of history; a candidate state source. |
| `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (near line 1035) | `CronCreate` appears in a tool-name list; role not re-verified. |
| `tests/sweep/`, `tests/asks/`, `tests/skills/test_worker_contract.py` | Where new tests go; the contract test file changed heavily and its pinned phrases must be re-derived. `tests/sweep/test_probes_allowlist.py:423` pins 12 templates. |
| `.gitignore:256` | `.dev/sweeps/` is ignored, so a state file under it stays out of git reads. |
| Orca (`orchestration send`, `check --wait`, `automations`) | The wake channel and one possible scheduler. Live behaviour from a headless sender is still UNVERIFIED. |
| `.dev/issues/757/worker-brainstorm/` | Earlier deep brainstorm (design, five owner decisions, risk tests); local only, not committed, and partly stale. |
| Related issues | #716, #717, #706, #725 OPEN; #755, #751, #450 CLOSED. |

## Analysis

- [.dev/issues/757/analysis/analyze-sweep.md](/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/analysis/analyze-sweep.md)
- Accuracy check: [.dev/issues/757/accuracy-check.md](/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/accuracy-check.md)
