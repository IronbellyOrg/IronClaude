d44863006de910297d2d3e414f7502c593de67a5
Review one task for spec compliance.

Task brief: 
## Task 8: Record the owner's D1 and D2 answers and the seven outcomes in the guide

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7

Covers: REQ-1324001, REQ-1324002

The owner's answers are inputs, not something to write from memory. D1 asks whether to keep the rule that an engine module gets at most two attempts per cycle (`RETRY_AFTER` and the retry clause of `is_due` in `src/superclaude/cli/engine/schedule.py`). D2 asks whether to keep counting a `latest.json` that was not written as `degraded` (`REASON_LATEST` in `src/superclaude/cli/sweep/module.py`, set in `SweepModule.output`). The recommendation of the earlier plan is keep for both. If no answer from the owner is in this session yet, ask before writing: end the message with one line that starts `DECISION NEEDED:` stating D1 and D2 with their options (keep, change the bound or classification, leave open) and what each does, and write nothing about D1 and D2 until the answer arrives. A "change" or "leave open" answer is recorded as given and reported as a follow-up; this plan changes no engine rule.

Then update `docs/developer-guide/sweep-engine.md`: in "Open items for the owner" replace item 2 (the five follow-up candidates) with the outcome of each of (a) to (g) and the test that proves it (read the section and the Follow-ups table first; the line numbers moved when other items were edited); update the last paragraph (the retry rule and the `latest.json` rule "still wait for the owner's confirmation") and any other D1 or D2 sentence the section on the due rule and the module table holds, to state the owner's answer and its date; in the table row FU-8 say item (b) is done and the rest remains, and in FU-9 say the `RUN_LEDGER_ORCA` cursor clause is done (shape checked in the ledger, real Orca cursors not verified live). Also update `docs/developer-guide/orchestration-cli-internals.md` (the sentence that a complete scan records `last_scan_at`, and the `net-status` sentence) and `docs/user-guide/run-ledger.md` (the `last_scan_at` sentence) for items (c) and (d): a payload without a root is unknown coverage, and `check` records the time only when it finds nothing to relay while `send` records it after a complete scan.

Acceptance criteria:
- T8.AC1: The guide's "Open items for the owner" section states the owner's answer to D1 and to D2 with the date, and no sentence in the guide still says either rule waits for the owner (search for "confirmation" and "owner-pending").
- T8.AC2: Each of (a) to (g) has an outcome line naming its test, and the guide still says that `engine tick` and the ask-net automation are not switched on.
- T8.AC3: The two other docs describe the new `last_scan_at` and missing-root behaviour, and no doc still says `check` stamps the time before any send.
- T8.AC4: `uv run pytest tests/engine tests/asks tests/sweep -q` passes, `uv run pytest tests/paid/test_harness.py -q` passes, and `uv run ruff check src tests` reports nothing for the touched files.

Global constraints: 
- Issue 1330 is merged (PR 1335), so the checkout root rule it set is already in the code this plan reads: `src/superclaude/cli/asks/module.py` passes `root=Path(".")` and ignores it, and a sweep payload gets `scope.root` from `_find_root(Path.cwd())` in `src/superclaude/cli/sweep/commands.py`. Do not touch the per-variable environment cleaning in `src/superclaude/cli/engine/worker.py`.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation on. No task starts a paid or live Orca session; every test uses fakes.
- Never pass Orca link flags; any pull request goes only to IronbellyOrg/IronClaude.
- The seven fixes are independent; keep each one a separate commit-sized change. A change to the retry bound (D1) or to the degraded classification (D2) is out of scope: only the owner's answer is recorded here.
- Edit only `src/superclaude/`, `tests/` and `docs/`; never stage or edit `.claude/` copies.

Start sha: d44863006de910297d2d3e414f7502c593de67a5
Diff against the start snapshot: 
diff --git a/docs/developer-guide/orchestration-cli-internals.md b/docs/developer-guide/orchestration-cli-internals.md
index 0d19ead9a..d7c473337 100644
--- a/docs/developer-guide/orchestration-cli-internals.md
+++ b/docs/developer-guide/orchestration-cli-internals.md
@@ -49,7 +49,7 @@ It is the one command group of the three that sends Orca messages. `asks relay -
 - **`--check`** is the precheck of the timer. Exit 0 means "run the relay agent": something is pending, coverage of the scan is unknown, or the scan failed. Exit 1 means a complete scan found nothing to relay. Every error exits 0, so a broken scan is never read as "nothing to relay".
 - **`--send`** relays every unrelayed ask once and prints a JSON summary with `scan` (`complete`, `coverage-unknown` or `failed`), `relayed`, `failed` and `skipped`. Exit 0 when the scan did not fail and nothing failed, 1 otherwise, and 3 (message `lock-timeout: ...` on stderr) when the ledger lock is not free. When the sweep read no single Run, each ask is reported as failed with "no single Run to send to".
 - The body of a message starts with `[ASK-RELAY] <ask id>`, then `Kind`, `Handle` and `First seen`, then the question and numbered options word for word. It adds a line saying a copy may already have been sent when a send is uncertain.
-- A complete scan records its time as `last_scan_at` in the Run ledger (see [Run ledger](../user-guide/run-ledger.md)). The sweep report shows that time and flags it when it is older than the delivery limit.
+- A complete scan records its time as `last_scan_at` in the Run ledger (see [Run ledger](../user-guide/run-ledger.md)). `--check` records it only when it finds nothing to relay; `--send` records it after a complete scan. A payload without a usable `scope.root` is unknown coverage, never a complete scan, so it records nothing. The sweep report shows that time and flags it when it is older than the delivery limit.
 
 ### The ask ledger (`store.py`)
 
@@ -65,7 +65,7 @@ The same ask id with a different payload (kind, question or options) is quaranti
 The "net" is one recurring Orca automation that runs the relay on a timer (`net.py`). Its fixed values: name `ironclaude-ask-net`, trigger `*/5 * * * *` (every 5 minutes), provider `claude`, extra agent argument `--model sonnet`, a fresh session each time, a precheck of `superclaude asks relay --check` with a 120 second timeout, and a prompt that tells the agent to run `superclaude asks relay --send`, report its output and change nothing else.
 
 - `asks install-net --workspace <selector>` (the selector names the coordinator's worktree, for example `path:/x`) lists Orca automations and creates the job only when none with that name exists. It prints JSON with `status` `exists`, `created`, `would-create` (with `--dry-run`, which creates nothing and prints the Orca argv) or `failed`. An existing job that is disabled is reported, never switched on. The help text says the first creation needs the owner's go in chat first; the command itself does not ask.
-- `asks net-status` prints JSON with `installed`, `enabled`, `last_scan_at` and `lapsed`, and exits 0 only when the job exists, is not disabled, and a complete scan time exists that is 600 seconds old or less (the delivery limit). Otherwise it exits 1.
+- `asks net-status` prints JSON with `installed`, `enabled`, `last_scan_at` and `lapsed`, and exits 0 only when the job exists, is not disabled, and a complete scan time exists that is 600 seconds old or less (the delivery limit). Otherwise it exits 1. While an ask is waiting to be relayed, `--check` leaves the time alone, so the age grows until `--send` has scanned and recorded it.
 
 ## `superclaude estimate`
 
diff --git a/docs/developer-guide/sweep-engine.md b/docs/developer-guide/sweep-engine.md
index 6c70f8606..ffc27276e 100644
--- a/docs/developer-guide/sweep-engine.md
+++ b/docs/developer-guide/sweep-engine.md
@@ -47,7 +47,7 @@ Stage 1 changes no behaviour. It adds one package, `src/superclaude/cli/engine/`
 
 `engine/registry.py` `validate` rejects a set of tick modules unless each has `timeout_s < cadence_s` and the timeouts plus 30 s fit in 240 s (Stage 1: 100 + 30 = 130).
 
-**How an output becomes a status** (applied by `engine/worker.py`): `ok` false, an exception, or an exception past the module's deadline is `failed`; `ok` true with a `reason` is `degraded` and the reason is the `reason_code`; anything else is `success`. Only `success` moves `last_success_at` and `last_complete_scan_at`. A kill writes nothing: the record stays `running` and the next tick marks it `interrupted`. For the sweep module `degraded` means the published payload's `ask_coverage.complete` is not the boolean `true`, or `latest.json` was not written (an owner-pending rule, see the open items).
+**How an output becomes a status** (applied by `engine/worker.py`): `ok` false, an exception, or an exception past the module's deadline is `failed`; `ok` true with a `reason` is `degraded` and the reason is the `reason_code`; anything else is `success`. Only `success` moves `last_success_at` and `last_complete_scan_at`. A kill writes nothing: the record stays `running` and the next tick marks it `interrupted`. For the sweep module `degraded` means the published payload's `ask_coverage.complete` is not the boolean `true`, or `latest.json` was not written (the owner kept this rule on 2026-12-13, see the open items).
 
 **How the two modules map onto the stages.** The sweep module (`sweep/module.py`) holds the collect, classify, render and publish block that `sweep run` used to hold; `run` calls it and keeps its argument checks, exit codes and the `[sweep <stage>] ...` stderr lines. The asks module (`asks/module.py`) is coarse on purpose: `process` calls `relay.check` whole, because `check` is the safety path and must keep failing open (exit 0 runs the relay agent, exit 1 only when a complete scan found nothing).
 
@@ -89,7 +89,7 @@ Each step was one reviewable change, gated by the whole-tree `uv run pytest` com
 | Step | Change |
 |---|---|
 | S0 | No code. Record the collected and failing test ids and the commit sha. |
-| S1 | `sweep/contract.py` and `tests/sweep/test_relay_contract.py` with the per-field mutation table (`scope.root` and `scope.runs` must fail the test). |
+| S1 | `sweep/contract.py` and `tests/sweep/test_relay_contract.py` with the per-field mutation table (`scope.runs` must fail the test; a payload without `scope.root` is unknown coverage and fails open, issue 1324). |
 | S2 | `tests/asks/test_failclosed_sentinels.py`, the constant pins, the `run-current` pin and the paid-harness argv test. |
 | S3 | Move `parse_time`, then `iso_utc` and `utc_now`, to `engine/clock.py`. |
 | S4 | Move `LockTimeout`, `LOCK_TIMEOUT_SECONDS`, `locked` and `write_atomic` to `engine/state.py`; `ledger.py` keeps a thin `locked` wrapper. |
@@ -141,16 +141,25 @@ Filing these as GitHub issues waits for the owner. Until then this table is wher
 | FU-5 | Remove the re-exports after moving the in-repo importers; narrow the `asks/` import rule | FU-1 is merged | no module imports a moved name from its old place, the re-export comments are gone, and the import-rule test is narrower |
 | FU-6 | Helper defects: `locked` waits by default, and `write_atomic` does not sync the folder | Stage 1 is merged | both are fixed with a test each, as separate changes from any move |
 | FU-7 | Cutover step 2: the engine wake send, the asks join the tick, `net.TRIGGER` derived, the automation switched off in the same owner step with its rollback written out | every step-2 precondition is met, including the X-006 live check, and the owner says go | the asks run from the tick, the automation is off, and the rollback is tested |
-| FU-8 | Make `check` and `_resolve_run` fail open on every `Exception` (some exits go from 1 to 0) | the owner says go | no unexpected exception can end `asks relay --check` with exit 1 |
-| FU-9 | Engine-owned read budgets and terminal-read timeouts (issue 757 Phase C); the sweep's reads use `ctx.deadline` through `call_timeout`, and `RUN_LEDGER_ORCA` meets the cursor shape Orca returns | FU-3 is merged, or the coordinator's terminal reads need it | every external call of a module is capped by the time left in the module's deadline |
+| FU-8 | Make `check` and `_resolve_run` fail open on every `Exception` (some exits go from 1 to 0) | the owner says go | no unexpected exception can end `asks relay --check` with exit 1. Item (b) is done (issue 1324): `probes.bind_run` turns the `ValueError` of a refused Orca argv into a `BindingError`, so `check` fails open and `send` fails. The rest remains. |
+| FU-9 | Engine-owned read budgets and terminal-read timeouts (issue 757 Phase C); the sweep's reads use `ctx.deadline` through `call_timeout`, and `RUN_LEDGER_ORCA` meets the cursor shape Orca returns | FU-3 is merged, or the coordinator's terminal reads need it | every external call of a module is capped by the time left in the module's deadline. The `RUN_LEDGER_ORCA` cursor clause is done (issue 1324): `ledger._fetch_workers` refuses a cursor outside the policy's shape before it sends it back. Real Orca cursors are not verified live. |
 
 ## Open items for the owner
 
-Decisions the design leaves to the owner. None is taken here.
+Decisions the design leaves to the owner. Items 1, 3 and 4 are still open; items 2, 5 and 6 are answered or closed, with the date.
 
 1. **Switch the ask-net automation back on now, or keep it off until cutover step 2?** It is installed and switched off. Switching on makes the paid agent relay asks every 5 minutes again while the engine is built, at today's cost per run. Keeping it off means no ask is relayed until step 2.
-2. **File five follow-up candidates as issues?** (a) a manual `asks relay` from another checkout can close a different root's transcript asks; (b) wrap the `ValueError` from `probes._orca` so it fails open; (c) a payload without `scope.root` counts as coverage unknown; (d) `check` stamps `last_scan_at` before any send; (e) the precheck's 120 s budget starts after interpreter start.
+2. **The follow-up candidates (a) to (g): fixed in issue 1324, nothing to file.** Each has a test that failed before the fix. The ask-net automation and `engine tick` stay switched off.
+   - (a) A manual `asks relay` from another checkout cannot close a different root's transcript asks: ledger rows keep a `project_key`, and a scan closes only rows whose key it could see. Tests: `test_a_scan_closes_only_rows_whose_project_key_it_could_see` and `test_a_relay_from_another_checkout_cannot_close_this_roots_transcript_ask` in `tests/asks/test_asks.py`.
+   - (b) A refused Orca argv no longer escapes `probes.bind_run` as a `ValueError`; it fails open in `check` and fails `send`. Tests: `test_bind_run_fails_open_when_the_orca_argv_is_refused` in `tests/sweep/test_probes_allowlist.py` and `test_a_refused_run_current_argv_fails_open_in_check_and_fails_the_send` in `tests/asks/test_run_discovery.py`.
+   - (c) A payload without a usable `scope.root` is unknown coverage. Tests: `test_a_payload_without_a_usable_scope_root_is_unknown_coverage` in `tests/asks/test_asks.py`, and `scope.root` is now `fail-open` in the mutation table of `tests/sweep/test_relay_contract.py`.
+   - (d) `check` records `last_scan_at` only when it finds nothing to relay; `send` records it after a complete scan. Test: `test_check_with_a_pending_ask_records_no_scan_time_and_send_then_records_it` in `tests/asks/test_asks.py`.
+   - (e) The precheck's time budget now subtracts a start-up allowance (`STARTUP_ALLOWANCE_S`, 10 s) and two lock waits from the 120 s limit, so `CHECK_BUDGET_S` is 90 s. Tests in `tests/asks/test_module_check.py`: `test_the_check_budget_is_the_precheck_limit_less_startup_and_two_lock_waits` and `test_the_deadline_for_the_module_and_the_sweep_timeout_follow_the_startup_budget`.
+   - (f) The paid-harness enumerator lists the one spread call `*argv` of `install_real_net` as the automation create argv and fails on any other spread call. Tests: `test_any_other_spread_orca_call_makes_the_enumeration_fail` in `tests/asks/test_sentinel_pins.py` and `test_the_create_argv_the_harness_sends_matches_the_enumerated_one` in `tests/paid/test_harness.py`.
+   - (g) `ledger._fetch_workers` checks a `worker-list` cursor against the shape `RUN_LEDGER_ORCA` enforces. Tests in `tests/sweep/test_ledger_input.py` (`test_a_cursor_outside_the_policy_form_fails_before_the_next_call`, `test_the_ledgers_cursor_pattern_is_the_one_the_policy_uses`) and `test_the_ledger_accepts_a_cursor_exactly_when_the_policy_does` in `tests/engine/test_allowlist_sweep.py`. Real Orca cursors are not verified live (FU-9).
 3. **Run the live send check (X-006)?** One real status message sent with `orchestration send` from a cron process to a throwaway Run. A pass clears one precondition of cutover step 2.
 4. **The order with issue 1285.** Recorded by the owner (see the move order above), and listed because the design left it open.
+5. **D1, the retry rule: answered.** The owner answered keep on 2026-12-13 (relayed by the coordinator in chat): an engine module gets at most two attempts per cycle (`RETRY_AFTER` and the retry clause of `is_due` in `engine/schedule.py`). No code changed.
+6. **D2, a `latest.json` that was not written: answered.** The owner answered keep on 2026-12-13 (relayed by the coordinator in chat): it still counts as `degraded` (`REASON_LATEST` in `sweep/module.py`, set in `SweepModule.output`). No code changed.
 
-Design details still to confirm: the exit codes of `engine tick`, the names `TickBusy`, `is_due`, `ModuleState`, `read_module_state` and `write_module_state`, and the JSON shape of the `engine tick` result. The retry rule per cycle (at most two attempts) and the rule that a `latest.json` that was not written counts as `degraded` are implemented as written and still wait for the owner's confirmation.
+Design details still to confirm: the exit codes of `engine tick`, the names `TickBusy`, `is_due`, `ModuleState`, `read_module_state` and `write_module_state`, and the JSON shape of the `engine tick` result. The retry rule per cycle (at most two attempts) and the rule that a `latest.json` that was not written counts as `degraded` are implemented as written, and the owner kept both on 2026-12-13 (items 5 and 6 above).
diff --git a/docs/user-guide/run-ledger.md b/docs/user-guide/run-ledger.md
index 962a65662..cd98ef036 100644
--- a/docs/user-guide/run-ledger.md
+++ b/docs/user-guide/run-ledger.md
@@ -15,7 +15,7 @@ Source issue: IronbellyOrg/IronClaude#895. The schedule and the hook registratio
 - It is rebuilt from scratch every time, so a settled Run drops out on the next build. No age cutoff exists: a Run held in only by an old `ready` or `blocked` Task stays until that Task is settled. `superclaude sweep ledger --dry-run` prints how many Runs are in that state, so the owner can decide on a cutoff.
 - Safe failure: on any Orca failure, or on a result that looks broken (no worktrees listed, no Runs listed while a ledger exists, or zero Runs kept while the old ledger had Runs and a Run is under 24 hours old), the old ledger is left untouched, one reason starting `orca-failure:` or `implausible:` goes to stderr, and the exit code is 1. Exit 2 is a usage error and exit 3 is a lock timeout. `--accept-empty` overrides only the zero-Runs check.
 - `superclaude sweep ledger --add <run_id>` appends one Run to the existing ledger at once, with no Orca call. The hook below uses it.
-- The ledger file also holds one more field, `last_scan_at`: the time of the last complete ask scan, written by `superclaude asks relay` (master only; see [Ask relay](orchestrator-mode.md#ask-relay)). It is absent until the first scan, a rebuild carries it over, and the relay never creates a ledger just to hold it (with no readable ledger the time is not recorded). The sweep report reads it to show whether the ask safety net has lapsed.
+- The ledger file also holds one more field, `last_scan_at`: the time of the last complete ask scan, written by `superclaude asks relay` (master only; see [Ask relay](orchestrator-mode.md#ask-relay)). `--check` writes it only when it finds nothing to relay, and `--send` writes it after a complete scan; a scan whose payload has no usable root counts as coverage unknown and writes nothing. It is absent until the first scan, a rebuild carries it over, and the relay never creates a ledger just to hold it (with no readable ledger the time is not recorded). The sweep report reads it to show whether the ask safety net has lapsed.
 
 ## Schedule for Coder#545 to register
 


Codegraph context: index_state: fresh; checked_at: 2026-12-13T03:31:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1324; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1324. Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (context only): Docs-only task: no symbol changed. The docs name tests and symbols that exist (checked by grep): RETRY_AFTER and is_due in src/superclaude/cli/engine/schedule.py, REASON_LATEST in src/superclaude/cli/sweep/module.py, STARTUP_ALLOWANCE_S in src/superclaude/cli/asks/commands.py, and the tests of tasks 1-7. Owner answer D1 = keep, D2 = keep, relayed by the coordinator in chat on 2026-12-13 (user message of this session, ask: "1324 keep both D1 and D2"). No code changed for D1/D2.
Final run: uv run pytest tests/engine tests/asks tests/sweep -q = 1702 passed; tests/paid/test_harness.py = 128 passed; ruff check src tests clean (artifacts/t8-test.log).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
