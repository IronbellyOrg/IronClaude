# Variant A: Requirements Specification

Issue 1347 (Sweep Engine stage 2: change watcher, wake send, quiet ticks, cron cutover and contract text). Persona: architect; lens: keep the engine easy to maintain and to extend. Every `file:line` below was read in this run; anything else is marked UNVERIFIED.

## 1 Problem and scope

The coordinator (the standing session that runs this project's workers) still wakes itself from an in-chat recurring prompt and spends model tokens on every wake. The code that should replace it is merged: the quiet tick rule in the sweep module, the `coord_watch` watcher as the third engine module (`src/superclaude/cli/engine/registry.py:13-17`), and one allowlisted wake send (`src/superclaude/cli/coord_watch/policy.py:31-57`). It has never woken anyone. The runbook records the watcher as `not_seeded` on every tick after stage two went in (`docs/developer-guide/sweep-engine-runbook.md:26`), and the accuracy check found the host crontab back on the stage-one line against an empty folder (`.dev/issues/1347/accuracy-check.md:9`), so today the watcher does not run at all.

Scope rule for this specification:

- CORE is the issue's four boxes (REQ-1347001 to 004) plus whatever is needed to make them true and keep the docs honest.
- CONDITIONAL-ON-DECISION-A is the 2026-12-21 field report's items 2 to 4 (watch open questions, inbox and open pull requests; a liveness file; a written no-change print rule). They apply only if the owner widens the issue. If the answer is no, they go to a new issue unchanged.
- Out of scope in both branches unless the owner names them: the owner additions of 2026-12-03 (merged-PR check, claim-without-worktree check, terminal-read timeouts FU-9, dropping the implement-finished watcher).

**Why the watcher stays `not_seeded`, and whether PR 1563 fixes it.** Seeding needs one complete observation. That means no unread row and no gap (`src/superclaude/cli/coord_watch/observation.py:338`). A gap is any unscanned source whose name starts with `orca worker-list` or with an ask-transcript prefix (`observation.py:315-318`). While the state file is missing, any incomplete observation returns `not_seeded` (`src/superclaude/cli/coord_watch/pending.py:467-472`). The recorded cause on 2026-12-15 was not an empty folder. The stage-one root was the real checkout `/home/coder/workspaces/IronClaude` (runbook `:25`). The cause was "14 old finished workers (9 with 'contract not readable', 5 with 'exited; fenced evidence not readable')" counted as unread (runbook `:26`). Issue 1443 later exempted settled and cleaned rows (`observation.py:208-217`); whether that clears all 14 kinds of row is UNVERIFIED. PR 1563 (`engine tick --workspace`) fixes a different, later fault: the Coder template's empty `engine-root` folder (runbook `:100`). It is necessary, because without it no real checkout is scanned, but it does not touch the seed rule. Best answer: PR 1563 alone does not fix `not_seeded`. A live read of the blocking rows and sources is needed before any code change (REQ-A01).

**Does a quiet tick refresh the stamp `engine status` reads?** Yes, when the scan is good. A quiet tick runs `quiet_step` (`src/superclaude/cli/sweep/module.py:312-315`), then the same reason logic as a publishing tick. `reason` stays None when scope is known, coverage is complete and `latest.json` was written (`module.py:337-353`). None gives `success` (`src/superclaude/cli/engine/worker.py:170-171`), and `success` sets `last_complete_scan_at` (`src/superclaude/cli/engine/state.py:259-268`), which `_health` reads with a 600 s limit (`src/superclaude/cli/engine/cli.py:25-27`, `:134-145`). A degraded tick (`scope_unknown`, `coverage_incomplete`, `latest_not_written`) keeps the stamp. Every finished attempt, degraded or failed, still writes `finished_at` (`state.py:264`, `:275`). A killed attempt leaves `running` with its `started_at` (`worker.py:135-136`). So a separate liveness file would repeat facts `state.json` already holds. The gap is that `engine status` reports only completeness, not "did the last attempt finish, and when".

## 2 Requirements

### CORE (holds whatever the owner answers on decision a)

| ID | Requirement | Acceptance proof |
|---|---|---|
| REQ-A01 | Before any seed-rule change, one read-only diagnosis on the host names every row id the watcher counts as unread and every unscanned source that makes a gap, for a scan of the real checkout. It reads the newest `latest.json` (its `sources[].unscanned` and row notes) and runs no tick. | Live check D-1, recorded in the runbook results table: counts of unread rows by note, and gap sources by name. |
| REQ-A02 | If D-1 shows only rows that stay unread for good (finished workers whose evidence is gone), the seed rule is changed in one place, `changes.py` `_seed` or `observation.py` `_unread_rows`. Then a row unread on two observations at least `HYSTERESIS_S` apart with the same notes no longer blocks the first seed. Gaps (`orca worker-list`, ask transcripts) keep blocking. If D-1 shows gaps, the fix is in the sweep's budget, not the seed rule. | New test `test_stable_unread_rows_do_not_block_the_first_seed` in `tests/coord_watch/test_changes.py`; `uv run pytest tests/coord_watch -q` and `uv run pytest tests/engine/test_quiet_tick.py -q` pass, including the existing `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy` (`tests/engine/test_quiet_tick.py:317-339`). |
| REQ-A03 | A quiet tick of the real sweep module ends `success` and moves `last_complete_scan_at`. Today this follows from code only. The existing test asserts `success` on a second tick at 300 s (`tests/engine/test_quiet_tick.py:186-191`); whether its lab runs `quiet_step` itself is UNVERIFIED. | New test `test_a_quiet_tick_ends_success_and_moves_the_complete_scan_stamp` in `tests/engine/test_quiet_tick.py`; `uv run pytest tests/engine/test_quiet_tick.py -q`. |
| REQ-A04 | The tick starts no process other than the one send template and the two read-only lookups; no model process. | Existing `test_every_process_the_ticks_start_is_the_allowed_send_and_none_is_a_model` (`tests/engine/test_quiet_tick.py:342`); `uv run pytest tests/engine -q`. |
| REQ-A05 | A `--workspace` tick without `--module sweep` sends at most one wake per tick, only to the project whose origin matches a `COORD-<RepoName>` Run; every other project ends `run_mismatch` and sends nothing. | New test in `tests/engine/` (name `test_a_workspace_tick_wakes_only_the_project_with_a_coordinator_run`); `uv run pytest tests/engine -q -k workspace`. Whether such a test exists today: UNVERIFIED. |
| REQ-A06 | WC-16 says what the code does. The pinned sentence ends "...sends one `[SWEEP-CHANGE]` wake only when something changed or a decision first became outstanding" (`tests/skills/test_worker_contract.py:2224`). Since issue 989 the watcher emits no decision wake and no decision bootstrap (`src/superclaude/cli/coord_watch/changes.py:19-23`). The clause "or a decision first became outstanding" is removed from both files the parity test compares, and the decision display is named as `superclaude asks outstanding --if-changed`. | `uv run pytest tests/skills/test_worker_contract.py -q` with `_WC16_SENTENCES` updated. |
| REQ-A07 | The engine guide and runbook agree on X-006 and on today's host state (section 6). | `rg -n "has to be re-run\|has to be run again" docs/developer-guide/sweep-engine.md` prints no line about the wake send. |
| REQ-A08 | LC4, LC8 and LC9 each get a dated result row in the runbook table, written by the agent that ran the step, in the same pull request as the contract correction of REQ-A06. | Runbook rows `LC4`, `LC8`, `LC9` hold a date and an outcome; reviewer reads them. |
| REQ-A09 | REQ-1347004 (chain map rows) stays met. | `rg -n "757" docs/designs/issue-watcher-chain-map.md` shows no row that names 757 as a live target. |

### CONDITIONAL-ON-DECISION-A (only if the owner widens the issue)

| ID | Requirement | Acceptance proof |
|---|---|---|
| REQ-A20 | Liveness is reported, not stored twice. `engine status` adds, per tick module, `last_attempt_finished_at`, its age, and `attempt_running_since` when `status` is `running`, from the existing `state.json`. `healthy` keeps its meaning. No new file. | New tests in `tests/engine/test_cli.py` (path from the issue estimate; its present content UNVERIFIED) for: a degraded attempt that is recent, a killed attempt left `running`, and no record. `uv run pytest tests/engine -q`. |
| REQ-A21 | One sentence in WC-16: on a wake whose sweep report shows no change and no outstanding decision, the coordinator prints nothing in chat and ends its turn. Pinned like the others. | Sentence added to `_WC16_SENTENCES`; `uv run pytest tests/skills/test_worker_contract.py -q`. |
| REQ-A22 | Each new watched source (open pull requests of `IronbellyOrg/IronClaude`, the coordinator Run's inbox read with `--peek`) is its own sweep source file with its own allowlist tuple and test, as FU-3 asks (`docs/developer-guide/sweep-engine.md:166`). The watcher gets one new change kind per source; `coord_watch/policy.py` grows only by read templates, never by a second send. | Per source: an allowlist test that refuses any other argv, a test that a peek never marks a message read, and a test that a source that cannot be read leaves the observation incomplete. `uv run pytest tests/sweep tests/coord_watch tests/engine -q`. |
| REQ-A23 | "Watch open questions" does not unmute decisions. Issue 989 made `asks outstanding --if-changed` the one change-only decision display (`changes.py:19-23`). Undoing that needs its own owner ruling. | Existing decision-silence tests (`tests/engine/test_quiet_tick.py:292`, `:300`) stay green. |

## 3 Design decisions

1. **Diagnose before changing the seed rule (REQ-A01 before A02).** Rejected: changing the seed rule now on the 2026-12-15 evidence. The root, the build and issue 1443 have all changed since then, so the old row list may be gone. The runbook also says seeding with known stable unread rows "is a design decision for the owner" (runbook `:26`), so REQ-A02 is written but waits for that ruling.
2. **Liveness lives in `engine status`, not in a new file (REQ-A20).** Rejected: a liveness file touched on every run. `state.json` is already written before module work and after every finished attempt (`worker.py:149`, `:177-178`). A second file would be a second source of the same truth with its own write-failure cases. Reporting the existing `finished_at` keeps one writer and one reader.
3. **New sources follow the FU-3 shape: one file, one allowlist tuple, one test per source (REQ-A22).** Rejected: adding pull-request and inbox reads inside `probes.py`. That file is already the place FU-3 says to split, and a shared allowlist makes a later audit of "what may this tick touch" harder. The watcher stays a pure consumer of the sweep payload (`changes.py:3-7`), so a new source needs no new process in the watcher.
4. **One send template, forever.** Rejected: a second wake template for pull requests or inbox. The fixed `--from coord-watch` template and its test (`policy.py:25-57`) are the safety boundary that makes the tick read-only except one message. New kinds change the body text, not the argv.
5. **Fix the contract to match the code, not the reverse (REQ-A06).** Rejected: re-enabling decision wakes so the WC-16 sentence becomes true. That would reverse issue 989 without the owner.
6. **The workspace line is the only long-term cron form.** Rejected: hand-installing `--root /home/coder/workspaces/IronClaude`. It works today but is lost at every boot (runbook `:123`), and it scans one project only.

## 4 Live host steps and gates

Every host step is a runbook entry and needs a typed go. The owner gives it in chat or the coordinator relays it (runbook `:3`). No agent writing this specification runs any of them.

| # | Step | Gate (who types the go) | Pass check | Rollback |
|---|---|---|---|---|
| 0 | Confirm the host build in `/home/coder/.aidev/engine-venv` holds PR 1563: `superclaude engine tick --help` lists `--workspace`. | Read-only; none. | Help lists `--workspace`. | None needed. |
| 1 | Coder template pull request (IronbellyOrg/Coder#634, another repository) writes the workspace line with `--module sweep`, guarded as runbook `:112` says. Until it merges, route B: the same line by hand after each boot (runbook `:123`). | Owner, in the Coder repository review; `go cron` for any hand install. | `crontab -l` shows `engine tick --module sweep --workspace /home/coder/workspaces`; after two ticks `superclaude engine status --root /home/coder/workspaces/IronClaude` shows `sweep` healthy. | Revert the template change; the old `--root` line still works (runbook `:113`). |
| 2 | D-1 diagnosis (REQ-A01) on the newest scan of the real checkout. | Read-only; none. | Counts recorded. | None. |
| 3 | The read-only Run check: `git -C /home/coder/workspaces/IronClaude remote get-url origin` and `orca orchestration run-list --json` show exactly one `COORD-IronClaude` Run (runbook `:94`). | Read-only; none. | Exactly one Run. | None. |
| 4 | Lift `--module sweep` (stage two on the workspace line): `* * * * * ORCA_CLI_COMMAND=<Orca CLI> <superclaude> engine tick --workspace /home/coder/workspaces >> <log> 2>&1`. | **Owner decision (b): `go wake`.** Only after steps 0 to 3 pass and, if D-1 required it, REQ-A02 is merged and installed. | `coord_watch` ends `success`, `watch.json` exists, `last_complete_scan_at` set. | Put back the `--module sweep` line; the coordinator's own pass is the live rule again (runbook `:119`). |
| 5 | LC3 re-check on the workspace line: quiet ticks keep one fingerprint. | Covered by step 4's go. | Equal fingerprints across a 30-minute window. | As step 4. |
| 6 | LC4: one real `[SWEEP-CHANGE]` wake reaches the coordinator Run and the coordinator handles it. | Covered by step 4's go (a real change, not a staged one). | Message id in the runbook row and the coordinator's handling noted. | As step 4. |
| 7 | LC8: the coordinator stops its recurring in-chat prompt and re-reads its scheduled tasks to confirm none is left (runbook `:127`). | **Owner decision (c).** Never before step 6 passes, or the coordinator has no wake at all. | Re-read shows no recurring prompt; next quiet hour shows no chat lines. | The coordinator re-creates its prompt. |
| 8 | LC9 at the next restart: `crontab -l` still shows the engine line. | No go; it is an observation. Passes only once step 1's template change is live. | Line present after boot. | Route B hand reinstall. |

X-006 for the wake send is met (runbook `:24`); it is not re-run. The ask-send X-006 (`--from ask-relay`) belongs to issue 1399 and is not a gate here.

## 5 Test and verification plan

- Unit and module tests, run in this order, each must pass before the next: `uv run pytest tests/coord_watch -q`, `uv run pytest tests/engine -q`, `uv run pytest tests/skills/test_worker_contract.py -q`. In the CONDITIONAL branch, add `uv run pytest tests/sweep -q`.
- New tests: REQ-A02 (stable unread rows, only if the owner allows the seed change), REQ-A03 (quiet tick moves the stamp), REQ-A05 (workspace wakes one project), and in the CONDITIONAL branch REQ-A20 and REQ-A22.
- Live checks, recorded as runbook rows: D-1, LC3 (workspace form), LC4, LC8, LC9. A live check counts only with a date, the exact command, and the observed output quoted.
- Out of the test plan: no test may start a real `orca orchestration send`; new tests use the existing lab of `tests/engine/test_quiet_tick.py`, which records calls (`lab.calls()`, `:192`) instead of sending.

## 6 Documentation and contract changes

| File | Change |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` (WC-16) and `docs/designs/orchestrator-mode.md` (the parity file, `tests/skills/test_worker_contract.py:2218`) | Remove "or a decision first became outstanding" (REQ-A06). CONDITIONAL: add the no-change print sentence (REQ-A21). Then `make sync-dev`; stage only the `src/` side. |
| `tests/skills/test_worker_contract.py` | Update `_WC16_SENTENCES` (`:2220-2227`) to the new text. |
| `docs/developer-guide/sweep-engine.md` | `:170`: replace "its live check (X-006) failed ... the check has to be re-run" with "met on 2026-12-14 at 23:53Z on the re-run with `--from coord-watch` (runbook)". `:187`: same correction, keeping the sentence that the ask-send check is unrun and belongs to issue 1399. `:7` and `:9`: they say stage two "runs on the host tick" since 2026-12-15; the accuracy check found the stage-one line against an empty folder today, so state the date of each fact instead of "since". |
| `docs/developer-guide/sweep-engine-runbook.md` | New rows: D-1, the workspace stage-two install, LC4, LC8, LC9. Update the "Wake enabled" row's finding with D-1's result. |

**The REQ-1347003 same-pull-request tension.** The wording landed in PR 1358, before the cutover, so the box cannot be met as written. Three options: re-land a cosmetic touch (rejected: noise with no reader benefit); restate the box (needs an issue edit, a GitHub write the owner must approve); or meet the box's intent. Recommended: the pull request that records LC4 and LC8 in the runbook also carries the REQ-A06 contract correction. That puts real contract wording in the same pull request as the cutover record. Post one issue comment, after the owner's go, saying so.

**The X-006 contradiction.** The runbook (`:24`) is the dated record and wins; the guide's `:170` and `:187` are older text that was not updated after PR 1372. The fix is in the guide only.

## 7 Risks and invariants

State variables: `watch.json` (missing, ok, invalid, recovering) per project root; `state.json` per module with `status`, `started_at`, `finished_at`, `last_complete_scan_at`; `publish.json` (fingerprint, published_at, report_path) in the sweep's state folder (`module.py:150-186`); the crontab line (stage one, stage two, workspace).

Invariants:

- I1: at most one wake per tick per project, and only through `WATCH_SEND`.
- I2: no seed from an incomplete observation (`observation.py:338` with `pending.py:467-472`), unless the owner rules on REQ-A02, and then only for stable unread rows, never gaps.
- I3: `last_complete_scan_at` moves only on `success` (`state.py:253-268`).
- I4: a quiet tick writes no new report pair; it publishes again when the last pair is 1800 s old or more (`module.py:153`, `:207`).
- I5: LC8 never before LC4.

Guard conditions and boundaries:

- Health flaps. `HEALTH_STALE_S` is 600 s, and the 2026-12-14 sweep used 81 to 92 s of a 90 s budget with three of nine ticks degraded (runbook `:25`). On the workspace line each project gets at most 205 s and a project with under 55 s left is deferred (runbook `:100`). With many checkouts, IronClaude may be scanned less often than every 600 s and look unhealthy while alive. REQ-A20 separates the two facts; the scan time with 25 or more worktrees is not measured (runbook `:115`).
- The workspace scan writes `.dev/sweeps/` into every checkout it scans, foreign repositories included (runbook `:115`).
- A hand-installed line is lost at boot until Coder#634 lands (runbook `:123`).
- The first tick after seeding may send one capped `bootstrap` wake (runbook `:96`); since issue 989 a first seed is silent for decisions (`tests/engine/test_quiet_tick.py:292`). Which of the two holds on the live host is UNVERIFIED.
- CONDITIONAL: an inbox read that marks messages read would change the coordinator's state. Only `--peek` is allowed, pinned by test.

## 8 Open questions

1. Owner decision (a): widen the issue to the field report's items 2 to 4? Both branches are specified above.
2. Owner decision (b): `go wake` for the workspace stage-two line (step 4).
3. Owner decision (c): retire the in-chat prompt (LC8, step 7), only after LC4.
4. Owner ruling named in the runbook (`:26`): may the watcher seed past stable unread rows (REQ-A02)? Needed only if D-1 shows such rows.
5. If decision (a) is yes: does "watch open questions" mean unmuting decision wakes, which reverses issue 989, or keeping `asks outstanding --if-changed` as the display (REQ-A23)?
6. The 2026-12-03 additions: stay out in both branches unless the owner names them.
7. Does the current host build hold PR 1563 and issue 1443? UNVERIFIED; step 0 answers the first.
