# Round 1 statement: advocate for Variant 2 (opus:analyzer)

## Position summary

Variant 2 is the only variant that starts from where the model turns actually come from. That is why it is the only one that can meet the issue's first acceptance criterion: "no model tokens are spent on the tick" (`.dev/issues/757/issue-body.md:26`). Its main choices check out against the source:

- **State file.** It goes under `.dev/sweeps/watch/`. That folder is gitignored (`.gitignore:256`), the location matches the issue's stated assumption (`issue-body.md:73,75`), and the sweep's own test pins that writes there leave `git status` unchanged (`tests/sweep/test_readonly.py:503-511`).
- **Fingerprint.** It leaves out worktree dirtiness, which flips on any edit (`cli/sweep/probes.py:949`, `uncommitted=bool(changed)`).
- **Wake body.** It never names a report path, because a `status` that names a report path can set S9 (`core/WORKER-CONTRACT.md:109`).
- **Dead watcher.** It covers both a stale watcher and a watcher pointed at the wrong Run, and falls back to the contract's 300000 ms wait.

Variant 2 has two real gaps:

- Its WC-16 wording keeps a `/sc:sweep` on every wait timeout. Variant 1's wording fixes that.
- A row that drops into `could not determine` for one tick can wake the coordinator again for the same decision. Variant 1's two-tick forgetting rule fixes that.

The merge should keep Variant 2's base and graft in those two pieces from Variant 1, plus Variant 1's module seams. From Variant 3 it should take the fail-closed checks on the state file.

## Steelman of each opposing variant

### Variant 1 (opus:architect)

**Strongest form.** A watcher that will be extended needs firm seams:

- Five modules, with one writer (`state.py`) and one process start (`wake.py`).
- A versioned JSON v1 boundary with a schema-version gate (V1 section 2). An internal refactor of `classify` then cannot silently change what counts as a change.
- A `WAKE_RULES` table, so a new kind of change is one row.
- AST boundary tests that keep the send verb out of the sweep package.

**What it gets right:**

- Its WC-16 replacement is the most complete. It says outright that "a wait timeout that delivered nothing runs no `/sc:sweep` and writes nothing to the channel" (V1 section 5). That removes the per-timeout report and sweep read, which Variant 2's wording leaves in place.
- Its `decisions_seen` rule drops a key only after the row has been out of the waiting class for 2 ticks. That correctly treats a one-tick read failure as no change (V1 section 3).
- Its `--run-file` follows a Run id as it changes after a resume (#755), which answers A-004 directly.
- It is honest about deviating from the issue on the state path, and about the "cron + one dispatcher" owner preference (V1 section 8).

### Variant 3 (haiku:backend)

**Strongest form.** Local state and Orca cannot be committed together, so a wake should be durable:

- Persist a pending event, with a stable event id, before sending.
- Retry it before collecting anything new.
- Have the coordinator deduplicate by event id.

This is the only variant that states its delivery guarantee honestly as "at-least-once, idempotent handling" and lists every crash boundary.

**What it gets right:**

- Fail-closed validation of the state file: unknown fields, wrong version, wrong Run, symlinks, size cap, file modes.
- An outer `timeout`, because the 90 s `Budget` is not a hard bound on the whole process (V3 "Operations"; `probes.py:130`).
- The rule "never ack externally".
- Publishing a report on change lets the woken coordinator read a report without spending a turn on a fresh `/sc:sweep`. Its wording also drops the sweep on a bare timeout.
- It flags the S9 collision itself: "Observer `status` must be recognized before worker S9 handling".
- It is the only variant that states sampling blindness: a change that reverses between ticks is missed.

## Strengths claimed (Variant 2)

1. **It finds the root cause** (V2 section 1). Its table separates four sources of model turns: the in-session CronCreate tick, timeout turns, heartbeat wakes and real messages. It marks which of them an outside task can remove.
   - The memory citation checks out. `coordinator-never-stop-polling.md:15` orders "a recurring CronCreate sweep (every ~10 minutes...) that re-checks the Orca run, ListAgents, open PRs ... and re-subscribes `notify_when_idle`".
   - The same line already uses `--timeout-ms 3600000`.
   - Neither other variant notices that `ListAgents`, the PR check and `notify_when_idle` are model-tool duties that cron cannot take over. Without that, retiring the CronCreate prompt would silently drop them.
2. **It is the only variant that cuts idle timeout turns.** It allows 3600000 ms while no Dispatch is unsettled and the watcher is fresh, which takes 12 turns an hour down to 1.
   - This sits inside the contract: "Every time and cap below is a starting value ... a brief may override them" (`WORKER-CONTRACT.md:98`).
   - It does not touch the re-arm, which is the only thing Out of Scope protects (`issue-body.md:34`).
   - It keeps the wait "compatible with being woken" (`issue-body.md:19`).
3. **Its state path is correct for this repo.** `.dev/sweeps/` is ignored (`.gitignore:256`), the sweep tests pin that a write there leaves `git status` unchanged (`test_readonly.py:503-511`), and the issue expects the state under `.dev/` (`issue-body.md:73`) with writes limited to the state file and `.dev/` report output (`issue-body.md:75`).
4. **Its fingerprint exclusions are grounded field by field.**
   - `_rule_idle` puts `({age} s old)` and `window_start` into the evidence (`classify.py:305-309`).
   - `_rule_person_active` puts `window_start` into the evidence (`classify.py:322-325`).
   - `freshness_age_s` is an age (`classify.py:935`).
   - `uncommitted` is `bool(changed)` (`probes.py:949`).
   - Dropping all `worktrees[]` data loses nothing that matters. A worktree is marked frozen only from row policy (`classify.py:941-947`), and Variant 2 already includes row `policy`.
5. **Contracts are in the fingerprint.** It hashes `(row_id, contract.path, worker_status, mtime)`. All of these are real fields (`models.py:116-125`). This matches the contract's own idea of a semantic change, "the contract file" (`WORKER-CONTRACT.md:114`).
6. **The wake body cannot trigger S9.** It forbids file paths and the word "complete", citing `WORKER-CONTRACT.md:109` ("one naming a report path or saying the work is complete sets S9").
7. **The dead-watcher check covers two failures.** The coordinator falls back when the watcher is stale or when it names the wrong Run, then returns to 300000 ms and tells the person once (V2 section 6). This makes the long wait safe.
8. **Duplicate wakes cost almost nothing.** The coordinator runs the pass "unless a pass started after the message's `observed_at`" (V2 section 7). A duplicate costs one cheap check against a time it already logs. It needs no event-id store, which Variant 3 itself marks UNVERIFIED.
9. **It needs `--run` and says why.** `bind_run` calls `run-current` and raises `BindingError` when no terminal is bound (`probes.py:397-407`), and a cron job has no bound terminal.

## Weaknesses identified in others

### Variant 1

- **C-005, its fingerprint includes `uncommitted`, `unpushed`, `dev_tasks_unsaved` and packages.** `uncommitted=bool(changed)` (`probes.py:949`) and `dev_tasks_unsaved` (`probes.py:951`) flip on a worker's first edit and again at each commit. These changes are recorded quietly, because `WAKE_RULES` wakes on none of these keys, but they still move the fingerprint and the baseline. That works against the noise goal of the issue.
- **It leaves contracts out of the fingerprint (C-006).** A contract rewrite that does not change the row's class goes unseen, even though `WORKER-CONTRACT.md:114` counts a contract change as semantic.
- **Its confirmation by report file is weak.** It infers delivery from any `*-sweep.md` newer than `sent_at`. A person running `/sc:sweep` by hand gives a false positive, as V1 section 8 admits.
- **Its run-file adds a coordinator duty** that the contract does not have (V1 section 8).
- **It accepts the timeout turns as out of scope (C-010).** The issue's own criterion says "no model tokens ... spent on the tick" (`issue-body.md:26`).
- **Its state lives outside `.dev/`,** against `issue-body.md:73,75`. Its reason for moving it does not apply to `.dev/sweeps/`.

### Variant 3

- **Its body carries `report_path` (X-004).** Under `WORKER-CONTRACT.md:109`, a `status` that names a report path sets S9. Variant 3 asks for a precedence rule but gives no wording for it.
- **It publishes a report on every change (X-003).** Each publish hard-links a file and never overwrites one (`commands.py:182-196`). That forces a 200-report/50-MiB quota whose exhaustion stops the watcher from advancing, which is a new failure mode. The report can also be stale by the time the coordinator reads it.
- **Its dedup by event id needs a run-notes store** that it marks UNVERIFIED itself. WC already logs message IDs (`WORKER-CONTRACT.md:105`), so this adds state and buys nothing.
- **It has no dead-watcher detection (C-009),** only a `last_error` field that nobody reads.
- **Its wording is loose.** "Absence is never death" and "Update 'Liveness supervision'" come with no replacement text (S-003).
- **Its test plan is one paragraph (S-004).**

## Concessions

1. **WC-16 wording.** Variant 2 replaces only the last two sentences of WC-16 (V2 section 7). The sentence "On every coordinator wake or wait timeout ... runs `/sc:sweep` and reads its report" (`WORKER-CONTRACT.md:290`) stays in force, so every 300000 ms timeout still runs `/sc:sweep` and publishes a report. Variant 1's "a wait timeout that delivered nothing runs no `/sc:sweep`" should be adopted.
2. **Decision flapping (C-007).** With Variant 2's keying on "present now and absent before", a row that is forced to `could not determine` for one tick (`classify.py:960-961`, the forced-unknown path) leaves the waiting list. When it comes back, the same decision wakes the coordinator again. The 2-tick guard covers only class flips, not decision keys. Variant 1's "absent for 2 ticks" rule is better.
3. **Coupling to internal types.** Variant 2 hashes `SweepResult` dataclasses directly (`models.py:261-278`) and has no schema gate. Variant 1's JSON v1 boundary with a version check is more robust to change.
4. **State checks and bounds.** Variant 2 has no fail-closed checks on the state file and no outer process timeout. Variant 3's checks (wrong Run, wrong version, symlinks, file modes, `timeout -k`) should be grafted in.
5. **Installation.** Variant 2 leaves "who installs the crontab line" open (V2 section 10) and does not account for the boot-rewritten managed crontab blocks (A-002).
6. **Unverified items.** The 3600000 ms value is seen only in the owner's memory, not in the source. It still needs a live acceptance test.

## Shared-assumption responses

- **A-001: QUALIFY.** All three designs depend on a send to `run:<id>` from a process with no terminal and no Run waking the coordinator's `check --wait`, and none has tested it. Accept it as a hypothesis only. The first implementation step must be a live send from cron to a scratch Run, with no fallback to typing into the terminal (V2 section 8). If that send is rejected, the design stops there.
- **A-002: REJECT.** A hand-added crontab line cannot be assumed to survive, because the existing blocks are marked "managed: rewritten on every boot". The line must be installed through the same managed or Coder-template path as `aidev02-issue-watch`, or as a hook in the existing dispatcher. The owner's "cron + one dispatcher, nothing manual" decision points the same way. This is an owner decision, not a design detail.
- **A-003: QUALIFY.** `probes.orca_binary()` honours `ORCA_CLI_COMMAND` and otherwise falls back to bare `orca-ide` (`probes.py:214-216`), so the cron line must set the variable. It should point at the binary the working issue watcher already uses from cron (`/home/coder/.config/orca/linux-orca-cli-shim/orca`), not at an `orca-ide` path that has not been proven under cron. The same live test should confirm it.
- **A-004: REJECT.** The Run id is not stable: #755 shows several Runs, and a resume needs `run-use`. The design needs both detection (Variant 2's `run` field plus the coordinator's mismatch fallback) and refresh (Variant 1's run-file, or reinstalling the managed line at Run binding). With detection alone, the watcher stays silent until someone acts.

## Per-point positions

| Point | Level | Winner | Confidence | Evidence |
|---|---|---|---|---|
| S-001 | L1 | V2 | 65% | Only V2 opens with a table of where model turns come from, and its memory citation (`coordinator-never-stop-polling.md:15`) checks out, so every later choice is tied to a cost. |
| S-002 | L2 | V1 | 70% | V1's one-writer `state.py` and one-process `wake.py` split carries the sweep's own one-writer rule (`commands.py:153`, `_publish`) over to the new package, so it can be enforced by AST tests. |
| S-003 | L2 | V1 | 65% | V1 edits WC-16, line 109 and line 111 with full text, and its WC-16 removes the per-timeout `/sc:sweep` that V2's wording keeps (`WORKER-CONTRACT.md:290`). |
| S-004 | L2 | V1 | 70% | V1's four files include parametrized exclusion tests and boundary tests. V2's nine numbered tests are concrete but narrower. |
| C-001 | L3 | V2 | 75% | `.dev/sweeps/` is ignored (`.gitignore:256`), the sweep tests show that writes there do not change `git status` (`test_readonly.py:503-511`), and the issue expects the state under `.dev/` (`issue-body.md:73,75`). |
| C-002 | L1 | V1 = V2 | 55% | `coord-watch` is shorter and matches the subject marker. It is cosmetic either way. |
| C-003 | L2 | Tie (all agree) | 90% | All three use the Run mailbox, and `status` is in the wake `--types` list (`WORKER-CONTRACT.md:102`). |
| C-004 | L1 | V1 | 55% | `[coord-watch] <n> change(s): ...` can be matched by prefix in the line-109 rule, as V2's fixed subject can, and it tells the person more at a glance. |
| C-005 | L3 | V2 | 80% | `uncommitted=bool(changed)` (`probes.py:949`) flips on every edit or commit, and a frozen worktree is derived from row policy (`classify.py:941-947`), so V2 loses nothing by dropping worktree data. |
| C-006 | L3 | V2 | 65% | V2 hashes the real `ContractRecord` fields `path`, `worker_status` and `mtime` (`models.py:116-125`), matching the contract's idea of a semantic change (`WORKER-CONTRACT.md:114`). V3 is close behind, and V1 leaves contracts out. |
| C-007 | L3 | V1 | 60% | V2's "present now, absent before" key wakes again after a one-tick forced-unknown (`classify.py:960-961`). V1's 2-tick forgetting rule does not. |
| C-008 | L3 | V2 | 60% | Advancing the baseline only after a successful send is at-least-once delivery, and the "pass started after `observed_at`" guard makes duplicates idempotent with no new store. V3's event-id run-note dedup is UNVERIFIED by its own account. |
| C-009 | L3 | V2 | 75% | V2 alone falls back on both staleness and a wrong Run, and returns to the contract's 300000 ms wait (`WORKER-CONTRACT.md:102`). V3 only records `last_error`. |
| C-010 | L3 | V2 | 70% | Only V2 meets "no model tokens are spent on the tick" (`issue-body.md:26`), using the brief override the contract allows (`WORKER-CONTRACT.md:98`) and the owner's existing 3600000 ms practice. |
| C-011 | L2 | V1 | 60% | `bind_run` cannot work under cron (`probes.py:397-407`). V1's re-read run-file follows Run changes (#755), where V2's mandatory `--run` only detects a mismatch. |
| X-001 | L3 | V2 | 80% | V1's reason (`git status` would flap) holds only for paths that are not ignored, and V2's path is under the ignored `.dev/sweeps/` (`.gitignore:256`). |
| X-002 | L3 | V2/V3 | 80% | `uncommitted` and `dev_tasks_unsaved` come from `changed` paths (`probes.py:935-951`), so they flip with normal worker progress. |
| X-003 | L2 | V2/V1 | 70% | `_publish` hard-links a new file and never overwrites one (`commands.py:182-196`), so publishing from the watcher forces a quota and a new failure mode, while the woken coordinator's `/sc:sweep` already publishes a report. |
| X-004 | L3 | V2 | 85% | `WORKER-CONTRACT.md:109` says a `status` "naming a report path ... sets S9", and V3's body carries `report_path`. |
| X-005 | L2 | V2 | 65% | Out of Scope protects only the re-arm (`issue-body.md:34`), times are overridable starting values (`WORKER-CONTRACT.md:98`), and the longer wait applies only while nothing is live and the watcher is fresh. |

**Not checked:** I did not run any live Orca send. The A-001 and A-003 positions rest on the variants' own UNVERIFIED notes and on the orchestrator's host checks.
