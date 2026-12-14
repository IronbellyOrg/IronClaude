---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261211-182727
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Issue watcher: watcher-made operation id on the first launch (issue 1062), Stage 3 build

Source: ./source.md
Goal: The issue watcher (`src/superclaude/cli/issue_watch/`) makes its own operation id for every first launch, saves it with the `pending` entry before Orca is called, sends it as `--retry-launch <id>`, and keeps it when the launch ends `unknown`, so a launch cut off at the 120 s limit leaves an id that an operator can replay by hand. The automatic replay gate stays closed.

## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.

## Phase 1: Shared id pattern and the store

## Task 1: Add the strict operation-id pattern and the id-time reader to predicates.py

In `src/superclaude/cli/issue_watch/predicates.py` (it already imports `re` and `datetime`, `timedelta`, `timezone`) add `ORCA_ID_PATTERN`, the compiled pattern `^\d{13}-[0-9a-f]{32}$` with `re.ASCII`, and `orca_id_time(op_id: str) -> datetime`. `orca_id_time` returns the first 13 digits as UTC milliseconds since 1970-01-01, computed with integer arithmetic (`timedelta(milliseconds=...)` added to an aware epoch), and raises `ValueError` for any string that does not fullmatch the pattern. In `src/superclaude/cli/issue_watch/record.py` replace the private definition `_ORCA_ID` (line 524) with an import of `ORCA_ID_PATTERN` from `predicates` and keep `_ORCA_ID = ORCA_ID_PATTERN` as an alias, so `retry_due` and every test that reads `record._ORCA_ID` keep working. Add the cases to `tests/issue_watch/test_predicates.py`.

Acceptance criteria:
- `ORCA_ID_PATTERN.fullmatch` accepts `1796995800123-0123456789abcdef0123456789abcdef` and rejects an uppercase hex digit, a 12-digit time, a 14-digit time, 31 and 33 hex digits, a missing dash and a trailing newline.
- `orca_id_time("1796995800123-0123456789abcdef0123456789abcdef")` equals `datetime(2026, 12, 11, 13, 30, 0, 123000, tzinfo=timezone.utc)`, and `orca_id_time("op-1")` raises `ValueError`.
- `record._ORCA_ID is predicates.ORCA_ID_PATTERN` holds, and `tests/issue_watch/test_module_boundaries.py` and the `retry_due` tests at `tests/issue_watch/test_record.py:2688-2723` pass unchanged.

## Task 2: Make mark_unknown keep a saved id and mark_spawn_error clear it

In `src/superclaude/cli/issue_watch/record.py` change `mark_unknown` (line 693): a malformed supplied id still raises `ValueError` first, as today; then, if the entry already holds an `operation_id`, that saved id is kept whatever the outcome supplies (None or a different valid id) and nothing raises on a difference; if the entry holds none, the supplied id is written as today. Change `mark_spawn_error` (line 794) so its `replace` also sets `operation_id=None`, because nothing was sent. Update both docstrings. Its one production caller of `mark_unknown` is `_launch` in `src/superclaude/cli/issue_watch/cycle.py` (line 1935), which Task 7 changes; the 11 other callers are tests, among them `_seed_unknown` in `tests/issue_watch/test_security_invariants.py:1224`, `_seed_unknown` in `tests/issue_watch/test_cycle.py:7427` and `_retry_rig` in `tests/issue_watch/test_crash_injection.py:394`, which seed a `pending` entry with no id and so still end `unknown` with the id they pass.

Acceptance criteria:
- New tests in `tests/issue_watch/test_record.py`: a saved id with None supplied keeps the saved id; a saved id with a different valid id supplied keeps the saved id and raises nothing; no saved id with a valid id supplied writes it; no saved id with None supplied stays None; a malformed supplied id raises `ValueError`; each case is followed by a store save and reload that returns an equal entry.
- A new test shows `mark_spawn_error` on a `pending` entry that holds an id ends `abandoned` with reason `spawn_error` and `operation_id` None.
- The existing tests `test_t6_unknown_outcome_keeps_the_operation_id_if_any__fr014` (`tests/issue_watch/test_record.py:1169`), `test_t7_spawn_error_abandons_a_pending_entry__fr013_fr014` (`:1182`) and the tests at `:2270-2290` pass unchanged, and the full `tests/issue_watch` suite is green.

## Task 3: Re-time the replay fixture ids so they sit inside the 24-hour window of their test clocks

Task 4 will count a replay's age from the time inside the id, so every fixture id used with `retry_due` or a replay must carry a time inside 24 hours before its test's clock and not more than 5 minutes after it. Add a helper `orca_id_at(when: datetime, n: int = 9) -> str` to `tests/issue_watch/conftest.py` that returns `f"{ms + n}-{n:032x}"`, where `ms` is `when` in whole UTC milliseconds (integer arithmetic). Use it to replace these fixture ids, keeping each test's intent and every assertion that compares against the constant: `ORCA_ID` at `tests/issue_watch/test_record.py:2656` (time = `RETRY_NOW - 1 hour`; the uppercase `"AB12"` malformed id at `:2677` stays as the malformed case), `_op` at `tests/issue_watch/test_cycle.py:7401` (time = `CYCLE_NOW - 10 minutes`), the ids at `tests/issue_watch/test_cycle.py:7667` and `:8282` (time = `CYCLE_NOW - 10 minutes`), `RETRY_OP` at `tests/issue_watch/test_crash_injection.py:390` (the entry is made `CYCLE_NOW - 10 minutes`), `_OP` at `tests/issue_watch/test_security_invariants.py:1213` (`_PENDING_AT` is `CYCLE_NOW - 10 minutes`) and `_ORCA_ID` at `tests/issue_watch/test_cli.py:1419` (`NOW - 30 minutes`). Find any other id with a time outside that window by searching `tests/issue_watch` for the pattern `\b1[0-9]{12}-[0-9a-f]{32}\b`, and re-time each hit the same way. This task changes tests only and no behaviour: the old `retry_due` ignores the id's time, so the suite stays green before and after.

Acceptance criteria:
- `uv run pytest tests/issue_watch -q` is green, with no assertion weakened or removed.
- A search of `tests/issue_watch` for `\b1[0-9]{12}-[0-9a-f]{32}\b` finds only ids built by `orca_id_at` or ids whose time lies within 24 hours before, and at most 5 minutes after, the clock of the test that uses them.
- A new test in `tests/issue_watch/test_record.py` shows `orca_id_at(when)` matches `ORCA_ID_PATTERN` and that `predicates.orca_id_time(orca_id_at(when, 0))` equals `when` truncated to the millisecond.

## Task 4: Carry the operation id in PendingContext and count the replay age from the id

Depends on: Task 1, Task 3

In `src/superclaude/cli/issue_watch/record.py` add the last field `operation_id: str | None = None` to `PendingContext` (line 112); the existing `**asdict(ctx)` in `mark_pending` (line 660) then carries it into the entry. In `mark_pending` (line 632) validate a non-None id with `valid_operation_id` and `ORCA_ID_PATTERN` and raise `ValueError` on a miss, and write `ctx.operation_id` always, including None. In `retry_due` (line 714) keep the order of reasons; an id whose time is more than 5 minutes after `now` returns the existing `retry_id_unusable` (that check sits in the `retry_id_unusable` step); compute the age as `now` minus the earlier of `pending_at` and `orca_id_time(operation_id)`; `retry_too_old` still fires at 24 hours or more and when `pending_at` is None. Update the docstring. Do not change `Entry`, `validate` or `SCHEMA_VERSION`: `validate` already accepts a safe id in any state (`record.py:195-236`), so a `pending` entry with an id loads. The constructors of `PendingContext` in `tests/issue_watch` (at `test_crash_injection.py:396`, `test_cycle.py:2661, 3108, 7431, 8519`, `test_dispatch.py:230`, `test_first_run.py:348`, `test_record.py:968`, `test_security_invariants.py:1226`) need no change because the field has a default.

Acceptance criteria:
- New tests in `tests/issue_watch/test_record.py`: `mark_pending` with a good id writes it, with a malformed id raises `ValueError`, with None leaves `operation_id` None; a hand-edited `failed` entry that holds a stale id ends with exactly the context id after `mark_pending` (normal code never leaves an id on a `failed` entry, since `fail()` sets none and `validate` needs `launches == 0`, so this test is defensive).
- Frozen-clock tests for `retry_due` at 24 hours minus 1 ms, exactly 24 hours, an id time 5 minutes ahead (replayable) and 5 minutes plus 1 ms ahead (`retry_id_unusable`), and an entry whose `pending_at` looks fresh but whose id time is older than 24 hours (`retry_too_old`).
- A store with null ids loads, saves and reloads with no id invented, and a `pending` entry holding an id survives a save and reload.
- `tests/issue_watch/test_record.py:2688-2723`, `tests/issue_watch/test_auto_retry_gate.py` and the full `tests/issue_watch` suite are green.

## Phase 2: The launcher

## Task 5: Add the id maker, the mismatch and local-refusal outcomes and the operation_id keyword to launch.py

Depends on: Task 1

In `src/superclaude/cli/issue_watch/launch.py`: add `import secrets`; add a strict pattern constant `ORCA_ID_PATTERN` next to `OPERATION_ID_PATTERN` (line 108) with the same text as the one in `predicates.py` (`launch.py` may not import `predicates`: `tests/issue_watch/test_module_boundaries.py` lets it import only `runner`); add `new_operation_id(now: datetime, entropy=...) -> str`. `now` must be an aware datetime or `ValueError`; milliseconds come from integer arithmetic on `timedelta` (never `timestamp() * 1000`); the id is `str(ms)` with no zero padding, a dash, then `entropy()` (default `secrets.token_hex(16)`); the result is checked against the strict pattern and `ValueError` is raised on a miss, so a time before 2001-09-09 (12 digits) or after 2286 (14 digits) fails instead of being padded. Add a constant for the local-refusal sentence `This host cannot replay` next to `OP_UNKNOWN_TEXT` (line 121). Add `operation_id_mismatch` and `replay_refused_locally` to `LAUNCH_DETAILS` (line 150; `LaunchOutcome.__post_init__` at line 407 raises for a detail outside the set). Add the keyword-only `operation_id: str | None = None` after `timeout` to `Launcher.launch` (line 445) and `OrcaLauncher.launch` (line 572): when set the argv is `retry_argv(orca, worktree, prompt, operation_id)` (14 elements, the id before `--json`), when None it is `launch_argv` (12 elements). Give `outcome_of` (line 502) the keyword `sent_id=None`: with None it is unchanged; with an id sent, after the existing `spawn_error` and `timed_out` rules, (a) the text `OP_UNKNOWN_TEXT` and the local-refusal sentence both present with a non-zero exit gives `unknown` with detail `replay_refused_locally` and no id, then the existing rules run, and finally (b) an exit-0 reply whose id differs from `sent_id` gives `unknown` with detail `operation_id_mismatch` and id None. `OrcaLauncher.launch` passes `sent_id=operation_id`. Leave `launch_argv`, `retry_argv`, `retry_outcome_of`, `OPERATION_ID_PATHS` and `AUTO_RETRY_ALLOWED` unchanged. Tests go in `tests/issue_watch/test_launch.py`.

Acceptance criteria:
- `new_operation_id` with a fixed aware `now` and a fixed entropy returns the exact expected string (for example `1796995800123-0123456789abcdef0123456789abcdef` for 2026-12-11T13:30:00.123Z); a 12-digit time, a 14-digit time, a naive datetime and an entropy that is not 32 lowercase hex digits each raise `ValueError`.
- `OrcaLauncher.launch` over a scripted `FakeRunner` runs exactly `retry_argv(...)` (14 elements) when an id is given and exactly `launch_argv(...)` (12 elements) when none is, with `cwd` equal to the worktree and the timeout unchanged.
- `outcome_of(result, sent_id=...)` is tested for a matching id (`launched`), a missing id, a malformed id, a mismatched id (`unknown`, detail `operation_id_mismatch`, id None), the local refusal sentence (`unknown`, detail `replay_refused_locally`), the same refusal sentence with a different wording (ordinary `unknown`/`op_unknown`) and a timeout (`unknown`/`timeout`); with `sent_id` None every existing result is unchanged.
- A test pins that `launch.ORCA_ID_PATTERN.pattern` equals `predicates.ORCA_ID_PATTERN.pattern`; the existing 12-element tests (`tests/issue_watch/test_launch.py:251-268`, `:1137`) and `tests/issue_watch/test_module_boundaries.py` pass unchanged.

## Phase 3: The cycle, the fallback and the status text

## Task 6: Add the id-maker dependency and teach the test fakes the operation_id keyword

Depends on: Task 5

In `src/superclaude/cli/issue_watch/cycle.py` give the frozen dataclass `Deps` (line 840) the last field `new_operation_id: Callable[[datetime], str] = launch.new_operation_id`; the three constructors (`src/superclaude/cli/issue_watch/cli.py:69`, `tests/issue_watch/conftest.py:496`, `tests/issue_watch/test_first_run.py:124`) need no edit. In `tests/issue_watch/conftest.py` change `FakeLauncher.launch` (line 294) to accept the keyword-only `operation_id=None`, build its `argvs` entry with `retry_argv` when the id is set and `launch_argv` otherwise, record the id in a new list `operation_ids`, and keep `calls` as 4-tuples (tests index them, for example `calls[0][3]`). Make `make_deps` (line 478), which `GhWorld.deps` (line 777) also uses, pass a deterministic `new_operation_id` that returns `orca_id_at(when, n)` with a counter. The cycle does not pass an id yet, so no behaviour changes.

Acceptance criteria:
- A test in `tests/issue_watch/test_cycle.py` or `tests/issue_watch/test_launch.py` shows `Deps(...)` built without `new_operation_id` uses `launch.new_operation_id`, and `make_deps(...)` yields ids that match `ORCA_ID_PATTERN` and differ per call.
- A test shows `FakeLauncher.launch(..., operation_id=X)` records `X` in `operation_ids` and a 14-element argv in `argvs`, and a call without the keyword still records a 12-element argv.
- `uv run pytest tests/issue_watch -q` is green with no existing assertion changed.

## Task 7: Make _launch save a watcher-made id before the call and send it, and update every test that pins the old argv or the id-less entries

Depends on: Task 2, Task 4, Task 5, Task 6

In `_launch` in `src/superclaude/cli/issue_watch/cycle.py` (line 1864): after the dry-run return (line 1867) and after revalidation, take one reading `now = self.now()`, call `d.new_operation_id(now)`, and put the id in `PendingContext` (constructed at line 1892). Move the existing block `mark_pending`, `set_seen_status`, `_save()` (lines 1901 to 1915) into one private helper `_write_pending(c, item, ctx, now, before_pending)` that the fallback of Task 8 can run again, with the order unchanged: pending write, save, cut-off check with its undo (lines 1918 to 1922, which restores the whole earlier document, so the id is dropped and the next cycle makes a fresh one), `_remember_prompt`, launch call. Call `d.launcher.launch(orca, cfg.worktree, prompt, LAUNCH_TIMEOUT_S, operation_id=op_id)`; the timeout stays 120.0 and is never shortened. The three outcome branches (lines 1926 to 1941) stay: `launched` calls `mark_launched` with the reply id, `unknown` calls `mark_unknown` with the outcome id (which now keeps the saved id, Task 2), `spawn_error` calls `mark_spawn_error` (which now clears the id). `sweep` (`record.py:801`) is unchanged: an orphaned `pending` entry keeps its id and is not replayed. Then update the tests that encode the old 12-element argv or an id-less entry. The cycle's first launch is allowed exactly one new flag pair, `--retry-launch <id>` before `--json`. Tests to change, found by running the suite: `test_the_launch_the_cycle_makes_is_the_literal_argv_in_the_worktree` (`tests/issue_watch/test_security_invariants.py:1070-1094`, including the `len(...) == 12` assertion and the T10 header comment at `:1033`, while `test_launch_argv_is_the_twelve_element_list_with_no_extra_flag` at `:1045-1067` stays), the `run_world` helper and its `launches` and `argvs` records (`:399` and following), `_orca_reply` in `tests/issue_watch/test_no_text.py:489-496` (it keys a scripted reply by `launch_argv`), the launch tests in `tests/issue_watch/test_cli_e2e.py` (`:337-367` and `:412`, which assert a literal 12-element argv), `test_build_deps_wires_the_real_dependencies_from_the_config` (`tests/issue_watch/test_cli.py:973`), the pending-entry and unknown-entry assertions in `tests/issue_watch/test_cycle.py` (the peeked `pending` entry near lines 4100 to 4131, `_UNKNOWN_OUTCOMES` and the test at `:4200-4231`) and `assert_pending` and `_assert_swept_by_first_rerun` in `tests/issue_watch/test_crash_injection.py` (`:170-182` and `:204-214`). Each updated test asserts the id element matches `ORCA_ID_PATTERN` and equals the id stored in the `pending` entry, or the injected id, never a hard-coded random value. The suite is red between the first edit of `_launch` and the last of these test edits, and green when the task ends.

Acceptance criteria:
- A fake launcher whose `on_call` reads `dispatch.json` finds, in the `pending` entry at call time, the exact id passed as `operation_id`, plus the stored prompt and approval fields (save before call).
- An injected `_save()` failure (an `OSError` from the store) ends the cycle with `state_dir_unwritable` and the launcher is called zero times; a deadline that has passed after the pending save leaves no entry, no id and zero launcher calls, and the next cycle's id differs from the dropped one.
- After a timeout, a non-JSON reply, a missing reply id, a non-zero exit, a matching id and a mismatched id, the entry holds the saved id (a matched `launched` outcome holds the reply id, which equals it), and a store reload gives an equal entry; the audit reason stays `launch_unknown` for every `unknown` branch and no new audit reason exists.
- A `spawn_error` outcome leaves `abandoned` with no id and the entry is not replayable (`retry_due` returns `not_unknown`); a dry run calls the id maker zero times, writes no entry and calls no launcher; a fake-runner timeout that never reaches the host ends `unknown` with the saved id.
- The cycle-level argv test asserts the literal 14-element list with `--retry-launch` and an id matching `^\d{13}-[0-9a-f]{32}$` before `--json`; `test_launch_argv_is_the_twelve_element_list_with_no_extra_flag` is untouched and green.
- `uv run pytest tests/issue_watch -q` and `make lint` pass, `tests/issue_watch/test_auto_retry_gate.py` is unedited, and `launch.AUTO_RETRY_ALLOWED` is still False.

## Task 8: Add the one-time legacy relaunch when the host refuses the replay marker locally

Depends on: Task 7

In `_launch` in `src/superclaude/cli/issue_watch/cycle.py`, branch first on `outcome.kind == "unknown" and outcome.detail == "replay_refused_locally"`. The Orca CLI throws this refusal before any host call (`/opt/Orca/resources/app.asar.unpacked/out/cli/agent-launch-request.js`, lines 81-83), so nothing was started and a legacy launch cannot duplicate. The fallback, in order: clear the id by restoring `before_pending` and running `_write_pending` again with `replace(ctx, operation_id=None)`, which repeats the seen-status write that `_launch` makes after `mark_pending` (issue 891), so no field of the entry except `operation_id` differs; if that `_save()` raises (`_Stop("state_dir_unwritable")`, `cycle.py:1045-1050`) no further launcher call is made; then check `self.deadline.launch_allowed()` (`cycle.py:834`): if False, restore `before_pending`, save, set `c.marked = False` and raise `_Skip("budget_exhausted")`, as the existing cut-off path does; then make exactly one launcher call with `operation_id=None` (today's 12-element argv). Its outcome goes through the same three-way branch as a normal first send, and an `unknown` there calls `mark_unknown` on an entry with no id, so it ends `unknown` with no id as today. Any other failure of the first send keeps the saved id and ends `unknown`. There is no probe of host capability and no second fallback. `launch_allowed()` is enough as the time cap because `DEADLINE_TOTAL_S - LAUNCH_CUTOFF_S >= LAUNCH_TIMEOUT_S` (`cycle.py:41, 43, 40`). Add an assumed-shape fixture under `tests/issue_watch/fixtures/_assumed_shape/` for the refusal reply, built from the source text and labelled assumed, not captured.

Acceptance criteria:
- Tests in `tests/issue_watch/test_cycle.py`: after the refusal the entry, field by field, equals the entry before clearing except `operation_id`; exactly two launcher calls are made (the first with the id, the second with None) and the second succeeds as `launched`; a legacy launch that times out ends `unknown` with no id; a fake clock past the cut-off after the refusal makes zero further launcher calls and ends `budget_exhausted` with the earlier document restored; a failed save while clearing makes zero further launcher calls.
- A refusal with different wording ends `unknown` with the saved id kept and exactly one launcher call.
- A test pins `DEADLINE_TOTAL_S - LAUNCH_CUTOFF_S >= LAUNCH_TIMEOUT_S` so the equivalence with `launch_allowed()` cannot break unnoticed.
- The fixture file carries the marker that it is assumed, `tests/issue_watch/test_no_text.py` and `tests/issue_watch/test_launch.py` still pass, and the full `tests/issue_watch` suite is green.

## Task 9: Print the replay warning sentences in the status text

Depends on: Task 7

In `src/superclaude/cli/issue_watch/cli.py` (the retry listing at lines 191 to 209, where `shlex.join(item['argv'])` is echoed) add four sentences after the argv line, only for an entry that prints a replay argv: run it on the host that launched, as the same user; wait until the first session has settled; check the session list first, because an id the host never saw starts a new session; the automatic path's approval and stage re-checks are not applied to a hand replay. The `--json` report from `status_report` (`src/superclaude/cli/issue_watch/cycle.py:2366`) gets no new key. Tests go in `tests/issue_watch/test_cli.py`, which has the helper `retry_argv(orca, n, cwd, op)` at line 248 and `_retryable` at line 1423.

Acceptance criteria:
- A `status` test for a timed-out entry that holds a saved id prints the argv with that id, `retry_state` `not_possible` with reason `gate_closed`, and each of the four sentences once.
- An entry that prints no argv (`(no claim prompt was recorded for this launch)`) and a `closed` entry print none of the four sentences, and `status --json` output is byte-identical to before.
- `uv run pytest tests/issue_watch/test_cli.py -q` is green.

## Phase 4: Documentation and the record

## Task 10: Document the build, record the upgrade rule and write the post-build smoke procedure

Depends on: Task 9

Covers: REQ-1062001

In `docs/designs/issue-watcher.md` update the passages that state a 12-element launch argv: the sentence at line 636 ("Launch argv (FR-013), exactly 12 elements"), the T10 row at line 684 and the AC-8 row at line 920. They now say: 12 elements, or 14 with exactly `--retry-launch <id>` before `--json` when the cycle sends its own id; the id is watcher-made (13 digits of UTC milliseconds, a dash, 32 hex digits), saved with the `pending` entry before the call and kept when the launch ends `unknown`; cite the Orca source for the client-side id (`cli/agent-launch-request.js` lines 52-62 and 79-103) and state the caller-identity limit (a replay from another caller identity may be admitted as a new session: UNVERIFIED). In `docs/designs/issue-watcher-live-test.md`, in the section "Watcher-made id live test (issue 1062)", append a "Built" line, the rule that row `L1062-P1` is repeated after each Orca upgrade, the rule that evidence for a different Orca version is version-bound, and a subsection "Post-build smoke (not yet run)" with the procedure: a PATH-first wrapper that passes the `skills list --json` probe through to the real Orca, an isolated `state_dir` (a config key), the production cron paused, one cycle on a disposable issue approved in chat, and the record showing the `pending` entry holding the id at call time, captured by the PATH-first wrapper, which copies the isolated `state_dir`'s dispatch file at the moment Orca is called (the copy is the evidence). Do not edit any existing U row, the three `L1062` rows or the `Ruling:` line. Do not stash, check out or revert either docs file, because the working tree holds the only copy of the Stage 1 and Stage 2 rows.

Acceptance criteria:
- The recorded live test of the watcher-made id stays in `docs/designs/issue-watcher-live-test.md` with its three PASS rows, its observed counts of sessions and submitted prompts and the single `Ruling:` line of the owner's decision in chat to build, and a search of the file for the decision line finds exactly one.
- `docs/designs/issue-watcher.md` no longer says the launch argv is exactly 12 elements without the 14-element case, and a search of both files finds the words "Built" and "repeat" with the Orca upgrade rule, and finds the heading "Post-build smoke (not yet run)" until Task 11 records the run and "Post-build smoke (run <date>)" after it.
- `uv run pytest tests/issue_watch/test_auto_retry_gate.py -q` passes with no edit to that test, no line starting with `U1`, `U2` or `U9` was added, `make verify-sync` still passes, and at the start of Task 10 the two docs files were copied into ./artifacts/task10-before/ (the live-test record already holds about 61 uncommitted lines that this task did not write, so a path-limited diff would still show them), and when Task 10 ends, comparing `docs/designs/issue-watcher-live-test.md` with its baseline copy shows only added lines and no removed or changed line, and comparing `docs/designs/issue-watcher.md` with its baseline copy shows changes only in the three passages named in Task 10's body (the sentence at line 636, the T10 row at line 684, the AC-8 row at line 920) and no other changed line (F1).

## Task 11: Record the post-build smoke on a disposable issue

Depends on: Task 10

Only when the owner has given the run approval in chat (record who and when in the live-test record), run the Task 10 procedure once on the disposable issue with the production cron paused, count sessions and submitted prompts by the method already in the record, add the record entry showing the `pending` entry holding the id at call time, and rename the subsection "Post-build smoke (not yet run)" to "Post-build smoke (run <date>)". If that approval has not been given, start nothing live: record the task as blocked with the reason "awaiting run approval in chat", and the run is reported `partial`, never `succeeded`.

Acceptance criteria:
- Approved: the record entry showing the `pending` entry holding the id at call time exists, and the heading "Post-build smoke (run <date>)" exists in `docs/designs/issue-watcher-live-test.md`.
- Not approved: no real Orca session was started, and the blocked reason "awaiting run approval in chat" is recorded.
