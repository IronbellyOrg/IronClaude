# Reviewer 1 brief (analyzer lens, read-only audit of supplied evidence)

## T1 card excerpt

## Findings

- F1 (Medium, Missing in substance): the live proof named by the first issue criterion (`crontab -l` shows the engine line and `superclaude engine status` reports healthy, source.md line 279) cannot be produced by the plan's executor. Task 15 (plan lines 260 to 270) only records rows from the coordinator's report, and the Constraints bullet (plan line 19) says host steps belong to the coordinator. The plan discloses this; the source design assigns the live steps to the coordinator (source.md lines 159 to 173). Risk: the criterion reads as covered by `Covers: REQ-1347001` (plan line 264) while its proof is outside the tasklist.
- F2 (Medium): no task documents the new `engine status` text fields and the `--workspace` option for users. Source section 3.6 (source.md lines 126 to 130) designs them; Tasks 8 and 9 (plan lines 150 to 175) change `src/superclaude/cli/engine/cli.py` and tests but name no document, while `docs/user-guide/cli-groups.md` is touched only for the decision clause (plan line 231).
- F3 (Note): the plan's Task 3 depends on a payload field that the design marks UNVERIFIED (source.md line 71); the task makes the discovery its first step and writes `./artifacts/t3-ended-proof.md` (plan line 63 onwards). Acceptable as written; an executor that finds no proof must add a sweep source note, which the task also states.
- F4 (Note): Task 12 branches on a runtime fact (whether `check --peek` can be scoped to the Run mailbox) with both branches specified (plan lines 202 to 218); both have acceptance criteria. No gap found.


Your lens: analyzer. Find root-cause defects, contradictions between the tasklist and the spec, steps that cannot be carried out as written, and unsupported claims. Audit only what is supplied here plus what you can Read, Grep and Glob.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-21T20:02:58Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1347-2 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1347-2

### .dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:12-24

```markdown
# Sweep Engine stage 2: seed fix, quiet wakes, new sources, contract text and cutover record

Source: ./source.md
Goal: The change watcher (the `coord_watch` module of `superclaude engine tick`) seeds on the real host shape, wakes the coordinator only on real changes with bounded messages, also watches open pull requests and the coordinator inbox, `engine status` shows liveness per module and per project, the WC-16 and Liveness supervision wording matches the code, and the runbook records the cutover, with every new behaviour pinned by a test.

## Constraints

- Plan only for the executor's code work: no task installs or edits a cron line, sends a message to a Run, posts to GitHub or restarts a host. Those host steps (design section 5, steps L0 to L6) belong to the coordinator under the owner's typed go; the runbook rows written here record what the coordinator reports and mark it as reported.
- Edit repo-relative paths under `src/superclaude/`, `tests/` and `docs/` only. The contract lives in `src/superclaude/core/WORKER-CONTRACT.md`: edit that file, never an installed or `.claude/` copy.
- The owner's scope answers are settled (everything in the coordinator's 2026-12-21 comment is in scope, the watcher is on, the in-chat prompt is retired, the seeding block gets a fix and a test). Host facts reported by the coordinator are UNVERIFIED by this plan.
- Defaults the tasks use for the open design questions (design section 9): a new row in a terminal ask stays frozen because the ask relay delivers asks (Q-D1); the live engine line keeps no `--module` flag so the `asks` module keeps running, because it is the live ask safety net, not a retired module (Q-D2); the inbox source is the last source built (Q-D3); the coordinator's start-up health read is one read per session start, not a recurring prompt (Q-D5); the pull-request source compares membership only (Q-D6). A different answer from the coordinator changes only the task named in each default.
- Deferred, with no task here: the four owner additions of 2026-12-03 (a merged-pull-request check, a claim-without-worktree check, terminal-read timeouts, dropping the implement-finished watcher) wait until the coordinator says which of its follow-up items 5, 6 and 7 is which (Q-D4); Coder issue 725 (the boot-time cron line) is another worker's job; removing the ask relay from the module registry belongs to issue 1399.
- Every new test is shown to fail before the change it pins (or, for a test of behaviour that already exists, to fail under a temporary mutation recorded in the task's artifact file). Test names in this plan are proposals; keep them unless a name clashes.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:61-148

```markdown
## Phase 2: Let the watcher seed on the real host shape

## Task 3: Waive settled rows that this scan proves ended, and prove it with a host-shaped seed test

Depends on: Task 1

Covers: REQ-1347002

Fix the seeding block with a named predicate, in one place. Today `_unread_rows` (`src/superclaude/cli/coord_watch/observation.py` lines 203 to 262) waives the exit note of a `settled` row (lines 248 to 249) and the contract note only when every unscanned `contract <dispatch>` source reads exactly `WORKTREE_GONE_REASON` (lines 237 to 241 and 250 to 251, issue 1443); every other reason keeps the row unread, `observe` (line 265) then reports an incomplete observation, and `_seed` (`src/superclaude/cli/coord_watch/changes.py` lines 173 to 194) seeds nothing. On 2026-12-15 this left 14 old finished workers (9 "contract not readable", 5 "exited; fenced evidence not readable", `docs/developer-guide/sweep-engine-runbook.md` row at line 26) blocking every tick.

First read `observe` (`observation.py` lines 265 to 345) and one existing test payload to find which payload field proves a worker ended (the `orca worker-list` source scanned without a gap and not listing the dispatch as live); write the finding to `./artifacts/t3-ended-proof.md`. If the payload lacks that proof, add one source note in `src/superclaude/cli/sweep/` (its own small change, tested in `tests/sweep/`), never a new read in the watcher.

Change in `src/superclaude/cli/coord_watch/observation.py`:
- `_unread_rows` gains `ended: frozenset[str]`, built by `observe` next to `read_contracts` (lines 196 to 200): dispatch ids of `settled` rows that this payload proves ended. For a dispatch in `ended`, the contract-unreadable note and any contract-source reason are waived, except the reasons that keep blocking: `outside root`, `kept copy refused: ...`, a worker-show cut by `CUT_SHOW_REASONS` (line 62), and a transcript gap for transcript rows (lines 224 and 258). Worker-list and ask-transcript gaps still make the observation incomplete.
- `Row` (lines 78 to 112) gains `waived: bool = False`, not part of `fields()` and not in `FINGERPRINT_FIELDS` (lines 65 to 72). Do not reuse `cleaned`: a cleaned row ignores class, rule and result (`CLEANUP_FIELDS`, lines 73 to 75), which would hide a real change if the contract becomes readable later. A waived row is stored with its result unknown and compares normally.

Tests: add `test_host_shape_seeds_through_run_tick` to `tests/engine/test_quiet_tick.py` (14 old finished workers with the notes above, fresh state folder, the tick ends `coord_watch` `success` and writes `watch.json`); `test_retired_exemption_preserves_blockers` (an `outside root` reason, a cut show and an unscanned transcript source each still give `not_seeded`); and a waived-row-compares-normally case in `tests/coord_watch/test_observation.py`. Add a test-side dry-seed helper in `tests/coord_watch/` that feeds a copy of a cron-origin `latest.json` through `observe` and `detect` in a temporary folder and never touches live state.

Acceptance criteria:
- The three new tests fail before the change and pass after it; the dry-seed helper runs on a fixture shaped like the 2026-12-15 payload and ends seeded.
- The one production dependent of `_unread_rows`, `observe` (`observation.py` line 265), still returns an incomplete observation for each blocking reason above; the issue 1443 tests (`tests/coord_watch/test_module.py` lines 412 to 437) and the existing first-seed tests in `tests/coord_watch/test_changes.py` pass unchanged.
- `uv run pytest tests/coord_watch -q` and `uv run pytest tests/engine/test_quiet_tick.py -q` pass, with `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy` still passing.
- `./artifacts/t3-ended-proof.md` names the payload field used as proof and the file and line where `observe` reads it.

## Task 4: Add a per-source seed marker so a failing source never blocks the first seed

Depends on: Task 3

Covers: REQ-1347002

A source that is added after the first seed, or that fails to read, must not block seeding and must never read as "the item disappeared". In `src/superclaude/cli/coord_watch/changes.py`, `DetectorState` (line 62) gains `sources: dict[str, str]` (source name to the observed-at of its first complete read, default empty). A source whose first complete read comes after the seed joins the baseline silently; a failed or partial read never sets the marker and never produces `row_gone`; `row_gone` for a row of a source needs that source scanned complete in the same observation. In `src/superclaude/cli/coord_watch/observation.py`, `Observation` (line 116) gains the set of sources scanned complete, filled by `observe`. First read `src/superclaude/cli/coord_watch/state.py` (the stored shape and version rule of `watch.json`) so an existing file without `sources` still loads with an empty mapping and a file written by the new code is rejected cleanly by nothing older than this change.

Acceptance criteria:
- New tests in `tests/coord_watch/test_changes.py`: `test_late_source_seeds_silently`, `test_source_failure_does_not_block_seed`, and a partial-page-never-row_gone case; a state round trip with and without `sources` in `tests/coord_watch/test_state.py`.
- Dependents keep working: `detect` is called by `tick` (`src/superclaude/cli/coord_watch/pending.py` line 436) and by 33 tests in `tests/coord_watch/test_changes.py`; `Detection.state()` feeds `src/superclaude/cli/coord_watch/state.py`. `uv run pytest tests/coord_watch -q` passes with no existing test edited except to add the new default.
- The first seed is still silent (`_seed`, `changes.py` line 173 onwards) and the decision mute (`changes.py` lines 19 to 23) is unchanged.

## Phase 3: Wake only on real changes, with bounded messages

## Task 5: Hold new could-not-determine rows for 600 seconds before waking

Depends on: Task 4

Covers: REQ-1347002

The coordinator reports that each newly started worker transcript wakes it as a `new_row` classed "could not determine". Add a grace hold in `src/superclaude/cli/coord_watch/changes.py`. In `detect`, a row with no baseline record (`prev is None`, lines 286 to 295) is announced at once today, except a row in a terminal ask (stored frozen, lines 287 to 291; keep that freeze, because the ask relay already delivers asks). Add constants `GRACE_S = 600` and `WAKE_NOW_CLASSES = ("waiting on a person", "finished", "stalled (proved)")` (class names are `CLASSES` in `src/superclaude/cli/sweep/models.py` lines 117 to 126), then:
- first seen in `WAKE_NOW_CLASSES`: announce `new_row` now, as today;
- first seen as "could not determine": write a baseline record with `held_at = obs.observed_at` and announce nothing;
- first seen in any other class: join the baseline silently, no hold and no wake.

Add a branch for a baseline record that carries `held_at` (next to the `entered_in_ask` branch, lines 296 to 300): now in `WAKE_NOW_CLASSES` announces `new_row` and clears the hold; still "could not determine" with `at - epoch(held_at) >= GRACE_S` announces `new_row` once (a stuck row, so a real change is never lost) and clears the hold; moved to another class promotes silently; absent from the observation drops the record silently with no `row_gone`. `held_at` is bookkeeping: keep it out of `FINGERPRINT_FIELDS` (`observation.py` lines 65 to 72), compare time only through `obs.observed_at` (the detector reads no clock, `changes.py` lines 3 to 7), and persist it with the baseline so a restart keeps it.

Tests in `tests/coord_watch/test_changes.py`: `test_startup_actionable_transitions` (one case per wake-now class), `test_unknown_599_600_and_restart` (no wake at 599 s, one wake at 600 s, same result across a state save and load), `test_working_then_idle_silent`, `test_grace_vanish_and_quiet_seed`.

Acceptance criteria:
- The four new tests fail before the change and pass after it.
- The existing first-seed tests (`tests/coord_watch/test_changes.py` lines 466 to 523), the `unread_ticks` and `stuck_partial` tests (line 275 onwards) and the decision-silence tests (`tests/engine/test_quiet_tick.py` lines 292 and 300) pass unchanged.
- `uv run pytest tests/coord_watch tests/engine/test_quiet_tick.py -q` passes.

## Task 6: Bound the wake payload, put urgent changes first and keep the full event

Depends on: Task 5

Covers: REQ-1347002

`build_event` (`src/superclaude/cli/coord_watch/pending.py` lines 108 to 160) puts every change into `payload["changes"]` (line 140) and `_wire` (lines 202 to 210) sends the stored payload whole, so one large burst can exceed the argument limit and fail on every retry; the body shows at most `BOOTSTRAP_LINES = 20` lines (lines 122 to 131) in `KIND_ORDER` order (`changes.py` lines 48 to 57), where `new_row` sorts before `class_changed`, so a real class change falls off the visible body. Read `_lines` (line 81) first.

Change in `src/superclaude/cli/coord_watch/pending.py`: order changes urgent first (every kind except `new_row` and `bootstrap`, in `KIND_ORDER` order) then `new_row`; cap the wire copy at `MAX_WIRE_CHANGES = 50` and `MAX_WIRE_BYTES = 32768` (JSON length of subject, body and payload), dropping from the tail and adding `omitted: {kind: count}` to the payload and `and N more` to the body (existing line, lines 130 to 131); save the full event to `<state folder>/events/<event_id>.json` BEFORE the send with the atomic writer `write_atomic` from `src/superclaude/cli/engine/state.py` (the one the other watcher state uses), keep it after acceptance, put its relative path in the payload as `full_event`, keep the newest 20 files and prune on write; apply the same caps to a superseding event (lines 144 to 146) and to every retry. The event id still hashes all changes (line 121), the send argv shape does not change.

Acceptance criteria:
- New tests in `tests/coord_watch/test_pending.py`: `test_wire_byte_bounds_and_priority` (thousands of rows give a payload under 32 KiB, urgent kinds first), `test_overflow_remains_readable_after_acceptance` (the saved file holds every change), one case with a single oversized change, and a case that a retry carries the same caps.
- Dependents keep working: `deliver` (`pending.py` line 329), `_without_muted` (line 295) and the test helper `_plant` (`tests/coord_watch/test_pending.py` line 1182); the send-template test in `tests/coord_watch/test_send.py` and the pinned argv in `src/superclaude/cli/coord_watch/policy.py` (lines 31 to 57) are unchanged.
- The kind ordering is applied by `_sorted` in `src/superclaude/cli/coord_watch/changes.py` (line 128, used with `KIND_ORDER`); the urgent-first order for the wire copy is added in `pending.py` or beside `_sorted` without changing the stored order, and the ordering tests in `tests/coord_watch/test_changes.py` pass unchanged.
- `uv run pytest tests/coord_watch -q` passes.

## Task 7: Send one fault notice after three not_seeded ticks

Depends on: Task 6

Covers: REQ-1347002

While the state file is missing and a read scan is incomplete, `tick` (`src/superclaude/cli/coord_watch/pending.py` lines 436 to 485; the `not_seeded` return is at lines 467 to 472) writes nothing, so nothing counts the failures and nothing tells the coordinator. Add `<state folder>/fault.json` (the watcher's state folder, never `watch.json`, which stays absent), written with `write_atomic` under the tick lock: `{version, episode, count, notice: {event_id, subject, body, accepted, tries}}`. On each `not_seeded` tick with a known coordinator Run, increase `count`; at three, create one notice per episode (identity derived from the episode and count), send it through the existing single template via `_wire` (lines 202 to 210) and retry it unchanged until it is accepted, across restarts. The notice body is one line: `[SWEEP-CHANGE] <id> watcher not seeded after 3 ticks: <unread count>, <up to 5 gap names>`; its kind is `watch_fault`, added to `KIND_ORDER` as an urgent kind. The first seeded tick closes the episode. A tick with no coordinator Run (`run_mismatch`), a refused send or a stopped cron cannot send; they are left to the start-up health read of Task 13.

Acceptance criteria:
- `test_not_seeded_notice_replay_across_restart` in `tests/engine/test_quiet_tick.py`, run through `run_tick`, passes for: three failing ticks send exactly one notice; an uncertain send is retried unchanged after a restart; a seeded tick closes the episode and no second notice is sent.
- The existing refusal counter (`pending.py` lines 196 to 199) and the send template (`policy.py` lines 31 to 57) are unchanged; no second send template exists.
- `uv run pytest tests/coord_watch tests/engine -q` passes.

```

### .dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/source.md:52-144

```markdown
## 3 Component designs

### 3.0 Corrections to the merged requirements found while grounding

| # | Merged requirement says | Code or docs say | Design consequence |
|---|---|---|---|
| K-1 | MR-21 and MR-22: the ask relay is "retired"; the live line must be watcher-only (`--module coord_watch`) | `asks/module.py:1-30`: the `asks` tick module IS the live ask relay (issue 1399 retired the Orca *automation*, not the module); `sweep-engine.md:30`: "The `asks` module is one of the tick's modules". The tick has one `--module` flag (`engine/worker.py:338-341`: it keeps that module and its needs), so "watcher plus asks" is only the no-flag line | `--module coord_watch` would also switch off the ask safety net. The line form is a decision (section 9, Q-D2), not a fix. Default recommended: keep the no-flag line; list the ask sends already made; keep the unrun ask-send check as issue 1399's recorded risk |
| K-2 | MR-16: a new row that carries an ask wakes at once | `changes.py:286-291`: a new row in a terminal ask is stored frozen and its `new_row` waits until it leaves the ask, because the ask relay already delivers asks | Design default keeps the freeze (no second wake for an ask the relay delivers); confirm with the coordinator (Q-D1) |
| K-3 | MR-02: add a waiver for settled rows that are proved ended | `observation.py:203-262` already waives a settled row when every unscanned `contract <dispatch>` source reads exactly `WORKTREE_GONE_REASON` (issue 1443) | MR-02 extends that rule to the other contract reasons seen on the host; it does not start from nothing. Which reasons occur is a host fact (D-1) |
| K-4 | MR-19: "if no non-consuming read exists, the inbox source is blocked" | The runbook's X-006 record shows `check --peek --json` was used by hand (`sweep-engine-runbook.md:24`), so Orca has a peek form | The open point is narrower: whether the peek can be scoped to the Run's mailbox from a cron process with no terminal (P0 discovery) |

### 3.1 Seed completeness (MR-01, MR-02, MR-15, MR-18)

**Today.** `observe` marks an observation `complete` only when no row is unread and no source has a gap (`observation.py:338`, read by the debate; the range `:265-345` is re-read in P0). `_seed` seeds only a complete observation (`changes.py:173-194`), and `pending.tick` returns `not_seeded` while the state file is missing (`pending.py:467-472`, read by the debate). On 2026-12-15 every tick ended `degraded` `not_seeded` because 14 old finished workers (9 "contract not readable", 5 "exited; fenced evidence not readable") counted as unread (`sweep-engine-runbook.md:26`). `_unread_rows` (`observation.py:203-262`) already waives the exit note for a `settled` row (`:248-249`) and the contract note when the contract source reads exactly the worktree-gone text (`:237-241`, `:250-251`); every other reason keeps the row unread (`:252-253`).

**Design.**

1. **Waiver predicate in one place.** `_unread_rows` gains a parameter `ended: frozenset[str]`, built by `observe` next to `read_contracts` (`observation.py:196-200`): the dispatch ids of rows whose lifecycle is `settled` AND that this payload proves ended, meaning the payload's `orca worker-list` source was scanned without a gap and does not list the dispatch as live. For a dispatch in `ended` the contract-unreadable note and any contract-source reason are waived EXCEPT the reasons that must keep blocking: `outside root`, `kept copy refused: ...`, a worker-show cut by the show cap or the time budget (`CUT_SHOW_REASONS`, `observation.py:62`), and any transcript gap for transcript rows (`:224`, `:258`). Worker-list and ask-transcript gaps still make the observation incomplete.
2. **Waived is not cleaned.** A waived row gets its own flag `waived` on `Row` (not in `fields()` or `FINGERPRINT_FIELDS`, like `cleaned` at `observation.py:91-93`). It must NOT reuse `cleaned`: a `cleaned` row has class, rule and result ignored when compared (`CLEANUP_FIELDS`, `:73-75`), which would swallow a real change if the contract becomes readable later. A waived row is stored with its result unknown and compares normally.
3. **Proof of "ended" is an open dependency (P0.1).** Whether the sweep payload already carries enough to prove it is UNVERIFIED here (`observe`'s source parsing was not read in full). If it does not, the sweep module adds one source note in `sweep/` (own file, tests in `tests/sweep/`), never a new read in the watcher.
4. **Seed-input record (MR-01, D-1).** A documented read-only command sequence in the runbook (JSON read of the newest cron-origin `latest.json` plus the `watch.json` baseline ids), not a new CLI. The dry seed (MR-02 proof) is a test-side helper that feeds a copy of a cron-origin `latest.json` through `observe` and `detect` in a temporary folder and never touches live state.
5. **Identity drop (MR-15).** `_worker_env` (`engine/worker.py:384-428`) copies the environment and does not pop the Orca terminal identity; `_launch_env` (`engine/workspace.py:123-143`) does, using `ORCA_IDENTITY` (`workspace.py:57`). Design: define `ORCA_IDENTITY` in `worker.py` (`workspace.py` already imports from the worker module), pop both names inside `_worker_env`, keep the workspace drop (idempotent). Blast radius (codegraph callers, graph rows checked by Read above): one production caller `run_tick` (`worker.py:529`) plus `_launch_env`; every other caller listed (18 of the 20 shown, 25 in total; graph rows, so leads) is a test in `tests/engine/test_worker.py` or `tests/engine/test_workspace.py:407`, and those must stay green. A cron tick has no identity (the X-006 record shows the cron process had only HOME, LOGNAME, PATH, PWD, SHELL, SHLVL and `_`, `sweep-engine-runbook.md:24`), so only hand ticks and ticks started inside an Orca terminal change; the runbook's finding 4 records the symptom (`:25`).
6. **Per-source seed marker (MR-18).** `DetectorState` (`changes.py:62`) gains `sources: dict[str, str]` (source name to the observed-at of its first complete read). A source whose first complete read comes after the seed joins the baseline silently; a failed or partial read never sets the marker and never produces `row_gone`. `row_gone` for a row of a source requires that source scanned complete in the same observation. Backward compatibility with an existing `watch.json` (default empty mapping) and the version rule of `coord_watch/state.py` are UNVERIFIED here (P0.3 reads `state.py`).

**Failure modes.** A worker waived as ended that is not: bounded, because the waiver needs a gap-free worker list and a later real change still wakes. Waiver too wide: the blocking reasons above stay tested (`test_retired_exemption_preserves_blockers`).

### 3.2 Watcher noise: grace hold for new rows (MR-16, NR-1)

**Today.** In `detect`, a row with no baseline record (`prev is None`) is announced as `new_row` at once, except a row in a terminal ask, which is stored frozen (`changes.py:286-295`). Row classes (`sweep/models.py:117-126`): "waiting on a person", "stalled (proved)", "fenced", "working", "finished", "idle", "person session (active)", "could not determine". A just-started worker is first seen as "could not determine", so each new transcript wakes the coordinator (coordinator note, seq 25 to 27).

**Design.** New constants in `changes.py`: `GRACE_S = 600` and `WAKE_NOW_CLASSES = ("waiting on a person", "finished", "stalled (proved)")`. In the `prev is None` branch, after the terminal-ask case:

| First seen as | Action |
|---|---|
| a class in `WAKE_NOW_CLASSES` | announce `new_row` now (as today) |
| "could not determine" | write a baseline record with `held_at = obs.observed_at`; announce nothing |
| any other class ("working", "idle", "fenced", "person session (active)") | join the baseline silently (no hold, no wake) |

For a baseline record that carries `held_at` (new branch next to `entered_in_ask`, `changes.py:296-300`):

- row now in `WAKE_NOW_CLASSES`: announce `new_row` (fields now), clear `held_at`;
- row still "could not determine" and `at - epoch(held_at) >= GRACE_S`: announce `new_row` once (a stuck row, so the detector never loses a real change), clear `held_at`;
- row moved to any other class: promote silently (clear `held_at`, no wake);
- row absent from the observation: drop the record silently (never announced, so no `row_gone`).

`held_at` is bookkeeping: not in `FINGERPRINT_FIELDS` (`observation.py:65-72`), never compared, persisted with the baseline so it survives a restart. Time comes only from `obs.observed_at` (`changes.py:237`); the detector reads no clock (`changes.py:3-7`), and two observations count as distinct only when their `observed_at` differs (the rule of `confirmed`, `changes.py:253-259`). The first seed stays silent (`_seed` unchanged). Why 600: the watcher runs at most every 300 s (UNVERIFIED here, from the debate; P0.4 reads the module SPEC cadence), so two further scans see the row before the decision, and the 240 s hysteresis floor (`changes.py:42`) would give only one.

**Interaction checks the plan must keep.** `unread_ticks` and `stuck_partial` bookkeeping (`changes.py:279-284`) are unchanged. A held row appears in `baseline` (silent bookkeeping) but not in `snapshot`, like the frozen ask row (`:290-291`). A row first seen as "could not determine" that goes straight to "working" never wakes anyone, which is the point.

### 3.3 Wire size and priority (MR-17)

**Today.** `build_event` puts every change into `payload["changes"]` (`pending.py:140`) and a body of at most `BOOTSTRAP_LINES = 20` lines (`pending.py:122-131`, `changes.py:47`). `_lines` follows `KIND_ORDER`, where `new_row` sorts before `class_changed` (`changes.py:48-57`), so in a burst of new rows a real class change falls off the visible body. `_wire` sends the stored payload whole (`pending.py:202-210`): its size is unbounded, and one oversized argument fails the send on every retry.

**Design.** In `build_event`: (1) order changes urgent first (every kind except `new_row` and `bootstrap`, in `KIND_ORDER`), then `new_row`; (2) cap the wire copy at `MAX_WIRE_CHANGES = 50` and `MAX_WIRE_BYTES = 32768` (JSON length of subject, body and payload), dropping from the tail and adding `omitted: {kind: count}` to the payload and `and N more` to the body (existing line, `pending.py:130-131`); (3) save the full event to `<state_dir>/events/<event_id>.json` with the engine's atomic writer BEFORE the send, keep it after acceptance, and put its relative path in the payload (`full_event`); keep the newest 20 files and prune on write; (4) the same caps apply to a superseding event and to every retry (`supersedes` path, `pending.py:144-146`). The event id still hashes all changes (`:121`), so identity does not change. The send argv shape does not change, only its size. Why 32 KiB: the Linux limit for one argument is 128 KiB (kernel constant, not measured on this host), so the cap leaves a fourfold margin.

### 3.4 Failure isolation and the self-fault notice (MR-18, MR-20)

**Today.** While the state file is missing and a read scan is incomplete, `pending.tick` returns `not_seeded` and writes nothing (`pending.py:467-472`), so nothing counts the ticks and nothing tells the coordinator.

**Design.** A small file `<state_dir>/fault.json` (watcher state folder, never `watch.json`, which stays absent): `{version, episode, count, notice: {event_id, subject, body, accepted, tries}}`, written with the engine's atomic writer under the tick lock (single writer). On each `not_seeded` tick with a known coordinator Run, `count += 1`; at `count >= 3` one notice is created per episode (id derived from episode and count), sent through the existing single template via `_wire` (`pending.py:202-210`), and retried UNCHANGED until the send is accepted, across restarts. The notice body is one line: `[SWEEP-CHANGE] <id> watcher not seeded after 3 ticks: <unread count>, <up to 5 gap names>`. The first seeded tick closes the episode. `run_mismatch`, a refused send and a stopped cron cannot send; they are covered by the coordinator's start-up health read (3.7). The notice kind is `watch_fault`; it is added to `KIND_ORDER` as urgent. Risk: a notice that loops; bounded by one notice per episode and the existing refusal counter (`pending.py:196-199`).

### 3.5 New sweep sources: open pull requests and the coordinator inbox (MR-13, MR-14, MR-18, MR-19)

**Today.** The engine allowlist has only `orca` and `git` families (`engine/contract.py:29-36`), so a `gh` read has no slot; the watcher policy is one send plus two reads (`coord_watch/policy.py:31-68`). The sweep's own probe policy (`sweep/probes.py`) was not read here (UNVERIFIED). No source reads pull requests or the inbox.

**Design.**

1. **Open pull requests.** New file `src/superclaude/cli/sweep/pr_source.py` with its own read-only argv tuple: `gh pr list --repo <owner>/<name> --state open --json number,title,headRefName,isDraft --limit 100`, where `<owner>/<name>` comes from the already-allowed `git remote get-url origin` read and must equal `IronbellyOrg/IronClaude` (any other value: source recorded unscanned, never queried). Allowlist: add a third family `gh` plus `check_gh` to `Allowlist` (default empty, so every other module is unchanged; the same shape as `orca` and `git`). The argv check reuses `engine/allowlist.py` (`Policy`, `check`, `ArgvRejected`, `:25-47`; `FORBIDDEN_TOKENS` at `:20` is read in P0.5 to confirm `gh pr list` passes it), and the new family is audited by the same style of test as `tests/engine/test_allowlist_*.py`. Rejected alternative: a sweep-local runner outside the engine contract (not audited with the others). The call-site inventory tests (`tests/engine/test_callsite_inventory.py`, `callsites.py`) must register the new call site; their content is UNVERIFIED (P0.5).
2. **Rows and changes.** One row per open pull request, id `pr:<number>`; the compared field is membership only (opened, closed or merged). Title and branch are display text and never compared, so a push or a comment never wakes. `row_gone` needs the source scanned complete in that observation (3.1 item 6).
3. **Paging and failure.** At most 3 pages of 100 and a per-call deadline from the sweep's time budget; a failed page, failed authentication, rate limit, timeout or malformed output records the source as unscanned with a reason: unknown coverage, never "item disappeared", and (MR-18) never a block on the first seed.
4. **Inbox.** A second sweep source `sweep/inbox_source.py` reading the coordinator Run's mailbox with a non-consuming read (Orca `check --peek`, shown by the X-006 record, `sweep-engine-runbook.md:24`). Rows `inbox:<message id>`, add-only: a message leaving the inbox by acknowledgement is never a change; messages from `coord-watch` or `ask-relay` are excluded (the wake is itself an inbox message, so the watcher would watch its own output). Whether the peek can be scoped to the Run mailbox from a process with no terminal is UNVERIFIED (P0.2); if not, the source is recorded `blocked` in the runbook and in `engine status`, never built on a consuming read.
5. **Watching open questions (MR-14)** adds no source: `superclaude asks outstanding --if-changed` stays the single change-only decision display (the watcher still emits no decision wake, `changes.py:19-23`); newly unanswered questions are kept visible by the printing rule (3.8).
6. **Watcher.** `coord_watch/policy.py` grows by read templates only, never a second send. One new change kind per source (`pr_new`, `pr_gone`, `inbox_new`) is added to `KIND_ORDER` after `new_row`.

### 3.6 `engine status`: liveness view and workspace rows (MR-11, MR-23)

**Today.** `_status` returns per module `name`, `trigger`, `cadence_s`, `state` (the whole record), `state_problem` and `health` (`engine/cli.py:148-170`); `_health` calls a module unhealthy when `last_complete_scan_at` is older than 600 s (`:134-145`, `HEALTH_STALE_S` at `:25-27` per the debate). The text view prints only `status` and `reason_code` (`:194-198`); the JSON view already carries `started_at`, `finished_at` and `status` of every record.

**Design.** No new file and no new writer. Liveness is a read-only view of the existing record: the text view appends `last_attempt_finished_at=<finished_at> age=<n>s` and, when `status` is `running`, `running_since=<started_at>`; the JSON view adds `age_s` per module. `healthy` keeps its meaning. A killed attempt is visible as `running` with an old `started_at`. `engine status --workspace <folder>` (mutually exclusive with `--root`) prints one block per discovered project using the same discovery as the tick (`engine/discover.py`, `workspace.py`; their API is UNVERIFIED here, P0.6), with a JSON shape `{projects: [{root, modules: [...]}]}`; the root variant's JSON stays as it is. A workspace with zero ready projects prints a fault and exits nonzero, never an empty table. A project without a coordinator Run shows `run_mismatch` as today. Rejected: a separate liveness file (it repeats `state.json`; debate points X-004, X-005, C-003).

### 3.7 Coordinator start-up health read (MR-22)

A contract duty, not code: at each session start or resume the coordinator runs `superclaude engine status` once for the recorded deployed root and state home (`--json` for reading) and reports to the owner an unreadable status, or an unhealthy watcher or watcher dependency (the sweep). It reads once; it is not a recurring prompt, so the retired prompt stays retired (WC-16 sentence 2 keeps saying the coordinator keeps no recurring prompt, `tests/skills/test_worker_contract.py:2222`). Per K-1 the `asks` module is NOT excluded from this read unless the owner decides the ask relay is off (Q-D2). This is the only reader that sees a stopped cron between restarts; that gap is a recorded residual risk.

### 3.8 Contract and documents (MR-03 to MR-10, MR-12, MR-21, MR-22)

- **WC-16 text.** `src/superclaude/core/WORKER-CONTRACT.md` (heading `### WC-16. Coordinator loop`) and its parity file `docs/designs/orchestrator-mode.md`; the pinned sentences are `_WC16_SENTENCES` (`tests/skills/test_worker_contract.py:2220-2227`), compared one by one by `_check_wc16_parity` (`:2236-2240`): every sentence must occur exactly once in each file. Edits, all in both files and in the tuple: (a) sentence 4 (`:2224`) loses "or a decision first became outstanding" and names `superclaude asks outstanding --if-changed` (MR-06); (b) new sentence: on a wake whose sweep report shows no actionable change the coordinator prints nothing in chat and ends its turn, still recording receipt and handling of the event and acknowledging it; a safety escalation (watcher fault notice, unhealthy or unreadable start-up read) and a newly unanswered question stay visible, an unchanged unanswered question is not printed again (MR-12); (c) new sentence for the start-up read (MR-22). The no-change rule is not stated anywhere today (`accuracy-check.md` row 16); `src/superclaude/commands/sweep.md` is a second candidate home, checked by grep in P0.7 together with any plugin mirror copy of the contract.
- **Sync.** The contract lives under `src/superclaude/core/`: edit there only, never the installed or `.claude/` copy; run `make verify-sync` before committing (CLAUDE.md "Component Sync").
- **Guide and runbook.** `docs/developer-guide/sweep-engine.md` `:170` and `:187` say the wake-send check "has to be re-run" while the runbook records it met on 2026-12-14 (`sweep-engine-runbook.md:24`): correct the guide, keep the sentence that the ask-send check is unrun and belongs to issue 1399; `:7` and `:9` say stage two runs "since 2026-12-15", which the host record contradicts: state the date of each fact. Runbook: add rows D-1, the stage-two line form, LC4, LC8, LC9; the "Wake enabled" row (`:26`) says whether the watcher may seed with stable unread rows is the owner's design decision, which the owner has since answered (fix it, with a test); `:96` (a first-seed decision wake) and `:100` were not read here and are listed for P0.7. `tests/engine/test_runbook.py` exists; its content is UNVERIFIED; new assertions pin: one X-006 answer, no first-seed decision promise, the stage-two line form, the LC9 row text.
- **REQ-1347003 (same pull request).** The wording already landed in PR 1358 before the cutover record, so the box cannot be met literally. Design: the pull request that records LC4, LC8 and LC9 also carries a real WC-16 correction ((a), (b), (c) above), never a cosmetic edit; one issue comment states this, written by the coordinator after the owner's go (workers post nothing).
- **REQ-1347004** (chain map rows) is already met; keep a grep check (`rg -n "757" docs/designs/issue-watcher-chain-map.md` shows no live-target row).
- **LC4 and LC8 rows** are written from real evidence: the coordinator reports message `msg_a18fd77f4b1d` (`[SWEEP-CHANGE] 554d909ba82baca3`, 100+ `new_row` lines "could not determine") and the retired prompt. The row records "reported by the coordinator" unless the writing agent reads the inbox or ledger itself; it never invents an observation.

```

## Coverage slice

| Requirement / row | Source | Matched task | Method | Cite |
|---|---|---|---|---|
| REQ-1347003 | parsed | Task 13 | exact | source.md:141 |
| REQ-1347004 | parsed | Task 14 | exact | source.md:142 |
| REQ-1347001 | parsed | Task 15 | exact | source.md:279 |
| REQ-1347002 | parsed | Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 11, Task 12 | exact | source.md:280 |
| INF-002 | inferred |  | none | source.md:19 |
| INF-004 | inferred |  | none | source.md:54 |
| INF-006 | inferred |  | none | source.md:63 |
| INF-011 | inferred |  | none | source.md:73 |
| INF-013 | inferred |  | none | source.md:78 |
| INF-017 | inferred |  | none | source.md:99 |
| INF-018 | inferred |  | none | source.md:101 |
| INF-019 | inferred |  | none | source.md:107 |
| INF-021 | inferred |  | none | source.md:113 |
| INF-027 | inferred |  | none | source.md:126 |
| INF-030 | inferred |  | none | source.md:134 |
| INF-031 | inferred |  | none | source.md:136 |
| INF-034 | inferred |  | none | source.md:143 |
| INF-039 | inferred |  | none | source.md:223 |
| INF-043 | inferred |  | none | source.md:244 |
