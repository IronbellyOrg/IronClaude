# Tier 1 observation (parent-collected, artifact-file)

## Engine tick log (/home/coder/.aidev/logs/engine-tick.log, read 2026-12-14T21:50Z)
- 78 tick lines: 22 `ran`, 34 `nothing_due`, 22 `skipped_overlap`.
- Of the 22 `ran` sweep ticks: 15 `success` (durations 81-90 s), 7 `degraded` with `reason_code: coverage_incomplete` (durations 91-92 s).
- So the premise "every tick ends degraded" is not what the log shows: about one in three.

## Sweep reports (/home/coder/workspaces/IronClaude/.dev/sweeps/)
- Last 12 reports: window=6h, scope.runs has 14 Runs in every one; complete=false in 4 of 12, with 42, 730, 253 and 179 sources marked "time budget reached"; rows 962-1326.
- Newest report 20261214-214402-sweep.json source kinds: orca worker-show 532, contract 230+, claude project 125, git status 36, orca task-list 28, orca worker-list 17.
- Unscanned reasons in that report: 237 "worktree removed: contract gone", 11 "worktree not readable", 2 "outside root".

## Run ledger (/home/coder/.local/state/superclaude/run-ledger.json)
- 16 Runs; 2 carry a live IronClaude worktree id (run_0fa9528f505c issue-1319, run_611d3880a358 1209-v2); 14 carry none, among them run_194a4f5c4a71 "COORD-IronClaude: take over the agents ..." and old Runs ("issue 980 paid suite" x4, "Close IronClaude issue #330", etc.).

## Fingerprint fields of two consecutive quiet-host scans (21:41:02Z vs 21:44:02Z, both rows=1326, complete=true)
- Raw diff of the fingerprint fields (document order, as `contract.fingerprint` hashes them): 42 changed lines: `sources[]` entries reordered (git status / claude project entries for issue-734, 733, 1047, 1319, 1209-v2 in different positions) and the note "timestamp in the future" moved from one row to another.
- After sorting sources by name, rows by row_id and notes inside each row: 6 changed lines, only the "timestamp in the future" note on two rows. No class, rule, policy, waiting_kind or result value changed.
- Files: fp-a.json, fp-b.json (raw), fps-a.json, fps-b.json (order removed) in this folder.
- Not compared: the four 20:34-21:00 ticks the issue 1347 session measured.
