## Inferred requirements (Pass 2)

| id | quote | citation | match result |
|---|---|---|---|
| INF-001 | Design: closeout releases the finished worker's terminal (issue 1209) | source.md:1 | Task 6 (containment, 0.75) |
| INF-002 | Words in the form `file:line` are current lines and must be re-read when building | source.md:6 | none (none, 0.556) |
| INF-003 | 1. What this design delivers | source.md:8 | none (none, 0.5) |
| INF-004 | After a done closeout of a merged pull request, `/sc:closeout` itself ends the finished worker's terminal with Orca's `worker-release`, reports what it did in a new `terminal` field of its result, and keeps the terminal, saying why, in every other case. | source.md:10 | Task 13 (containment, 0.8) |
| INF-005 | The coordinator's standing order O9 and its Terminal settlement paragraph change in the same pull request | source.md:10 | Task 6 (containment, 0.8) |
| INF-006 | new `cmd_terminal`, helpers, header, usage line, dispatcher | source.md:14 | Task 2 (containment, 0.857) |
| INF-007 | wave 2 step (e); Will Not line 118; Orca scope line 124; Will Do line; files row line 41 | source.md:15 | Task 4 (containment, 0.9) |
| INF-008 | option `--handback-clear`; `--dispatch` row; Usage and argument-hint; Will Not line 75; Orca scope line 81; Will line | source.md:16 | Task 5 (containment, 1.0) |
| INF-009 | `closeout.terminal` field, the `TERMINAL` line, token rows, direct-script route | source.md:17 | Task 3 (containment, 0.889) |
| INF-010 | O9 (326); Closeout (451); Merge check (458); Terminal settlement (461) | source.md:18 | Task 6 (containment, 0.8) |
| INF-011 | change only sentences that contradict the new rule | source.md:19 | Task 13 (containment, 1.0) |
| INF-012 | new and changed tests (section 9) | source.md:20 | Task 13 (containment, 1.0) |
| INF-013 | regenerated, never hand-edited | source.md:21 | Task 7 (containment, 0.75) |
| INF-014 | Not touched: `scripts/worktree_cleanup.py` (the lock file is never whitelisted, #881) | source.md:23 | Task 10 (containment, 0.778) |
| INF-015 | settled value for gate 6 is `completed` only | source.md:33 | Task 2 (containment, 1.0) |
| INF-016 | requiring `bound` on every page scopes the read to the coordinator's Run | source.md:38 | none (none, 0.571) |
| INF-017 | the `runId` comparison and the `other_run` token are dropped (DD-3) | source.md:39 | none (none, 0.167) |
| INF-018 | They stay live checks V-1 and V-2 (section 10). | source.md:42 | Task 10 (containment, 0.667) |
| INF-019 | The owner's decisions D1 to D9 of the requirements are taken as given. | source.md:46 | none (none, 0.286) |
| INF-020 | owner question, not resolved; the pull request names it | source.md:68 | Task 14 (containment, 0.833) |
| INF-021 | owner question; recommended answer is to cover what closeout could not reach | source.md:69 | none (none, 0.571) |
| INF-022 | follow-up issue, out of scope | source.md:77 | none (none, 0.333) |
| INF-023 | 4. The `terminal` step: behaviour | source.md:81 | Task 1 (containment, 1.0) |
| INF-024 | Nothing is read from stdin before gate 3. | source.md:89 | Task 2 (containment, 0.75) |
| INF-025 | Standard input: the `ISSUE` lines the skill got (in order), the `TASK` line, and the `AUDIT` line when step (d) ran. | source.md:89 | Task 2 (containment, 0.667) |
| INF-026 | `--dispatch` must match `^[A-Za-z0-9_][A-Za-z0-9_.-]*$`. | source.md:90 | Task 2 (containment, 1.0) |
| INF-027 | An empty value, a leading `-` (so `--run` and `--json` can never become an Orca flag), or any other character is `SETTLE_FAIL usage`, exit 2. | source.md:90 | Task 1 (containment, 0.615) |
| INF-028 | Stdout: exactly one line. Stderr: details. | source.md:91 | none (none, 0.5) |
| INF-029 | Exit 0 for `released`, `already_gone`, `not_applicable` and `kept`; exit 1 for `failed`; exit 2 for usage. | source.md:91 | Task 2 (containment, 1.0) |
| INF-030 | No value holds a space; the handle and the state are sanitized with the same filter as `DISPATCH_STATE` | source.md:98 | Task 1 (containment, 0.625) |
| INF-031 | The key is `dispatch_id=` because `dispatch=` on the `TASK` line already means the dispatch status | source.md:98 | Task 1 (containment, 0.778) |
| INF-032 | 4.2 Closed token sets | source.md:100 | Task 2 (containment, 0.667) |
| INF-033 | `not_reached` (set only by the skill, never printed by the script) | source.md:107 | Task 3 (containment, 1.0) |
| INF-034 | why `release_unknown`, `release_failed`, `readback_failed` | source.md:108 | Task 2 (containment, 1.0) |
| INF-035 | One token per gate; the person's keep order and an open S14 ask have no token of their own because the attestation covers them (DD-9). | source.md:110 | none (none, 0.4) |
| INF-036 | 4.3 Ordered gates | source.md:112 | none (none, 0.5) |
| INF-037 | First match wins. Nothing is read or written past the gate that matched. | source.md:114 | none (none, 0.333) |
| INF-038 | `kept why=merge_differs` | source.md:119 | Task 2 (containment, 1.0) |
| INF-039 | `not_applicable why=no_dispatch` | source.md:120 | Task 2 (containment, 1.0) |
| INF-040 | more than two `ISSUE` lines or more than one `TASK` or `AUDIT` line | source.md:121 | Task 2 (containment, 0.857) |
| INF-041 | `settled how=left_open` is `not_done`; any `escalated` line is `unclear`; no done proof (4.4) is `done_unproven` | source.md:122 | Task 2 (containment, 0.889) |
| INF-042 | `AUDIT flagged` is `handback_pending`; `AUDIT escalated` is `audit_escalated`; a final `ISSUE` with `links=closing` and no `AUDIT` line is `audit_missing` | source.md:123 | Task 2 (containment, 0.727) |
| INF-043 | no `TASK` line, `escalated`, `none_found`, or `already_final how=already_failed` is `task_open` | source.md:124 | none (none, 0.571) |
| INF-044 | a `dispatch=` value on the `TASK` line other than `completed` (or none) is `dispatch_not_completed` | source.md:124 | Task 2 (containment, 0.857) |
| INF-045 | `kept why=handback_unknown` | source.md:125 | Task 2 (containment, 1.0) |
| INF-046 | `gh pr view <PR> --repo <R> --json mergedAt` as at `settle.sh:1192-1194` | source.md:126 | Task 2 (containment, 1.0) |
| INF-047 | `gh issue view <N> --repo <R> --json state,stateReason` as at `settle.sh:405` | source.md:126 | Task 2 (containment, 1.0) |
| INF-048 | Orca and Run as at `settle.sh:1197-1201` | source.md:127 | Task 2 (containment, 1.0) |
| INF-049 | any page failed, not `ok`, not `bound`, total changed, cursor cycle, over 10 pages, or rows collected not equal to the total is `lookup_failed` | source.md:128 | Task 9 (containment, 0.857) |
| INF-050 | zero rows or more than one row for the Dispatch, or an empty handle is `identity_uncertain` | source.md:128 | Task 1 (containment, 1.0) |
| INF-051 | another row with the same handle and a `terminalState` other than `released` is `shared_handle` | source.md:129 | Task 1 (containment, 1.0) |
| INF-052 | anything else is `not_releasable` with `state=` | source.md:129 | Task 1 (containment, 1.0) |
| INF-053 | re-read all pages right before the release and run gates 10 and 11 again | source.md:130 | Task 9 (containment, 0.778) |
| INF-054 | release once, then read back (4.5) | source.md:131 | Task 2 (containment, 1.0) |
| INF-055 | Gates 0 to 7 make no `gh` and no `orca` call. Gates 3 to 7 never authorize a release; they only keep. | source.md:133 | Task 2 (containment, 0.7) |
| INF-056 | The reported reason is the first gate that matches, so paired cases are deterministic | source.md:134 | none (none, 0.5) |
| INF-057 | No title, issue number, worktree name or first-row fallback identifies the target. A remote row never authorizes the release of a local terminal (no `--include-remote`). | source.md:135 | none (none, 0.412) |
| INF-058 | 4.4 Done proof | source.md:137 | none (none, 0.5) |
| INF-059 | The final `ISSUE` line proves done when it is one of: | source.md:139 | Task 2 (containment, 0.833) |
| INF-060 | (a) `settled` with `how=closed_now`; | source.md:141 | Task 1 (containment, 1.0) |
| INF-061 | (b) `already_final` with `how=already_closed` and `note=posted` or `note=already_there`; | source.md:142 | Task 1 (containment, 1.0) |
| INF-062 | (c) `already_final` with `how=already_closed` and an `AUDIT clear` line with `how=done` and the same `n=`. | source.md:143 | Task 1 (containment, 1.0) |
| INF-063 | In every case the line must not carry `reason=NOT_PLANNED` | source.md:145 | Task 1 (containment, 0.6) |
| INF-064 | A bare closed issue is `done_unproven` | source.md:145 | none (none, 0.5) |
| INF-065 | The skill pipes every `ISSUE` line it got. | source.md:147 | Task 3 (containment, 0.6) |
| INF-066 | the existing `check` reads the first match (`settle.sh:139`) and stays unchanged because it is not a release test. | source.md:147 | none (none, 0.538) |
| INF-067 | 4.5 Orca calls, in order | source.md:149 | Task 2 (containment, 0.667) |
| INF-068 | `orca orchestration run-current --json` (gate 9). | source.md:151 | Task 2 (containment, 1.0) |
| INF-069 | Every page must have `ok` true, `scope.source` `bound`, the same `page.total` as page 1, and a cursor not seen before | source.md:152 | Task 1 (containment, 1.0) |
| INF-070 | At most 10 pages. | source.md:152 | Task 1 (containment, 1.0) |
| INF-071 | After the last page the rows collected must equal `page.total`. | source.md:152 | Task 1 (containment, 0.833) |
| INF-072 | The same snapshot again right before the release (gate 12). | source.md:153 | Task 2 (containment, 1.0) |
| INF-073 | `orca orchestration worker-release --dispatch <ID> --json`, once. Exit 1 is `failed why=release_unknown`; any other non-zero exit is `failed why=release_failed`; the answer is not parsed. | source.md:154 | Task 2 (containment, 0.867) |
| INF-074 | A row showing `terminalState` `released` is `released how=released state=released`; an unreadable or incomplete snapshot is `failed why=readback_failed`; any other state is `failed why=release_failed state=<state>`. | source.md:155 | Task 2 (containment, 0.636) |
| INF-075 | No retry and no `--retry-request`. | source.md:157 | Task 1 (containment, 1.0) |
| INF-076 | Never `--run`, `--terminal-state`, `--include-remote`, `--limit`, `--retry-request`, `--pairing-code`, `--environment`, `--issue` or `--pr`. | source.md:157 | Task 1 (containment, 0.643) |
| INF-077 | `settle.sh` may call exactly `run-current`, `worker-list`, `task-list`, `task-update` and `worker-release`; `worker-release` appears once in the file, inside `cmd_terminal`. | source.md:157 | Task 2 (containment, 0.733) |
| INF-078 | 5. Code structure of `cmd_terminal` | source.md:159 | Task 8 (containment, 0.667) |
| INF-079 | Design sketch, not final code: names may change while building, behaviour may not. | source.md:161 | none (none, 0.375) |
| INF-080 | `cmd_terminal` parses the arguments (4.1), runs gates 1 to 9 in order, then: | source.md:234 | Task 2 (containment, 0.667) |
| INF-081 | `terminal_gate_out` maps `already_gone` to `already_gone how=already_released`, the other non-`go` decisions to `kept why=<decision>`, and returns for `go`. | source.md:250 | Task 1 (containment, 0.7) |
| INF-082 | Second, `cmd_task` is not refactored: the merged check and the Orca-run check (`settle.sh:1190-1201`) are copied into `cmd_terminal` with a comment that they mirror `cmd_task` | source.md:250 | Task 2 (containment, 0.812) |
| INF-083 | Header edits in `settle.sh`: the usage block (`:14-18`) gains the `terminal` line | source.md:252 | Task 2 (containment, 0.818) |
| INF-084 | 6. Skill and command edits (exact text) | source.md:254 | Task 4 (containment, 0.8) |
| INF-085 | Plain English, no em or en dashes (`SKILL.md:54`). | source.md:256 | none (none, 0.5) |
| INF-086 | Edit under `src/superclaude/`, never under `.claude/` or `plugins/`. | source.md:256 | Task 5 (containment, 1.0) |
| INF-087 | Run `<skill base>/scripts/settle.sh terminal <PR> [--dispatch <id>] [--handback-clear] --match <M>` | source.md:260 | Task 2 (containment, 0.769) |
| INF-088 | Pass `--dispatch` and `--handback-clear` exactly when the command received them. | source.md:260 | Task 5 (containment, 0.75) |
| INF-089 | It is not an item: `check` does not read it, and a kept or failed terminal never changes the result status. | source.md:260 | Task 3 (containment, 0.8) |
| INF-090 | Run it on every run that did not stop, so the block always says what happened to the terminal. | source.md:260 | Task 3 (containment, 0.714) |
| INF-091 | The script calls `orca` itself; this skill never runs an Orca verb by hand. | source.md:260 | none (none, 0.556) |
| INF-092 | Fill the `terminal` field from the `TERMINAL` line of step (e); the check does not read it. | source.md:262 | Task 4 (containment, 0.857) |
| INF-093 | identical text | source.md:264 | Task 5 (containment, 1.0) |
| INF-094 | that step releases only the one Dispatch passed as `--dispatch`, with Orca's release operation, only after a done closeout of a merged pull request with no hand-back pending, and never ends a terminal with the terminal close command. | source.md:266 | Task 6 (containment, 0.905) |
| INF-095 | Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`. | source.md:268 | Task 4 (containment, 1.0) |
| INF-096 | Release the finished worker's terminal after a done closeout, or keep it and say why, in the `terminal` field of the result. | source.md:270 | Task 4 (containment, 1.0) |
| INF-097 | The files row for `settle.sh` (`SKILL.md:41`) names the terminal step. | source.md:270 | Task 4 (containment, 1.0) |
| INF-098 | New option row `--handback-clear` (no value), in the file's own table format | source.md:274 | Task 5 (containment, 0.889) |
| INF-099 | Without it closeout keeps the terminal. | source.md:274 | Task 5 (containment, 1.0) |
| INF-100 | The `--dispatch` row (`:37`) becomes | source.md:275 | Task 5 (containment, 0.75) |
| INF-101 | The argument-hint (`:9`) and the Usage line (`:28`) gain `[--handback-clear]` in place. | source.md:276 | Task 5 (containment, 0.889) |
| INF-102 | the option row and the Will bullet make exactly 100 | source.md:277 | Task 5 (containment, 1.0) |
| INF-103 | The Will Not and Orca scope lines are edited in place. | source.md:277 | Task 5 (containment, 1.0) |
| INF-104 | Longer text lives in `SKILL.md`, not here. | source.md:277 | Task 13 (containment, 0.8) |
| INF-105 | change only the sentences that now contradict the code. | source.md:279 | Task 13 (containment, 1.0) |
| INF-106 | D15 gets one added sentence naming the new step. | source.md:279 | Task 13 (containment, 0.75) |
| INF-107 | Line 366 records that `dispatch=` still means the dispatch status and that `dispatched` was seen on 2026-11-19. | source.md:279 | Task 13 (containment, 0.917) |
| INF-108 | 7. Result block and references | source.md:281 | Task 3 (containment, 1.0) |
| INF-109 | `\| closeout.terminal \| status, detail, dispatch_id, handle, state \|` | source.md:283 | Task 3 (containment, 1.0) |
| INF-110 | `status` is `released`, `already_gone`, `kept`, `failed`, `not_applicable` or `null`. | source.md:285 | Task 1 (containment, 0.714) |
| INF-111 | A skill STOP prints all five keys `null` (no terminal step ran, so nothing is observed). | source.md:286 | Task 3 (containment, 0.727) |
| INF-112 | A usage stop still prints no block. | source.md:286 | Task 3 (containment, 0.8) |
| INF-113 | A `SETTLE_FAIL` of step (e) prints `status: kept` and `detail: not_reached`. | source.md:286 | Task 3 (containment, 1.0) |
| INF-114 | The terminal is not an item, like `closeout.audit` (`refs/result.md:26`): it adds no `escalations` entry and never turns `complete` into `partial`, also when it is `failed`. | source.md:287 | Task 3 (containment, 0.765) |
| INF-115 | a complete block can carry `failed` with `release_unknown`, and that is stated, not hidden. | source.md:287 | none (none, 0.429) |
| INF-116 | says the check still reads only `ISSUE` and `TASK` and ignores a `TERMINAL` line. | source.md:288 | Task 3 (containment, 0.889) |
| INF-117 | The direct-script route (`:59-67`) gains, after the `task` line and before `check`: | source.md:289 | Task 3 (containment, 0.778) |
| INF-118 | the paragraph at `:69` gains one sentence on `--handback-clear`. | source.md:289 | Task 3 (containment, 0.857) |
| INF-119 | after the `task:` group (`:22-26`) and before `escalations` (`:27`): | source.md:291 | Task 3 (containment, 1.0) |
| INF-120 | a `TERMINAL` row in the line-shape table (`:20-25`) and a paragraph with the five statuses and the closed tokens of 4.2. | source.md:302 | Task 3 (containment, 1.0) |
| INF-121 | Token rows use the first cell `terminal` | source.md:302 | Task 3 (containment, 1.0) |
| INF-122 | Each row has one plain meaning, not an escalation sentence, because no terminal token is an escalation. | source.md:302 | Task 3 (containment, 0.778) |
| INF-123 | moves F1 to F10 to verified and keeps the four facts still open. | source.md:302 | Task 3 (containment, 0.778) |
| INF-124 | 8. Contract edits (`src/superclaude/core/WORKER-CONTRACT.md`) | source.md:304 | Task 6 (containment, 0.857) |
| INF-125 | every phrase a test pins stays word for word | source.md:306 | Task 12 (containment, 0.6) |
| INF-126 | This design only adds sentences and re-subjects one clause, so it removes no pin. | source.md:306 | none (none, 0.556) |
| INF-127 | all six pinned phrases of `:4585-4596` are present | source.md:308 | none (none, 0.5) |
| INF-128 | `/sc:closeout` itself ends the finished worker's terminal by Orca's release operation (its `settle.sh terminal` step) and reports it in the `terminal` field of its result | source.md:310 | Task 6 (containment, 1.0) |
| INF-129 | the coordinator itself releases only a terminal that closeout kept, before a hand-back round, or on the person's own order | source.md:310 | Task 6 (containment, 1.0) |
| INF-130 | The O9 key-phrase tuple gains `/sc:closeout itself ends` and the limit `releases only a terminal that closeout kept, before a hand-back round`; no existing pin is removed. | source.md:312 | Task 12 (containment, 0.842) |
| INF-131 | add one sentence after the first | source.md:314 | Task 3 (containment, 1.0) |
| INF-132 | It passes `--handback-clear` with it only after it read its run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order of the person to keep that terminal or issue, and no open terminal ask. | source.md:314 | Task 7 (containment, 0.65) |
| INF-133 | (and `--handback-clear`, as the Closeout duty says) | source.md:316 | Task 6 (containment, 1.0) |
| INF-134 | and the coordinator releases a terminal that closeout kept only before a hand-back round or on the person's own order, without asking, and tells the owner afterwards in one line per pull request: | source.md:320 | Task 6 (containment, 0.842) |
| INF-135 | The pins `the owner's standing order of 2026-12-04` and `without asking, and tells the owner afterwards in one line per pull request` (`:5478-5479`) stay contiguous. | source.md:320 | none (none, 0.579) |
| INF-136 | verbatim (`:5480` and the weakening tests at `:5691-5693` and `:5700`) | source.md:321 | none (none, 0.571) |
| INF-137 | The coordinator reads the `terminal` field of the closeout result and records the mark from it with the mapping below | source.md:322 | Task 7 (containment, 0.8) |
| INF-138 | a Dispatch whose field shows `released` or `already_gone` is never released again by the coordinator. | source.md:322 | Task 7 (containment, 1.0) |
| INF-139 | `/sc:closeout` stays on the never-as-worker list: a worker never runs it, so closeout never releases a worker's own terminal. | source.md:323 | Task 7 (containment, 1.0) |
| INF-140 | A terminal kept this way is released by the coordinator only before a hand-back round starts, or on the person's own order. | source.md:324 | Task 7 (containment, 1.0) |
| INF-141 | The keep sentence itself, pinned at `:5498` and in the mutation at `:5694-5699`, is unchanged. | source.md:324 | none (none, 0.444) |
| INF-142 | insert the mapping as one sentence (no full stop inside it, because the vocabulary test splits sentences at full stops, and `shared-handle` must share a sentence with `waiting-on-person`) | source.md:325 | Task 7 (containment, 0.667) |
| INF-143 | Closeout's `terminal` field maps to marks as follows: `released` and `already_gone` record `terminal-released`; | source.md:325 | Task 7 (containment, 0.667) |
| INF-144 | `not_applicable` writes no mark and is reported once. | source.md:325 | none (none, 0.5) |
| INF-145 | Unchanged: `:456` (Post-merge finish opening), `:457` (the person-run notice, until OI-2 is answered), `:459` (Not-done result, OI-1), `:462` (Terminal accounting) and `:471` (Never). | source.md:327 | Task 7 (containment, 0.619) |
| INF-146 | it adds the acceptance requirement that no send ever targets a released terminal | source.md:329 | Task 7 (containment, 0.875) |
| INF-147 | 9. Test design | source.md:331 | Task 13 (containment, 1.0) |
| INF-148 | Run after every edit group: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q`. | source.md:333 | Task 13 (containment, 0.917) |
| INF-149 | The contract file is run in full, because several pins sit in tuples far from the lines edited. | source.md:333 | none (none, 0.417) |
| INF-150 | extend, keeping the old shape working for the existing `task` tests. | source.md:337 | Task 8 (containment, 0.625) |
| INF-151 | `worker-list` returns the verified shape of F1 and F2 | source.md:339 | Task 8 (containment, 0.714) |
| INF-152 | `worker-release --dispatch <id> --json` moves the matching row from `reclaimable` to `released`, answers `already_released` on a repeat, and honours `rules` for exit codes and a no-op. | source.md:340 | Task 8 (containment, 1.0) |
| INF-153 | the extended fake must keep that order so the old `task` tests stay green. | source.md:341 | Task 8 (containment, 0.778) |
| INF-154 | one assertion group per gate of 4.3, in gate order | source.md:343 | Task 2 (containment, 0.6) |
| INF-155 | refusals for `--dispatch` values `--run`, `--json`, empty, whitespace and a slash | source.md:347 | none (none, 0.5) |
| INF-156 | `--match differs` gives `merge_differs` with no Dispatch (paired) | source.md:348 | Task 2 (containment, 0.667) |
| INF-157 | neither makes a `gh` or `orca` call | source.md:348 | Task 2 (containment, 1.0) |
| INF-158 | both normal orders of the two `ISSUE` lines (INV-015) | source.md:349 | none (none, 0.286) |
| INF-159 | `done_unproven` on a bare `already_closed` (also the rerun case) and on `reason=NOT_PLANNED` | source.md:350 | none (none, 0.571) |
| INF-160 | `handback_pending`, `audit_escalated`, `audit_missing` | source.md:351 | Task 2 (containment, 1.0) |
| INF-161 | `dispatch_not_completed` for `dispatch=dispatched` and `dispatch=failed` | source.md:352 | Task 8 (containment, 1.0) |
| INF-162 | the flag lets the run go on | source.md:353 | Task 1 (containment, 0.75) |
| INF-163 | `not_merged`, `issue_changed` (open; `NOT_PLANNED`), `lookup_failed` when `gh` fails, each with no Orca call | source.md:354 | Task 8 (containment, 0.778) |
| INF-164 | no `orca` on the path is `no_orca`; `run: null` is `no_orca_run` | source.md:355 | Task 2 (containment, 0.667) |
| INF-165 | target on page 2 is found | source.md:356 | Task 9 (containment, 1.0) |
| INF-166 | `released` row: `already_gone`, no `worker-release` call, a second full run also `already_gone` | source.md:357 | Task 9 (containment, 1.0) |
| INF-167 | a snapshot that changes between the first read and the re-read gives zero releases and the tripped gate's token | source.md:358 | Task 9 (containment, 0.727) |
| INF-168 | exact Orca call order on success: `run-current`, snapshot, snapshot, `worker-release --dispatch ctx_1 --json`, snapshot | source.md:359 | Task 9 (containment, 1.0) |
| INF-169 | `check` ignores a `TERMINAL` line | source.md:361 | Task 3 (containment, 1.0) |
| INF-170 | the tokens of 4.2 match `refs/settle.md` | source.md:361 | Task 10 (containment, 1.0) |
| INF-171 | the `terminal` keys of `templates/result.md` match `refs/result.md` | source.md:361 | Task 10 (containment, 1.0) |
| INF-172 | the order of wave 2 steps (a) to (e) is pinned | source.md:361 | Task 10 (containment, 1.0) |
| INF-173 | the direct-script route and the skill route give the same eligibility, at most one release and the same field | source.md:361 | Task 10 (containment, 1.0) |
| INF-174 | the attestation travels from the command's option to step (e) to the script, and an absent flag keeps | source.md:361 | Task 10 (containment, 0.889) |
| INF-175 | `scripts/worktree_cleanup.py` never names `scheduled_tasks` | source.md:361 | Task 10 (containment, 1.0) |
| INF-176 | drops `worker-release` from its list (`:1438`) and asserts it occurs once, inside `cmd_terminal`. | source.md:365 | Task 8 (containment, 1.0) |
| INF-177 | split so `worker-release` stays banned in `branch-landed.sh` and is allowed only in `settle.sh`; `worker-stop`, `worker-abandon`, `worker-start`, send and terminal close stay banned everywhere. | source.md:366 | Task 8 (containment, 1.0) |
| INF-178 | a new full run with `terminal` has exactly one `task-update` and one `worker-release`. | source.md:367 | Task 10 (containment, 1.0) |
| INF-179 | Template test (`:3919`): gains the five `terminal` keys. | source.md:368 | Task 8 (containment, 1.0) |
| INF-180 | Unchanged: the 16-token pin (`:3234-3237`) and the four-verb task test (`:3346`). | source.md:369 | Task 10 (containment, 0.909) |
| INF-181 | `OPTION_ROWS` (`:14`) and the argument-hint pin (`:57`) gain `--handback-clear` | source.md:373 | Task 11 (containment, 0.889) |
| INF-182 | the options test (`:60-61`, named for three arguments) is renamed for four | source.md:373 | Task 11 (containment, 1.0) |
| INF-183 | the 100-line cap (`:107-108`) holds at exactly 100 | source.md:373 | Task 11 (containment, 0.857) |
| INF-184 | the Will lists stay equal (`:131-140`) | source.md:373 | Task 5 (containment, 0.8) |
| INF-185 | the plugin byte copy (`:66-71`, `:151`) passes after `make build-plugin` | source.md:373 | Task 11 (containment, 0.889) |
| INF-186 | The O9 tuple (`:4585-4596`) gains two pins and loses none. | source.md:377 | Task 12 (containment, 0.889) |
| INF-187 | `settlement_scope` (`:5477-5485`) keeps its seven pins and gains pins for | source.md:377 | Task 12 (containment, 0.857) |
| INF-188 | `settlement_not_done` (`:5496-5499`) is unchanged. | source.md:377 | Task 7 (containment, 0.75) |
| INF-189 | The mapping sentence gets its own pin. | source.md:377 | Task 7 (containment, 0.75) |
| INF-190 | New pins cover the wording added to `:451` and `:458`. | source.md:377 | Task 12 (containment, 0.857) |
| INF-191 | The closed vocabulary test (`:6030`) must pass unchanged. No existing pin or mutation (`:5691-5700`) is removed. | source.md:377 | none (none, 0.417) |
| INF-192 | 9.4 Requirement to check | source.md:379 | Task 14 (containment, 1.0) |
| INF-193 | 10. Live checks, and what this pull request can claim | source.md:389 | Task 14 (containment, 0.667) |
| INF-194 | The pull request therefore ships the default order of DD-10 and carries the procedure for the coordinator or the owner. | source.md:391 | none (none, 0.417) |
| INF-195 | V-1, before shape-dependent code is trusted | source.md:393 | none (none, 0.5) |
| INF-196 | record the fields of `.result.run` (the Run-id field) | source.md:395 | Task 13 (containment, 0.667) |
| INF-197 | confirm `scope.source` is `bound` and the rows are only that Run's | source.md:396 | Task 1 (containment, 0.833) |
| INF-198 | record the Task status and the Dispatch status; run `orca orchestration worker-release --dispatch <id> --json`; record the exit code | source.md:397 | Task 1 (containment, 0.846) |
| INF-199 | record the `dispatch=` value of the `TASK` line closeout prints | source.md:398 | Task 1 (containment, 0.857) |
| INF-200 | one end-to-end done closeout on a test Run with `--dispatch` and `--handback-clear` | source.md:400 | Task 14 (containment, 1.0) |
| INF-201 | Record the archive refusal on `.claude/scheduled_tasks.lock` before | source.md:400 | Task 14 (containment, 1.0) |
| INF-202 | Acceptance is never faked by deleting or whitelisting the lock. | source.md:400 | Task 14 (containment, 1.0) |
| INF-203 | 11. Risks, owner questions, and the smaller option | source.md:404 | none (none, 0.5) |
| INF-204 | no `orca` call in `settle.sh` has a timeout today, and the new calls follow that convention | source.md:406 | none (none, 0.5) |
| INF-205 | Questions for the owner, to put in the pull request | source.md:408 | Task 14 (containment, 0.8) |
| INF-206 | OI-1: D2 has the coordinator release a kept terminal before a hand-back round | source.md:410 | Task 6 (containment, 0.778) |
| INF-207 | OI-2: should the coordinator also release terminals closeout could not reach | source.md:411 | none (none, 0.5) |
| INF-208 | OI-3: closeout needs a done proof (4.4) | source.md:412 | Task 14 (containment, 0.6) |
| INF-209 | 12. Build order and checks | source.md:416 | Task 2 (containment, 0.75) |
| INF-210 | Run the existing closeout tests first to confirm nothing else moved (`bash -n` on the script too). | source.md:418 | Task 1 (containment, 0.6) |
| INF-211 | `refs/settle.md`, `refs/result.md`, `templates/result.md`; then the tests of 9.1 that pin them. | source.md:419 | Task 3 (containment, 0.75) |
| INF-212 | `SKILL.md` and `commands/closeout.md`; then 9.2. | source.md:420 | Task 5 (containment, 1.0) |
| INF-213 | `WORKER-CONTRACT.md` (sections 8) and 9.3; run the whole contract test file. | source.md:421 | Task 10 (containment, 0.75) |
| INF-214 | grep, then edit only the contradicting sentences | source.md:422 | Task 13 (containment, 1.0) |
| INF-215 | `make sync-dev`, `make build-plugin`, `make verify-sync`, `make lint`; the three test files | source.md:423 | Task 13 (containment, 0.7) |
| INF-216 | justify every hit (the new text adds none) | source.md:423 | none (none, 0.5) |
| INF-217 | Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. | source.md:424 | none (none, 0.556) |
| INF-218 | Commit on the feature branch, then `/sc:pr-submit --monitor 3`, with the owner's decided block in the body, the three questions above, and `Refs #1209`. | source.md:424 | none (none, 0.562) |
| INF-219 | Neighbouring work to re-check before the final push: #869 (other paragraphs of `WORKER-CONTRACT.md`) and #881 (what counts as ignored local state; it must not whitelist the lock). | source.md:426 | none (none, 0.556) |
| INF-220 | 13. Corrections from the plan review (regeneration brief) | source.md:428 | none (none, 0.167) |
| INF-221 | Where it disagrees with sections 1 to 12, this section wins. | source.md:430 | Task 2 (containment, 0.6) |
| INF-222 | The plan built from this design carries every correction below and does not repeat the defects they name. | source.md:430 | none (none, 0.2) |
| INF-223 | Blocking corrections | source.md:432 | none (none, 0.0) |
| INF-224 | Correction 1, plugin copies (replaces every mention of `make build-plugin` | source.md:434 | none (none, 0.571) |
| INF-225 | The copies are therefore made with `cp -p`, the source over its copy, for every file of `src/superclaude/skills/sc-closeout-protocol/` that exists in the plugin tree and for `src/superclaude/commands/closeout.md`, keeping the executable bit of `settle.sh` and `branch-landed.sh`, and checked with `cmp` over every file. | source.md:434 | Task 5 (containment, 0.815) |
| INF-226 | This is done twice: after the edits of `SKILL.md` and `closeout.md`, and again after the last edit under `src/superclaude/`. | source.md:434 | Task 13 (containment, 0.9) |
| INF-227 | The plugin copies are never edited in place. | source.md:434 | Task 5 (containment, 1.0) |
| INF-228 | Correction 2, test edits that the first tasks break. | source.md:436 | Task 8 (containment, 0.667) |
| INF-229 | All three are edited at the start of the first test task, before any acceptance check that runs the whole file `tests/skills/test_closeout_protocol.py` | source.md:436 | Task 8 (containment, 0.667) |
| INF-230 | Correction 3, never-a-worker pin. | source.md:438 | Task 7 (containment, 0.75) |
| INF-231 | `SKILL.md` holds no such sentence and none is added. | source.md:438 | Task 3 (containment, 0.667) |
| INF-232 | The pin of section 9.1 covers the command sentence and the contract clause only. | source.md:438 | Task 10 (containment, 0.857) |
| INF-233 | Correction 4, O9 pin text. | source.md:440 | Task 12 (containment, 0.75) |
| INF-234 | and it is added as a limit of the O9 row. | source.md:440 | Task 12 (containment, 1.0) |
| INF-235 | The row has one key phrase string, which stays as it is | source.md:440 | Task 12 (containment, 0.833) |
| INF-236 | Correction 5, write-verb classification. | source.md:442 | Task 2 (containment, 0.75) |
| INF-237 | The contract-test task adds an entry (category `never-worker`, reason `_CLOSEOUT_REASON`) for each new `gh pr` or `gh api` line of `settle.sh`, once the script text is final, and leaves no stale entry. | source.md:442 | Task 12 (containment, 0.818) |
| INF-238 | Medium corrections | source.md:444 | none (none, 0.0) |
| INF-239 | Only `completed` passes. A `TASK` line with no `dispatch=` value is `dispatch_not_completed` too | source.md:446 | Task 2 (containment, 1.0) |
| INF-240 | The gate 6 tests cover the missing value. | source.md:446 | Task 2 (containment, 0.6) |
| INF-241 | nothing in the edited Terminal settlement paragraph tells the coordinator to send an instruction to a terminal it has released | source.md:448 | Task 7 (containment, 1.0) |
| INF-242 | the pull request notes state the requirement as the acceptance check for whatever resolves the owner question OI-1 | source.md:448 | Task 14 (containment, 0.917) |
| INF-243 | requires `--repo` on every `gh issue` or `gh pr` text in `settle.sh`, comments included | source.md:452 | Task 2 (containment, 0.7) |
| INF-244 | New comments and reference text name such commands only with | source.md:452 | none (none, 0.5) |
| INF-245 | The pull request notes tell the pull request step to re-check the neighbouring work #869 and #881 before the final push. | source.md:454 | Task 14 (containment, 0.923) |
| INF-246 | Note corrections | source.md:456 | none (none, 0.5) |
| INF-247 | Constraints allow the package's own `./artifacts/` and the plugin byte copies of correction 1. | source.md:458 | none (none, 0.375) |
| INF-248 | The pull request notes also list the follow-up OI-10 (a Run past 100 rows) and the owner decision OI-8. | source.md:458 | Task 14 (containment, 0.923) |
| INF-249 | The documentation task depends on the test tasks it runs. | source.md:458 | Task 8 (containment, 0.667) |
| INF-250 | `SKILL.md` holds no `why=<token>` other than the 16 tokens and `gh_failed` (test `:3844-3845`). | source.md:458 | Task 4 (containment, 0.6) |
| INF-251 | The header Writes line of `settle.sh` does not name `worker-release`, so the verb occurs once. | source.md:458 | Task 2 (containment, 0.8) |
| INF-252 | The documentation task also updates the closeout line of `docs/user-guide/commands.md` (line 107) so it no longer describes closeout without a terminal release. | source.md:458 | Task 13 (containment, 0.812) |
