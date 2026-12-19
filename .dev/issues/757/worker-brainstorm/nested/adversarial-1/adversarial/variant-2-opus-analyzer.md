# Variant 2 (analyzer): change-only coordinator wake for issue #757

## 1. Root cause: what costs a model turn today

Every line below was read during this session. Paths are relative to `src/superclaude/` unless they start with `~`.

| Source of a model turn | Cadence | Evidence | Can an outside task remove it? |
|---|---|---|---|
| In-session CronCreate prompt (the "Nothing has changed" tick) | about every 10 min | Not in the repo. The owner's memory `~/.claude/projects/-home-coder-workspaces-IronClaude/memory/coordinator-never-stop-polling.md:15` orders a "recurring CronCreate sweep (every ~10 minutes)" that re-checks the Orca Run, `ListAgents` and open PRs, and renews `notify_when_idle`. In the source, CronCreate appears only as an allowlist string (`skills/sc-issue-protocol/scripts/orca_worktree.py:890`). | Only the Orca part. `ListAgents` and `notify_when_idle` are model tools, and the PR check is a network read outside the sweep read model. |
| Wait timeout, followed by the WC-16 pass | every 5 min | `core/WORKER-CONTRACT.md:102` (`--timeout-ms 300000`), `:111`, `:290` | Only while no worker is live (see section 5). The S0 to S9 deadlines are time-based and read heartbeat records that exist only in the session (`:111-115`). |
| `heartbeat` wakes | once per worker heartbeat | `heartbeat` is in `--types` (`:102`) and updates the record (`:109`) | No. |
| Real messages (`worker_done`, `question`, and so on) | per event | `:109` | No, and it should not. |

The memory and the contract disagree. The memory uses `--types worker_done,escalation,question --timeout-ms 3600000`, while the contract says all nine types and 300000 (`WORKER-CONTRACT.md:102`). This spec follows the contract and treats the memory as the owner's current practice.

**Conclusion.** The noise has one root cause: a prompt that reports on every tick. The token cost has two: cron ticks (6 per hour) and timeout turns (12 per hour). An outside task can take over the Orca observation part of the cron tick. It can remove timeout turns only when nothing is live. It cannot take over the model-tool duties.

## 2. What runs outside the session

- **Scheduler:** one user crontab line. It runs every 5 minutes, matching the WC-16 limit of one pass per 5 minutes (`WORKER-CONTRACT.md:290`). It follows the issue-watch pattern: absolute paths, because cron has no PATH (`cli/issue_watch/dispatch.py:10,367`), and a non-blocking `fcntl.flock` that skips an overlapping tick (`dispatch.py:152-171`, note at `:449-451`). CronCreate is rejected because it is model-run, which is the cost being removed.
- **Entry:** `*/5 * * * * PATH=/usr/bin:/bin ORCA_CLI_COMMAND=/home/coder/.local/bin/orca-ide /abs/superclaude coord-watch tick --run run_<12hex> --root /abs/checkout >>/abs/state/coord-watch.log 2>&1`.
  - `orca-ide` lives in `~/.local/bin` (checked with `command -v`), which is not on cron's PATH. `probes.orca_binary()` honours `ORCA_CLI_COMMAND` (`cli/sweep/probes.py:214-216`), and `_git` calls bare `git` (`/usr/bin/git`).
- **`--run` is mandatory.** Without it, `bind_run` calls `run-current` and raises `BindingError` when no terminal is bound (`probes.py:397-407`). A cron job has no bound terminal.

## 3. Where the comparison runs

A new package, `cli/coord_watch/`, is registered beside `sweep_group` (`cli/main.py:585-587`). It **imports** `probes.collect` (`probes.py:1322-1396`) and `classify.classify_all` (`classify.py:880`) in-process. It does **not** shell out to `sweep run`, and it does not call `report.render` or `_publish`.

**Why:** `sweep run` calls `_publish` unconditionally (`cli/sweep/commands.py:275`), and `_publish` links a new `<ts>-sweep[-n].md` on every call without overwriting (`commands.py:153-208`). That would leave 288 report files per day. The wake also cannot live in the sweep package: `ALLOWED_ORCA` holds only read verbs (`probes.py:49-60`) and every call is checked against it (`probes.py:226-238`). Putting the state write and the send in a separate package keeps the sweep's single-writer rule and its allowlist tests untouched.

The watcher publishes no report. After a wake, the coordinator runs `/sc:sweep` itself under WC-16, and that run publishes the report.

## 4. The state file

**Path:** `<root>/.dev/sweeps/watch/<run_id>.json`, with the lock beside it at `<run_id>.lock`. `.dev/sweeps/` is gitignored, and writing there leaves `git status` unchanged (`tests/sweep/test_readonly.py:503-512`). That keeps the issue's rule that all writes go to the state file and report output.

**Write method:** temp file, then `os.replace`.

**Shape:**

```json
{"schema": 1, "run": "run_…", "root": "/abs",
 "digest": "sha256:…", "fingerprint": {…},
 "pending_unknown": {"orca:ctx_…": "working"},
 "last_tick_at": "…", "last_wake_at": "…", "wake_seq": 7}
```

**What goes into the fingerprint** (canonical JSON with `sort_keys`, then sha256). It is built from `SweepResult` (`cli/sweep/models.py:261-278`):

- `orca_available`;
- `truncated`;
- the set of source names whose `coverage == "unscanned"`;
- for every row whose `row_id` starts with `orca:` (`classify.py:903`): `class_name`, `waiting_kind`, `rule` and `policy`;
- for every row that has a contract: `(row_id, contract.path, worker_status, mtime)`. A contract change is a semantic change (`WORKER-CONTRACT.md:114`);
- the sorted `waiting_a` and `waiting_b` lists.

**What is left out, and why:**

| Excluded field | Reason |
|---|---|
| `observed_at`, `collected.*` | Wall-clock times. |
| `sources[].age_seconds` | Changes every tick. |
| `sources[].coverage` text | For `ccsession orca-tabs` it is a tab count (`probes.py:1376`). |
| `evidence` | `_rule_idle` embeds `({age} s old)` and `window_start` (`classify.py:305-309`); `_rule_person_active` embeds `window_start` (`classify.py:322-325`). |
| `notes` | Free text. |
| `freshness_age_s` | An age (`classify.py:935`). |
| `safe_to_close`, all `worktrees[]` data | `uncommitted` flips while workers edit. |
| Summary counts | Derived from the rows. |
| The class of `transcript:` rows | Person sessions drift from active to idle as the window slides (`classify.py:295-327`). They are never messaged anyway (`WORKER-CONTRACT.md:290`). |

**Key for a first-time outstanding decision:** `(row_id, waiting_kind)` taken from the waiting lists. A key that is present now and was absent at the last tick triggers a wake. A decision that clears and comes back wakes again, because that is a real change, so no all-time "seen" set is kept.

A change from `b` (ready Task) to `b` (frozen plan) on the same row keeps the same key. It still triggers a wake, because the contract tuple changes.

**First tick (no state file):** record a baseline, and wake only if the waiting lists are not empty.

## 5. The wake

- **Channel:** the Orca Run mailbox only.
- **Command:** this is the new package's single write template, checked by its own allowlist:
  `$ORCA_CLI_COMMAND orchestration send --to run:<run_id> --type status --subject "coord-watch change" --body "<body>" --json`
  - The send help says "a sender in no Run must use run:<id>", and that group sends exclude the owning coordinator, so `run:<id>` is the address that reaches it.
  - `status` is in the coordinator's wake `--types` (`WORKER-CONTRACT.md:102`).
- **Body:** `coord-watch seq=<n> observed_at=<iso> digest=<12hex>` followed by the changed keys: new decisions, class transitions as `old->new`, contracts, the Orca flip and degraded sources. It is sanitized and capped at 2000 characters.
  - The body must never contain a file path or the word "complete". A `status` "naming a report path or saying the work is complete" can set S9 (`WORKER-CONTRACT.md:109`).
- **Rejected channels:**
  - `orca terminal send` is rejected. A3 allows typed input only after a probe positively shows an idle, empty prompt, and its input veto forbids typing into a busy session (`WORKER-CONTRACT.md:136-138`). Cron cannot make that judgment.
  - `SendMessage` is rejected because it is a model tool.
- **Coordinator not inside its wait:** the message waits in the inbox. "A bound Run replays the same Delivery until --ack" (from the `check --help` text), so the next `check --wait` picks it up after the re-arm. Re-arming is the coordinator's existing duty (`WORKER-CONTRACT.md:290`).
- **Lost wake (at-least-once delivery):** `digest`, `fingerprint` and `wake_seq` are saved only after `send` exits 0. If the send fails, the state stays unchanged, the next tick finds the same difference and sends again.
  - Duplicates are harmless: the coordinator logs each message ID (`WORKER-CONTRACT.md:105`), and its guard (section 7) stops a redundant pass.
  - `last_tick_at` is written only after a collect and compare that succeeded.
- **Flapping guard:** a move into or out of `could not determine` triggers a wake only when it is seen on 2 ticks in a row (`pending_unknown`). Budget cuts force rows to unknown (`classify.py:358-366`, `Budget` at `probes.py:124-140`), and a single cut tick should not wake anyone.

## 6. Cost that remains, and what to do about it

| Remaining cost | Action |
|---|---|
| Timeout turns while workers are live (12 per hour) | Keep them. The S0 to S9 deadlines need a clock and the session's heartbeat records. |
| Timeout turns with nothing live | The coordinator may wait with `--timeout-ms 3600000` when `worker-list` shows no unsettled Dispatch and the watcher is fresh. That brings 12 turns per hour down to 1. The contract already calls these values starting values that a brief may override (`WORKER-CONTRACT.md:98`). |
| `heartbeat` wakes | Out of scope. Taking `heartbeat` out of `--types` would delay the "arrival time" the records need (`:111`). Measure first. |
| Model-only cron duties (`ListAgents`, PR check, `notify_when_idle` renewal) | `notify_when_idle` is already event-driven: renew it on each notice. Fold `ListAgents` and the PR check into each real wake. Retire the 10-minute CronCreate, or, if the owner keeps it, run it at 60 minutes with no output when nothing changed. **Owner decision:** the memory is an owner order. |
| A dead watcher | On each pass, the coordinator checks `last_tick_at` with `stat`. If it is more than 15 minutes old, or `run` does not match the Run being watched, the coordinator goes back to 300000 and reports to the person once. |

## 7. Replacement contract wording

**WC-16.** Replace "The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler." with:

> The coordinator keeps that pass scheduled while work remains. A model-free watcher (`superclaude coord-watch tick`, run by cron every 5 minutes) reads the same sources as `/sc:sweep`, compares them with its last recorded state, and sends one `status` message whose subject is `coord-watch change` to `run:<id>` only when an outstanding decision first appears, an Orca row changes class, a contract changes, or Orca or a source becomes unreadable or readable again. On such a message the coordinator logs it and runs the pass, unless a pass started after the message's `observed_at`; the 5-minute limit does not delay it. The watcher writes only its state file, recommends nothing and never messages a worker. When the watcher's state is more than 15 minutes old, or names another Run, the coordinator waits with the 300000 ms timeout and reports the stale watcher to the person once. The watcher does not change WC-10: only Orca's stall proofs make a worker stalled.

**Liveness supervision.** After the wait command (`:102`), add:

> While `worker-list` shows no unsettled Dispatch and the watcher is fresh (WC-16), the coordinator may use `--timeout-ms 3600000`; at the first dispatch it returns to 300000.

In the per-type list (`:109`), before "any other is logged", add:

> a `status` whose subject is `coord-watch change` triggers the WC-16 pass and is never read as an ack or a report;

## 8. Risks

| Risk | Mitigation |
|---|---|
| Orca rejects a send from a process with no terminal or Run | Make it the first implementation step: one live send from cron to a scratch Run. If rejected, stop and escalate, with no fallback to typing into the terminal. |
| Orca runtime cannot be reached from the cron environment | The same live test. Issue-watch already calls Orca from cron (`dispatch.py:5`), but which binary it uses was not checked. |
| A watcher bound to the wrong Run after a resume (#755) | The `run` field plus the coordinator's mismatch check. |
| Spurious wakes | The exclusions above plus the 2-tick unknown guard. |
| A long timeout misses a change while the watcher is dead | The staleness fallback. |
| The new send verb spreading into the sweep | `ALLOWED_ORCA` is unchanged, pinned by the existing allowlist tests. |

## 9. Tests (`tests/sweep/test_coord_watch.py`, reusing `patch_orca`, `patch_git`, `sweep_root` and the `snapshot`/`diff` helpers from `test_readonly.py:172-223`)

1. The digest stays the same when `observed_at`, `age_seconds`, `evidence`, `freshness_age_s`, worktree dirtiness or a person row's active-to-idle change are the only differences.
2. Two unchanged ticks: zero send calls, empty stdout, and the snapshot diff shows only the state file changed. No file under `.dev/sweeps/` other than `watch/`.
3. A new waiting row gives exactly one send, whose argv matches the template. The following unchanged tick gives zero.
4. A send that exits 1 leaves the digest and seq unchanged, and the next tick sends again.
5. The lock is held: exit 0, `collect` never called.
6. First tick with and without waiting rows.
7. The unknown flip wakes only on the second tick.
8. The coord-watch allowlist rejects every argv except the send template.
9. A contract text test checks the new WC-16 wording and the absence of "Phase 1 adds this duty, not a scheduler".

Gates: `uv run pytest tests/sweep/`, `make test`, `make lint`, `make verify-sync`.

## 10. UNVERIFIED

- That `orchestration send --to run:<id>` from a process with no terminal handle or Run is accepted and wakes the coordinator's `--wait`.
- That `check --wait` returns at once when an unacked Delivery is already waiting.
- That `--timeout-ms 3600000` is accepted. It is seen only in the owner's memory, not in the source.
- That `orca-ide` reaches the Orca runtime from cron's environment.
- The CronCreate traits in the brief (session-only, 30-day expiry). No source in the repo states them.
- The exact text of the current 10-minute cron prompt. It is not in the repo.
- Whether `/usr/bin/git` is enough for every worktree on the host.
- The names `coord-watch` and `watch/` are proposals.
- Who installs the crontab line (the person, or the issue-watch installer). The owner decides.
