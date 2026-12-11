## Inferred requirements (Pass 2)

| id | quote | citation | match result |
|---|---|---|---|
| INF-001 | After a done closeout of a merged pull request, `/sc:closeout` itself ends the finished worker's terminal with Orca's `worker-release`, reports what it did in a new `terminal` field of its result, and keeps the terminal, saying why, in every other case. | source.md:10 | Task 13 (containment, 0.8) |
| INF-002 | closeout releases on the done path, and the coordinator releases only a terminal that closeout kept, before a hand-back round or on the person's own order (decision D2 of the owner's block). | source.md:10 | Task 7 (containment, 0.75) |
| INF-003 | new `cmd_terminal`, helpers, header, usage line, dispatcher | source.md:14 | Task 2 (containment, 0.857) |
| INF-004 | wave 2 step (e); Will Not line 118; Orca scope line 124; Will Do line; files row line 41 | source.md:15 | Task 4 (containment, 0.9) |
| INF-005 | option `--handback-clear`; `--dispatch` row; Usage and argument-hint; Will Not line 75; Orca scope line 81; Will line | source.md:16 | Task 5 (containment, 1.0) |
| INF-006 | `closeout.terminal` field, the `TERMINAL` line, token rows, direct-script route | source.md:17 | Task 3 (containment, 0.889) |
| INF-007 | O9 (326); Closeout (451); Merge check (458); Terminal settlement (461) | source.md:18 | Task 6 (containment, 0.8) |
| INF-008 | regenerated, never hand-edited (they hold the old lines at 75, 81, 118 and 124) | source.md:21 | none (none, 0.5) |
| INF-009 | Not touched: `scripts/worktree_cleanup.py` (the lock file is never whitelisted, #881), `cmd_task` output, `check` (still two items), the coordinator's Terminal accounting duty (WC:462). | source.md:23 | none (none, 0.429) |
| INF-010 | An empty value, a leading `-` (so `--run` and `--json` can never become an Orca flag), or any other character is `SETTLE_FAIL usage`, exit 2. | source.md:90 | Task 1 (containment, 0.615) |
| INF-011 | Stdout: exactly one line. Stderr: details. Exit 0 for `released`, `already_gone`, `not_applicable` and `kept`; exit 1 for `failed`; exit 2 for usage. | source.md:91 | Task 2 (containment, 0.769) |
| INF-012 | `merge_differs`, `receipt_invalid`, `not_done`, `unclear`, `done_unproven`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open`, `dispatch_not_completed`, `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed`, `no_orca`, `no_orca_run`, `identity_uncertain`, `shared_handle`, `not_releasable` (19 printed by the script), and `not_reached` (set only by the skill, never printed by the script) | source.md:107 | Task 2 (containment, 0.654) |
| INF-013 | One token per gate; the person's keep order and an open S14 ask have no token of their own because the attestation covers them (DD-9). | source.md:110 | none (none, 0.4) |
| INF-014 | First match wins. Nothing is read or written past the gate that matched. | source.md:114 | none (none, 0.333) |
| INF-015 | receipts malformed: a line that is not `ISSUE`, `TASK` or `AUDIT`; no `ISSUE` line; more than two `ISSUE` lines or more than one `TASK` or `AUDIT` line | source.md:121 | Task 2 (containment, 0.778) |
| INF-016 | final `ISSUE` line: `settled how=left_open` is `not_done`; any `escalated` line is `unclear`; no done proof (4.4) is `done_unproven` | source.md:122 | Task 2 (containment, 0.909) |
| INF-017 | audit: `AUDIT flagged` is `handback_pending`; `AUDIT escalated` is `audit_escalated`; a final `ISSUE` with `links=closing` and no `AUDIT` line is `audit_missing` | source.md:123 | Task 2 (containment, 0.727) |
| INF-018 | task: no `TASK` line, `escalated`, `none_found`, or `already_final how=already_failed` is `task_open`; a `dispatch=` value on the `TASK` line other than `completed` (or none) is `dispatch_not_completed` | source.md:124 | Task 2 (containment, 0.667) |
| INF-019 | \| 7 \| no `--handback-clear` \| none \| `kept why=handback_unknown` \| | source.md:125 | Task 2 (containment, 0.8) |
| INF-020 | fresh reads: `gh pr view <PR> --repo <R> --json mergedAt` as at `settle.sh:1192-1194` (empty is `not_merged`; failed or malformed is `lookup_failed`) | source.md:126 | Task 2 (containment, 0.882) |
| INF-021 | snapshot (4.5): any page failed, not `ok`, not `bound`, total changed, cursor cycle, over 10 pages, or rows collected not equal to the total is `lookup_failed`; zero rows or more than one row for the Dispatch, or an empty handle is `identity_uncertain` | source.md:128 | Task 9 (containment, 0.909) |
| INF-022 | the row: `terminalState` `released` is `already_gone how=already_released` with no release call; another row with the same handle and a `terminalState` other than `released` is `shared_handle` | source.md:129 | Task 1 (containment, 1.0) |
| INF-023 | re-read all pages right before the release and run gates 10 and 11 again; a change is reported by the gate it trips | source.md:130 | none (none, 0.538) |
| INF-024 | Gates 0 to 7 make no `gh` and no `orca` call. Gates 3 to 7 never authorize a release; they only keep. | source.md:133 | Task 2 (containment, 0.7) |
| INF-025 | No title, issue number, worktree name or first-row fallback identifies the target. A remote row never authorizes the release of a local terminal (no `--include-remote`). | source.md:135 | none (none, 0.412) |
| INF-026 | (a) `settled` with `how=closed_now`; | source.md:141 | Task 1 (containment, 1.0) |
| INF-027 | (b) `already_final` with `how=already_closed` and `note=posted` or `note=already_there`; | source.md:142 | Task 1 (containment, 1.0) |
| INF-028 | (c) `already_final` with `how=already_closed` and an `AUDIT clear` line with `how=done` and the same `n=`. | source.md:143 | Task 1 (containment, 1.0) |
| INF-029 | In every case the line must not carry `reason=NOT_PLANNED` (the line prints `reason=` at `settle.sh:858`), and gate 8 re-reads the issue. | source.md:145 | Task 2 (containment, 0.615) |
| INF-030 | Every page must have `ok` true, `scope.source` `bound`, the same `page.total` as page 1, and a cursor not seen before (matching `^[A-Za-z0-9_=-]+$` and not starting with `-`). At most 10 pages. | source.md:152 | Task 1 (containment, 0.938) |
| INF-031 | `orca orchestration worker-release --dispatch <ID> --json`, once. Exit 1 is `failed why=release_unknown`; any other non-zero exit is `failed why=release_failed`; the answer is not parsed. | source.md:154 | Task 2 (containment, 0.867) |
| INF-032 | A row showing `terminalState` `released` is `released how=released state=released`; an unreadable or incomplete snapshot is `failed why=readback_failed`; any other state is `failed why=release_failed state=<state>`. | source.md:155 | Task 2 (containment, 0.636) |
| INF-033 | No retry and no `--retry-request`. The only flags passed are those above. | source.md:157 | Task 1 (containment, 0.6) |
| INF-034 | Never `--run`, `--terminal-state`, `--include-remote`, `--limit`, `--retry-request`, `--pairing-code`, `--environment`, `--issue` or `--pr`. | source.md:157 | Task 1 (containment, 0.643) |
| INF-035 | `settle.sh` may call exactly `run-current`, `worker-list`, `task-list`, `task-update` and `worker-release`; `worker-release` appears once in the file, inside `cmd_terminal`. | source.md:157 | Task 10 (containment, 0.8) |
| INF-036 | Second, `cmd_task` is not refactored: the merged check and the Orca-run check (`settle.sh:1190-1201`) are copied into `cmd_terminal` with a comment that they mirror `cmd_task` | source.md:250 | Task 2 (containment, 0.812) |
| INF-037 | the usage block (`:14-18`) gains the `terminal` line | source.md:252 | Task 2 (containment, 0.857) |
| INF-038 | the main usage string (`:1256`) and the dispatcher (`:1259-1266`) gain `terminal`. | source.md:252 | none (none, 0.556) |
| INF-039 | Pass `--dispatch` and `--handback-clear` exactly when the command received them. | source.md:260 | Task 1 (containment, 0.625) |
| INF-040 | Run it on every run that did not stop, so the block always says what happened to the terminal. | source.md:260 | Task 3 (containment, 0.714) |
| INF-041 | Stop, abandon or message a worker or its Dispatch, or release a worker's terminal in any way other than `settle.sh terminal`. | source.md:266 | Task 4 (containment, 0.9) |
| INF-042 | Under the owner's standing order of 2026-12-04 (O9) that step releases only the one Dispatch passed as `--dispatch`, with Orca's release operation, only after a done closeout of a merged pull request with no hand-back pending, and never ends a terminal with the terminal close command. | source.md:266 | Task 6 (containment, 0.929) |
| INF-043 | Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`. | source.md:268 | Task 4 (containment, 1.0) |
| INF-044 | Release the finished worker's terminal after a done closeout, or keep it and say why, in the `terminal` field of the result. | source.md:270 | Task 4 (containment, 1.0) |
| INF-045 | Attests that you read the coordinator's run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order to keep or not release this terminal or issue, and no open terminal ask. Without it closeout keeps the terminal. | source.md:274 | Task 7 (containment, 0.64) |
| INF-046 | The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal | source.md:275 | Task 5 (containment, 1.0) |
| INF-047 | Line budget: 98 lines today; the option row and the Will bullet make exactly 100, the cap tested at `tests/commands/test_closeout_command.py:107-108`. | source.md:277 | Task 5 (containment, 0.737) |
| INF-048 | gains, after `closeout.task`: `\| closeout.terminal \| status, detail, dispatch_id, handle, state \|` | source.md:283 | Task 3 (containment, 0.889) |
| INF-049 | A skill STOP prints all five keys `null` (no terminal step ran, so nothing is observed). A usage stop still prints no block. | source.md:286 | Task 3 (containment, 0.714) |
| INF-050 | The terminal is not an item, like `closeout.audit` (`refs/result.md:26`): it adds no `escalations` entry and never turns `complete` into `partial`, also when it is `failed`. | source.md:287 | Task 3 (containment, 0.765) |
| INF-051 | after the `task:` group (`:22-26`) and before `escalations` (`:27`) | source.md:291 | Task 3 (containment, 1.0) |
| INF-052 | Rule for all of them: every phrase a test pins stays word for word, and the closed vocabulary of the Terminal settlement lines stays exactly the 13 backticked hyphenated tokens of `tests/skills/test_worker_contract.py:5995-6034`. | source.md:306 | none (none, 0.522) |
| INF-053 | it never uses the terminal close command, closeout does not either | source.md:310 | Task 6 (containment, 1.0) |
| INF-054 | It passes `--handback-clear` with it only after it read its run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order of the person to keep that terminal or issue, and no open terminal ask. | source.md:314 | Task 7 (containment, 0.65) |
| INF-055 | The release asks the person nothing. It happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. | source.md:321 | Task 7 (containment, 1.0) |
| INF-056 | a Dispatch whose field shows `released` or `already_gone` is never released again by the coordinator. | source.md:322 | Task 7 (containment, 1.0) |
| INF-057 | `/sc:closeout` stays on the never-as-worker list: a worker never runs it, so closeout never releases a worker's own terminal. | source.md:323 | Task 7 (containment, 1.0) |
| INF-058 | A terminal kept this way is released by the coordinator only before a hand-back round starts, or on the person's own order. | source.md:324 | Task 7 (containment, 1.0) |
| INF-059 | `not_applicable` writes no mark and is reported once. | source.md:325 | none (none, 0.5) |
| INF-060 | it adds the acceptance requirement that no send ever targets a released terminal. | source.md:329 | none (none, 0.5) |
| INF-061 | `scripts/worktree_cleanup.py` never names `scheduled_tasks` (true today, a static test keeps it true) | source.md:361 | Task 10 (containment, 0.818) |
| INF-062 | `test_settle_script_source_scan` (`:1433`): drops `worker-release` from its list (`:1438`) and asserts it occurs once, inside `cmd_terminal`. | source.md:365 | Task 10 (containment, 1.0) |
| INF-063 | The closed vocabulary test (`:6030`) must pass unchanged. No existing pin or mutation (`:5691-5700`) is removed. | source.md:377 | none (none, 0.417) |
| INF-064 | one end-to-end done closeout on a test Run with `--dispatch` and `--handback-clear`. | source.md:400 | Task 5 (containment, 1.0) |
| INF-065 | Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. | source.md:424 | none (none, 0.556) |
