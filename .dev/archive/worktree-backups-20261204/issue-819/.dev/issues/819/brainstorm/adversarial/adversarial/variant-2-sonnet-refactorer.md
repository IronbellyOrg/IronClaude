# Spec: W11, one retry of an unknown launch outcome (issue 819)

Variant: refactorer. Aim: the smallest change that reuses `retry_argv`, `mark_unknown`, the stored `launch_cwd` and the saved prompt that already exist.

Labels: VERIFIED means I read it in a repo file. UNVERIFIED means it needs the live test FU-1. All Orca facts below come from the enrichment note (Orca's JavaScript read, never run), so every Orca fact is UNVERIFIED.

## 1. Goal and non-goals

Goal: when a launch ends `unknown` and Orca gave an operation id, the watcher replays that id once, so at most one session exists and the entry ends `claimed`, or is reported for a person.

Non-goals:
- No second fresh launch, ever. A replay is the only thing the watcher may add.
- No loop. One retry per entry, spent for good.
- No new text in `--prompt`; no new files, daemon or config key.
- No change to day-cap counting (`launches` stays 1).
- Q2 is not decided here.

## 2. Functional requirements

- FR-1. The watcher retries only an entry in state `unknown` that has a valid `operation_id`, a `launch_cwd`, a saved prompt that passes `PROMPT_PATTERN`, and no spent-retry mark.
- FR-2. Before any retry call, the cycle re-reads the claim marker. If a marker exists at or after `pending_at` minus 300 s, the entry moves to `claimed` (T-10) and no retry runs.
- FR-3. The retry argv is built by `launch.retry_argv` (VERIFIED, `launch.py:169-182`), run with `cwd=launch_cwd`, under the same 120 s timeout.
- FR-4. The spent-retry mark is saved to the store before the retry call, as `pending` is saved before a launch (VERIFIED pattern, `cycle.py:1343`). A crash after the save never causes a second retry.
- FR-5. An entry whose mark is set is never retried again, across cycles and restarts.
- FR-6. A retry reply of success with a valid id moves the entry to `launched` (lease), then a later cycle finds the marker and sets `claimed`.
- FR-7. A retry reply that is lost, times out, is non-JSON, or is refused as unknown or expired leaves the entry `unknown`, mark set, reported by `status`, exit 7 for that cycle.
- FR-8. A retry reply that Orca classes as `failed` (proves nothing started) ends the entry in the state chosen in section 3.5.
- FR-9. An `unknown` entry with no operation id is never retried; `status` keeps saying a person must look.
- FR-10. A retry never runs when the cycle is out of launch budget (`deadline.launch_allowed()`, VERIFIED `cycle.py:1346`); it waits for the next cycle.
- FR-11. `status` prints the retry command only for entries whose mark is not set; for a spent entry it prints "retry spent" and the reason.
- FR-12. No launch argv other than `launch_argv` and `retry_argv` is ever run, and the retry id passes `OPERATION_ID_PATTERN` (VERIFIED, `launch.py:73`).

## 3. Design direction

### 3.1 Where the retry runs: the next cycle

Run it in the next cycle, not the same one. Reasons: the 240 s cycle deadline already holds a 120 s launch (design constraint in the brief); the next cycle re-reads the claim marker first (FR-2), which is the cheapest proof that no session exists; Orca's replay window (about 48 h, UNVERIFIED) fits many cycles. This also keeps `_launch` untouched in shape: the first launch still ends `unknown`, exit 7, as today (VERIFIED `cycle.py:1362-1366`).

Cost: one cycle of delay. Accepted.

### 3.2 How the record remembers the one retry

Smallest option: reuse `last_reason`, no schema bump. Today `mark_unknown` writes `last_reason="launch_unknown"` (VERIFIED `record.py:651`). Add one new function `mark_retry_started` (unknown to unknown, `last_reason="retry_started"`), saved before the call. After the call the reply sets `last_reason` to `retry_unknown`, or moves the state. "Spent" means `last_reason` is not `launch_unknown`.

Check before building: `record.py` says `last_reason` "is checked as a ..." (line 240, text cut off in my read). If it is validated against a fixed set, add the new values to that set. If it turned out to be too loose to carry meaning, the fallback is a new `retry_spent: bool` field with `SCHEMA_VERSION` 2 to 3 and a migration step next to the one at `record.py:274`. That is the bigger change; take it only if the reviewer rejects reuse of `last_reason`.

### 3.3 What each Orca reply does to the entry

| Reply to the retry | Entry |
|---|---|
| Success, valid id | `unknown` to `launched` (new transition T-14), `last_reason="launched"`; claim marker later gives `claimed` |
| Lost, timeout, non-JSON, exit non-zero | stay `unknown`, `last_reason="retry_unknown"` |
| Refused `unknown` or `expired` | stay `unknown`, `last_reason="retry_refused_unknown"` |
| Refused `unsupported` | stay `unknown`, `last_reason="retry_unsupported"` |
| Refused `failed` | see 3.5 |
| Claim marker found before the call | `claimed` (T-10), no call |

`record.py` today has no unknown-to-launched edge (VERIFIED: T-6 and T-10 only, design lines 490 and 494), so T-14 is one new row plus one table-driven test case.

### 3.4 Files

- `launch.py`: add `Launcher.retry(orca, worktree, prompt, operation_id, timeout)` and `OrcaLauncher.retry`, which runs `retry_argv` with `cwd=str(worktree)` and maps through `outcome_of` plus a refusal classifier (section 5, step c). `outcome_of` stays as it is.
- `record.py`: `mark_retry_started`, `mark_retry_result` (or two small functions), T-14.
- `cycle.py`: one new step before discovery of new work: for each eligible `unknown` entry, at most one per cycle, run FR-2 then FR-4 then the call. Nothing else in `_launch` changes. `status_report` (VERIFIED `cycle.py:1634-1651`) adds the "retry spent" branch.
- Status output: `retry` rows gain `spent` and `reason`; `argv` is null when spent.
- Design doc `docs/designs/issue-watcher.md`: NG-5 (line 76), AC-9 (line 903), FR-015 text, C20 (line 107), FU-8 (line 881), the T table (lines 490-494). Rewrite NG-5 and AC-9 to "at most one automatic replay of Orca's own operation id; never a fresh launch". Needs the owner's approval in chat.
- Runbook (setup runbook 11.4 and the FU-8 lines): say the watcher retries once itself and what a spent entry means; keep the manual `reset N --forfeit-guarantee` path.

### 3.5 The `failed` ending

The brief says the entry ends `claimed` or `failed`. VERIFIED conflict: `record.py:227` rejects a `failed` entry with `launches` 1, and `launches` is 1 here. Moving to `failed` would need `launches` back to 0, which hands back a day-cap slot and allows a fresh launch. That breaks "no second session" unless Orca's `failed` class is proven to mean nothing started (UNVERIFIED).

Recommendation: until FU-1 proves it, a `failed` refusal ends in `abandoned` with `last_reason="retry_refused_failed"`, reported, and a person resets it. If FU-1 proves `failed` is safe, add a T-15 to `failed` with `launches` 0 as a follow-up.

## 4. Id-path prerequisite

`OPERATION_ID_PATHS` is `receipt.operation_id` and `error.operation_id` (VERIFIED, `launch.py:79-82`, marked PROPOSAL, UNVERIFIED). Orca's source suggests `result.operationId` on success and `error.data.operationId` on the lost reply, camelCase (UNVERIFIED). If so, every real launch is stored `unknown` with no id (`no_operation_id`, VERIFIED path `launch.py:400-401`), and FR-1 would be moot or, worse, a wrong path fix would make it fire on every launch.

So the path fix ships first, as its own change:
1. Record real success and lost-reply replies in FU-1.
2. Replace `OPERATION_ID_PATHS` with the observed paths; replace the two `_assumed_shape` fixtures with the recorded replies.
3. Only then merge the retry. Gate: a test that a recorded success reply gives `launched`.

Cheap guard to add with the fix: the retry step requires `last_reason == "launch_unknown"` and `detail` in (`timeout`, `op_unknown`), not `no_operation_id`. Reason: a missing id means a reply we cannot read, not a lost one.

## 5. Unverified assumptions

| # | Assumption (all UNVERIFIED) | Live-test step that settles it | Fallback if unfavourable |
|---|---|---|---|
| a | Id sits at `result.operationId` / `error.data.operationId` on stdout with `--json` | FU-1: one real launch, one forced lost reply; save both | Use the observed paths; if the lost-reply error has no id, FR-9 applies and W11 retries nothing |
| b | `--retry-launch <id>` of a known id returns the original result and starts no second session | FU-1: launch, drop the reply, replay once, count sessions in the worktree | If a second session appears, cancel W11; keep the manual `status` command |
| c | Refusals are distinguishable: `unknown`/`expired`/`unsupported` versus `failed` | Replay a made-up valid-format id and an expired id; save the error code | Treat every refusal as `unknown` (never `failed`), which is the safe side |
| d | A replay needs the same directory and host | Replay once from another directory | None needed; we already pass `cwd=launch_cwd` |
| e | Replay window about 48 h | Not worth testing live; read the doc quote | Retry only if `pending_at` is under 24 h old (the existing stale threshold) |
| f | The 120 s timeout is enough for a replay | Time one replay | Raise only the retry timeout, not the launch one |

## 6. Test plan (named cases)

- `test_retry_first_reply_lost_then_success`: launch gives `unknown` with id; next cycle retries; entry `launched`; later cycle `claimed`.
- `test_retry_also_lost`: retry times out; entry `unknown`, `retry_unknown`; third cycle runs no retry.
- `test_retry_refused_unknown_id`: Orca refuses the id as unknown; entry stays `unknown`, `retry_refused_unknown`, reported.
- `test_retry_skipped_when_claim_marker_present`: first launch really worked; marker found; entry `claimed`; retry runner never called.
- `test_retry_not_run_without_id` and `test_retry_not_run_without_saved_prompt_or_cwd`.
- `test_retry_mark_saved_before_call`: crash injected inside the runner; reload; no second retry.
- `test_retry_refused_failed_goes_abandoned` (3.5).
- `test_retry_respects_launch_budget`.
- `test_retry_argv_matches_launch_argv_plus_flag` and `test_retry_runs_in_launch_cwd`.
- `test_t14_table`: unknown to launched allowed; every other new pair still raises `TransitionError`.
- `test_status_spent_retry_prints_no_argv`.
- `test_id_paths_match_recorded_replies` (prerequisite).

## 7. Q2, one plain question

Q2: Do you accept the full original argv plus `--retry-launch <id>` (design C20, what `status` prints today) as the retry form, or do you want FR-015's short form `<orca> agent launch --retry-launch <id> --json`?

- Answer A: full argv form. Matches Orca's help quote and reuses `retry_argv` unchanged; no new code path. Recommended.
- Answer B: short form. Smaller command, but it drops `--agent`, `--worktree`, `--prompt` and may not satisfy "same command" (UNVERIFIED); needs a second argv builder and a live test of it.
- Answer C: neither, keep the manual retry. W11 closes as not done; NG-5 and AC-9 stay as written.

Answer line for you: `Q2: A` or `Q2: B` or `Q2: C`. Not assumed answered.

## 8. Risks

- Orca replay may start a second session (assumption b). Biggest risk; FU-1 gates the whole build.
- Wrong id path would fire a retry on every launch (section 4). Mitigated by shipping the path fix first and the `detail` guard.
- Reusing `last_reason` as the retry mark is a little implicit. Mitigated by named constants and a test; schema bump is the fallback.
- The `failed` ending conflicts with the `launches` invariant (3.5); the safe default is `abandoned`.
- Next-cycle retry delays recovery by one cycle; accepted.
- Doc edits to NG-5 and AC-9 need owner approval in chat, not in a file.
- No code or live Orca call was made for this spec.
