# Variant B: Requirements Specification

Notation: `<pkg>` is the project's Python package folder under `src/`, `<cli>` is the project's command-line program, and `<main checkout>` is the project's main clone on the host. Every `file:line` below was read in this run unless marked UNVERIFIED. Host state (crontab, engine state folders) was not read in this run.

## 1 Problem and scope

**Problem.** The coordinator (the standing session that runs this project's workers) wakes on an in-chat timer and spends tokens on every wake. Issue 1347 moves that check into the no-model cron tick (`<cli> engine tick`), whose `coord_watch` module (the change watcher) sends one `[SWEEP-CHANGE]` wake only on a real change. The code is merged; the watcher has never seeded or sent on the host, the crontab is rewritten at each boot, and the in-chat prompt still fires.

**Scope.** CORE is the issue's four boxes (REQ-1347001 to 004) plus the defects found below. CONDITIONAL-ON-DECISION-A holds the 2026-12-21 field report's items 2 to 4; it is built only if the owner widens the issue.

### 1.1 Root cause: why the watcher stayed `not_seeded`

**RC1. What the token means.** `pending.tick` returns `not_seeded` only when the state file `watch.json` is missing, the scan was a usable observation, and `detect` did not seed (`<pkg>/cli/coord_watch/pending.py:462-472`). `detect` seeds only a complete observation (`coord_watch/changes.py:182`). Confidence: high.

**RC2. What makes a scan incomplete.** `complete = not unread and not gap` (`coord_watch/observation.py:338`).
- *Gap*: any unscanned source whose name starts with `orca worker-list` or with one of the two ask prefixes, the project-folder source and `transcript ` (`observation.py:315-318`; prefixes at `sweep/report.py:91`). A worker-list call failure or Orca being unavailable (`sweep/probes.py:1512-1538`), or a transcript skipped because the time budget ran out (`probes.py:2397-2408`), each makes a gap. A missing project folder is `no folder` with no unscanned reason, so it is not a gap (`probes.py:2386-2388`).
- *Unread rows*: a row with an unread note, a worker-show cut by the show cap or time budget, a dispatch with an unreadable contract, or a transcript row while any transcript source is unscanned (`observation.py:242-259`).
Confidence: high.

**RC3. The recorded host cause was unread rows, not an empty root.** The stage-two row of the runbook says every tick from 02:44Z on 2026-12-15 ended `degraded` with `not_seeded` because "14 old finished workers (9 with 'contract not readable', 5 with 'exited; fenced evidence not readable')" were unread (`docs/developer-guide/sweep-engine-runbook.md:26`). That line's root was the real main checkout, not the empty folder (`runbook.md:25`; stage two only removed `--module sweep`). The seed brief's and enrichment's lead ("an empty or unscoped root") does **not** hold for the recorded ticks. Confidence: high for the record; the host itself was not re-read.

**RC4. An empty root cannot produce `not_seeded`.** `process` looks up the coordinator Run before `pending.tick` runs (`coord_watch/module.py:104-111`). In a folder that is not a git checkout, `git remote get-url origin` fails, the lookup returns `unreadable` (`coord_watch/target.py:61-72`), and the tick ends `run_mismatch` with no state change (`module.py:116-127`). Today's boot-written line also carries `--module sweep` (accuracy check row 1), so the watcher does not run at all. "`not_seeded` on every host tick since 2026-12-15" is true only until the boot that restored the stage-one line. Confidence: medium-high (git failing in a non-checkout is assumed, not run).

**RC5. PR 1563 does not remove the recorded cause.** `engine tick --workspace` calls the unchanged `run_tick` once per ready checkout (`engine/workspace.py:1-15`). Each project's watcher sees the same scan shape it saw under `--root`. PR 1563 fixes a different fault: a line that scans an empty folder sees no project. Confidence: high.

**RC6. Issue 1443 targets the recorded cause, and it has never run live with the watcher on.** Commit `33a53d918` ("seed the watcher when settled workers or removed worktrees leave rows unread", 2026-12-18, PR 1445) makes `_unread_rows` drop the exited note on a row whose lifecycle is exactly `settled`, and the contract note when every unscanned contract source of that dispatch reads exactly `worktree removed: contract gone` (`observation.py:215-251`, constant at `:45`). The stage-two build was `0d1727401` (`runbook.md:26`), which predates it. Still unseedable after 1443: a contract unreadable for any other reason (`outside root`, kept copy refused), a row not `settled`, a show cut by the budget, a spent transcript budget, a worker-list failure, and the known dropped-row gap (`sweep/classify.py:858-860`). Whether the 9 contract rows of 2026-12-15 carried exactly the worktree-gone reason: UNVERIFIED. Confidence that 1443 alone lets the host seed: medium.

### 1.2 Root cause: does a quiet tick refresh the stamp `engine status` reads?

**RC7. Yes, when the scan is complete.** The sweep module's `output` returns no reason when the scope is known, `ask_coverage.complete` is `True` and `latest.json` was written (`sweep/module.py:336-343`); the quiet path rewrites `latest.json` in place (`module.py:212-235`). The worker maps `ok` with no reason to `success` (`engine/worker.py:164-171`), and `finish_attempt` sets `last_complete_scan_at` on `success` only (`engine/state.py:259-269`). `engine status` calls a module unhealthy past 600 s (`engine/cli.py:134-145`). `tests/sweep/test_quiet_publication.py:101` asserts `(ok, reason) == (True, None)` on the quiet second run. No test drives a real quiet sweep through `run_tick` (`tests/engine/test_quiet_tick.py:3-8` uses a stand-in sweep). Confidence: high.

**Consequence for the liveness file.** The stamp means "last complete scan", not "last run": a tick that runs but ends `degraded` (3 of 9 ticks on 2026-12-14, `runbook.md:25`) does not move it. The per-attempt record (`status`, `reason_code`) is printed by `engine status` (`cli.py:194-198`), so "cron stopped" and "scan incomplete" are already distinguishable. A file touched on every run adds no fact the record lacks. The real gap is elsewhere: `engine status` takes only `--root` (`cli.py:174-179`), so under `--workspace` no single command shows every project. Confidence: medium-high.

**Other contradictions found.** (1) The pinned WC-16 sentence says the watcher wakes "only when something changed or a decision first became outstanding" (`tests/skills/test_worker_contract.py:2224`); decision kinds are muted since issue 989 (`changes.py:19-23`). (2) `runbook.md:96` promises a first-tick decision `bootstrap` wake; the muting and `test_quiet_tick.py:292` say none is sent. (3) The engine guide says X-006 is met (`sweep-engine.md:9`) and that it "has to be re-run" (`:170`, `:187`): the seed brief's claim holds.

## 2 Requirements

### CORE (holds whatever decision (a) is)

| ID | Requirement | Acceptance proof |
|---|---|---|
| REQ-B01 | A scan shaped like the 2026-12-15 host (settled rows with only the exited note, or only worktree-gone contract sources) seeds the watcher through the real `run_tick`, ends `coord_watch` `success` and writes `watch.json`. | New test in `tests/engine/test_quiet_tick.py`; `uv run pytest tests/engine/test_quiet_tick.py -q` |
| REQ-B02 | A `not_seeded` tick names its cause in the module payload: count of unread rows and the names of gap sources, bounded (at most 5 names). | New test in `tests/coord_watch/test_module.py`; `uv run pytest tests/coord_watch -q` |
| REQ-B03 | A quiet real-sweep tick run through `run_tick` ends `success` and moves `last_complete_scan_at`; a `degraded` one does not. | New test in `tests/engine/test_quiet_tick.py` or `tests/sweep/test_quiet_publication.py`; `uv run pytest tests/engine tests/sweep/test_quiet_publication.py -q` |
| REQ-B04 | No tick starts a model, and the watcher's allowlist stays one send plus two reads (`coord_watch/policy.py:31-74`). | `uv run pytest tests/engine/test_zero_invocation.py tests/engine/test_allowlist_watch.py -q` |
| REQ-B05 | The WC-16 wake sentence matches issue 989 (no decision wake), in the contract and in `docs/designs/orchestrator-mode.md`. | Updated `_WC16_SENTENCES`; `uv run pytest tests/skills/test_worker_contract.py -q` |
| REQ-B06 | The engine guide and runbook give one X-006 answer and no decision-bootstrap promise. | New assertion in `tests/engine/test_runbook.py`; `uv run pytest tests/engine/test_runbook.py -q` |
| REQ-B07 | Live: the engine line runs the watcher on the main checkout and `engine status --root <main checkout>` shows `sweep` and `coord_watch` healthy. | Live check, recorded in the runbook results table: `crontab -l` line plus status output |
| REQ-B08 | Live LC4: one real `[SWEEP-CHANGE]` wake is received and handled by a coordinator (event id `received`, then `handled`). | Live check, results table row LC4 |
| REQ-B09 | Live LC8: after LC4 and the owner's go (c), the coordinator holds no recurring prompt. | Live check, results table row LC8 |
| REQ-B10 | Live LC9: the engine line survives a restart. | Live check after the Coder template change; results table row |

### CONDITIONAL-ON-DECISION-A (only if the owner widens the issue)

| ID | Requirement | Acceptance proof |
|---|---|---|
| REQ-C01 | Open pull requests become a sweep source with its own read-only allowlist tuple and test (FU-3 shape, `sweep-engine.md:166`); a change in the set wakes once. | `uv run pytest tests/engine/test_allowlist_sweep.py tests/coord_watch -q` with new tests |
| REQ-C02 | Inbox: no new source. The coordinator's own `check --wait` already wakes on every inbox type (`WORKER-CONTRACT.md:136`); the requirement is a written statement of that. | Contract sentence pinned in `tests/skills/test_worker_contract.py` |
| REQ-C03 | Open questions: stay with `asks outstanding --if-changed`; a wake lists the count of outstanding decisions without un-muting decision events. | New test in `tests/coord_watch/test_pending.py` |
| REQ-C04 | Liveness: `engine status --workspace <folder>` prints one row per project (read-only), instead of a new file. | New test in `tests/engine/test_cli.py` |
| REQ-C05 | A written rule: a coordinator turn that finds no change prints nothing. | Sentence in WC-16, pinned in `tests/skills/test_worker_contract.py` |

## 3 Design decisions

1. **Seed rule: keep "complete scan only", fixed by 1443's exact-text exemptions.** Rejected: seeding with "known, stable unread rows" (the option `runbook.md:26` left to the owner). It would make a later disappearance of an unread row look like a real change with no positive proof, which `changes.py` refuses on purpose (`changes.py:14-17`).
2. **Diagnose before widening (REQ-B02).** Rejected: guessing the next cause again. The 2026-12-15 cause was found by hand; a bounded cause list in the payload makes the next one visible from `engine status`.
3. **Liveness through the existing record, not a new file.** Rejected: a file touched every run. RC7 shows the record already carries the last attempt; a second file can disagree with it.
4. **Inbox through the existing wait.** Rejected: a watcher read of the coordinator's own inbox. The wake is itself an inbox message, so the watcher would watch its own output.
5. **No decision un-muting.** Rejected: restoring `new_decision`. It reverses issue 989's single change-only decision display.
6. **REQ-1347003 met by a real wording fix in the cutover PR (REQ-B05).** Rejected: re-landing unchanged text to satisfy the letter. The WC-16 decision clause is wrong today, so the cutover PR carries a needed contract edit.

## 4 Live host steps and gates

Every go below is typed by the owner in chat or relayed by the coordinator (`runbook.md:3`). No agent runs a step on its own.

**X-006.** The wake-send check is met (2026-12-14 23:53Z, `runbook.md:24`); it is not re-run. The ask-send X-006 (`--from ask-relay`) belongs to issue 1399.

**Order of operations.**

1. Merge the CORE pull request.
2. Install a frozen engine build that holds both issue 1443 and PR 1563. Go: owner (route B hand install, `runbook.md:123`).
3. Workspace line with `--module sweep`: through the Coder template pull request (IronbellyOrg/Coder#634, another repository), or by hand under route B. Line shape: `runbook.md:104-106`. Go: owner for the template PR.
4. Check: `engine status --root <main checkout>` shows `sweep` healthy, and the read-only coordinator Run lookup finds exactly one `COORD-<RepoName>` Run (`runbook.md:94`).
5. **Gate (b):** the owner types `go wake`; `--module sweep` is removed. Not before steps 2 to 4 hold.
6. Watch until `coord_watch` ends `success` and `watch.json` exists. If `not_seeded` persists, stop, read the REQ-B02 cause list and report; do not re-seed by hand.
7. LC4: the first real change wake; the coordinator records `received` and `handled`.
8. **Gate (c):** after LC4 is recorded, the owner gives the go for LC8; the coordinator stops its recurring prompt and confirms none is left.
9. LC9 at the next restart: `crontab -l` still shows the line. Before Coder#634 it will not (`runbook.md:127`); the line is put back by hand.

If (b) is refused, steps 6 to 9 do not run and LC8 stays closed: retiring the prompt with no proven wake leaves the coordinator with no wake at all.

## 5 Test and verification plan

- Offline: `uv run pytest tests/engine tests/coord_watch tests/sweep/test_quiet_publication.py tests/skills/test_worker_contract.py -q`.
- New tests for REQ-B01, B02, B03, B05, B06; each must fail before its change.
- Negative cases kept: an `outside root` contract reason or a budget-cut show still gives `not_seeded` (`observation.py:219-220`).
- Live: steps 4 and 6 to 9 above, each recorded in the results table by the agent that ran it.

## 6 Documentation and contract changes

- `<pkg>/core/WORKER-CONTRACT.md` WC-16 (`:388` on): drop "or a decision first became outstanding"; same edit in `docs/designs/orchestrator-mode.md`; update `_WC16_SENTENCES` (`test_worker_contract.py:2220-2227`). This lands in the cutover PR and resolves the REQ-1347003 tension with a real edit; the issue's criterion is restated as "the contract wording that the cutover needs lands in the cutover PR; the first wording landed in PR 1358".
- `docs/developer-guide/sweep-engine.md`: `:170` and `:187` say the wake-send X-006 is met on 2026-12-14 and only the ask-send check is unrun, matching `:9` and `runbook.md:24`.
- `runbook.md:96`: remove the decision-bootstrap sentence. `runbook.md:100`: "while it reports `success`" becomes `degraded` with `scope_unknown` if PR 1563's reason applies to that folder (`sweep/module.py:338-339`; UNVERIFIED for the host).
- Results table rows for the cause found, LC4, LC8, LC9.
- If (a) is yes: the C02, C03 and C05 sentences in WC-16, and the `engine status --workspace` text in the guide.

## 7 Risks and invariants

**State variables.** `watch.json` (missing / ok / invalid), its pending slot, `last_complete_scan_at`, `last_success_at`, `failure_count`, the module record `status`, the publish record fingerprint, the cron line form (stage one, workspace, stage two).

**Guards.**
- Seed only on a complete observation; a missing state stays missing otherwise (`pending.py:467-472`).
- `run_mismatch` changes no state and sends nothing (`module.py:116-127`).
- The send sits between state write (a) and state write (b) (`pending.py:423-433`).
- Stamps move only on `success` (`state.py:259-269`).
- LC8 only after LC4; `--module sweep` lifted only after `go wake`.

**Boundaries.** Health limit 600 s; quiet publication cap 1800 s (`sweep/module.py:153`); watcher timeout 60 s (`coord_watch/module.py:150`); workspace project minimum 20 s and 35 s overhead (`workspace.py:52-54`).

**Risks.**
- Lifting `--module sweep` on a workspace line turns the watcher on in every project. A project with no `COORD-<RepoName>` Run ends `run_mismatch` (harmless, unhealthy in status). A project that does have one gets wakes, which may not be wanted.
- A sweep near its time budget cuts shows and transcripts, which keeps rows unread; once seeded, an unread row freezes its candidate and after `STUCK_TICKS` scans gives `stuck_partial` (`module.py:75-78`).
- Decisions never wake the coordinator; a new question is seen only through `asks outstanding --if-changed`.
- The boot rewrite drops a hand line, so LC9 fails until Coder#634.

## 8 Open questions

1. Decision (a), (b), (c): owner only.
2. Did the 9 contract rows of 2026-12-15 carry exactly `worktree removed: contract gone`? A read-only `<cli> sweep` JSON on the host answers it.
3. Should a workspace watcher run only in projects that have a `COORD-` Run, or should a `run_mismatch` there count as healthy?
4. Owner additions of 2026-12-03 (merged-PR check, claim-without-worktree check, FU-9 read timeouts, dropping the implement-finished watcher): in or out?
5. Is REQ-B02 wanted in CORE, or only if step 6 fails? The smaller option is to diagnose by hand with the sweep JSON.
