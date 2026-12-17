---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261213-030927
version: "1"
priority: Medium
created_date: "2026-12-13"
---

# Sweep Engine follow-ups from issue 1210: seven small fixes and two owner rules

Source: ./source.md
Goal: Items (a) to (g) of issue 1324 are each fixed with a test that fails before the fix, and the owner's answers to the two rules D1 (at most two attempts per cycle) and D2 (a latest.json that was not written counts as degraded) are recorded in the Sweep Engine guide.

## Constraints

- Issue 1330 is merged (PR 1335), so the checkout root rule it set is already in the code this plan reads: `src/superclaude/cli/asks/module.py` passes `root=Path(".")` and ignores it, and a sweep payload gets `scope.root` from `_find_root(Path.cwd())` in `src/superclaude/cli/sweep/commands.py`. Do not touch the per-variable environment cleaning in `src/superclaude/cli/engine/worker.py`.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation on. No task starts a paid or live Orca session; every test uses fakes.
- Never pass Orca link flags; any pull request goes only to IronbellyOrg/IronClaude.
- The seven fixes are independent; keep each one a separate commit-sized change. A change to the retry bound (D1) or to the degraded classification (D2) is out of scope: only the owner's answer is recorded here.
- Edit only `src/superclaude/`, `tests/` and `docs/`; never stage or edit `.claude/` copies.

## Phase 1: Ask relay scope and timestamp fixes

## Task 1: Count a sweep payload without scope.root as unknown ask coverage (item c)

Covers: REQ-1324001

In `src/superclaude/cli/asks/relay.py` add a private helper `_scope_root(payload)` that returns `payload["scope"]["root"]` only when `scope` is a dict and the root is a non-empty string, else None. Make `coverage_unknown` return True first (before its `ask_coverage` branch) when the helper gives None, and make `own_project_asks` read the root through the same helper. Also make `single_run` read `runs` only when `scope` is a dict, so a non-dict `scope` gives no Run (F-1: today a `scope` that is not a dict raises AttributeError in `own_project_asks` and in `single_run`, which `_scan` and `send` call; the handler of `relay.check` does not name it and `relay.send` has no handler). Update the `coverage_unknown` docstring. Effect: `relay._scan` then passes `coverage_complete=False` to `store.observe`, so nothing is closed, `relay.check` exits 0 and records no scan time, and `relay.send` reports the scan as `coverage-unknown` and lists any pending ask as failed with "no single Run to send to" (F-1). A real sweep always writes the root (`to_json` in `src/superclaude/cli/sweep/report.py`), so a real payload is unaffected.

Update the dependents that pin the old behaviour. In `tests/sweep/test_relay_contract.py` the row `"scope.root"` of `MUTATION_CLASS` is "must-fail" (a missing root made `check` return 1), and `test_every_consumed_field_has_a_mutation_class` asserts that must-fail set contains `scope.root`: change the row to "fail-open", reduce that assertion to `scope.runs`, and fix the comment block above the table and the `TYPES` comment for `scope.root`. In `tests/asks/test_asks.py` the payload helper `payload_of` already carries a root, and `test_only_the_destination_projects_asks_are_kept` still expects `own_project_asks` to keep only the `orca:` rows when the root is missing.

Acceptance criteria:
- New tests in `tests/asks/test_asks.py` fail before the change: `relay.coverage_unknown` is True for a payload with `ask_coverage.complete` True and no `scope.root`, with an empty-string root, with a non-string root, and with a `scope` that is not a dict (no exception raised).
- `relay.check` on such a payload exits 0, `run_ledger.last_scan(...)` stays None, and a pending row in the ask ledger is not closed. This holds for a `scope` of `["x"]` too, and `relay.send` on that payload returns `scan` `coverage-unknown` and raises nothing (F-1).
- In `tests/sweep/test_relay_contract.py` deleting or renaming `scope.root` now gives exit 0 from `relay.check` (class "fail-open"), and `scope.runs` stays "must-fail".
- `uv run pytest tests/asks tests/sweep/test_relay_contract.py tests/sweep/test_report.py -q` passes.

## Task 2: Close an ask only from a scan that could have seen it (item a)

Depends on: Task 1

Covers: REQ-1324001

Today a manual `superclaude asks relay` run from another checkout of the same Run can close a different root's transcript asks: `src/superclaude/cli/asks/store.py` `observe` closes every pending row of that Run that is missing from a complete scan, and a row stores no project. Design chosen: a row remembers the Claude project folder key (`project_key`) of its ask, and a scan may close only rows whose key it could have seen. A key set is more exact than storing the root string, because `own_project_asks` also admits the sibling folders under the root's parent.

In `src/superclaude/cli/asks/relay.py` split `own_project_asks` into `own_project_keys(payload) -> frozenset[str]` (the root's own key plus its sibling folder keys; an empty set when there is no root, using the helper of Task 1) and the filter that uses it, so both read one set. `relay._scan` passes `scanned_keys=own_project_keys(payload)` to `store.observe`. In `store.observe` add the keyword parameter `scanned_keys: frozenset[str] | None = None` (None keeps today's behaviour for direct callers such as tests/paid/test_terminal_asks_real.py). Store `project_key` on a new row, and fill it in on a re-seen row that lacks one. In the closing loop skip a pending row whose `project_key` is a string that is not in `scanned_keys` (when `scanned_keys` is not None). Rows with no `project_key` (rows of `orca:` workers, and rows stored before this change) keep closing as today, so no data migration is needed; they gain a key the next time a scan sees them. Do not add `project_key` to `payload_hash`. Say this in the `observe` docstring.

Acceptance criteria:
- New tests in `tests/asks/test_asks.py` fail before the change: a row stored from checkout A (key under one parent folder) stays pending after a complete scan of checkout B (a root under a different parent) of the same Run that does not list it, and closes after a complete scan of checkout A that does not list it. Use real temporary folders so the sibling-folder logic runs, and go through `relay.check` as well as `store.observe`.
- A stored row with no `project_key` still closes from a complete scan as before, and an `orca:` row still closes through any complete scan of its Run (`test_a_scan_of_one_run_never_closes_another_runs_ask` and the `coverage_excluded` tests still pass).
- `uv run pytest tests/asks tests/sweep/test_relay_contract.py -q` passes.

## Task 3: Stamp last_scan_at in check only when nothing is left to relay (item d)

Covers: REQ-1324001

In `src/superclaude/cli/asks/relay.py` `check` calls `run_ledger.record_scan` on a complete scan before it knows whether anything is pending, so the safety net looks healthy while an ask still waits for a send that may never run. Change `check` to compute `pending` first and call `run_ledger.record_scan(run_ledger_file, now)` only when the scan is complete and `pending` is empty (the one case where `check` exits 1 and no `send` follows). When asks are pending, `check` exits 0 and the `send` pass that follows stamps the time itself after its own complete scan, so `send` is left as it is. Keep the call inside the existing single `try` with its five exception classes: `tests/asks/test_failclosed_sentinels.py` pins that handler and requires that a `LockTimeout` from `record_scan` still ends in exit 0. Correct the module docstring sentence "Both record the time of a complete scan".

Acceptance criteria:
- New tests in `tests/asks/test_asks.py` fail before the change: `relay.check` on a complete payload with one unrelayed ask exits 0 and `run_ledger.last_scan(run_file)` is None; running `relay.send` on the same payload then records `NOW`.
- `relay.check` on a complete empty payload still exits 1 and records `NOW` (`test_a_complete_scan_records_the_time_and_an_incomplete_one_does_not`), and `tests/asks/test_failclosed_sentinels.py` passes unchanged.
- `uv run pytest tests/asks -q` passes.

## Phase 2: Precheck fail-open and time budget

## Task 4: Make bind_run fail open when its Orca argv is refused (item b)

Covers: REQ-1324001

`probes._orca` in `src/superclaude/cli/sweep/probes.py` raises `ValueError` from `check_orca_argv` before any process starts. Tests pin that behaviour (`tests/sweep/test_probes_allowlist.py`), and the worker-list paging code in the same file catches it for a bad cursor, so leave `_orca` and `_call` alone. The ask path reaches it only through `probes.bind_run`, and `_resolve_run` in `src/superclaude/cli/asks/commands.py` catches only `probes.BindingError`, so a refused `orchestration run-current` would escape `asks relay --check` as exit 1.

In `bind_run`, catch `ValueError` around the `_call` and raise `BindingError` with a message that starts `Orca unavailable` (never `no Run bound`, which `_resolve_run` treats as the go-ahead for the project lookup; reuse the wording of the existing unavailable branch). `_resolve_run` then returns the problem, `--check` prints it to stderr and exits 0, and `--send` prints the failed summary and exits 1. The other caller, `_build_context` in `src/superclaude/cli/sweep/commands.py`, already maps `BindingError` to its Run-ledger fallback. The broader rule "fail open on every Exception" stays guide item FU-8 and is not done here.

Acceptance criteria:
- A new test in `tests/sweep/test_probes_allowlist.py` fails before the change: with `probes.ALLOWED_ORCA` patched to a tuple that lacks `("orchestration", "run-current")`, `probes.bind_run(probes.Budget())` raises `probes.BindingError` (not `ValueError`), the message starts `Orca unavailable`, and no process was started.
- New tests in `tests/asks/test_run_discovery.py` (it has the `Fakes` helper and real-binding cases) show the same patch gives `asks relay --check` exit 0 with the message on stderr, and `--send` exit 1 with a `failed` summary, and the project Run lookup (`run-list`) is never called.
- `tests/sweep/test_probes_allowlist.py` cases for the other `bind_run` outcomes and `tests/asks/test_sentinel_pins.py::test_run_current_stays_allowed_for_the_ask_command` still pass.

## Task 5: Count start-up time inside the precheck's 120-second limit (item e)

Covers: REQ-1324001

Orca kills `superclaude asks relay --check` at `net.PRECHECK_TIMEOUT_S` (120 s, `src/superclaude/cli/asks/net.py`) counted from process start, but `relay_command` in `src/superclaude/cli/asks/commands.py` starts its clock (`started = _monotonic()`) after the interpreter and imports are up. Design chosen: a fixed allowance, because a measured process age needs a platform-specific read, and an extra `_monotonic()` call would break `tests/asks/test_module_check.py` (it asserts exactly two clock calls). Add `STARTUP_ALLOWANCE_S = 10` to `commands.py` and define `CHECK_BUDGET_S = net.PRECHECK_TIMEOUT_S - STARTUP_ALLOWANCE_S - 2 * run_ledger.LOCK_TIMEOUT_SECONDS` (90 s). Extend the explanatory comment above it and mark the shortcut with a comment of the form `shortcut: fixed allowance, upgrade to a measured process age if start-up is seen to exceed it`. The value 10 is an assumption of this plan; the worst case the existing test checks (a fresh session's Run lookup, 50 s) still leaves the sweep more than `MIN_SWEEP_S` (30 s). `asks/module.py` `SPEC.timeout_s` stays 120.0.

Update the tests that pin 100: `tests/asks/test_module_check.py` (`test_the_check_budget_is_the_precheck_limit_less_two_lock_waits` asserts `CHECK_BUDGET_S == 100`) and the arithmetic tests in `tests/asks/test_run_discovery.py` (`test_check_gives_the_sweep_only_what_is_left_of_the_precheck_budget`, `test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget`).

Acceptance criteria:
- A new test fails before the change: `commands.STARTUP_ALLOWANCE_S + commands.CHECK_BUDGET_S + 2 * run_ledger.LOCK_TIMEOUT_SECONDS == net.PRECHECK_TIMEOUT_S`, and with a fake clock where the Run lookup took 50 s the sweep timeout is `commands.CHECK_BUDGET_S - 50` and the deadline handed to `ask_module.run_check` is `started + commands.CHECK_BUDGET_S`.
- `test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget` includes the start-up term and still holds, and `tests/engine/test_registry_modules.py` (`SPEC.timeout_s == net.PRECHECK_TIMEOUT_S`) passes unchanged.
- `uv run pytest tests/asks tests/engine/test_registry_modules.py -q` passes.

## Phase 3: Test harness and ledger cursor rules

## Task 6: Let the paid-harness enumerator see the spread automations create call (item f)

Covers: REQ-1324001

`harness_orca_argvs` in `tests/asks/test_sentinel_pins.py` skips every `<x>.orca.call(...)` that has a starred argument, so the one `reply = self.orca.call(*argv)` in `install_real_net` (`tests/paid/harness.py`) never reaches the engine allowlist inventory in `tests/engine/test_callsite_inventory.py`. That `argv` is `net.create_args(...)` with the values after `--name`, `--precheck` and `--prompt` replaced and `--json` removed (`Orca.call` appends `--json`).

Change the enumerator so it takes an optional source path (default the real harness, so the two existing callers are unchanged). For a starred call it accepts exactly one form, `*argv` inside `install_real_net`, and adds the argv built from `net.create_args("<arg>")` with the values after `--name`, `--precheck` and `--prompt` set to `<arg>` and `--json` last; any other starred call raises an AssertionError that names the line, so a new spread call can no longer be skipped silently.

Acceptance criteria:
- A new test fails before the change: the enumerated set contains an `("automations", "create", ...)` argv ending in `--json`, and a temporary harness source with a different spread call, or `*argv` in another function, makes the enumerator raise.
- A new test in `tests/paid/test_harness.py` runs `install_real_net` with the fake runner already used there and checks that the argv it sends matches the enumerated create argv token for token, where `<arg>` stands for a value.
- `tests/engine/test_callsite_inventory.py::test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy` and `tests/asks/test_sentinel_pins.py::test_every_orca_call_of_the_paid_harness_goes_through_orca_runner` pass: the create argv is admitted by no ask policy (its name, precheck and prompt are `<arg>`, the policy has literals) and the shared runner does not reject it. The floor tuple of the second test gains `("automations", "create")`.
- `uv run pytest tests/asks/test_sentinel_pins.py tests/engine/test_callsite_inventory.py tests/paid/test_harness.py -q` passes and starts no live session.

## Task 7: Check the run-ledger cursor against the shape RUN_LEDGER_ORCA enforces (item g)

Covers: REQ-1324001

`RUN_LEDGER_ORCA` in `src/superclaude/cli/sweep/module.py` types the `<cursor>` placeholder as `probes.CURSOR_RE` (`[!-,.-~][ -~]{0,2047}`: no leading dash, printable ASCII, at most 2048 characters), but `_fetch_workers` in `src/superclaude/cli/sweep/ledger.py` accepts any string `nextCursor` it has not seen before, so a cursor the policy would refuse is sent to Orca unchecked and any future runtime check of these calls would fail on it. `tests/run_ledger/test_imports.py` lets `ledger.py` take only `RUN_ID_RE` and `parse_time` from `.probes`, so keep a local copy of the pattern in `ledger.py` (F-2) and, in `_fetch_workers`, raise `OrcaFailure` (new message, in the style of the existing ones: the cursor for the Run is outside the allowed form) when `re.fullmatch(CURSOR_RE, cursor)` fails. Keep the existing repeated-or-missing cursor failure. Whether real Orca cursors always fit this shape is not verified here (no live call); note that in the guide in Task 8.

Acceptance criteria:
- A new test in `tests/sweep/test_ledger_input.py` fails before the change: `_fetch_workers` with a runner that returns `hasMore` true and `nextCursor` of `-x`, an empty string, 2049 characters, a string with a newline, and `café` raises `OrcaFailure` before a second `worker-list` call is made; cursors `abc.DEF-123`, `cur_1==` and a 2048-character string are accepted.
- A new test in `tests/engine/test_allowlist_sweep.py` runs the same cursor list through `check(sweep_module.RUN_LEDGER_ORCA, argv)` and asserts the ledger accepts a cursor exactly when the policy does, so the two cannot drift.
- A test in `tests/sweep/test_ledger_input.py` asserts the local copy in `ledger.py` equals `probes.CURSOR_RE` (the test may import both; `ledger.py` itself still takes only `RUN_ID_RE` and `parse_time` from probes) (F-2).
- `tests/engine/test_callsite_inventory.py` (page cursor `c1`) and `tests/engine/test_allowlist_sweep.py` pass; `uv run pytest tests/sweep/test_ledger_input.py tests/engine tests/run_ledger -q` passes, so `tests/run_ledger/test_imports.py` still holds (F-2).

## Phase 4: Owner rules and guide

## Task 8: Record the owner's D1 and D2 answers and the seven outcomes in the guide

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7

Covers: REQ-1324001, REQ-1324002

The owner's answers are inputs, not something to write from memory. D1 asks whether to keep the rule that an engine module gets at most two attempts per cycle (`RETRY_AFTER` and the retry clause of `is_due` in `src/superclaude/cli/engine/schedule.py`). D2 asks whether to keep counting a `latest.json` that was not written as `degraded` (`REASON_LATEST` in `src/superclaude/cli/sweep/module.py`, set in `SweepModule.output`). The recommendation of the earlier plan is keep for both. If no answer from the owner is in this session yet, ask before writing: end the message with one line that starts `DECISION NEEDED:` stating D1 and D2 with their options (keep, change the bound or classification, leave open) and what each does, and write nothing about D1 and D2 until the answer arrives. A "change" or "leave open" answer is recorded as given and reported as a follow-up; this plan changes no engine rule.

Then update `docs/developer-guide/sweep-engine.md`: in "Open items for the owner" replace item 2 (the five follow-up candidates) with the outcome of each of (a) to (g) and the test that proves it (read the section and the Follow-ups table first; the line numbers moved when other items were edited); update the last paragraph (the retry rule and the `latest.json` rule "still wait for the owner's confirmation") and any other D1 or D2 sentence the section on the due rule and the module table holds, to state the owner's answer and its date; in the table row FU-8 say item (b) is done and the rest remains, and in FU-9 say the `RUN_LEDGER_ORCA` cursor clause is done (shape checked in the ledger, real Orca cursors not verified live). Also update `docs/developer-guide/orchestration-cli-internals.md` (the sentence that a complete scan records `last_scan_at`, and the `net-status` sentence) and `docs/user-guide/run-ledger.md` (the `last_scan_at` sentence) for items (c) and (d): a payload without a root is unknown coverage, and `check` records the time only when it finds nothing to relay while `send` records it after a complete scan.

Acceptance criteria:
- The guide's "Open items for the owner" section states the owner's answer to D1 and to D2 with the date, and no sentence in the guide still says either rule waits for the owner (search for "confirmation" and "owner-pending").
- Each of (a) to (g) has an outcome line naming its test, and the guide still says that `engine tick` and the ask-net automation are not switched on.
- The two other docs describe the new `last_scan_at` and missing-root behaviour, and no doc still says `check` stamps the time before any send.
- `uv run pytest tests/engine tests/asks tests/sweep -q` passes, `uv run pytest tests/paid/test_harness.py -q` passes, and `uv run ruff check src tests` reports nothing for the touched files.
