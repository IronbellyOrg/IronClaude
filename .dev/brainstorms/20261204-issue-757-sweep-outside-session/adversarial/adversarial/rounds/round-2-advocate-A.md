# Round 2: Advocate for Variant A (architect lens), rebuttals

Blind debate, round 2 of up to 3, sequential (A first, then B, then C). Variants are named only A, B and C. Items marked CODE-VERIFIED were read by this advocate in this worktree (origin/integration 55fb2a574) on 2026-12-04 during this round. Facts taken from the other advocates or the diff analysis are attributed to them and not re-labelled.

Files read this round for fact checks: `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/sweep/commands.py` (the `run` command), `src/superclaude/cli/sweep/report.py` (`to_json`), `src/superclaude/cli/sweep/probes.py` (`bind_run`, `RUN_ID_RE`), `src/superclaude/cli/sweep/scope.py` (`ledger_entry_in_scope`), `src/superclaude/cli/sweep/ledger.py` (module docstring), `src/superclaude/cli/asks/net.py` (`TRIGGER`), `src/superclaude/core/WORKER-CONTRACT.md` ("Run rule", "Liveness supervision", "Ask safety net", "WC-16. Coordinator loop"), `docs/designs/orchestrator-mode.md` ("WC-16. Coordinator loop"), `.dev/issues/757/worker-brainstorm/risk-tests/results.md` (T0-cron, T1), `DECISIONS-2.md`, `scripts/t0_cron.py`.

## 1. Responses to criticisms of A

Each criticism is named by its source (B-adv or C-adv, section 4 item number). Verdict: COUNTERED, PARTLY COUNTERED or CONCEDED.

### From B's advocate

**B-4.1 Two jobs, two clocks, two health rules; the `2-59/5` offset assumes the net's sweep ends within 2 minutes. PARTLY COUNTERED.**
The offset is a latency choice, not a correctness rule. A's freshness test accepts `latest.json` up to 600 s old, so a slow or skipped net tick only delays a wake by one tick; it never yields a wrong comparison. CODE-VERIFIED: the net's schedule is `TRIGGER = "*/5 * * * *"` in `asks/net.py`, and T1 measured the sweep at 14 to 20 s in a cron-like environment ("Environment: empty except cron's PATH, HOME, SHELL, LOGNAME", `results.md`), so a 2-minute offset has a wide margin. Concession: two installs and two health commands are a real operating cost, and A-003 (survival across restarts) bites twice. The merged spec must state this cost and gate both installs on the same restart test.

**B-4.2 `latest.json` is written by every caller, so it is not a stable series (A-004). MOSTLY COUNTERED.**
The budget part of this objection does not hold. CODE-VERIFIED in `sweep/commands.py`, the `run` command: it builds `budget = probes.Budget()` with no argument, and the command has only `--run`, `--window`, `--root` and `--output` options. No caller can pass a different budget, so every `sweep run` (net precheck, paid `relay --send`, coordinator `/sc:sweep`, A's fallback) uses the same default. Every other profile field is in the JSON: CODE-VERIFIED in `report.py` `to_json`, the object carries `schema_version`, `observed_at`, `scope: {runs, root, worktrees}` and a top-level `window`. A time-cut read still differs per run, but it shows up as `sources[].unscanned` and `summary.bound_reached`, which A already turns into a `partial` outcome (A, D7), never a row change. What I concede: A checks age, root and Run only; it must also check `window` and `schema_version`. With those two fields added, a coordinator `/sc:sweep` made in the bound terminal is as valid an observation as the net's. (A separate scope problem with the net's own sweep is a NEW defect, section 3, N1.)

**B-4.3 Stale budget fact. CONCEDED** (already in Round 1). A's D7 bullet "raised as approved ... UNVERIFIED" and rollout step 5 ("Re-collect T2 live with the raised budget") are replaced by B's E14 wording: shows are sized from the worker count by default and still bounded by the 90 s total.

**B-4.4 A 55-minute health limit on a 5-minute tick. CONCEDED.** The 55-minute value was simulated for a 25-minute watchman ("55 min: 0.18% in one seed, 0% in the other two", `DECISIONS-2.md`, CODE-VERIFIED). See K5.

**B-4.5 Detector framework ahead of need. CONCEDED IN PART.** Two of A's three detectors have no read tool, and an interface designed around one real implementation is a guess. I drop the `DETECTORS` tuple and the five-field interface from this issue. I keep the separate `coord_watch/` package and its write and Orca boundaries, because those protect the ask relay regardless of how many checks exist (see K4).

**B-4.6 Up to 10 minutes of staleness by design, 15 minutes for a class change. PARTLY COUNTERED.** 600 s is the acceptance ceiling, not the normal age: with the net on `*/5` and the tick at `2-59/5`, the usual input is about 2 minutes old. New rows and new decisions wake on first sight (A, "Hysteresis"), so their worst case is one net tick plus the offset. The 15-minute figure applies only to class changes, which B also delays by 2 complete ticks (B, "Hysteresis"). Concession: `status` should show the input age, and the payload keeps `snapshot_observed_at` (A already has it).

**B-4.7 A keeps the full WC-16 pass on every wait timeout. CONCEDED.** B's rule (pass on a timeout only while a worker runs or the net is lapsed) is better and is adopted in K7.

### From C's advocate

**C-4.1 A keeps a model-backed path and can collect twice on an ask tick. PARTLY COUNTERED.** CODE-VERIFIED in `asks/relay.py`: `check()` and `send()` both call `_scan`, so an ask tick runs two sweeps. That is today's behavior for S14, not a cost A adds. C removes it by replacing the ask net, which moves the 10-minute owner-visible relay onto new code. The trade is a second sweep on ask ticks only against a rewrite of S14 delivery. I keep the net in this issue and accept a follow-up to retire it once C's FR-009 test ("S14 relay and repeat deadlines survive the handover") exists and passes.

**C-4.2 A and B do not meet the literal "no new report file" criterion. PARTLY COUNTERED.** Discussed in K3. A adds no report on a quiet tick; the report that remains is the shipped net's. CODE-VERIFIED: `coverage_unknown()` in `asks/relay.py` reads `Path(payload["report_path"]).read_text(...)`, looks for `COVERAGE_MARK`, and returns True (fail open, so the paid run starts) when the file cannot be read. Stopping publication therefore requires an S14 code change first, which C calls "required new work" without naming this dependency.

**C-4.3 A's coalescing is unsafe after an uncertain send. PARTLY CONCEDED.** C is right that if the old event was stored but its receipt was lost, the receiver can later see overlapping changes under two unrelated ids, and event-id dedupe alone does not catch it. The harm is small in this protocol: the receiver re-reads current state before acting (B's U-007, adopted by all three advocates), and the coordinator's actions are keyed by their own ids (CODE-VERIFIED contract: "writes one run-notes line per message ID before it sends `--ack`"; S14 "one relay per ask id"). An overlapping notice costs at most one extra read. The fix is cheap and keeps A's single pending slot: persist before send, carry `supersedes` and `duplicate_possible`. See K2.

**C-4.5 A's corrupt-state recovery silently adopts a baseline and can hide a merge or a completion. CONCEDED.** A's "first complete snapshot becomes the baseline silently, except every current decision id wakes once" loses non-decision changes made while state was missing. C's rule is better: missing state needs `set-run`/`bind`, invalid state is kept and the tick exits with a state error, and an explicit `recover` quarantines the file, starts a new epoch and sends one full-current-state event.

**C-4.7 A defers coordinator-side terminal-read timeouts to another issue. CONCEDED.** The owner's 2026-12-03 addition asks for a timeout on every terminal read. B's Phase C keeps it in this issue; A's split only made the issue smaller. Adopt B's phases with C's full scope.

**C, A-004 verdict: A's freshness test does not validate the whole collection profile. CONCEDED IN PART**, with the counter-evidence under B-4.2: the budget cannot differ by caller, and `window` and `schema_version` are in the JSON, so the profile check is two more field comparisons.

**C, X-003: A applies 25/55 to settings they were not sized for. CONCEDED** for the health limit. For merged-PR and claim checks, a 25-minute stamp-gated cadence remains a reasonable default because they are not on the S14 path, but they move to Phase B anyway.

### Net effect on A

A keeps three claims: the ask relay's precheck should not carry new duties until a precheck sender and its time margin are measured; one producer with a fresh, scoped, profile-checked file is enough input; and exact, testable contract text. A gives up: the detector framework, the 55-minute health limit, the stale budget bullet, the pass on idle timeouts, silent re-baselining, and the deferral of terminal-read timeouts.

## 2. Clusters K1 to K7

### K1. Scheduler and fate of the ask net (C-001, X-001, X-002, X-008)

**Steelman (B).** One outside job is simpler than two: one schedule, one install, one health command, one restart test, and no second sweep. The wake goes through Orca in every design, so a cron job is no more available than the Orca automation when Orca is down. A's exit-code objection is wrong (B never changes the precheck code), and with `--from` adopted in the precheck the sender gap is closed by one live check. C adds the strongest version of the other side: a cron job plus an outside stale alarm sits in a different failure domain from the automation it watches.

**Answer.** B's structural point is right and I concede X-008: a guarded side-effect send from the precheck is possible. Two facts still argue against making it the default now. First, the precheck sender is unmeasured, and the only measurement says a process not traceable to a terminal is refused ("FAIL without `--from` (6 of 6 sends refused)", `results.md` T0-cron, CODE-VERIFIED); whether an automation precheck may pass the coordinator's handle as `--from` is untested. Second, the margin: CODE-VERIFIED in `asks/relay.py`, `SWEEP_TIMEOUT_S = 110` with the comment "the precheck's outer limit is 120 s". A precheck that overruns is skipped, and that tick's S14 relay with it. A cron job is measured (3/3 with `--from`) and cannot cost S14 a tick.

**Resolution (from A, with B's upgrade path and C's retirement as a follow-up).** "The change check is one model-free command, `superclaude coord-watch tick`, run by a crontab line with `--from <recorded coordinator handle>`; the ask net stays installed and unchanged as the single sweep producer and is not retired in this issue. Moving the check into the ask-net precheck is an allowed later step, gated on LC1 from a real precheck and a measured precheck duration; retiring the net is a separate issue gated on C's FR-009 handover test."

**What would change my mind.** LC1 passing from a real automation precheck (send with `--from`, waiting `check --wait` wakes), plus 20 or more measured precheck runs whose 99th-percentile duration including the change step is under 60 s. With both, B's single job wins and I would switch C-001 and X-001 to B.

### K2. Pending event semantics (C-010, X-005)

**Steelman (C).** After a transport timeout the old event may already be stored. If the sender then replaces it with a new combined id, the receiver can see the same change under two unrelated ids, and no event-id dedupe catches that. An immutable payload persisted before send, retried under its own id, gives every observed change a stable retry identity, and a queue keeps A-to-B-to-A transitions distinct.

**Answer.** The overlap is real; its cost is not. The coordinator re-reads state on every wake (B's "the message is a hint, the state is re-read"), and its actions are keyed by its own ids, so an overlapping notice causes one extra read, never a second action. A queue of old states has no reader that needs them, and C's own advocate conceded the queue still lacks an urgent lane, an overflow rule and a rebind rule (C-adv concession 5). C's persist-before-send and its `duplicate_possible` flag are the parts worth taking.

**Resolution (A's single pending slot, C's write order and flags, B's level-triggered receiver).** "There is at most one pending event. It is written to state before the first send and retried under the same id and payload while no new change arrives; if a new change arrives, it is replaced by one combined event against the delivered baseline with a new id, a `supersedes` field naming the old id, and `duplicate_possible: true` when any earlier attempt ended uncertain. The coordinator dedupes by event id, treats the change list as a hint, and re-reads current state before acting."

**What would change my mind.** A change kind on which the coordinator acts without re-reading state (a non-idempotent action driven by the message body). If one is introduced, C's immutable queue becomes necessary for that kind.

### K3. Quiet-tick report versus the ask coverage check (X-004, C-006)

**Steelman (C).** The brief says "no new report file" on an unchanged tick. A and B redefine the goal ("no new coordinator-facing output") instead of meeting it. The sweep command publishes unconditionally, so separating collection from publication is the honest fix, and it also removes the coordinator's duplicate report per pass.

**Answer.** The literal reading cannot be met in this issue without first changing S14 code. CODE-VERIFIED: `coverage_unknown()` reads the published report for `COVERAGE_MARK` and fails open when the file is unreadable; CODE-VERIFIED in `sweep/commands.py`, `run` always reaches `stage = "publish"` and swaps `latest.json` for the default folder. A sweep that stops publishing would make every quiet net tick start a paid run unless coverage first moves into the JSON. That is a sound follow-up, not part of a change-wake issue. Where C is right: the coordinator itself does not need to run `/sc:sweep` on a change wake when a fresh, matching `latest.json` already exists. That removes the only new report a quiet period would add.

**Resolution (B's reading, C's coordinator-side reduction, owner confirmation).** "The watcher writes no report and prints nothing on a quiet tick; the ask net's existing report per tick is pre-existing S14 behavior and is not counted as new. On a change wake the coordinator reads `latest.json` when it passes the freshness and profile test and runs `/sc:sweep` only when it does not. The owner confirms this reading in chat; a follow-up issue moves ask coverage into the sweep JSON and adds a no-publish mode so the producer can stop writing reports on quiet ticks."

**What would change my mind.** The owner saying in chat that the literal reading is required in this issue. Then C's collection/publication split, with coverage moved into JSON first, becomes Phase A work.

### K4. Input source and code location (C-002, S-002)

**Steelman (B).** The precheck already holds the parsed payload in memory. Using it avoids a second file read, any cross-caller comparability question and any staleness window, and needs no new package. A's latest.json can be moved by any caller, and A's detector framework serves detectors that do not exist yet.

**Answer.** The comparability worry is answered by code (section 1, B-4.2): every caller uses `probes.Budget()` and the JSON carries `window`, `scope` and `schema_version`. The in-memory route is only available if the check lives inside `check()`, which K1 defers until LC1. I concede the framework (S-002) to B and C. I hold the package boundary: a separate `coord_watch/` package with its own one-template Orca allowlist keeps the ask relay and the sweep package's three writers unchanged, and is what lets the check later move into the precheck as a single function call.

**Resolution (A's input with a profile pin, A's package without the framework, C's state file rules).** "Input is `<root>/.dev/sweeps/latest.json`, accepted only when its `schema_version` is known, `observed_at` is at most 600 s old, and `scope.root`, `scope.runs == [run]` and `window` equal the recorded binding; otherwise the tick runs one pinned `sweep run --run <run> --root <root>` itself. Code lives in a new `coord_watch/` package (commands, state, fingerprint, one notify module), with no detector interface until a second check is built. The baseline is the package's own XDG state file under C's missing, invalid and recover rules."

**What would change my mind.** If K1 flips to the precheck, the in-memory payload is strictly better and I would adopt B's C-002. Also, if a live check shows the net's `latest.json` fails the scope test on most ticks (see N1), the file stops being a usable shared input and B's in-process route, with `--run` pinned, should win.

### K5. Cadence approvals (C-005, X-003)

**Steelman (C).** Recorded owner approvals must not be silently replaced by advocates' preferences. The 3-minute and 45-minute waits and the 25/55 watcher settings were approved together; any change to them is a proposal that needs the owner, and T3 never simulated a 5-minute tick.

**Answer.** Agreed on process. On substance, CODE-VERIFIED in `DECISIONS-2.md`: the waits are separate rows ("Coordinator wait is 3 minutes while any worker is running", "Coordinator wait is 45 minutes with no running worker"), and the 55-minute limit was the T3 result for a 25-minute watchman. The file also says "Reading of 'all' is the orchestrator's", so the approval of 25/55 was for a design (a self-sweeping watchman) that none of the three variants now builds. Keeping the waits is safe; carrying 55 minutes onto a 5-minute tick means 11 missed ticks before anyone is told.

**Resolution (B's values, C's process).** "Coordinator waits stay 3 minutes while any worker runs and 45 minutes otherwise, as approved. The watcher ticks every 5 minutes; its health limit is proposed at 15 minutes, written in the spec as a proposal that replaces the approved 55 only after the owner confirms it in chat and a T3 re-run for a 5-minute tick shows an acceptable false-alarm rate. Until both, `status` uses 55."

**What would change my mind.** A T3 re-run for a 5-minute tick showing a 15-minute limit above the false-alarm rate the owner accepted for 55 (0.18%); then 20 or 25 minutes is the right proposal.

### K6. Wake marker and event id (C-009)

**Steelman (C).** A scoped id built from root, Run, epoch, sequence, kind and target fingerprint survives recovery and tells an A-to-B-to-A return apart from a retry; one envelope can carry asks and changes together so nothing urgent is split across messages.

**Answer.** C's id inputs are better than A's (A hashed only changes and `seq`, which collide across a recovery epoch). The envelope is not needed: the ask net keeps sending its own `[ASK-RELAY] <ask id>` messages, and the contract recognizes an S14 relay only by "a `status` whose first body line starts `[ASK-RELAY]`" (CODE-VERIFIED, "Per type"). Nesting asks inside another marker would break that rule.

**Resolution (A and B's marker, C's id inputs, B's exclusion of asks).** "The wake is a `status` whose first body line is `[SWEEP-CHANGE] <event_id>`; `event_id` is the first 16 hex characters of SHA-256 over root, Run, epoch, `seq` and the canonical change list; payload `source` is `coord-watch`. Own-project ask ids are excluded from the change fingerprint, because the ask net relays them."

**What would change my mind.** If the ask net is retired (C's X-002), asks must travel with the watcher; then C's envelope, with an explicit consumer rule placed before the `[ASK-RELAY]` clause, becomes the right design.

### K7. Contract text consistency (S-003)

**Steelman (B).** A's "identical WC-16 text" test fails as written because the two paragraphs already differ elsewhere, and every variant left at least one sentence that contradicts its own new rule (B kept "keeps that pass scheduled"; A kept the pass on every timeout).

**Answer.** Conceded in Round 1; the fix is narrower tests and a rewritten trigger sentence. One more constraint found this round: the 5-minute throttle must stay. CODE-VERIFIED: both the contract's "The sweep." ("After every wake or timeout, at most once every 5 minutes") and both WC-16 paragraphs ("at most once every 5 minutes", contract and `docs/designs/orchestrator-mode.md`) bound the pass, and the wait includes `heartbeat` messages, so dropping the throttle makes every heartbeat a pass (see N2). Also, "The sweep." is the coordinator's heartbeat sweep (`worker-list`, `worktree ps --agent-wait`, one `stat` per contract path), which WC-16 says `/sc:sweep` "does not replace"; new text must never say "the sweep runs outside every session" (see N3).

**Resolution (A's exact texts, B's edit set and timeout rule, a sentence-level test).** "Rewrite the WC-16 trigger sentence and the 'keeps that pass scheduled ... exception' sentences in both files to: on every wake, and on a wait timeout only while a worker runs or the ask net or watcher is lapsed, at most once every 5 minutes, the coordinator runs 'The sweep.' and reads `latest.json` when fresh (else runs `/sc:sweep`); no session schedules this pass; two model-free outside jobs exist (ask net, change watcher). Make the same timing edit in 'The sweep.', add the `[SWEEP-CHANGE]` clause before the ack and S9 clauses, and test that each replaced sentence appears verbatim in both files, not that the whole paragraphs match."

**What would change my mind.** A decision to sync the whole WC-16 paragraph in the design doc (bringing over the ask-net, `cap_reached`, WC-18 and WC-19 sentences); then A's whole-paragraph identity test becomes valid and simpler.

## 3. New defects (not raised in Round 1)

**N1. The ask net's sweep is not pinned to a Run or root, so its output may not be a single-Run snapshot. Affects A (input) and B (baseline). CODE-VERIFIED, effect partly UNVERIFIED.**
`run_sweep()` in `asks/relay.py` runs `superclaude sweep run` with `--run` only "when given, else the Run bound to this terminal", and `check()` calls it with no Run. In `sweep/commands.py`, with no `--run` the command calls `probes.bind_run` (`orchestration run-current`); on `no_binding` it takes "the Run ids from the Run ledger", keeping every ledger Run unless all its worktree ids lie outside the project (`ledger_entry_in_scope`). The ledger docstring says "Orca keeps every Run for ever and has no open/settled status". So a precheck process with no terminal binding (UNVERIFIED whether it has one) may produce `scope.runs` with several Runs, unless the collection's trust rule narrows it (`collected.trusted_runs`, not traced). Effect on A: the test `scope.runs == [run]` fails, A runs its own sweep every tick (two sweeps per tick) and, as A's D6 is worded, raises a false `net_lapsed`. Effect on B: the in-memory payload mixes Runs into the baseline, which B's advocate partly saw (concession 8, "pin `--run` and `--root`") but without noting that pinning changes the S14 sweep's arguments. Fix for the merged spec: (a) a scope or profile mismatch is "input unusable" with its own counter, never `net_lapsed` (which stays age-only); (b) a live check counts, over 12 net ticks, how often `scope.runs == [run]`; (c) if it is not always true, the net's precheck passes `--run` and `--root` from the recorded binding, a small change that also helps `single_run()` in today's relay.

**N2. B's timing edit removes the 5-minute bound on the heartbeat sweep. Affects B. CODE-VERIFIED.**
B's contract edit 3 turns "After every wake or timeout, at most once every 5 minutes" into "after every wake, and on a wait timeout only while a worker runs or the ask safety net is lapsed". The throttle disappears. The contract wait lists `heartbeat` in `--types` ("The wait.", `--types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat`), so with N workers each heartbeat becomes a wake and, without the throttle, a full heartbeat sweep. That raises busy-period turns and reads, the opposite of the issue's goal, and it also contradicts WC-16, which keeps "at most once every 5 minutes" in both files. The merged text must keep the throttle (K7).

**N3. B's WC-16 replacement says the heartbeat sweep runs outside the session. Affects B. CODE-VERIFIED.**
B's text begins "No session schedules this pass. The sweep runs outside every session in the ask safety net". In the contract, "The sweep." is the coordinator's own heartbeat sweep ("one `worker-list`, one prompt-wait listing ... and one `stat` per worker contract path (WC-11), updating each worker's heartbeat record"), and WC-16 says `/sc:sweep` "does not replace that sweep". The design doc records the same rule: "the text calls the command `/sc:sweep` and uses 'The sweep.' only for master's sweep" (`orchestrator-mode.md`, D6 note). B's sentence makes the outside job sound like it updates heartbeat records, which it never does, and conflicts with B's own FR-014 and edit 3. Merged text must name the outside job's output "the sweep report" or `latest.json`, never "The sweep".

**N4. A throttled change wake can wait 45 minutes when the coordinator is idle. Affects A, B and C. CODE-VERIFIED (rules), effect by reasoning.**
WC-16 runs the pass "at most once every 5 minutes". If a `[SWEEP-CHANGE]` wake arrives within 5 minutes of the last pass, the pass is skipped, the batch is acked (the contract acks after the run-notes write), and the next pass comes only at the next wake or timeout. With the approved idle wait of 45 minutes ("Coordinator wait is 45 minutes with no running worker", `DECISIONS-2.md`), a change seen right after an idle pass can sit for up to 45 minutes, which defeats the wake. None of the three variants says what a throttled wake does. Fix: when a wake is throttled, the coordinator re-arms its wait with a timeout equal to the time left in the throttle window, so the pass runs as soon as it is allowed; the state is re-read then (level-triggered), so nothing is lost.

**N5. The receiver's payload check rests on a field whose visibility to the coordinator was never measured. Affects A, B and C. CODE-VERIFIED (test script and results).**
All three accept a wake only after checking payload `source`, `version`, `run` and `event_id`. `scripts/t0_cron.py` already sent `--payload '{"source":"coord-watch","version":1,"test":true}'` with `--from`, and T0-cron passed 3/3, so Orca accepts `--payload` from cron (this answers B's "`--payload` is not used by `orca_send` today, so LC1 covers it" for the cron path). But `results.md` T0 says "The coordinator's real wait (Claude session handling the message) was not exercised, only Orca's delivery". Whether `check --wait` output shows the payload to the coordinator is unmeasured. Fix: the live coordinator-handling check (B's LC4) must confirm the payload is visible; until then the body's second line repeats `source`, `version` and `run` so the check can run on the body alone.

**N6. Cron output and exit codes go nowhere by default. Affects A and C. Reasoning, not measured.**
C's `tick` prints one JSON object on every non-quiet tick and returns codes 0 to 8; A prints status on demand only, but its fallback sweep prints JSON. Under cron, stdout is mailed or dropped and exit codes are ignored, so these signals never reach `status`. Fix: the crontab line redirects stdout and stderr to a bounded log under the watcher's XDG state folder, and every outcome that `status` reports is written to the state file, not inferred from cron.

## 4. Delta table versus Round 1

Only rows whose pick changed or whose confidence moved by 15 points or more.

| Point | Round 1 pick | Round 2 pick | Reason (max 20 words) |
|---|---|---|---|
| S-002 | HYBRID: A package with detector seam (65) | HYBRID: A package, no detector interface yet (C's "no plugin framework") (75) | Two of three detectors lack a read tool; package boundary alone protects the ask relay |
| C-002 | HYBRID: A fresh `latest.json` input (70) | HYBRID: A input with profile pin and mismatch counter; B in-memory if N1 bites (55) | Net's sweep has no `--run`; ledger fallback may list several Runs (N1) |
| C-009 | HYBRID: `[SWEEP-CHANGE]`, A's id form (60) | HYBRID: `[SWEEP-CHANGE]`, C's id inputs incl. epoch, asks excluded (75) | Ask net keeps `[ASK-RELAY]`; nesting would break the "first body line" recognition rule |
| C-010 | HYBRID: A coalescing plus persist-before-send (65) | HYBRID: A single slot plus C's persist, `supersedes`, `duplicate_possible` (70) | C's overlap case is real; flags make it visible without a queue |
| C-014 | C (80) | C, replacing A's silent re-baseline entirely (95) | A's silent baseline can hide a merge or completion; conceded to C |
| X-005 | A: coalesce, new id (60) | HYBRID: A coalesce with C's flags and write order (70) | Same as C-010 |
| X-008 | A: no side-effect send (55) | B: side-effect send allowed later, gated by LC1 and a measured time margin (60) | Exit-code objection fails; only sender and 120 s margin remain, both testable |
| C-004 | HYBRID: B phases, A detector seam (70) | HYBRID: B phases with C's full scope, all terminal-read timeouts in Phase C (85) | Owner asked for a timeout on every read; A's deferral conceded |
| C-013 | B (65) | B plus kept 5-minute throttle and throttled-wake re-arm (80) | N2 and N4: throttle must stay; a throttled wake must not wait 45 minutes |

## Summary

A concedes the detector framework, the 55-minute health limit, silent re-baselining and the terminal-read deferral, and keeps cron plus an untouched net until LC1 and a timing measurement justify B's single job. New defects: the net's unpinned sweep (N1), B's dropped throttle and "The sweep" naming (N2, N3), a 45-minute delay for throttled wakes (N4), unmeasured payload visibility (N5), and lost cron output (N6).
