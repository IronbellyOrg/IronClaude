# Reviewer 2 brief (qa lens, read-only audit of supplied evidence)

## T1 card excerpt

## Coverage

- Parsed requirement ids (Pass 1, `ID_REGEX`): 4 (REQ-1347001 to REQ-1347004, source.md lines 279-282). All 4 are matched exactly by a `Covers:` line (plan lines 30 to 264). `coverage_pct = 1.0`.
- Inferred rows (Pass 2): 44, quote-pinned. 29 match a task by containment (>= 0.6); 15 do not, listed in `artifacts/coverage-matrix.json`. `coverage_pct_union = 0.6875`. `inferred_count > parsed_count`, so `coverage_degraded: parsed-sparse` (the spec labels only the issue's four criteria; the design's own requirements are `MR-nn` ids that the regex does not parse).
- The unmapped inferred rows are mostly section headings (source.md lines 54, 63, 78, 101, 107, 113, 126, 136: the headings of design sections 3.0 to 3.8) and constraint sentences whose content is carried by a Constraints bullet or by task prose with different wording, not by a missing task. Real candidates: source.md line 223 (invariant I5, the second half: the watcher's durable state is never reset to turn health green) has no acceptance bullet in any task; source.md line 134 (the start-up health read does not exclude the `asks` module) is not stated in Task 13.

## Findings

- F1 (Medium, Missing in substance): the live proof named by the first issue criterion (`crontab -l` shows the engine line and `superclaude engine status` reports healthy, source.md line 279) cannot be produced by the plan's executor. Task 15 (plan lines 260 to 270) only records rows from the coordinator's report, and the Constraints bullet (plan line 19) says host steps belong to the coordinator. The plan discloses this; the source design assigns the live steps to the coordinator (source.md lines 159 to 173). Risk: the criterion reads as covered by `Covers: REQ-1347001` (plan line 264) while its proof is outside the tasklist.
- F2 (Medium): no task documents the new `engine status` text fields and the `--workspace` option for users. Source section 3.6 (source.md lines 126 to 130) designs them; Tasks 8 and 9 (plan lines 150 to 175) change `src/superclaude/cli/engine/cli.py` and tests but name no document, while `docs/user-guide/cli-groups.md` is touched only for the decision clause (plan line 231).
- F3 (Note): the plan's Task 3 depends on a payload field that the design marks UNVERIFIED (source.md line 71); the task makes the discovery its first step and writes `./artifacts/t3-ended-proof.md` (plan line 63 onwards). Acceptable as written; an executor that finds no proof must add a sweep source note, which the task also states.
- F4 (Note): Task 12 branches on a runtime fact (whether `check --peek` can be scoped to the Run mailbox) with both branches specified (plan lines 202 to 218); both have acceptance criteria. No gap found.

## Recommendations

- Add one acceptance bullet to Task 15 stating the live proof for the first criterion is recorded as "owed by the coordinator" with the exact commands `crontab -l` and `superclaude engine status`, so the dependency is explicit in the tasklist (plan line 264 region).
- Add a documentation bullet to Task 9 naming `docs/user-guide/cli-groups.md` (and `docs/developer-guide/sweep-engine.md`) for the new status output.
- Add to Task 7 or Task 3 an acceptance bullet that a failed or unseeded tick never resets `watch.json` or `fault.json` to turn `engine status` green.

confidence (self-reported, to be re-graded blind): 0.80

Your lens: qa. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Also check that every task has observable acceptance criteria, that the tests named would fail before the change, and that the tasklist honours the gate rules in its own template (Covers lines, Start state bullets, no numbered or checkbox lines). Audit only what is supplied here plus what you can Read, Grep and Glob.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-21T20:02:58Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1347-2 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1347-2

### .dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/source.md:1-283

```markdown
# Design Spec: Sweep Engine stage 2 (issue 1347)

- Type: architecture. Format: spec. Date: 2026-12-21.
- Requirements source: `.dev/brainstorms/20261221-183837-sweep-engine-stage-2/merged-requirements.md` (MR-01 to MR-23 and section 9 "Scope to confirm"). Debate record: `.dev/brainstorms/20261221-183837-sweep-engine-stage-2/adversarial/adversarial/`.
- Grounding: index_state: fresh (checked_at 2026-12-21T19:49:05Z; worktree_root `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2`; access: mcp). Codegraph tools used: `codegraph_status`, `codegraph_search`, `codegraph_node` (file outline only), `codegraph_callers`. Every `file:line` below was Read in this run; graph rows were used only to find code. Lines the merged requirements cite that were not re-read here are marked UNVERIFIED.
- Plain words: the "watcher" is the `coord_watch` module of `superclaude engine tick`; the "coordinator" is the standing Claude session that runs this project's workers; a "wake" is the one `[SWEEP-CHANGE]` message the watcher sends to the coordinator's Run inbox.
- This document designs; it writes no code. The plan that follows (`/sc:workflow`) turns each component below into tasks.

## 1 Scope and settled inputs

**Goal.** The coordinator's periodic checks run outside the chat as a model-free cron job (the Sweep Engine). A quiet tick spends no model tokens and prints nothing in chat; the coordinator is woken only by a real change. Issue 1347 closes the gap between what is merged and what runs live.

**Owner answers (quoted as relayed by the coordinator, message `msg_ab560ef99e43`, 2026-12-21; recorded in `.dev/brainstorms/20261221-183837-sweep-engine-stage-2/owner-answers.md`):** "Decision 1: yes, everything belongs in this issue"; "D2: Yes, include it, issue 725 on Coder should be done as soon as possible"; "D3: Yes, retire it"; follow-up list "5. yes, join the issue", "6. yes", "7. Yes retire it". Settled meaning: everything in the coordinator's 2026-12-21 comment is in scope (open-question, inbox and open-pull-request watching, a liveness view, a written no-change printing rule, a quiet chat); the watcher is switched on; the coordinator's in-chat recurring prompt is retired. The seeding block must be fixed with a test.

**Coordinator note (`msg_eaffedc7ea5b`, a requirement request, not owner words):** new worker rows still classed "could not determine" wake the coordinator for no decision; add a grace rule and a test (NR-1, MR-16).

**Out of scope here.** Coder issue 725 (workspace cron line and boot rewrite; another worker's job, an external dependency of LC9). Removing the ask relay from the module registry (issue 1399). The owner additions of 2026-12-03 stay in the optional last phase until the coordinator says which of its follow-up items 5, 6 and 7 is which (section 9).

**Host facts from the coordinator are UNVERIFIED by this run:** the watcher is already seeded by a hand tick with the installed 6.5.0 build; a stage-two cron line (`engine tick --root /home/coder/workspaces/IronClaude`, every minute) is installed; the in-chat prompt is retired. The design treats them as claims to record and re-check, never as proof.

## 2 Architecture overview

```text
host cron (every minute, no model)
  superclaude engine tick [--module coord_watch] (--root R | --workspace W)
    engine.worker.run_tick            env from _worker_env (worker.py:384); the Orca terminal identity
                                      is dropped only on the --workspace path (workspace.py:57, :141)
    registry MODULES (registry.py:13-17), in order:
      sweep         scan -> publish latest.json, or a quiet tick (sweep/module.py:148-314)
      asks          ask relay (needs sweep)             <- also runs when no --module flag is given
      coord_watch   (needs sweep)
        gather   the sweep JSON of this tick (module.py)
        ingest   observation.observe -> Observation(rows, complete)       (observation.py:265)
        process  find the one COORD-<RepoName> Run, else run_mismatch     (module.py, target.py)
        detect   changes.detect(obs, state)  pure, reads no clock         (changes.py:225)
        deliver  pending.tick/deliver: slot, one send, state write        (pending.py:329, :436)
                 send = one template, --from coord-watch                  (policy.py:31-57)
  engine status   per module: state.json -> _health (600 s) -> text/JSON   (cli.py:134-199)
```

Design stance: **no new process, no new send, no model.** Every change below is inside a module that already exists, or is documentation and contract text. The watcher stays a pure consumer of the sweep payload (`changes.py:3-7` states the detector reads no clock and starts no process). The only new reads are two sweep sources (open pull requests, the coordinator Run's inbox) and they live in the sweep, never in the watcher.

Four layers, each changed independently:

| Layer | Components | Requirements |
|---|---|---|
| L1 Seed and scope | `observation._unread_rows`, `engine.worker._worker_env`, per-source seed marker in `changes` | MR-01, MR-02, MR-15, MR-18 |
| L2 Wake quality | `changes.detect` new-row branch, `pending.build_event`, fault notice | MR-16, MR-17, MR-20 |
| L3 Sources and visibility | sweep sources for pull requests and inbox, `engine status` view, coordinator start-up read | MR-11, MR-13, MR-14, MR-19, MR-22, MR-23 |
| L4 Contract, docs, host record | WC-16 text and its parity file, runbook rows, cron line form | MR-03 to MR-10, MR-12, MR-21 |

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

## 4 State and data model

| Store | Writer | Change in this design | Reader |
|---|---|---|---|
| `watch.json` in the watcher's state folder (`ctx.state_dir`, `coord_watch/module.py`) | `pending.tick` / `deliver` under the tick lock, engine atomic writer | baseline records may carry `held_at`; `DetectorState.sources` added; pending slot unchanged except the wire caps | `coord_watch` only |
| `fault.json` (same folder) | `pending.tick` on a `not_seeded` tick | NEW: episode, count, notice slot | `coord_watch`, runbook |
| `events/<event_id>.json` (same folder) | `build_event` before the send | NEW: full event, newest 20 kept | the coordinator or a person reading a capped wake |
| engine `state.json` per module | the engine worker | none; read by `engine status` | `engine status`, the coordinator's start-up read |
| sweep `latest.json`, `publish.json` | sweep module (`sweep/module.py:148-314`) | `sources[]` gains `gh pr list` and `inbox peek` entries; rows `pr:<n>`, `inbox:<id>` | `coord_watch.observe`, `asks` |
| host crontab line | the coordinator, with the owner's go | form chosen in Q-D2; managed file, rewritten at each boot until Coder issue 725 ships | cron |
| runbook results table | the agent that ran the step, in its pull request | rows D-1, stage-two line, LC4, LC8, LC9 | the owner |

Single-writer rule kept: every file above is written by one module inside the tick lock. `engine status` and the start-up read write nothing.

## 5 Live host procedure and gates

Workers run none of these host steps: every install, cron edit and live wake belongs to the coordinator under the owner's typed go (outward actions are off for a worker). The owner has answered the three scope decisions; each host step below still needs its own typed go where it changes the host. The coordinator reports steps L2 to L4 below as already done on 2026-12-21; they are re-checked and recorded, not repeated.

| # | Step | Who and gate | Pass check | Rollback |
|---|---|---|---|---|
| L0 | Confirm the installed build holds this change (after merge and a frozen build install): `superclaude --version`; `superclaude engine tick --help` lists `--workspace`; the issue 989 mute and the issue 1443 waiver are in the build | coordinator; owner's go to install a build | help text and version recorded | keep the previous frozen build folder |
| L1 | D-1 seed-input record (3.1 item 4): newest cron-origin `latest.json`, state folder read, `watch.json` baseline ids missing from it | any agent, read-only, no go | non-empty list reported to the owner, or "none" | none needed |
| L2 | Read the installed engine line (`crontab -l`); list every ask-relay send, ledger `asked` event and mirror copy already made (listing only, nothing deleted) | coordinator, read-only | listing recorded in the runbook row | none needed |
| L3 | Line form (Q-D2). Default: keep the no-flag line, so `asks` keeps running; the watcher-only form `--module coord_watch` is used only if the owner decides the ask relay stays off | coordinator; owner's typed go for any line change | `crontab -l` shows exactly one engine line; `engine status` shows `sweep`, `coord_watch` (and `asks` if kept) healthy after two ticks | restore the previous line from the coordinator's backup (`/home/coder/.local/state/superclaude/engine/stage2-20261221/`, per the coordinator, UNVERIFIED) |
| L4 | LC3 on the live line (equal fingerprints over quiet ticks), LC4 (one real wake received then handled), LC8 (no recurring prompt left; next quiet hour shows no chat lines) | coordinator records; the agent writing the runbook row cites the evidence | runbook rows dated, with the exact command and quoted output | none (observations) |
| L5 | LC9: after the next restart, `crontab -l` still shows the engine line in the chosen form and the watcher ends `success` | observation at the next owner-authorised restart; depends on Coder issue 725 | row recorded with date and quoted output; a sweep-only line after boot fails LC9 | hand reinstall of the line (route B) |
| L6 | Live no-change chat check: an hour of quiet ticks leaves no line in the coordinator chat | coordinator records | runbook row | none |

Order rule: LC8 is never recorded before LC4 passes (the coordinator would otherwise have no wake). The coordinator reports this order already holds (LC4 wake received 2026-12-21; prompt retired).

## 6 Test architecture

Rules: each new test must fail before its change and pass after (the plan records both runs); no test starts a real `orca orchestration send` (the existing engine tests use a lab that records calls, UNVERIFIED line; new tests reuse it); new tests extend files that exist today (listed by `ls`: `tests/coord_watch/{test_changes,test_module,test_observation,test_pending,test_send,test_state,test_target}.py`; `tests/engine/{test_cli,test_worker,test_workspace,test_quiet_tick,test_runbook,test_allowlist_*,test_callsite_*}.py`; `tests/sweep/`; `tests/skills/test_worker_contract.py`). Test names below are proposals to add, not tests that exist.

| Requirement | Proposed test (file) | Command |
|---|---|---|
| MR-02 seed waiver | `test_host_shape_seeds_through_run_tick` (`tests/engine/test_quiet_tick.py`: 14 old finished workers with the notes of runbook `:26`, fresh state folder, ends `coord_watch` `success`, `watch.json` written); `test_retired_exemption_preserves_blockers` (an `outside root` reason, a cut show, an unscanned transcript source each still give `not_seeded`); waived-row-compares-normally case (`tests/coord_watch/test_observation.py`) | `uv run pytest tests/coord_watch -q`; `uv run pytest tests/engine/test_quiet_tick.py -q` (keep `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy` green) |
| MR-15 identity | `test_root_tick_drops_orca_identity` (`tests/engine/test_worker.py`); the existing `_worker_env` tests and `test_workspace.py:407` stay green | `uv run pytest tests/engine/test_worker.py tests/engine/test_workspace.py -q` |
| MR-18 sources | `test_late_source_seeds_silently`, `test_source_failure_does_not_block_seed`, a partial-page-never-row_gone case (`tests/coord_watch/test_changes.py`) | `uv run pytest tests/coord_watch -q` |
| MR-16 noise | `test_startup_actionable_transitions` (one case per wake-now class), `test_unknown_599_600_and_restart`, `test_working_then_idle_silent`, `test_grace_vanish_and_quiet_seed` (`tests/coord_watch/test_changes.py`); the existing first-seed-is-silent tests stay green | `uv run pytest tests/coord_watch -q` |
| MR-17 wire | `test_wire_byte_bounds_and_priority`, `test_overflow_remains_readable_after_acceptance`, one oversized single change, thousands of rows (`tests/coord_watch/test_pending.py`); the send-template test stays green | `uv run pytest tests/coord_watch -q` |
| MR-20 fault notice | `test_not_seeded_notice_replay_across_restart` through `run_tick`, with uncertain-send and recovery cases (`tests/engine/test_quiet_tick.py`) | `uv run pytest tests/coord_watch tests/engine -q` |
| MR-13, MR-19 sources | a rejected-command test per new tuple, paging (reordered, missing pages), partial and failed source, own-wake exclusion, inbox ack is not a change, the read never marks a message read (`tests/sweep/`, `tests/coord_watch/test_changes.py`, `tests/engine/test_allowlist_*.py`, `test_callsite_*.py`) | `uv run pytest tests/sweep tests/coord_watch tests/engine -q` |
| MR-03 real quiet sweep | `test_a_quiet_tick_ends_success_and_moves_the_complete_scan_stamp` through the real sweep module, with the 1800 s boundary, an absent report, incomplete coverage and a failed latest write (`tests/engine/test_quiet_tick.py`; the existing file uses a stand-in sweep, `:3-8` per the debate) | `uv run pytest tests/engine/test_quiet_tick.py -q` |
| MR-05 workspace | `test_a_workspace_tick_wakes_only_the_project_with_a_coordinator_run` (`tests/engine/test_workspace.py`) | `uv run pytest tests/engine -q -k workspace` |
| MR-11, MR-23 status | text view with times (degraded recent, killed attempt left `running`, no record); `--workspace` with one, many and zero projects (`tests/engine/test_cli.py`) | `uv run pytest tests/engine/test_cli.py -q` |
| MR-06, MR-12, MR-22 contract | updated `_WC16_SENTENCES` (`tests/skills/test_worker_contract.py:2220-2227`) and parity check | `uv run pytest tests/skills/test_worker_contract.py -q` |
| MR-07, MR-09, MR-21 docs | assertions in `tests/engine/test_runbook.py`: one X-006 answer, no first-seed decision promise, LC9 row text, the chosen stage-two line form | `uv run pytest tests/engine/test_runbook.py -q` |
| MR-04, MR-14 | existing process-allowlist test (`tests/engine/test_quiet_tick.py:342`, per the debate) and decision-silence tests (`:292`, `:300`) stay green | `uv run pytest tests/engine -q` |
| MR-10 | grep check, no test | `rg -n "757" docs/designs/issue-watcher-chain-map.md` |

Whole-change gate before any pull request: `uv run pytest tests/coord_watch tests/engine tests/sweep tests/skills/test_worker_contract.py -q`, then `make lint` and `make verify-sync`.

## 7 Phasing and dependencies

Phases are ordered by dependency; the plan splits them into tasks. Every phase ends with its tests green.

| Phase | Content | Requirements | Depends on |
|---|---|---|---|
| P0 Discovery (read-only) | P0.1 sweep payload fields that prove "ended" (`observation.py:265-345`, a real `latest.json`); P0.2 Orca `check --peek` scoping to the Run mailbox from a process with no terminal; P0.3 `coord_watch/state.py` version rule for new `watch.json` fields; P0.4 the module SPEC cadence of `coord_watch` and `sweep`; P0.5 `tests/engine/callsites.py` and the call-site tests; P0.6 `engine/discover.py` and `workspace.py` API for `status --workspace`; P0.7 grep for other copies of WC-16 and for the runbook lines `:96`, `:100`; P0.8 the real host reasons (D-1) | MR-01 | none |
| P1 Seed and scope | waiver predicate, `waived` flag, identity drop, per-source marker, host-shape test | MR-01, MR-02, MR-15, MR-18 | P0.1, P0.3 |
| P2 Wake quality | grace hold, wire cap and priority, saved full event, fault notice | MR-16, MR-17, MR-20 | P1 (shares `changes.py`, `pending.py`), P0.4 |
| P3 Visibility | `engine status` view and `--workspace` | MR-11, MR-23 | P0.6 |
| P4 Sources | pull-request source, inbox source (or recorded blocked), `gh` allowlist family, new change kinds | MR-13, MR-14, MR-19 | P1, P0.2, P0.5 |
| P5 Contract and docs | WC-16 sentences (both files and the tuple), guide and runbook corrections, runbook assertions | MR-03 to MR-10, MR-12, MR-22 | P2 to P4 decided; Q-D1, Q-D2 answered |
| P6 Live record | steps L0 to L6, by the coordinator | MR-08, MR-09, MR-21 | P1 to P5 merged and a build installed |
| P7 Scope to confirm (optional) | the 2026-12-03 additions, once the coordinator maps its items 5, 6 and 7 | merged requirements section 9 | Q-D4 |

Pull request rule from REQ-1347003: the pull request that records LC4, LC8 and LC9 also carries the P5 contract edits (a real correction, not a cosmetic edit). The split of P1 to P4 into one or several pull requests is for the plan; no phase may leave the watcher worse than the previous one (P1 before P2, because noise suppression on a watcher that cannot seed proves nothing).

## 8 Risks, invariants and accepted risk

**Invariants the design keeps (each has a test in section 6):**

- I1: at most one wake per tick per project, and only through the one send template (`policy.py:31-57`); new sources add read templates only.
- I2: a first seed needs a complete observation; only a gap-free worker list and ask transcripts block it, plus the unchanged blocking reasons of 3.1 (`outside root`, `kept copy refused`, cut shows, transcript gap).
- I3: `last_complete_scan_at` moves only on a `success` attempt (`engine/state.py:253-268` per the debate); `engine status` and the start-up read write nothing.
- I4: a quiet tick writes no new report pair and republishes only when the last pair is 1800 s old (`sweep/module.py:153`).
- I5: LC8 is never recorded before LC4; the watcher's durable state is never reset to turn health green.
- I6: a row that reaches the watcher is either announced, held with a timer, or joins silently; nothing is lost: a held row announces at 600 s at the latest.
- I7: a source that cannot be read is unknown coverage, never "item disappeared", and never blocks the first seed.

**Accepted risk INV-024 (all three advocates, merged requirements section 7).** A hand-installed cron line is lost at the next boot until Coder issue 725 puts the line into the template; until then a reboot silences the watcher. Mitigation: LC9 row names it, and the coordinator's start-up read (3.7) makes it visible at the next session start. A cron stop between starts is a recorded residual risk.

**Boundary risks.** Health flaps: `HEALTH_STALE_S` is 600 s while the sweep used 81 to 92 s of a 90 s budget on this host (`sweep-engine-runbook.md:25`); with a workspace line each project has at most about 205 s (runbook `:100`, not read here), so a project scanned less often than every 600 s can look unhealthy while alive; the per-project status rows (3.6) separate the facts. A workspace scan writes `.dev/sweeps/` into every checkout it scans (runbook, not read here). A wake with 100+ rows is capped by 3.3 (the first live wake had 100+ `new_row` lines, per the coordinator). The grace hold adds one persistent field; a restart between two scans keeps it. Twelve MEDIUM findings of the invariant probe are listed in `merged-requirements.md` section 7 and in `adversarial/adversarial/invariant-probe.md`; they are warnings, not gates.

**Safety.** No change adds a send, a write outside the watcher's state folder and the sweep's folders, or a model call. The `gh` family is read-only with one fixed repository check. Secrets: no token or credential is read, logged or written by any new source; `gh` authentication stays the host's.

## 9 Open design questions

Each question has a default the plan uses unless the owner or coordinator answers differently. None of them reopens the three scope answers.

| # | Question | Default used by the plan | What a different answer changes |
|---|---|---|---|
| Q-D1 | Does MR-16's "a new row that carries an ask wakes at once" mean the watcher must announce ask rows itself? Today an ask row is frozen until it leaves the ask (`changes.py:286-291`), because the ask relay delivers asks | Keep the freeze: the relay (`[ASK-RELAY]`, within 10 minutes) is the ask wake; the watcher adds no second wake for the same ask. Record this in the runbook | Yes: P2 also changes the frozen-ask branch, which stores pre-ask fields as unknown (`seeded_in_ask`, `entered_in_ask`), and risks a duplicate wake per ask |
| Q-D2 | The live engine line: no `--module` flag (sweep, asks and coord_watch run) or `--module coord_watch` (asks off)? K-1: `asks` is the live ask safety net; its ask-send check (`--from ask-relay`) has never been run (issue 1399) | Keep the no-flag line; list the ask sends already made (L2); the unrun ask-send check stays issue 1399's recorded risk | Watcher-only: the ask safety net stops on this host unless a second cron line runs `--module asks`; merged requirements MR-21 and MR-22 are then correct as written |
| Q-D3 | Inbox watching: Orca already nudges a terminal that has mail ("you have 1 orchestration message" reached this worker's terminal while it worked). Does an inbox wake add a second wake for the same message? | Build the source as asked by the owner, as the last phase of P4, with its own change kind and a one-line body; keep it removable | If the coordinator's own terminal gets the same nudge, the source adds noise and could be dropped by the owner |
| Q-D4 | Which of the coordinator's follow-up items 5, 6 and 7 is which? ("5. yes, join the issue", "6. yes", "7. Yes retire it"). The four 2026-12-03 additions are: merged-pull-request check, claim-without-worktree check, terminal-read timeouts (FU-9), dropping the implement-finished watcher | P7 stays optional and last; nothing from it is built until mapped | Mapped: P7 becomes tasks; "7. Yes retire it" would most plausibly be dropping the implement-finished watcher, but that is a guess and is not used |
| Q-D5 | Does the coordinator's single start-up health read (3.7) count as the retired recurring prompt? | No: it is one read per session start, written into WC-16 | Yes: the cron-stop gap between restarts has no reader and the notice (3.4) is the only signal |
| Q-D6 | Pull-request source compares membership only (opened, closed or merged). Is that the coordinator's wake-prompt check? | Yes: a push or a comment never wakes | More fields mean more wakes; the noise rule of NR-1 would apply again |
| Q-D7 | Host facts reported by the coordinator (seeded by a hand tick with 6.5.0; stage-two line installed; prompt retired) are UNVERIFIED by the design | Recorded as reported, re-checked in L0 to L4 | A fact that does not hold changes P1 (seed) and L3 |

P0 discovery items (section 7) are not questions for a person: they are read-only checks that the first tasks perform.

## 10 Traceability

| MR | Design section | Main files (source side) | Test file |
|---|---|---|---|
| MR-01 D-1 record | 3.1 item 4, L1 | runbook | `tests/engine/test_runbook.py` |
| MR-02 seed waiver | 3.1 items 1 to 3 | `coord_watch/observation.py` (`_unread_rows`, `Row`) | `tests/coord_watch/test_observation.py`, `tests/engine/test_quiet_tick.py` |
| MR-03 real quiet sweep | 6 | `sweep/module.py` (read only) | `tests/engine/test_quiet_tick.py` |
| MR-04 no extra process | 6 | none | `tests/engine/test_quiet_tick.py` |
| MR-05 workspace one wake | 6 | `engine/workspace.py` (read only) | `tests/engine/test_workspace.py` |
| MR-06 WC-16 clause | 3.8 (a) | `core/WORKER-CONTRACT.md`, `docs/designs/orchestrator-mode.md` | `tests/skills/test_worker_contract.py` |
| MR-07 guide and runbook agree | 3.8 | `docs/developer-guide/sweep-engine*.md` | `tests/engine/test_runbook.py` |
| MR-08 LC4, LC8 rows | 3.8, L4 | runbook | `tests/engine/test_runbook.py` |
| MR-09 LC9 | 3.8, L5 | runbook | `tests/engine/test_runbook.py` |
| MR-10 chain map | 3.8 | `docs/designs/issue-watcher-chain-map.md` (read only) | grep check |
| MR-11 liveness view | 3.6 | `engine/cli.py` | `tests/engine/test_cli.py` |
| MR-12 no-change printing | 3.8 (b) | contract files | `tests/skills/test_worker_contract.py` |
| MR-13 pull-request source | 3.5 items 1 to 3 | `sweep/pr_source.py`, `engine/contract.py`, `coord_watch/policy.py` | `tests/sweep/`, `tests/engine/test_allowlist_*.py` |
| MR-14 open questions | 3.5 item 5 | none | `tests/engine/test_quiet_tick.py` |
| MR-15 identity drop | 3.1 item 5 | `engine/worker.py`, `engine/workspace.py` | `tests/engine/test_worker.py` |
| MR-16 grace hold | 3.2 | `coord_watch/changes.py` | `tests/coord_watch/test_changes.py` |
| MR-17 wire cap | 3.3 | `coord_watch/pending.py` | `tests/coord_watch/test_pending.py` |
| MR-18 source failure never blocks seed | 3.1 item 6 | `coord_watch/changes.py`, `observation.py` | `tests/coord_watch/test_changes.py` |
| MR-19 inbox source | 3.5 item 4 | `sweep/inbox_source.py`, `coord_watch/policy.py` | `tests/sweep/`, `tests/coord_watch/test_changes.py` |
| MR-20 fault notice | 3.4 | `coord_watch/pending.py`, new `fault.json` | `tests/engine/test_quiet_tick.py` |
| MR-21 live line | 3.0 K-1, L2, L3, Q-D2 | host crontab, runbook | `tests/engine/test_runbook.py` |
| MR-22 start-up read | 3.7, 3.8 (c) | contract files | `tests/skills/test_worker_contract.py` |
| MR-23 `status --workspace` | 3.6 | `engine/cli.py`, `engine/discover.py` | `tests/engine/test_cli.py` |

<!-- sc:issue:criteria v1 issue=1347 body_sha256=83e6bb1a1315031452e83b851e02608de5fd5266e58dfea693c8d237e50833ee items=4 items_sha256=15a406d41eb49b36f6fc3deb360a7d14ee80bba6afa37cdd4a08f6b294f9b7f5 -->
## Acceptance criteria (quoted from issue #1347; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-1347001: The live send check X-006 is run and its result recorded, then the engine's cron line is installed and the in-chat recurring prompt is retired (proof: `crontab -l` shows the engine line and `superclaude engine status` reports healthy).
- REQ-1347002: A change watcher module and the one wake send exist in the engine and a quiet tick produces no report file and spends no model tokens (proof: `uv run pytest tests/engine -q` passes with new tests for the quiet tick and the single wake, and a recorded live run).
- REQ-1347003: The contract wording for WC-16 and "Liveness supervision" lands in the same pull request as the cron cutover (proof: `uv run pytest tests/skills/test_worker_contract.py -q` passes).
- REQ-1347004: The chain map rows that cite 757 point at this issue.
<!-- /sc:issue:criteria -->
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:1-274

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261221-200046
version: "1"
priority: Medium
created_date: "2026-12-21"
---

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

## Phase 1: Pin the real quiet path and make hand ticks match cron ticks

## Task 1: Add real-sweep quiet-tick and workspace one-wake tests

Covers: REQ-1347002

Add tests to `tests/engine/test_quiet_tick.py` and `tests/engine/test_workspace.py` that exercise the behaviour the existing stand-in tests do not reach. The file header of `tests/engine/test_quiet_tick.py` (lines 3 to 8) says the sweep there is a stand-in, so no engine test drives the real quiet branch of `src/superclaude/cli/sweep/module.py` (`quiet_step` at line 212, `QUIET_MAX_AGE_S = 1800` at line 153, quiet branch around lines 295 to 315). Read that file range, `src/superclaude/cli/engine/worker.py` (`run_tick`, line 529) and `src/superclaude/cli/engine/state.py` (success sets `last_complete_scan_at`, lines 253 to 268) before writing the tests.

Tests to add:
- `test_a_quiet_tick_ends_success_and_moves_the_complete_scan_stamp` in `tests/engine/test_quiet_tick.py`: through `run_tick` with the real sweep module, an unchanged fingerprint and a fresh report give a tick that publishes no new report pair, ends `success` and moves `last_complete_scan_at`. Add cases for a publication age just under and exactly at 1800 s, an absent report, incomplete coverage (ends degraded, stamp unchanged) and a failed `latest.json` write.
- `test_a_workspace_tick_wakes_only_the_project_with_a_coordinator_run` in `tests/engine/test_workspace.py`: a `--workspace` tick over two projects (`run_workspace`, `src/superclaude/cli/engine/workspace.py` line 242) sends at most one wake per tick, only to the project whose origin matches a `COORD-<RepoName>` Run; the other project ends `run_mismatch` and sends nothing. Use the lab that records calls; start no real `orca orchestration send`.

Change source code only if a test exposes a defect, and then only in the file the defect is in.

Acceptance criteria:
- The two new tests exist at the paths above and pass under `uv run pytest tests/engine/test_quiet_tick.py tests/engine/test_workspace.py -q`.
- `./artifacts/t1-mutation.md` records, for each new test, the temporary change that made it fail (for example forcing a quiet tick to publish a pair, or making the workspace tick send to both projects) and that the test passed again after reverting it.
- `test_every_process_the_ticks_start_is_the_allowed_send_and_none_is_a_model` (`tests/engine/test_quiet_tick.py` line 342) and `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy` (lines 317 to 339) still pass: a quiet tick starts no model process and spends no model tokens.
- `uv run pytest tests/engine -q` passes.

## Task 2: Drop the Orca terminal identity in every engine tick

Covers: REQ-1347002

`_worker_env` in `src/superclaude/cli/engine/worker.py` (lines 384 to 428) copies the environment for the worker and does not remove `ORCA_AGENT_SESSION_ID` and `ORCA_TERMINAL_HANDLE`. The workspace path removes them in `_launch_env` (`src/superclaude/cli/engine/workspace.py` lines 123 to 143, tuple `ORCA_IDENTITY` at line 57). A hand tick started inside an Orca terminal therefore scans the Runs of that terminal, while a cron tick (which has no identity) scans the project's Runs, so a hand-seeded baseline can differ from what cron later sees.

Change: define `ORCA_IDENTITY` in `src/superclaude/cli/engine/worker.py` and pop both names inside `_worker_env` (never change the mapping that is passed in). In `src/superclaude/cli/engine/workspace.py` import the tuple from the worker module instead of defining it at line 57, and keep the drop in `_launch_env` (it stays harmless and idempotent).

Add `test_root_tick_drops_orca_identity` to `tests/engine/test_worker.py`: with both names set in the environment, the environment `run_tick` (`worker.py` line 529) gives the worker holds neither.

Acceptance criteria:
- `test_root_tick_drops_orca_identity` fails before the change and passes after it.
- The dependents of `_worker_env` keep working: `run_tick` (`src/superclaude/cli/engine/worker.py` line 529) and `_launch_env` (`src/superclaude/cli/engine/workspace.py` line 123); the existing `_worker_env` tests in `tests/engine/test_worker.py` (for example `test_worker_env_does_not_change_the_mapping_it_is_given`) and `test_a_workers_python_path_and_orca_identity_do_not_leak_from_other_checkouts` in `tests/engine/test_workspace.py` (line 407) still pass.
- `uv run pytest tests/engine/test_worker.py tests/engine/test_workspace.py -q` passes.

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

## Phase 4: Show liveness in engine status

## Task 8: Show last attempt, age and running-since in the engine status view

Covers: REQ-1347002

Liveness is a read-only view of the existing record, not a new file. In `src/superclaude/cli/engine/cli.py`, `_status` (lines 148 to 170) already returns each module's whole record under `state`, and the text view (lines 187 to 199) prints only `status` and `reason_code`. Extend the text view of `status_command` (line 181) so each module with a record also prints `last_attempt_finished_at=<finished_at> age=<n>s` and, when `status` is `running`, `running_since=<started_at>`; add `age_s` per module to the JSON view. `healthy` keeps its meaning (the 600 s rule of `_health`, lines 134 to 145). Nothing is written, and `last_complete_scan_at` is never moved by this view.

Acceptance criteria:
- New tests in `tests/engine/test_cli.py` for a recent degraded attempt, a killed attempt left `running` with an old `started_at`, and a module with no record; each asserts the text and the JSON output.
- The one dependent, `status_command` (`engine/cli.py` line 181), and the existing status tests in `tests/engine/test_cli.py` pass unchanged; `uv run pytest tests/engine/test_cli.py -q` passes.

## Task 9: Add engine status --workspace with one block per project

Depends on: Task 8

Covers: REQ-1347002

Add `--workspace <folder>` to `status_command` (`src/superclaude/cli/engine/cli.py` lines 173 to 199), mutually exclusive with `--root`. First read `src/superclaude/cli/engine/discover.py` and `src/superclaude/cli/engine/workspace.py` (`run_workspace`, line 242) to reuse the same project discovery the tick uses. Output one block per discovered project with the same per-module rows as Task 8; the JSON shape is `{projects: [{root, modules: [...]}]}`, and the existing `--root` JSON shape does not change. A workspace with zero ready projects prints a fault and exits nonzero, never an empty table. A project without a coordinator Run shows `run_mismatch` as the module record says today.

Acceptance criteria:
- New tests in `tests/engine/test_cli.py` for one project, many projects and zero projects (zero exits nonzero with a fault line).
- `status --root` output and JSON are byte-identical to before for the same state (an existing test pins this, or a new one does).
- `tests/engine/test_discover.py` and `tests/engine/test_workspace.py` still pass; `uv run pytest tests/engine -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/engine/cli.py:173

## Phase 5: Watch open pull requests and the coordinator inbox

## Task 10: Add a read-only gh command family to the engine allowlist

Covers: REQ-1347002

The engine allowlist has only `orca` and `git` families (`src/superclaude/cli/engine/contract.py` lines 29 to 36), so a `gh` read has no slot. Add `gh: tuple[tuple[str, ...], ...] = ()` and `check_gh` to `Allowlist` (default empty, so every module that does not use it is unchanged), and teach the argv check in `src/superclaude/cli/engine/allowlist.py` (`Policy`, `check`, `ArgvRejected`, lines 25 to 47; `FORBIDDEN_TOKENS` at line 20) to accept exactly one template: `gh pr list --repo <owner/name> --state open --json number,title,headRefName,isDraft --limit 100`, and to reject every other `gh` argv (`pr merge`, `pr comment`, `api`, any extra flag). First read `src/superclaude/cli/engine/worker.py` and `tests/engine/callsites.py` with `tests/engine/test_callsite_inventory.py` and `tests/engine/test_callsite_static.py` to see how a command family and its call sites are registered and audited, and register the new family the same way.

Acceptance criteria:
- A new test file or cases in `tests/engine/test_allowlist_sweep.py` show that the one template passes and that `gh pr merge`, `gh pr comment`, `gh api`, an extra flag and a `--repo` other than a plain `<owner>/<name>` are rejected with `ArgvRejected`.
- The call-site inventory tests (`tests/engine/test_callsite_inventory.py`, `tests/engine/test_callsite_static.py`) pass with the new family registered; `tests/engine/test_allowlist_asks.py`, `test_allowlist_watch.py` and `test_allowlist_isolation.py` pass unchanged.
- Dependents keep working: every `ModuleSpec` that builds an `Allowlist` (`src/superclaude/cli/sweep/module.py` line 388, `src/superclaude/cli/coord_watch/module.py` line 145, the `asks` module `SPEC`) works with no edit.
- `uv run pytest tests/engine -q` passes.

## Task 11: Add the open pull request sweep source and its wake kinds

Depends on: Task 4, Task 10

Covers: REQ-1347002

Add `src/superclaude/cli/sweep/pr_source.py`: one read-only source that runs the allowed `gh pr list` template for the repository named by the already-allowed `git remote get-url origin` read, and only when that name equals `IronbellyOrg/IronClaude` (any other value records the source as unscanned and queries nothing). Register it in the sweep module (`src/superclaude/cli/sweep/module.py`, `SPEC` at line 388, allowlist `gh` tuple from Task 10). Rows are `pr:<number>`; the compared field is membership only (opened, closed or merged), title and branch are display text and never compared, so a push or a comment never wakes. Paging is bounded (at most 3 pages of 100) with a per-call deadline taken from the sweep's time budget; a failed page, failed authentication, rate limit, timeout or malformed output records the source as unscanned with a reason (unknown coverage), never as the item disappearing, and never blocks the first seed (Task 4). In `src/superclaude/cli/coord_watch/observation.py` accept `pr:` row ids and the source's completeness; in `src/superclaude/cli/coord_watch/changes.py` add kinds `pr_new` and `pr_gone` to `KIND_ORDER` (lines 48 to 57) as urgent kinds, emitted only for a source scanned complete in that observation.

Acceptance criteria:
- New tests in `tests/sweep/` (for example `tests/sweep/test_pr_source.py`) cover a rejected command, paging with reordered and missing pages, a partial source, a failed source and a wrong repository; new cases in `tests/coord_watch/test_changes.py` cover `pr_new`, `pr_gone`, a failed source never giving `pr_gone`, and a first seed that is not blocked by a failing pull-request source.
- The watcher's send template and policy (`src/superclaude/cli/coord_watch/policy.py` lines 31 to 57) are unchanged: still one send.
- Existing sweep tests in `tests/sweep/` and `uv run pytest tests/sweep tests/coord_watch tests/engine -q` pass.

## Task 12: Add the coordinator inbox source, or record it as blocked

Depends on: Task 10, Task 11

Covers: REQ-1347002

The runbook's X-006 record shows Orca has a non-consuming inbox read (`check --peek --json`, `docs/developer-guide/sweep-engine-runbook.md` row at line 24). First run the read-only commands `orca orchestration check --help` and `orca orchestration run-list --json` (resolve the Orca command as the repository's tests and `src/superclaude/cli/coord_watch/policy.py` do) and write to `./artifacts/t12-peek-scope.md` whether the peek can be scoped to the coordinator Run's mailbox from a process that has no terminal, quoting the command output. Then do exactly one of two things.

If the peek can be scoped: add `src/superclaude/cli/sweep/inbox_source.py` with its own allowlist tuple (peek only, never a consuming read), rows `inbox:<message id>` that are add-only (a message leaving the inbox by acknowledgement is never a change), messages whose sender is `coord-watch` or `ask-relay` excluded (the wake is itself an inbox message), a new kind `inbox_new` as the last urgent kind, a one-line body per message, and the same unknown-coverage and no-seed-block rules as Task 11.

If it cannot: do not build the source; record it as `blocked` with the artifact's evidence in the runbook (`docs/developer-guide/sweep-engine-runbook.md`) and show it in `engine status` (`src/superclaude/cli/engine/cli.py`), never built on a consuming read and never reported as complete.

Acceptance criteria:
- `./artifacts/t12-peek-scope.md` exists with the quoted command output and the chosen branch.
- Built branch: tests in `tests/sweep/` and `tests/coord_watch/test_changes.py` cover own-wake exclusion, acknowledgement is not a change, the read never marks a message read, and a failed read never blocks the first seed.
- Blocked branch: a test in `tests/engine/test_runbook.py` and one in `tests/engine/test_cli.py` assert the blocked row and status line.
- `uv run pytest tests/sweep tests/coord_watch tests/engine -q` passes.

## Phase 6: Make the contract text and the documents match the code

## Task 13: Correct the WC-16 and Liveness supervision wording and add the quiet-chat and start-up read rules

Depends on: Task 7

Covers: REQ-1347003

Since issue 989 the watcher emits no decision wake and no decision bootstrap (`src/superclaude/cli/coord_watch/changes.py` lines 19 to 23), but the contract still says it sends a wake "when something changed or a decision first became outstanding". That clause is in `src/superclaude/core/WORKER-CONTRACT.md` (the WC-16 paragraph at line 390 under the heading at line 388, and the change-watcher paragraph under `### Liveness supervision`, line 130 section, around line 167), in `docs/designs/orchestrator-mode.md` (WC-16 heading line 684, paragraph line 686), in the pinned tuple `_WC16_SENTENCES` (`tests/skills/test_worker_contract.py` lines 2220 to 2227, sentence at line 2224) and in `docs/user-guide/cli-groups.md` (line 177). Parity is checked sentence by sentence by `_check_wc16_parity` (line 2236): each pinned sentence must occur exactly once in both contract files.

Edits, identical in both contract files and in the tuple where a sentence is pinned:
- Replace the end of the sentence at test line 2224: "sends one `[SWEEP-CHANGE]` wake only when something changed or a decision first became outstanding." becomes "sends one `[SWEEP-CHANGE]` wake only when something changed; outstanding decisions are shown by `superclaude asks outstanding --if-changed`, never by a wake." Make the same correction in the Liveness supervision change-watcher paragraph and in `docs/user-guide/cli-groups.md` line 177.
- Add a sentence: "On a wake whose sweep report shows no actionable change the coordinator prints nothing in chat and ends its turn; it still records receipt and handling of the event and acknowledges it. A safety escalation (a watcher fault notice, an unhealthy or unreadable start-up health read) and a newly unanswered question stay visible; an unchanged unanswered question is not printed again."
- Add a sentence: "At each session start or resume the coordinator reads `superclaude engine status` once for the recorded deployed root and state home and reports to the owner an unreadable status or an unhealthy watcher or watcher dependency. This is one read at session start, not a recurring prompt."
- Search the repository for any other copy of the WC-16 heading or of the corrected clause (`grep` over `src/`, `docs/`, `plugins/`, excluding `.dev/`) and update each; also check `src/superclaude/commands/sweep.md` for a conflicting printing rule.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the updated `_WC16_SENTENCES` (the two new sentences added to the tuple and the corrected sentence replaced) and the parity check green for both files.
- `rg -n "decision first became outstanding" src docs tests` prints no line.
- The wording of both the WC-16 paragraph and the Liveness supervision change-watcher paragraph matches what Tasks 5 to 7 build: a held row, a capped wake, a fault notice.
- `make verify-sync` passes.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:388

## Task 14: Correct the engine guide and runbook, pin them with tests, and keep the chain map rows

Depends on: Task 5

Covers: REQ-1347004

Fix text that disagrees with the code and the dated record, and pin it. In `docs/developer-guide/sweep-engine.md`: lines 170 and 187 say the wake-send check (X-006) has to be re-run while the runbook records it met on 2026-12-14 (`docs/developer-guide/sweep-engine-runbook.md` row at line 24); correct them and keep the sentence that the ask-send check (`--from ask-relay`) is unrun and belongs to issue 1399; lines 7 and 9 say stage two runs "since 2026-12-15", which the host record contradicts, so state the date of each fact. In `docs/developer-guide/sweep-engine-runbook.md`: the "Wake enabled" row (line 26) calls the seed question the owner's design decision, which the owner has answered (fix it, now built by Tasks 3 to 5), and the sentences at lines 96 (a first-seed decision wake, which the decision mute and `tests/engine/test_quiet_tick.py` line 292 contradict) and 100 (workspace caps) must be read first and corrected where they disagree with the code. Read `tests/engine/test_runbook.py` and add assertions: one X-006 answer in the guide and runbook, no first-seed decision promise, and the guide and runbook agree on the dates they state.

Also check `docs/designs/issue-watcher-chain-map.md` (lines 348 and 370): every row that cites 757 must point at #1347 and say it replaces the closed 757, and edit it only if a row names 757 as a live target.

Acceptance criteria:
- `uv run pytest tests/engine/test_runbook.py -q` passes with the new assertions, and the assertions fail against the text as it is before the edit.
- `rg -n "has to be re-run|has to be run again" docs/developer-guide/sweep-engine.md` prints no line about the wake send.
- `rg -n "757" docs/designs/issue-watcher-chain-map.md` shows no row that names 757 as a live target; each row that cites it names #1347.

## Phase 7: Record the cutover

## Task 15: Record the cutover rows and the live line form in the runbook

Depends on: Task 14

Covers: REQ-1347001

Add the cutover results to the results table of `docs/developer-guide/sweep-engine-runbook.md` (rows at lines 24 to 30 show the shape: Gate, Entry, Result). Rows to add or update: D-1 (the seed-input record: the read-only command sequence over the newest cron-origin `latest.json` and the `watch.json` baseline ids, result "not run" unless evidence exists); the stage-two line form (default: no `--module` flag, so the `asks` module keeps running; state why `--module coord_watch` would also stop the ask safety net, and that the ask-send check of issue 1399 stays unrun); LC4 (one real wake handled), recorded as "reported by the coordinator on 2026-12-21: message msg_a18fd77f4b1d, `[SWEEP-CHANGE] 554d909ba82baca3`, 100+ new_row lines", not as an observation of the writing agent; LC8 (the in-chat recurring prompt is retired), likewise reported by the coordinator; LC9 as "not run: needs Coder issue 725 and the next owner-authorised restart", with the pass condition (after boot `crontab -l` shows the engine line in the chosen form and the watcher ends `success`); and the live no-change chat check as "not run". The existing LC8 row (line 30, "not run (not part of the go)") is replaced, not duplicated. Per the runbook's own rule (line 20), a later live step is recorded by the agent that runs it, in its own pull request; no row here claims an observation that was not made.

Pin the rows in `tests/engine/test_runbook.py`: one X-006 answer, the LC4 row holds a date and the word reported, the LC9 row holds its pass condition, and the stage-two line form row names whether `asks` runs.

Acceptance criteria:
- `uv run pytest tests/engine/test_runbook.py -q` passes with the new assertions, which fail against the runbook before this edit.
- Every row added states its date, its source (the coordinator's report or a named command) and its status in plain words; none states an observation the plan's executor did not make.
- The runbook still names the engine line and `superclaude engine status` as the proof commands for the cron line and its health, and says the coordinator, not a worker, performs the host steps under the owner's typed go.
- The final whole-change gate passes: `uv run pytest tests/coord_watch tests/engine tests/sweep tests/skills/test_worker_contract.py -q`, then `make lint` and `make verify-sync`.
```

## Coverage slice

| Requirement / row | Source | Matched task | Method | Cite |
|---|---|---|---|---|
| REQ-1347003 | parsed | Task 13 | exact | source.md:141 |
| REQ-1347004 | parsed | Task 14 | exact | source.md:142 |
| REQ-1347001 | parsed | Task 15 | exact | source.md:279 |
| REQ-1347002 | parsed | Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 11, Task 12 | exact | source.md:280 |
| INF-001 | inferred | Task 3 | containment | source.md:13 |
| INF-002 | inferred |  | none | source.md:19 |
| INF-003 | inferred | Task 9 | containment | source.md:41 |
| INF-004 | inferred |  | none | source.md:54 |
| INF-005 | inferred | Task 15 | containment | source.md:58 |
| INF-006 | inferred |  | none | source.md:63 |
| INF-007 | inferred | Task 3 | containment | source.md:69 |
| INF-008 | inferred | Task 3 | containment | source.md:70 |
| INF-009 | inferred | Task 3 | containment | source.md:71 |
| INF-010 | inferred | Task 3 | containment | source.md:72 |
| INF-011 | inferred |  | none | source.md:73 |
| INF-012 | inferred | Task 4 | containment | source.md:74 |
| INF-013 | inferred |  | none | source.md:78 |
| INF-014 | inferred | Task 5 | containment | source.md:93 |
| INF-015 | inferred | Task 5 | containment | source.md:95 |
| INF-016 | inferred | Task 5 | containment | source.md:97 |
| INF-017 | inferred |  | none | source.md:99 |
| INF-018 | inferred |  | none | source.md:101 |
| INF-019 | inferred |  | none | source.md:107 |
| INF-020 | inferred | Task 7 | containment | source.md:111 |
| INF-021 | inferred |  | none | source.md:113 |
| INF-022 | inferred | Task 10 | containment | source.md:119 |
| INF-023 | inferred | Task 11 | containment | source.md:120 |
| INF-024 | inferred | Task 11 | containment | source.md:121 |
| INF-025 | inferred | Task 12 | containment | source.md:122 |
| INF-026 | inferred | Task 7 | containment | source.md:124 |
| INF-027 | inferred |  | none | source.md:126 |
| INF-028 | inferred | Task 9 | containment | source.md:130 |
| INF-029 | inferred | Task 7 | containment | source.md:132 |
| INF-030 | inferred |  | none | source.md:134 |
| INF-031 | inferred |  | none | source.md:136 |
| INF-032 | inferred | Task 13 | containment | source.md:138 |
| INF-033 | inferred | Task 13 | containment | source.md:139 |
| INF-034 | inferred |  | none | source.md:143 |
| INF-035 | inferred | Task 15 | containment | source.md:173 |
| INF-036 | inferred | Task 1 | containment | source.md:177 |
| INF-037 | inferred | Task 4 | containment | source.md:183 |
| INF-038 | inferred | Task 11 | containment | source.md:187 |
| INF-039 | inferred |  | none | source.md:223 |
| INF-040 | inferred | Task 11 | containment | source.md:225 |
| INF-041 | inferred | Task 5 | containment | source.md:239 |
| INF-042 | inferred | Task 15 | containment | source.md:240 |
| INF-043 | inferred |  | none | source.md:244 |
| INF-044 | inferred | Task 4 | containment | source.md:270 |
